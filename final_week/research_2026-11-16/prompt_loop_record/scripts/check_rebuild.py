import json, sys, hashlib
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, "src")
from secreqgen.generation.prompts import SecurityRequirementsPromptBuilder
from secreqgen.generation.schemas import UserStory
R = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases")
split = json.load(open(Path(sys.argv[1])))
ids = split["dev"] + split["holdout"]
pb = SecurityRequirementsPromptBuilder(prompts_dir=Path("data/winning_prompts_s2b/rep"))
bad = 0; n = 0
for project in ("mastodon","keycloak","bitwarden"):
    ds = json.load(open(R/"study2"/project/"stories.json"))
    sc = R/project/"system_context.yaml"
    sctx = sc.read_text() if sc.exists() else None
    print(project, ds.keys() if n==0 else "", sc.exists())
    for model in ("qwen3_8_27b","gemma4_26b"):
        cell = R/"study2b"/project/model
        fz = json.load(open(cell/"retrieval_frozen.json"))
        recs = {}
        for line in open(cell/"records.jsonl"):
            r = json.loads(line)
            if r["arm"]=="B2": recs[r["story_id"]] = r
        for s in ds["stories"]:
            st = UserStory(id=s["id"], title=s["title"], story=s["story"], acceptance_criteria=list(s["acceptance_criteria"]))
            ctx = fz[s["id"]]["context"]
            u = pb.build_rag_prompt(user_story=st, retrieved_context=ctx, system_context=sctx)
            sy = pb.build_system_prompt()
            r = recs[s["id"]]
            n += 1
            ok = u == r["prompt_user_sent"] and sy == r["prompt_system"]
            if not ok: bad += 1; print("DIFF", project, model, s["id"])
print(n, "cases", bad, "bad")
