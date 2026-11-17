"""The models side by side for the chosen configuration (version s1_word_3000) on the 38 stories.

Qwen and Gemma: the answers and final labels of the runs x2 to x6. The other models: the runs m1_<product>_models.
Usage: python four_models.py [qg]   ("qg": only Qwen and Gemma, a test of the script)
Read only. Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
"""
import collections, json, math, statistics as st, sys
from pathlib import Path
from tuning_lib import lab_measures as L
from tuning_lib.paths import RTC, TUNING_ROOT
from tuning_lib.xproject import ALLOWED_PRODUCTS

SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
X = {"mattermost": "x2_mattermost_search", "gitlab": "x3_gitlab_search", "keycloak": "x4_keycloak_older", "bitwarden": "x5_bitwarden_older", "mastodon": "x6_mastodon_older"}
VERSION = "s1_word_3000"
only_qg = len(sys.argv) > 1 and sys.argv[1] == "qg"
cell = collections.defaultdict(collections.Counter); kinds = collections.defaultdict(collections.Counter)
ans = collections.defaultdict(list); failed = collections.Counter(); fallback = collections.Counter(); planned = collections.Counter()
for product, xrun in X.items():
    runs = [xrun] + ([] if only_qg else [f"m1_{product}_models"])
    docs = [p.read_text(encoding="utf-8") for p in sorted(ALLOWED_PRODUCTS[product].docs_dir.glob("**/*.md"))]
    doc_text = "\n".join(docs); vocab = L._vocab(docs)
    stories = {s["id"]: s for s in json.load(open(RTC / product / "user_stories.json"))["user_stories"]}
    sysctx = (RTC / product / "system_context.yaml").read_text(encoding="utf-8")
    cache = {}
    def in_text(name, text): return any(L.whole_rx(f).search(text) for f in L.search_forms(name))
    for run in runs:
        key = json.load(open(TUNING_ROOT / run / "judging/j1/private/key.json"))
        judg = json.load(open(SP / f"judgments_{run}_j1.json"))
        for seats in judg.values():
            for r in seats["final"]:
                k = key[r["qid"]]
                if k["version"] != VERSION: continue
                cell[(k["story_id"], k["model"])][r["label"]] += 1
                if r["label"] == "U": kinds[k["model"]][r["kind"]] += 1
        last = {}
        for p in sorted((TUNING_ROOT / run).glob("*/*/records.jsonl")):
            for line in open(p, encoding="utf-8"):
                r = json.loads(line)
                if r["config_id"] != VERSION: continue
                last[(r["story_id"], r["model"], r["run"])] = r      # the last attempt of a job
        for (sid, model, rep), r in last.items():
            planned[model] += 1
            if not r.get("requirements"):
                failed[model] += 1; continue
            fallback[model] += bool(r.get("parsed_by_fallback"))
            s = stories[sid]
            given = s["title"] + "\n" + s["story"] + "\n" + "\n".join(s["acceptance_criteria"]) + "\n" + sysctx
            names = set()
            for req in r["requirements"]: names.update(L.extract_names(L.requirement_text(req), vocab))
            names = {n for n in names if not in_text(n, given)}
            ind = 0
            for n in names:
                if n not in cache: cache[n] = in_text(n, doc_text)
                ind += cache[n]
            ans[model].append((len(r["requirements"]), ind, r["completion_tokens"], (r.get("latency_ms") or 0) / 1000, r.get("cost_usd") or 0.0, r.get("attempt", 1)))
models = sorted(ans, key=lambda m: ["qwen3.8:27b", "gemma4:26b", "mistral-small3.2:24b", "nemotron3-nano:30b"].index(m))
stories_all = sorted({s for (s, m) in cell})
print("stories:", len(stories_all), "| models:", models)
print(f"{'model':22s} judged   S     G     U   | answers failed fallback | req/answer  S/answer  G/answer  U/answer | names/answer | answer tok | seconds | cents")
for m in models:
    c = collections.Counter()
    for s in stories_all: c.update(cell[(s, m)])
    n = sum(c.values()); a = ans[m]; req = st.mean(x[0] for x in a)
    print(f"{m:22s} {n:5d} {100*c['S']/n:5.1f} {100*c['G']/n:5.1f} {100*c['U']/n:5.1f} | {planned[m]:6d} {failed[m]:6d} {fallback[m]:8d} | {req:9.2f} {req*c['S']/n:9.2f} {req*c['G']/n:9.2f} {req*c['U']/n:9.2f} | {st.mean(x[1] for x in a):11.2f}  | {st.mean(x[2] for x in a):9.0f}  | {st.mean(x[3] for x in a):6.1f}  | {100*st.mean(x[4] for x in a):.3f}")
print("\nstory differences of the score (S share minus U share), row model minus column model: mean points (SE)")
def net(s, m):
    c = cell[(s, m)]; return (c["S"] - c["U"]) / sum(c.values())
for a in models:
    row = []
    for b in models:
        if a == b: row.append("      -      "); continue
        d = [net(s, a) - net(s, b) for s in stories_all]; se = st.stdev(d) / math.sqrt(len(d))
        row.append(f"{100*st.mean(d):+5.1f} ({100*se:4.1f})")
    print(f"  {a:22s} " + " | ".join(row))
print("\nkinds of U:", {m: dict(kinds[m]) for m in models})
groups = {"Mattermost+GitLab": ("MM", "GL"), "older stories": ("KC", "BW", "MT")}
for label, pref in groups.items():
    print(" ", label + ":", " | ".join(f"{m.split(':')[0]} " + "/".join(f"{100*sum(cell[(s, m)][l] for s in stories_all if s.startswith(pref))/max(1,sum(sum(cell[(s, m)].values()) for s in stories_all if s.startswith(pref))):.0f}" for l in "SGU") for m in models))
