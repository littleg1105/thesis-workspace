#!/usr/bin/env python3
"""Render Slides-format slide files to 1920x1080 PNGs with headless Chrome and
report layout problems the static lint cannot see.

Usage: render.py <slides-dir> <out-dir> [slide-id ...]

Each <section> is wrapped in a preview page that approximates the viewer's base
styles (margins reset, border-box, section = 1920x1080 positioned canvas, notes
hidden). The page measures itself after the web fonts load and the report is
read back with --dump-dom. Chrome runs with a throwaway profile per slide, so
the user's own browser profile is never touched.

Checks: content below/right of the safe area, text wider than its box, text
under 24px, pinned text boxes overlapping each other, missing section.
"""
import concurrent.futures
import html
import json
import pathlib
import re
import subprocess
import sys

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONTS = [
    "https://fonts.googleapis.com/css2?family=Source+Serif+4:wght@400..700&display=swap",
    "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&display=swap",
    "https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500&display=swap",
]
BASE_CSS = """
*{margin:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;overflow:hidden;background:#777}
section{position:relative;width:1920px;height:1080px;overflow:hidden}
section > aside{display:none}
ul,ol{padding-left:1.25em}
table{border-collapse:collapse;width:100%}
th,td{text-align:left;vertical-align:top;padding:8px 16px 8px 0}
th{font-weight:600}
"""
PROBE_JS = r"""
function label(el){
  const t=(el.textContent||'').trim().replace(/\s+/g,' ').slice(0,60);
  return el.tagName.toLowerCase()+' "'+t+'"';
}
function textRect(el){
  const r=document.createRange(); r.selectNodeContents(el); return r.getBoundingClientRect();
}
function hit(a,b){return a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1;}
function probe(){
  const out={issues:[],fonts:document.fonts?document.fonts.status:'n/a'};
  const sec=document.querySelector('section');
  if(!sec){out.issues.push({kind:'no-section'});return out;}
  out.id=sec.id;
  const cs0=getComputedStyle(sec);
  const limB=1080-parseFloat(cs0.paddingBottom), limR=1920-parseFloat(cs0.paddingRight);
  out.safe={bottom:limB,right:limR};
  let maxB=0;
  for(const el of sec.querySelectorAll('*')){
    if(el.tagName==='ASIDE'||el.closest('aside'))continue;
    const cs=getComputedStyle(el);
    if(cs.display==='none')continue;
    const r=el.getBoundingClientRect();
    if(!r.width&&!r.height)continue;
    const footer=cs.position==='absolute'&&cs.bottom==='64px';
    const hasText=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
    if(!footer){
      maxB=Math.max(maxB,r.bottom);
      if(r.bottom>limB+1)out.issues.push({kind:'below-safe-area',el:label(el),bottom:Math.round(r.bottom),limit:limB});
      if(r.right>limR+1)out.issues.push({kind:'right-of-safe-area',el:label(el),right:Math.round(r.right),limit:limR});
    }
    if(hasText){
      if(parseFloat(cs.fontSize)<24)out.issues.push({kind:'font-under-24',el:label(el),size:cs.fontSize});
      if(el.scrollWidth>el.clientWidth+2&&cs.display!=='inline')out.issues.push({kind:'text-wider-than-box',el:label(el),scrollWidth:el.scrollWidth,clientWidth:el.clientWidth});
      const tr=textRect(el);
      if(!footer&&tr.bottom>limB+1&&tr.height>0)out.issues.push({kind:'text-below-safe-area',el:label(el),bottom:Math.round(tr.bottom),limit:limB});
    }
  }
  out.contentBottom=Math.round(maxB);
  const pinned=[...sec.querySelectorAll('p,h1,h2,h3')].filter(e=>!e.closest('aside')&&getComputedStyle(e).position==='absolute');
  for(let i=0;i<pinned.length;i++)for(let j=i+1;j<pinned.length;j++){
    const a=textRect(pinned[i]),b=textRect(pinned[j]);
    if(a.width&&b.width&&hit(a,b))out.issues.push({kind:'pinned-text-overlap',a:label(pinned[i]),b:label(pinned[j])});
  }
  return out;
}
function finish(){
  let rep; try{rep=probe();}catch(e){rep={issues:[{kind:'probe-error',msg:String(e)}]};}
  const pre=document.createElement('pre'); pre.id='__report'; pre.style.display='none';
  pre.textContent=JSON.stringify(rep); document.body.appendChild(pre);
}
window.addEventListener('load',()=>{
  (document.fonts?document.fonts.ready:Promise.resolve()).then(()=>setTimeout(finish,400));
});
"""


def wrap(section_html: str) -> str:
    links = "".join(f'<link rel="stylesheet" href="{u}">' for u in FONTS)
    return (
        '<!doctype html><html><head><meta charset="utf-8">'
        f"{links}<style>{BASE_CSS}</style></head><body>"
        f"{section_html}<script>{PROBE_JS}</script></body></html>"
    )


def chrome(profile: pathlib.Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [
            CHROME, "--headless=new", f"--user-data-dir={profile}",
            "--disable-gpu", "--hide-scrollbars", "--no-first-run",
            "--no-default-browser-check", "--force-device-scale-factor=1",
            "--window-size=1920,1080", "--virtual-time-budget=8000", *extra,
        ],
        capture_output=True, text=True, timeout=120,
    )


def render(slide: pathlib.Path, out: pathlib.Path) -> tuple[str, dict]:
    sid = slide.stem
    page = out / "pages" / f"{sid}.html"
    page.write_text(wrap(slide.read_text()))
    profile = out / "profiles" / sid
    png = out / f"{sid}.png"
    chrome(profile, f"--screenshot={png}", page.as_uri())
    dom = chrome(profile, "--dump-dom", page.as_uri()).stdout
    m = re.search(r'<pre id="__report"[^>]*>(.*?)</pre>', dom, re.S)
    report = json.loads(html.unescape(m.group(1))) if m else {"issues": [{"kind": "no-report"}]}
    report["png"] = str(png) if png.exists() else None
    return sid, report


def main() -> None:
    slides_dir, out = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve()
    wanted = set(sys.argv[3:])
    (out / "pages").mkdir(parents=True, exist_ok=True)
    (out / "profiles").mkdir(parents=True, exist_ok=True)
    slides = sorted(p for p in slides_dir.glob("*.html") if not wanted or p.stem in wanted)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = dict(pool.map(lambda s: render(s, out), slides))
    (out / "report.json").write_text(json.dumps(results, indent=1))
    for sid, rep in results.items():
        issues = rep.get("issues", [])
        status = "ok" if not issues else f"{len(issues)} issue(s)"
        print(f"{sid:16} bottom={rep.get('contentBottom')}/{rep.get('safe', {}).get('bottom')} fonts={rep.get('fonts')} {status}")
        for i in issues[:8]:
            print("   ", json.dumps(i, ensure_ascii=False))


if __name__ == "__main__":
    main()
