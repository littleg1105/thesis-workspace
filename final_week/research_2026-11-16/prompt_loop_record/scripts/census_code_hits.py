"""Census of the code-search hits in the stored passage blocks of the 10 development stories.

Read only. For each story and model: number of documentation passages and of code hits, and for each hit:
does its file exist in the local repository, and is its stored line equal to that line of the file?
Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
"""
import collections
import json
from pathlib import Path

from tuning_lib import passages as PS

RT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases")
REPO = {"bitwarden": "bitwarden-server", "keycloak": "keycloak", "mastodon": "mastodon"}
splits = json.load(open("scripts/tuning_lib/splits.json", encoding="utf-8"))
DEV = splits["dev"]
PROJECT = {"BW": "bitwarden", "KC": "keycloak", "MT": "mastodon"}

tot = collections.Counter()
rows = []
kinds = collections.Counter()
for story in DEV:
    project = PROJECT[story[:2]]
    for model in ("qwen3.8:27b", "gemma4:26b"):
        ctx = PS.read_study2b_context(project, model, story)
        ps = PS.split_context(ctx.text)
        docs = PS.doc_passages(ps)
        hits = PS.code_passages(ps)
        ok = same = 0
        for h in hits:
            loc = h.code_location or ""
            path, _, line = loc.rpartition(":")
            f = RT / "repos" / REPO[project] / path
            tot["hits"] += 1
            suffix = Path(path).suffix or "(none)"
            kinds[suffix] += 1
            is_test = any(t in path.lower() for t in ("spec/", "test/", "tests/", "_spec.", "test."))
            tot["hits in a test file"] += 1 if is_test else 0
            if f.is_file() and line.isdigit():
                ok += 1
                tot["file found"] += 1
                try:
                    file_lines = f.read_text(encoding="utf-8", errors="replace").split("\n")
                    n = int(line)
                    stored = [x for x in h.text.split("\n")[3:] if x.strip() and not x.startswith("```")]
                    if 1 <= n <= len(file_lines) and stored and stored[0].strip() == file_lines[n - 1].strip():
                        same += 1
                        tot["line equal"] += 1
                    tot["file lines total"] += len(file_lines)
                except Exception as exc:  # report, do not hide
                    tot[f"read error {type(exc).__name__}"] += 1
        rows.append((story, model, len(docs), len(hits), ok, same, len(ctx.text)))
        tot["doc passages"] += len(docs)
        tot["blocks"] += 1
print("story | model | doc passages | code hits | file found | line equal | block characters")
for r in rows:
    print(" | ".join(str(x) for x in r))
print(dict(tot))
print("file types of the hits:", dict(kinds.most_common(12)))
