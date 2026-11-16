import sys, json
sys.dont_write_bytecode=True
sys.path.insert(0,"scripts"); sys.path.insert(0,"src")
from tuning_lib.passages import split_context, read_study2b_context, SEPARATOR
from tuning_lib.paths import PROJECTS, MODELS
import json
from pathlib import Path
R=Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/study2")
n=0
for p in PROJECTS:
    ids=[s["id"] for s in json.load(open(R/p/"stories.json"))["stories"]]
    for m in MODELS:
        for i in ids:
            c=read_study2b_context(p,m,i); ps=split_context(c.text)
            assert SEPARATOR.join(x.text for x in ps)==c.text
            kinds="".join("D" if x.kind=="doc" else "c" for x in ps)
            n+=1
            if n<8 or "D" not in kinds: print(i,m,kinds)
print(n)
