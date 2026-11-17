"""How much of the passage text do the answers use? Read only, no model.
For each stored answer of runs s1b_search and x2_mattermost_search: the passages of its prompt (rebuilt with the
lab code), and the passage numbers that its requirements cite ("passage 7").
Run from coded_project/secreqgen with PYTHONPATH=src:scripts."""
import collections, json, re, statistics as st, sys
import tiktoken
from tuning_lib import lab_measures as L
from tuning_lib.passages import split_context
from tuning_lib.paths import TUNING_ROOT
from tuning_lib.prompts import PromptBuilder
from tuning_lib.xproject import XProjectBuilder

enc = tiktoken.get_encoding("cl100k_base")
CITE = re.compile(r"[Pp]assages?\s+(\d+(?:\s*(?:,|and|&|or|to|-|–)\s*(?:passages?\s+)?\d+)*)")
HEAD = re.compile(r"^### \[(\d+)\] (.*?)(?: \(Relevance: [0-9.]+\))?$", re.M)
NAME = {"v3_pn_render_fact_hits": "old search", "s1_word_3000": "word 3,000", "s1_both_3000": "emb+words 3,000", "s1_both_4500": "emb+words 4,500"}

def cited(text):
    out = set()
    for m in CITE.finditer(text):
        out.update(int(x) for x in re.findall(r"\d+", m.group(1)))
    return out

def passages_of(block):
    out = []
    for p in split_context(block):
        head = p.text.split("\n", 1)[0]
        m = HEAD.match(head)
        title = m.group(2) if m else head
        out.append({"kind": p.kind, "file": title.split(" > ")[0], "title": title, "tokens": len(enc.encode(p.text))})
    files = list(dict.fromkeys(x["file"] for x in out if x["kind"] == "doc"))
    for x in out:
        x["page"] = files.index(x["file"]) + 1 if x["kind"] == "doc" else 0
    return out

def run(run_name, builder):
    recs = [json.loads(l) for p in sorted((TUNING_ROOT / run_name).glob("*/*/records.jsonl")) for l in open(p, encoding="utf-8")]
    cache = {}
    per = collections.defaultdict(lambda: collections.defaultdict(list))
    pos = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))      # version -> bucket -> [given, cited]
    page = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0, 0]))  # version -> page -> [given, cited, tokens]
    union = collections.defaultdict(lambda: {"tokens": {}, "cited": set()})             # (story, version) -> doc passages by title
    for r in recs:
        if not r.get("requirements"): continue
        k = (r["story_id"], r["model"], r["config_id"])
        if k not in cache:
            cache[k] = passages_of(builder.build(*k).block)
        ps = cache[k]; n = len(ps); v = r["config_id"]
        c = set()
        for req in r["requirements"]:
            c |= {x for x in cited(L.requirement_text(req)) if 1 <= x <= n}
        doc_tokens = sum(p["tokens"] for p in ps if p["kind"] == "doc")
        used_tokens = sum(ps[i - 1]["tokens"] for i in c if ps[i - 1]["kind"] == "doc")
        per[v]["n_pass"].append(n); per[v]["n_doc"].append(sum(p["kind"] == "doc" for p in ps)); per[v]["doc_tokens"].append(doc_tokens)
        per[v]["n_cited"].append(len(c)); per[v]["used_share"].append(used_tokens / doc_tokens if doc_tokens else 0); per[v]["n_req"].append(len(r["requirements"]))
        per[v]["req_with_cite"].append(sum(bool(cited(L.requirement_text(q))) for q in r["requirements"]) / len(r["requirements"]))
        for i, p in enumerate(ps, start=1):
            b = "1-5" if i <= 5 else "6-10" if i <= 10 else "11-15" if i <= 15 else "16+"
            pos[v][b][0] += 1; pos[v][b][1] += (i in c)
            if p["kind"] == "doc":
                page[v][p["page"]][0] += 1; page[v][p["page"]][1] += (i in c); page[v][p["page"]][2] += p["tokens"]
                u = union[(r["story_id"], v)]; u["tokens"][p["title"]] = p["tokens"]
                if i in c: u["cited"].add(p["title"])
    print(f"\n######## run {run_name}: {len(recs)} answers")
    print(f"{'':18s} doc passages  doc tokens  passages cited by one answer  text that one answer cites  requirements with a passage number")
    for v in NAME:
        if v not in per: continue
        d = per[v]
        print(f"{NAME[v]:18s} {st.mean(d['n_doc']):10.1f} {st.mean(d['doc_tokens']):11.0f} {st.mean(d['n_cited']):18.1f} {100*st.mean(d['used_share']):24.0f}% {100*st.mean(d['req_with_cite']):24.0f}%")
    print("text of the passages that NONE of the 6 answers of a story cites (share of the documentation tokens):")
    for v in NAME:
        if v not in per: continue
        shares, never, total = [], 0, 0
        for (sid, vv), u in union.items():
            if vv != v: continue
            tot = sum(u["tokens"].values()); un = sum(t for title, t in u["tokens"].items() if title not in u["cited"])
            shares.append(un / tot); never += sum(1 for title in u["tokens"] if title not in u["cited"]); total += len(u["tokens"])
        print(f"   {NAME[v]:18s} {100*st.mean(shares):5.1f}% of the tokens | {never} of {total} passages are cited by no answer")
    print("share of the passages at each position that an answer cites:")
    for v in NAME:
        if v not in per: continue
        print("   " + NAME[v].ljust(18) + " | ".join(f"{b}: {100*pos[v][b][1]/pos[v][b][0]:4.0f}%" for b in ("1-5", "6-10", "11-15", "16+") if pos[v][b][0]))
    print("by page of the block (page 1 = the first file): share of the documentation tokens, and share of its passages that an answer cites:")
    for v in NAME:
        if v not in per: continue
        tot = sum(x[2] for x in page[v].values())
        print("   " + NAME[v].ljust(18) + " | ".join(f"page {pg}: {100*x[2]/tot:3.0f}% of text, cited {100*x[1]/x[0]:3.0f}%" for pg, x in sorted(page[v].items()) if pg <= 4))
    return cache

c1 = run("s1b_search", PromptBuilder())
c2 = run("x2_mattermost_search", XProjectBuilder(("mattermost",)))
