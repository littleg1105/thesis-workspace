"""Count with no text model: how many needed names of the answer keys are in the selected passages
for different token budgets. Read only: it writes no file of the tool. 15 stories with an answer key.
Run from coded_project/secreqgen with PYTHONPATH=src:scripts."""
import json, os, sys
os.environ.setdefault("HF_HUB_OFFLINE", "1"); os.environ.setdefault("TRANSFORMERS_OFFLINE", "1"); os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
from tuning_lib import search as S
from tuning_lib.paths import PROJECTS, RTC, STUDY2
from tuning_lib.prompts import load_stories
from sentence_transformers import CrossEncoder, SentenceTransformer

BUDGETS = [500, 1000, 1500, 2000, 2500, 3000, 4500]
embedder = SentenceTransformer(S.EMBEDDER_NAME); cross = CrossEncoder(S.RERANKER_NAME)
stories = load_stories()
res = {(kind, b): {"found": 0, "tokens": [], "passages": [], "pages": [], "by_project": {p: 0 for p in PROJECTS}} for kind in ("word", "both") for b in BUDGETS}
needed = 0
for project in PROJECTS:
    docs_dir = RTC / json.loads((STUDY2 / project / "stories.json").read_text(encoding="utf-8"))["docs_dir"]
    chunks = S.load_chunks(docs_dir)
    index = S.SearchIndex(chunks, embedder, cross)
    for story in stories.values():
        if story.project != project: continue
        ids = list(dict.fromkeys(story.identifiers)); needed += len(ids)
        query = S.clean_query(story.title, story.story, story.acceptance_criteria)
        for kind in ("word", "both"):
            for b in BUDGETS:
                opt = S.SearchOption(f"{kind}_{b}", dense=(kind == "both"), words=True, reranker=(kind == "both"), budget=b)
                shown = index.run(opt, query)
                text = "\n".join(chunks[i].text for i in shown)
                r = res[(kind, b)]
                n = sum(1 for name in ids if name in text)
                r["found"] += n; r["by_project"][project] += n
                r["tokens"].append(sum(chunks[i].tokens for i in shown)); r["passages"].append(len(shown)); r["pages"].append(len({chunks[i].file for i in shown}))
print("needed names:", needed)
for kind in ("word", "both"):
    print(f"== {kind} search, page fill")
    for b in BUDGETS:
        r = res[(kind, b)]; n = len(r["tokens"])
        print(f"  budget {b:5d}: names {r['found']:3d} of {needed} ({100*r['found']/needed:4.1f}%) | mean tokens {sum(r['tokens'])/n:6.0f} | passages {sum(r['passages'])/n:4.1f} | pages {sum(r['pages'])/n:3.1f} | {r['by_project']}")
