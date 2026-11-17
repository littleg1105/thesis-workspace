"""Build the SecReqGen pipeline diagrams.

Run:  python3 build.py
Output:
  pipeline_diagrams.html                      (this folder; open it in a browser)
  ../SecReqGen pipeline diagrams.pdf          (made with headless Google Chrome)

dfd.py   draws the shapes and arrows as inline SVG.
figs.py  holds the content and the position of each figure. Change a diagram there.
The fonts (IBM Plex) come from Google Fonts, so the build needs a network connection.
"""
import subprocess
from pathlib import Path

import dfd
import figs

HERE = Path(__file__).parent
F = {fn.__name__: fn() for fn in figs.ALL}

CSS = r"""
/* Layout: one column of numbered sections. Each section holds wide data-flow figures on a fixed grid. */
:root{
  --bg:#eef1f3; --fig-bg:#fafbfc; --surface:#ffffff; --ink:#15212a; --muted:#566772;
  --line:#cfd7dc; --line-strong:#8c9aa3; --arrow:#3d4c56; --ext:#e4e9ec;
  --ing:#0c7a70; --ing-t:#d9f0ec;
  --ret:#2257c0; --ret-t:#dfe8fb;
  --gen:#a15c00; --gen-t:#fbead0;
  --eva:#7b3bb0; --eva-t:#eee2f9;
  --warn:#b42318; --warn-t:#fde7e4;
  --exp:#3d4c56; --exp-t:#e4e9ec;
  --sans:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
  --mono:"IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;
  --cond:"IBM Plex Sans Condensed","IBM Plex Sans",system-ui,sans-serif;
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    --bg:#0e1418; --fig-bg:#141c22; --surface:#1b252d; --ink:#e4ebef; --muted:#93a4af;
    --line:#2c3a44; --line-strong:#5d6f7b; --arrow:#a9b8c2; --ext:#26333d;
    --ing:#4ecdc0; --ing-t:#103631;
    --ret:#82aaff; --ret-t:#182c52;
    --gen:#f2b057; --gen-t:#3b2a0f;
    --eva:#c99af2; --eva-t:#2f1f43;
    --warn:#ff8f85; --warn-t:#40191a;
    --exp:#a9b8c2; --exp-t:#26333d;
    color-scheme:dark;
  }
}
:root[data-theme="dark"]{
  --bg:#0e1418; --fig-bg:#141c22; --surface:#1b252d; --ink:#e4ebef; --muted:#93a4af;
  --line:#2c3a44; --line-strong:#5d6f7b; --arrow:#a9b8c2; --ext:#26333d;
  --ing:#4ecdc0; --ing-t:#103631;
  --ret:#82aaff; --ret-t:#182c52;
  --gen:#f2b057; --gen-t:#3b2a0f;
  --eva:#c99af2; --eva-t:#2f1f43;
  --warn:#ff8f85; --warn-t:#40191a;
  --exp:#a9b8c2; --exp-t:#26333d;
  color-scheme:dark;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 var(--sans)}
.page{max-width:1232px;margin:0 auto;padding-block:36px 64px;
  padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));
  display:flex;flex-direction:column;gap:56px}
.top{display:flex;flex-direction:column;gap:16px}
.eyebrow{font:500 12px var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:0}
h1{font:600 clamp(30px,5vw,46px)/1.05 var(--cond);margin:0;text-wrap:balance}
.lede{max-width:62ch;margin:0;color:var(--muted);font-size:16px}
.jump{display:flex;flex-wrap:wrap;gap:8px}
.jump a{font:500 13px var(--sans);color:var(--ink);text-decoration:none;padding:6px 12px;border:1px solid var(--line-strong);
  border-radius:999px;display:inline-flex;gap:8px;align-items:center;background:var(--surface)}
.jump a:hover{border-color:var(--ink)}
.jump a:focus-visible{outline:2px solid var(--ret);outline-offset:2px}
.dot{width:9px;height:9px;border-radius:2px;display:inline-block;flex:none}
.dot.l{background:var(--exp)} .dot.ing{background:var(--ing)} .dot.ret{background:var(--ret)}
.dot.gen{background:var(--gen)} .dot.eva{background:var(--eva)}
.legend{display:flex;flex-wrap:wrap;gap:10px 28px;padding:14px 16px;border:1px solid var(--line);border-radius:6px;
  background:var(--fig-bg);margin:0;list-style:none}
.legend li{display:flex;align-items:center;gap:10px;font-size:13px;color:var(--muted)}
.legend b{color:var(--ink);font-weight:600}
.legend svg{flex:none}
section{display:flex;flex-direction:column;gap:18px;scroll-margin-top:16px}
.shead{display:flex;flex-direction:column;gap:4px;border-top:2px solid var(--ink);padding-top:12px}
.lvl{font:600 12px var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:0;
  display:flex;align-items:center;gap:8px}
h2{font:600 28px/1.15 var(--cond);margin:0;text-wrap:balance}
h3{font:600 15px/1.3 var(--sans);margin:10px 0 0}
figure{margin:0;display:flex;flex-direction:column;gap:8px;min-width:0}
.figscroll{overflow-x:auto;background:var(--fig-bg);border:1px solid var(--line);border-radius:6px;padding:12px 16px}
.dfd{display:block;width:100%;height:auto}
figcaption{font-size:13.5px;color:var(--muted);max-width:84ch}
.facts{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px;margin:0}
.facts div{background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:9px 13px;
  display:flex;flex-direction:column;gap:2px;min-width:0}
.facts dt{font:500 11px var(--sans);letter-spacing:.05em;text-transform:uppercase;color:var(--muted)}
.facts dd{margin:0;font:500 13px/1.4 var(--mono);overflow-wrap:anywhere}
.src{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:0;font-size:12.5px;color:var(--muted)}
.src code{font:400 12px var(--mono);background:var(--surface);border:1px solid var(--line);padding:2px 7px;
  border-radius:4px;color:var(--ink);overflow-wrap:anywhere}
.tblwrap{overflow-x:auto}
.cmp{border-collapse:collapse;width:100%;min-width:600px;font-size:13.5px;background:var(--surface)}
.cmp th,.cmp td{border:1px solid var(--line);padding:8px 12px;text-align:left;vertical-align:top}
.cmp thead th{font-weight:600;background:var(--fig-bg)}
.cmp tbody th{font-weight:500;color:var(--muted);white-space:nowrap}
.cmp code{font:400 12.5px var(--mono)}
footer{font-size:13px;color:var(--muted);border-top:1px solid var(--line);padding-top:16px}
footer p{margin:0 0 6px;max-width:84ch}

/* ---- diagram vocabulary ---- */
svg text{font-family:var(--sans)}
.tt{font:600 12.5px var(--sans);fill:var(--ink)}
.tb{font:400 11.5px var(--sans);fill:var(--ink)}
.tm{font:400 10.5px var(--mono);fill:var(--ink)}
.tl{font:500 10.5px var(--sans);fill:var(--muted)}
svg .mu{fill:var(--muted)}
svg .b{font-weight:600}
svg .wn{fill:var(--warn)}
.num{font:600 11px var(--mono)}
.n-ing{fill:var(--ing)} .n-ret{fill:var(--ret)} .n-gen{fill:var(--gen)} .n-eva{fill:var(--eva)} .n-exp{fill:var(--exp)}
.pbody{fill:var(--surface)}
.band-ing{fill:var(--ing-t)} .band-ret{fill:var(--ret-t)} .band-gen{fill:var(--gen-t)}
.band-eva{fill:var(--eva-t)} .band-exp{fill:var(--exp-t)}
.p{fill:none;stroke-width:1.4}
.p-ing{stroke:var(--ing)} .p-ret{stroke:var(--ret)} .p-gen{stroke:var(--gen)} .p-eva{stroke:var(--eva)} .p-exp{stroke:var(--exp)}
.p.chunkbox{fill:var(--ing-t)}
.dash{stroke-dasharray:5 4}
.e{fill:var(--ext);stroke:var(--ink);stroke-width:1.6}
.stbg{fill:var(--surface)} .sttag{fill:var(--ext)} .st{fill:none;stroke:var(--ink);stroke-width:1.4}
.d{fill:var(--surface);stroke:var(--line-strong);stroke-width:1.2}
.dfold{fill:none;stroke:var(--line-strong);stroke-width:1.2}
.dm{fill:var(--surface);stroke:var(--ink);stroke-width:1.4}
.nt{stroke-width:1.2;stroke-dasharray:4 3}
.nt-warn{fill:var(--warn-t);stroke:var(--warn)} .nt-info{fill:var(--surface);stroke:var(--line-strong)}
.tw-warn{fill:var(--warn)} .tw-info{fill:var(--ink)}
.lane{stroke:none} .lane-gen{fill:var(--gen-t)}
.grp{fill:none;stroke:var(--line-strong);stroke-width:1.2;stroke-dasharray:6 5}
.lbg{fill:var(--fig-bg);opacity:.9} .lbg.solid{opacity:1}
.ar{fill:none;stroke:var(--arrow);stroke-width:1.4}
.ahf{fill:var(--arrow)}
.lead{fill:none;stroke:var(--warn);stroke-width:1.2;stroke-dasharray:3 3}
.cb{stroke:none} .bw{fill:var(--warn-t)} .b1{fill:var(--ing-t)} .b2{fill:var(--ing-t);opacity:.55}
.axis{stroke:var(--ink);stroke-width:1.2}
.lim{stroke-width:2} .lim-now{stroke:var(--ret)} .lim-old{stroke:var(--warn);stroke-dasharray:5 4}
.brk{fill:none;stroke:var(--line-strong);stroke-width:1.2}
.blk{fill:var(--surface);stroke:var(--line-strong);stroke-width:1.2}
.blk-hi{fill:var(--gen-t);stroke:var(--gen);stroke-width:1.6}
.blk-empty{fill:none;stroke-dasharray:4 4}
.eq{font:500 14px var(--mono);fill:var(--muted)} .eqd{font:700 15px var(--mono);fill:var(--gen)}
.cell{fill:var(--surface);stroke:var(--line-strong);stroke-width:1}
.c-used{fill:var(--ext)}
.c-match{fill:var(--eva-t);stroke:var(--eva);stroke-width:1.6}
.c-part{fill:var(--gen-t);stroke:var(--gen);stroke-width:1.6}
.c-none{fill:var(--warn-t);stroke:var(--warn);stroke-width:1.6}
.zone{stroke:none}
.z-drop{fill:var(--ext)} .z-keep{fill:var(--surface)}
.zone.z-typ{fill:var(--ret-t);stroke:var(--ret);stroke-width:1.4}
.strike{stroke:var(--muted);stroke-width:1}
.rule{stroke:var(--line);stroke-width:1}

/* ---- PDF ---- */
@page{size:340mm 255mm;margin:10mm}
@media print{
  :root{--bg:#ffffff}
  *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
  .page,.top,section,figure{display:block}
  .page{max-width:none;padding:0}
  .top > * + *{margin-top:12px}
  .jump{display:none}
  section{break-before:page}
  #level-0{break-before:auto;margin-top:26px}
  section > * + *{margin-top:14px}
  figure > figcaption{margin-top:6px}
  figure,.facts,.tblwrap,.legend,footer{break-inside:avoid}
  .shead,h3{break-after:avoid}
  .figscroll{overflow:visible}
  .dfd{min-width:0 !important}
  footer{margin-top:22px}
}
"""

LEGEND = """
<ul class="legend" aria-label="Legend">
  <li><svg width="46" height="26" viewBox="0 0 46 26" aria-hidden="true"><rect x="1" y="1" width="44" height="24" rx="6" class="pbody"/><path d="M1,10 V7 Q1,1 7,1 H39 Q45,1 45,7 V10 Z" class="band-exp"/><rect x="1" y="1" width="44" height="24" rx="6" class="p p-exp"/></svg><span><b>Process.</b> A step in the code.</span></li>
  <li><svg width="46" height="26" viewBox="0 0 46 26" aria-hidden="true"><rect x="1" y="3" width="44" height="20" class="stbg"/><rect x="1" y="3" width="12" height="20" class="sttag"/><path d="M45,3 H1 V23 H45" class="st"/><line x1="13" y1="3" x2="13" y2="23" class="st"/></svg><span><b>Data store.</b> A file or a database.</span></li>
  <li><svg width="46" height="26" viewBox="0 0 46 26" aria-hidden="true"><rect x="1" y="3" width="44" height="20" class="e"/></svg><span><b>External.</b> A person or a server.</span></li>
  <li><svg width="46" height="26" viewBox="0 0 46 26" aria-hidden="true"><path d="M1,3 H37 L45,11 V23 H1 Z" class="d"/><path d="M37,3 V11 H45" class="dfold"/></svg><span><b>Data.</b> It moves between steps.</span></li>
  <li><svg width="46" height="26" viewBox="0 0 46 26" aria-hidden="true"><rect x="1" y="1" width="44" height="24" rx="6" class="pbody"/><rect x="1" y="1" width="44" height="24" rx="6" class="p p-ret dash"/></svg><span><b>Dashed.</b> Only in the experiment configuration.</span></li>
  <li><svg width="46" height="26" viewBox="0 0 46 26" aria-hidden="true"><rect x="1" y="3" width="44" height="20" rx="4" class="nt nt-warn"/></svg><span><b>Note.</b> A limit or a known problem.</span></li>
</ul>
"""


def fig(name, caption):
    return (f'<figure><div class="figscroll">{F[name].svg()}</div>'
            f"<figcaption>{caption}</figcaption></figure>")


def facts(pairs):
    return '<dl class="facts">' + "".join(
        f"<div><dt>{dfd.esc(k)}</dt><dd>{dfd.esc(v)}</dd></div>" for k, v in pairs) + "</dl>"


def src(refs):
    return '<p class="src"><span>Code:</span>' + "".join(f"<code>{dfd.esc(r)}</code>" for r in refs) + "</p>"


def head(level, title, dot):
    return (f'<div class="shead"><p class="lvl"><span class="dot {dot}"></span>{level}</p>'
            f"<h2>{title}</h2></div>")


BODY = f"""
<div class="page">
<header class="top">
  <p class="eyebrow">SecReqGen · data-flow diagrams</p>
  <h1>How the pipeline works</h1>
  <p class="lede">A user story goes in. Scored security requirements come out. The diagrams show the same tool at three zoom levels.</p>
  <nav class="jump" aria-label="Sections">
    <a href="#level-0"><span class="dot l"></span>Level 0</a>
    <a href="#level-1"><span class="dot l"></span>Level 1</a>
    <a href="#ingestion"><span class="dot ing"></span>1.0 Ingestion</a>
    <a href="#retrieval"><span class="dot ret"></span>2.0 Retrieval</a>
    <a href="#generation"><span class="dot gen"></span>3.0 Generation</a>
    <a href="#evaluation"><span class="dot eva"></span>4.0 Evaluation</a>
  </nav>
  {LEGEND}
</header>

<section id="level-0">
  {head("Level 0", "The tool and the things around it", "l")}
  {fig("level0", "The full tool is one box. Stores D2 to D6 are inputs. D7 and the requirements file are outputs. Dashed lines exist only in the experiment configuration.")}
</section>

<section id="level-1">
  {head("Level 1", "The four parts", "l")}
  {fig("level1", "Each numbered box is one part of the tool. Part 3.0 sends the same story through two arms. Part 4.0 compares the arms.")}
  <h3>One experiment cell</h3>
  {fig("level1_cell", "The experiment script does these six steps for each model and each project.")}
  {src(["scripts/run_cross_family_winning_config.py:333", "cli.py:81 ingest", "cli.py:477 generate", "cli.py:858 evaluate"])}
</section>

<section id="ingestion">
  {head("Level 2 · part 1.0", "Ingestion", "ing")}
  {fig("ingestion", "A Markdown file becomes chunks. Each chunk becomes one vector in the database.")}
  <h3>The same steps on one small file</h3>
  {fig("chunk_example", "Three chunks come out. Each chunk starts with its heading path, so the vector also carries the place of the text in the document.")}
  {facts([
      ("Largest chunk", "512 tokens (tiktoken cl100k_base)"),
      ("Overlap", "50 tokens"),
      ("Headings that start a section", "levels 1, 2 and 3"),
      ("Vector", "768 numbers, length 1"),
      ("Chunk ID", "chunk_ + 12 hex digits of SHA-256(path:index)"),
      ("Collections", "policies, architecture, standards, system_context"),
  ])}
  <div class="tblwrap"><table class="cmp">
    <thead><tr><th></th><th>Experiment script</th><th>CLI <code>ingest documents</code></th></tr></thead>
    <tbody>
      <tr><th>Files</th><td><code>**/*.md</code></td><td><code>.md .markdown .pdf .docx .yaml .yml</code></td></tr>
      <tr><th>Before ingest</th><td>Empties the vector DB</td><td>Keeps the rows that are there</td></tr>
      <tr><th>Collection</th><td>All chunks go to <code>architecture</code></td><td>From <code>--type</code> (default: <code>policies</code>)</td></tr>
      <tr><th>Other formats</th><td>Not used</td><td>PDF: one page at a time. YAML: one chunk.</td></tr>
    </tbody>
  </table></div>
  {src(["ingestion/loader.py:59", "ingestion/chunker.py:155", "ingestion/chunker.py:397", "ingestion/chunker.py:531",
        "ingestion/embedder.py:100", "retrieval/vectorstore.py:150", "scripts/run_cross_family_winning_config.py:307"])}
</section>

<section id="retrieval">
  {head("Level 2 · part 2.0", "Retrieval", "ret")}
  {fig("retrieval", "Solid boxes are the base retriever. Dashed boxes are the code search that the experiment configuration adds.")}
  <h3>The similarity limit</h3>
  {fig("sim_scale", "With the limit at 0.7, no chunk passed and every query got the fallback text. The band of typical scores comes from a comment in config.py.")}
  {facts([
      ("Chunks kept (top_k)", "5"),
      ("Candidates for the reranker", "30"),
      ("Similarity limit", "0.4"),
      ("Collections searched", "policies, architecture, standards"),
      ("Query text", "Security requirements: <terms> Feature: <title> Requirements: <criteria>"),
      ("Code search", "3 patterns, 3 lines each, 5 hits kept, 20 s per pattern"),
      ("Merged context", "8 chunks at most"),
      ("Agent call", "400 output tokens, temperature 0.1"),
  ])}
  {src(["retrieval/retriever.py:139", "retrieval/retriever.py:238", "retrieval/retriever.py:328",
        "retrieval/reranker.py:76", "retrieval/vectorstore.py:41", "retrieval/vectorstore.py:217",
        "scripts/run_cross_family_winning_config.py:159", "scripts/run_cross_family_winning_config.py:232"])}
</section>

<section id="generation">
  {head("Level 2 · part 3.0", "Generation", "gen")}
  <h3>What each arm sends to the model</h3>
  {fig("prompts", "The experiment templates in data/winning_prompts/. The arms differ in two blocks: the retrieved context and the task text. One heading name is also different. The built-in templates have the same blocks, without the two worked examples.")}
  <h3>From prompt to requirements</h3>
  {fig("generation", "Both arms use these steps. Only the prompt is different.")}
  {facts([
      ("Endpoint", "POST /api/generate"),
      ("Temperature", "0.1"),
      ("Output limit", "4096 tokens"),
      ("Time limit for one call", "120 s"),
      ("Tries on bad JSON", "3 (waits: 1 s, 2 s)"),
      ("Fields in one requirement", "10"),
      ("ASVS categories", "V1 to V14"),
      ("Priorities", "critical, high, medium, low"),
  ])}
  {src(["generation/generator.py:111", "generation/generator.py:232", "generation/generator.py:281",
        "generation/generator.py:409", "generation/prompts.py:184", "generation/llm_client.py:178",
        "data/winning_prompts/"])}
</section>

<section id="evaluation">
  {head("Level 2 · part 4.0", "Evaluation", "eva")}
  <h3>One run</h3>
  {fig("eval_run", "One run makes the two sets of requirements and scores each set against the ground truth.")}
  <h3>How one story is scored</h3>
  {fig("match_example", "The scores in the grid are invented for this example. The rules are the rules in the code.")}
  <h3>N runs and the statistics</h3>
  {fig("eval_stats", "The main test uses one pair for each story. The test by run is a second check.")}
  {facts([
      ("Match", "similarity 0.85 or more"),
      ("Partial", "0.70 to below 0.85"),
      ("No match", "below 0.70"),
      ("Text that is compared", "title + description"),
      ("Main test", "Wilcoxon signed-rank, paired by story"),
      ("Effect size", "Cohen's d_z"),
  ])}
  {src(["evaluation/baseline.py:217", "evaluation/semantic_matcher.py:197", "evaluation/metrics.py:139",
        "evaluation/pipeline.py:232", "evaluation/multi_run.py:150", "evaluation/multi_run.py:312",
        "evaluation/multi_run.py:448"])}
</section>

<footer>
  <p>Source: <code>coded_project/secreqgen/src/secreqgen/</code> and <code>scripts/run_cross_family_winning_config.py</code>, read on 2026-11-15.</p>
  <p>All numbers on this page are parameters in the code. They are not experiment results.</p>
</footer>
</div>
"""

HEAD = """<title>SecReqGen Pipeline Diagrams</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Sans+Condensed:wght@600&display=swap">
"""

doc = ('<!doctype html><html lang="en" data-theme="light"><head><meta charset="utf-8">'
       '<meta name="viewport" content="width=device-width,initial-scale=1">'
       + HEAD + "<style>" + CSS + "</style></head><body>" + BODY + "</body></html>")
html_path = HERE / "pipeline_diagrams.html"
html_path.write_text(doc, encoding="utf-8")
print(f"wrote {html_path}")
for w in dfd.WARNINGS:
    print("WARN", w)

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
pdf_path = HERE.parent / "SecReqGen pipeline diagrams.pdf"
if Path(CHROME).exists():
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=8000", f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                   check=True, capture_output=True)
    print(f"wrote {pdf_path}")
else:
    print("Google Chrome not found. Open pipeline_diagrams.html and print it to PDF.")
