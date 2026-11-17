"""Count with no judge: code-like names in each answer that exist in the documentation folder of the product.
Names of the story and of the system description are left out. Usage: python names_no_judge.py <run>:<project> [...]
Run from coded_project/secreqgen with PYTHONPATH=src:scripts. Read only."""
import collections, json, math, statistics as st, sys
from tuning_lib import lab_measures as L
from tuning_lib.paths import RTC, TUNING_ROOT
from tuning_lib.xproject import ALLOWED_PRODUCTS

V = ["v3_pn_render_fact_hits", "s1_word_3000", "s1_both_3000"]
NAME = dict(zip(V, ["old search", "word search", "embeddings + words"]))
per = collections.defaultdict(list); per_story = collections.defaultdict(lambda: collections.defaultdict(list))
for spec in sys.argv[1:]:
    run, project = spec.split(":")
    docs = [p.read_text(encoding="utf-8") for p in sorted(ALLOWED_PRODUCTS[project].docs_dir.glob("**/*.md"))]
    doc_text = "\n".join(docs); vocab = L._vocab(docs)
    stories = {s["id"]: s for s in json.load(open(RTC / project / "user_stories.json"))["user_stories"]}
    sysctx = (RTC / project / "system_context.yaml").read_text(encoding="utf-8")
    cache = {}
    def in_text(name, text):
        return any(L.whole_rx(f).search(text) for f in L.search_forms(name))
    for p in sorted((TUNING_ROOT / run).glob("*/*/records.jsonl")):
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            if not r.get("requirements"): continue
            s = stories[r["story_id"]]
            given = s["title"] + "\n" + s["story"] + "\n" + "\n".join(s["acceptance_criteria"]) + "\n" + sysctx
            names = set()
            for req in r["requirements"]:
                names.update(L.extract_names(L.requirement_text(req), vocab))
            names = {n for n in names if not in_text(n, given)}
            ind = 0
            for n in names:
                if n not in cache: cache[n] = in_text(n, doc_text)
                ind += cache[n]
            per[r["config_id"]].append((len(r["requirements"]), len(names), ind, r["prompt_tokens"], r["completion_tokens"]))
            per_story[r["story_id"]][r["config_id"]].append(ind)
print("answers:", {NAME[v]: len(per[v]) for v in V}, "| stories:", len(per_story))
for v in V:
    rows = per[v]; m = lambda i: st.mean(x[i] for x in rows)
    print(f"  {NAME[v]:20s} requirements {m(0):.2f} | names {m(1):.2f} | names that exist in the documentation {m(2):.2f} ({100*sum(x[2] for x in rows)/max(1,sum(x[1] for x in rows)):.0f}% of names) | prompt tokens {m(3):.0f} | answer tokens {m(4):.0f}")
for v in V[1:]:
    d = [st.mean(per_story[s][v]) - st.mean(per_story[s][V[0]]) for s in sorted(per_story)]
    se = st.stdev(d) / math.sqrt(len(d))
    print(f"  {NAME[v]} minus old, names in the documentation for each answer: mean {st.mean(d):+.2f}, SE {se:.2f}, ratio {st.mean(d)/se:+.2f}, stories higher {sum(x>0 for x in d)}, lower {sum(x<0 for x in d)}")
