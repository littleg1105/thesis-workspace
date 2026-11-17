import os, re, json, sys, collections
os.environ["HF_HUB_OFFLINE"] = "1"; os.environ["TRANSFORMERS_OFFLINE"] = "1"
from pathlib import Path
from transformers import AutoTokenizer
from secreqgen.ingestion.chunker import ArchitectureAwareChunker, Section

tok = AutoTokenizer.from_pretrained("sentence-transformers/all-mpnet-base-v2")
LIMIT = 382  # 384 minus the two special tokens
R = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases")
PROJ = ["mastodon", "keycloak", "bitwarden"]
MODELS = ["qwen3_8_27b", "gemma4_26b"]
ch = ArchitectureAwareChunker()

def ntok(t):
    return len(tok(t, add_special_tokens=False)["input_ids"])

stories = {}; docs_dir = {}
for p in PROJ:
    d = json.load(open(R / "study2" / p / "stories.json"))
    docs_dir[p] = R / d["docs_dir"]; stories[p] = d["stories"]

SECS = {}
RAW = {}
for p in PROJ:
    secs = []; raw = {}
    for f in sorted(docs_dir[p].rglob("*.md")):
        rel = str(f.relative_to(docs_dir[p]))
        txt = f.read_text(errors="replace")
        raw[rel] = txt
        content = ch._strip_front_matter(txt)
        ss = ch._parse_markdown_structure(content) or [Section("", 0, content, [])]
        for i, s in enumerate(ss):
            pre = ch._format_hierarchy_prefix(s.hierarchy)
            full = pre + s.content if pre else s.content
            chunks = ch._chunk_section(s, rel, 0)
            secs.append(dict(file=rel, idx=i, hier=s.hierarchy, text=full, pre=pre, body=s.content,
                             chunks=[c.content for c in chunks]))
    SECS[p] = secs; RAW[p] = raw

def form_at(sec, pos):
    t = sec["text"]
    pre_len = len(sec["pre"])
    if pos < pre_len:
        return "heading"
    infence = False
    line_start = t.rfind("\n", 0, pos) + 1
    for line in t[:line_start].split("\n"):
        if line.lstrip().startswith("```") or line.lstrip().startswith("~~~"):
            infence = not infence
    line_end = t.find("\n", pos); line_end = len(t) if line_end < 0 else line_end
    line = t[line_start:line_end]
    if infence or line.lstrip().startswith("```"):
        return "fenced code"
    if re.match(r"^#{1,6}\s", line):
        return "heading"
    if line.lstrip().startswith("|"):
        return "table row"
    if line[: pos - line_start].count("`") % 2 == 1:
        return "backticks"
    return "plain prose"

def occ_positions(t, name):
    out = []; i = t.find(name)
    while i >= 0:
        out.append(i); i = t.find(name, i + 1)
    return out

names = {}
for p in PROJ:
    for s in stories[p]:
        st = " ".join([s["title"], s["story"]] + list(s["acceptance_criteria"]))
        for n in dict.fromkeys(s["fact_sheet"]["identifiers"]):
            info = dict(p=p, sid=s["id"], name=n, in_story=(n in st), secs=[], files=set())
            for sec in SECS[p]:
                ps = occ_positions(sec["text"], n)
                if not ps: continue
                info["files"].add(sec["file"])
                first_form = form_at(sec, ps[0])
                inside = []; after = []
                for q in ps:
                    end = q + len(n)
                    (inside if ntok(sec["text"][:end]) <= LIMIT else after).append(q)
                real_in = False
                for c in sec["chunks"]:
                    for q in occ_positions(c, n):
                        if ntok(c[: q + len(n)]) <= LIMIT: real_in = True; break
                    if real_in: break
                info["secs"].append(dict(file=sec["file"], idx=sec["idx"], form=first_form, n_in=len(inside),
                                         n_after=len(after), real_in=real_in, only_after=(len(inside) == 0)))
            info["raw_files"] = {f for f, t in RAW[p].items() if n in t}
            names[(p, s["id"], n)] = info

def groups():
    for p in PROJ + ["TOTAL"]:
        yield p, [v for k, v in names.items() if p == "TOTAL" or k[0] == p]

def table(rows, header):
    w = [max(len(str(x)) for x in col) for col in zip(header, *rows)]
    f = lambda r: "| " + " | ".join(str(x).ljust(w[i]) for i, x in enumerate(r)) + " |"
    print(f(header)); print("|" + "|".join("-" * (x + 2) for x in w) + "|")
    for r in rows: print(f(r))
    print()

print("##### POINT 1")
rows = []
for g, vs in groups():
    N = len(vs)
    ins = sum(v["in_story"] for v in vs)
    nodoc = sum(1 for v in vs if not v["files"])
    onefile = sum(1 for v in vs if len(v["files"]) == 1)
    multi = sum(1 for v in vs if len(v["files"]) > 1)
    secn = sorted(len(v["secs"]) for v in vs)
    med = secn[len(secn) // 2]
    forms = collections.Counter(s["form"] for v in vs for s in v["secs"])
    rows.append([g, N, ins, N - ins, nodoc, onefile, multi, med, max(secn),
                 forms["heading"], forms["table row"], forms["backticks"], forms["fenced code"], forms["plain prose"]])
table(rows, ["group", "names", "in story text", "not in story", "in no doc file", "1 file", ">1 file", "median sections", "max sections",
             "form:heading", "table row", "backticks", "fenced code", "prose"])
print("Per story")
rows = []
for p in PROJ:
    for s in stories[p]:
        vs = [v for k, v in names.items() if k[1] == s["id"]]
        rows.append([s["id"], len(vs), sum(v["in_story"] for v in vs), sum(1 for v in vs if not v["files"]),
                     sum(1 for v in vs if v["in_story"] and not v["files"]),
                     sum(len(v["secs"]) for v in vs)])
table(rows, ["story", "names", "in story text", "in no doc", "in story AND in no doc", "name-section pairs"])
print("Names NOT in story text: count, and how many of those are in no doc file")
for g, vs in groups():
    ns = [v for v in vs if not v["in_story"]]
    print(" ", g, len(ns), sum(1 for v in ns if not v["files"]))
print()
print("Names in no doc file:")
for k, v in names.items():
    if not v["files"]: print(" ", k[0], k[1], k[2], "(in story)" if v["in_story"] else "")
print()

print("##### POINT 2  (limit %d word pieces, mpnet tokenizer; section = whole heading section, before any 512-token split)" % LIMIT)
rows = []
for g, vs in groups():
    occ_in = sum(s["n_in"] for v in vs for s in v["secs"]); occ_af = sum(s["n_after"] for v in vs for s in v["secs"])
    pairs = [s for v in vs for s in v["secs"]]
    pa = sum(1 for s in pairs if s["only_after"])
    hidden_all = sum(1 for v in vs if v["secs"] and all(s["only_after"] for s in v["secs"]))
    has = sum(1 for v in vs if v["secs"])
    real_hidden = sum(1 for v in vs if v["secs"] and not any(s["real_in"] for s in v["secs"]))
    rows.append([g, occ_in, occ_af, len(pairs), pa, has, hidden_all, real_hidden])
table(rows, ["group", "occ inside", "occ after cut", "name-section pairs", "pairs only after cut", "names in docs",
             "hidden in ALL sections (section view)", "hidden in ALL real chunks"])
print("Per story")
rows = []
for p in PROJ:
    for s in stories[p]:
        vs = [v for k, v in names.items() if k[1] == s["id"] and v["secs"]]
        rows.append([s["id"], len(vs), sum(1 for v in vs if all(x["only_after"] for x in v["secs"])),
                     sum(1 for v in vs if any(not x["only_after"] for x in v["secs"])),
                     sum(1 for v in vs if not any(x["real_in"] for x in v["secs"]))])
table(rows, ["story", "names in docs", "only after cut everywhere", "inside cut somewhere", "hidden in real chunks"])
sz = [ntok(sec["text"]) for p in PROJ for sec in SECS[p]]
print("Sections total:", len(sz), "; longer than", LIMIT, "pieces:", sum(1 for x in sz if x > LIMIT),
      "; sections the chunker splits (>512 cl100k tokens):", sum(1 for p in PROJ for s in SECS[p] if len(s["chunks"]) > 1))
print()

print("##### POINT 3")
HDR = re.compile(r"^### \[(\d+)\] (.+?) > (.*?) \(Relevance: ([\d.]+)\)\s*$", re.M)
cat_rows = []
detail = []
for p in PROJ:
    for m in MODELS:
        fr = json.load(open(R / "study2b" / p / m / "retrieval_frozen.json"))
        for s in stories[p]:
            ctx = fr[s["id"]]["context"]
            hs = list(HDR.finditer(ctx))
            doc_text = []; files = set(); codes = []
            for i, h in enumerate(hs):
                end = hs[i + 1].start() if i + 1 < len(hs) else len(ctx)
                body = ctx[h.start():end]
                second = body.split("\n")[1] if "\n" in body else ""
                if second.startswith("### code search hit"): codes.append(body)
                else: doc_text.append(body); files.add(h.group(2))
            dt = "\n".join(doc_text); ct = "\n".join(codes)
            touched = set()
            for f in files:
                touched |= {r for r in RAW[p] if r == f or os.path.basename(r) == f}
            found = miss = a = b = c = codeonly = 0
            miss_list = []
            ids = list(dict.fromkeys(s["fact_sheet"]["identifiers"]))
            for n in ids:
                v = names[(p, s["id"], n)]
                if n in dt: found += 1; continue
                miss += 1
                if n in ct: codeonly += 1
                if not v["raw_files"]: cat = "c"; c += 1
                elif v["files"] & touched: cat = "a"; a += 1
                elif v["files"]: cat = "b"; b += 1
                else: cat = "c"; c += 1
                miss_list.append((n, cat))
            cat_rows.append([p, s["id"], m, len(hs) - len(codes), len(codes), len(ids), found, miss, a, b, c, codeonly])
            detail.append((s["id"], m, miss_list))
table(cat_rows, ["project", "story", "model", "doc passages", "code hits", "names", "in doc passages", "missed",
                 "a: right page wrong section", "b: wrong page", "c: nowhere in docs", "missed but in code hits"])
print("Totals")
rows = []
for p in PROJ + ["TOTAL"]:
    for m in MODELS + ["both"]:
        rs = [r for r in cat_rows if (p == "TOTAL" or r[0] == p) and (m == "both" or r[2] == m)]
        rows.append([p, m] + [sum(r[i] for r in rs) for i in range(5, 12) if i != 5 or True][0:0] + [sum(r[i] for r in rs) for i in (5, 6, 7, 8, 9, 10, 11)])
table(rows, ["project", "model", "names", "found", "missed", "a", "b", "c", "missed but in code hits"])
print("Missed names (story, model, name:category):")
for sid, m, ml in detail:
    if ml: print(" ", sid, m, ", ".join(f"{n}:{c}" for n, c in ml))
print()

print("##### POINT 4")
byname = collections.defaultdict(lambda: dict(files=set(), stories=set()))
for (p, sid, n), v in names.items():
    byname[(p, n)]["files"] |= v["files"]; byname[(p, n)]["stories"].add(sid)
dist = collections.Counter()
for (p, n), v in byname.items():
    nf = len(v["files"]); dist["0" if nf == 0 else "1" if nf == 1 else "2-3" if nf <= 3 else "4+"] += 1
print("Names by number of files:", dict(dist), "of", len(byname), "unique (project,name)")
top = sorted(byname.items(), key=lambda kv: (-len(kv[1]["files"]), kv[0][1]))[:10]
for (p, n), v in top:
    fl = sorted(v["files"])
    print(f"- {p} {n}: {len(fl)} files; stories {sorted(v['stories'])}; files: {', '.join(fl[:14])}{' ...+%d' % (len(fl) - 14) if len(fl) > 14 else ''}")
print("\nTop 5 by project:")
for p in PROJ:
    t = sorted([(k, v) for k, v in byname.items() if k[0] == p], key=lambda kv: (-len(kv[1]["files"]), kv[0][1]))[:5]
    print(" ", p, "; ".join(f"{k[1]}={len(v['files'])}" for k, v in t))
print()

print("##### POINT 5")
def first_heading(txt):
    txt = ch._strip_front_matter(txt)
    m = re.search(r"^#{1,6}\s+(.+)$", txt, re.M)
    return m.group(1).strip() if m else ""
FOLD = {"mastodon": docs_dir["mastodon"], "keycloak": docs_dir["keycloak"], "bitwarden": docs_dir["bitwarden"],
        "mattermost": R / "mattermost/docs", "gitlab": R / "gitlab/docs"}
def label(rel):
    parts = rel.split("/")
    if len(parts) > 1: return parts[0]
    base = parts[0][:-3]
    if base in ("README", "SECURITY"): return None
    return re.split(r"[_-]", base)[0]
for p, d in FOLD.items():
    fs = sorted(x.relative_to(d) for x in d.rglob("*") if x.is_file())
    mds = [str(x) for x in fs if x.suffix == ".md"]
    others = [str(x) for x in fs if x.suffix != ".md"]
    cnt = collections.Counter(); nolab = []
    for rel in mds:
        l = label(rel)
        if l is None: nolab.append(rel)
        else: cnt[l] += 1
    print(f"{p}: {len(mds)} md files; other files: {others}")
    print("  rule 1 (prefix of file name before first _ or -, or first folder):", dict(cnt.most_common()))
    print("  no label:", nolab)
    print("  first headings (first 4 files):", [(m, first_heading((d / m).read_text(errors='replace'))) for m in mds[:4]])
    if p == "keycloak":
        kw = collections.Counter(); unl = []
        for rel in mds:
            if not rel.startswith("partials-"): continue
            hd = first_heading((d / rel).read_text(errors="replace")).lower(); key = (rel + " " + hd).lower()
            if any(x in key for x in ("saml", "idp", "sp_", "keystore", "key_pems", "assertion")): kw["saml-adapter"] += 1
            elif any(x in key for x in ("oidc", "oauth", "openid", "fapi")): kw["oidc-adapter"] += 1
            else: kw["unlabelled"] += 1; unl.append(rel)
        print("  rule 2 for partials-* (keyword in file name or first heading):", dict(kw), "unlabelled:", unl)
print()

print("##### POINT 6")
def forms_for(p, n):
    f = set()
    for sec in SECS[p]:
        t = sec["text"]
        if n not in t: continue
        lines = t.split("\n")
        infence = False
        for i, ln in enumerate(lines):
            if ln.lstrip().startswith("```"): infence = not infence; continue
            if infence or n not in ln: continue
            if re.match(r"^#{1,6}\s", ln):
                body = ""
                for l2 in lines[i + 1:]:
                    if re.match(r"^#{1,6}\s", l2): break
                    if l2.strip() and l2.strip() != "---": body = l2; break
                f.add("heading + body text" if body else "(heading, empty body)")
            elif ln.lstrip().startswith("|"):
                cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                others = [c for c in cells if n not in c and c and not set(c) <= set("-: ")]
                if len(cells) >= 2 and others: f.add("table row with other cells")
            if i + 1 < len(lines) and lines[i + 1].startswith(":"): f.add("definition list")
            m = re.search(r"`[^`\n]*" + re.escape(n) + r"[^`\n]*`\s*(?:[:\-]|is|are|sets|enables|defines|specifies)?\s*(.*)$", ln)
            if m and len(m.group(1).split()) >= 3 and not ln.lstrip().startswith("|"): f.add("backticks + sentence")
    return f
FORMS = ["heading + body text", "table row with other cells", "definition list", "backticks + sentence", "(heading, empty body)"]
rows = []
anyform = {}
for p in PROJ + ["TOTAL"]:
    ks = [k for k in names if p == "TOTAL" or k[0] == p]
    cnt = collections.Counter(); anyc = 0
    for k in ks:
        if k not in anyform: anyform[k] = forms_for(k[0], k[2])
        fs = anyform[k]
        for x in fs: cnt[x] += 1
        if fs - {"(heading, empty body)"}: anyc += 1
    rows.append([p, len(ks)] + [cnt[x] for x in FORMS] + [anyc, sum(1 for k in ks if names[k]["files"]) - anyc])
table(rows, ["group", "names"] + FORMS + ["any usable form", "in docs, no usable form"])
print("(a name can have several forms, so form counts add up to more than the name count)")
