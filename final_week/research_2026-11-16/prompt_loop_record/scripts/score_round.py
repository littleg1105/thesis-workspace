"""Turn the answers of a judging workflow into a judgments file, and score it.

Usage: python score_round.py <workflow journal.jsonl[,second journal,...]> <run name> <round name> [baseline]
A later journal replaces the answer of an agent with the same label (used when one agent gave a broken answer
and ran again). Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
"""
import collections
import json
import sys
from pathlib import Path

from tuning_lib import judging as J
from tuning_lib.paths import TUNING_ROOT

journals, run_name, round_name = sys.argv[1].split(","), sys.argv[2], sys.argv[3]
baseline = sys.argv[4] if len(sys.argv) > 4 else None
by_label = {}
order = []
for journal in journals:
    labels = {}
    for line in open(journal, encoding="utf-8"):
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get("type") == "started":
            labels[d["agentId"]] = d.get("label")
        elif d.get("type") == "result":
            r = d.get("result")
            if isinstance(r, str):
                try:
                    r = json.loads(r)
                except Exception:
                    r = None
            label = labels.get(d.get("agentId"), "?")
            if label in by_label:
                print("replaced by a later journal:", label)
            else:
                order.append(label)
            by_label[label] = r

judgments = collections.defaultdict(lambda: collections.defaultdict(list))
missing = []
for label in order:
    r = by_label[label]
    # label form: judge<seat>:<story_id>:<from>-<to>
    parts = label.split(":")
    seat, story = parts[0], parts[1]
    rows = (r or {}).get("rows")
    if not rows:
        missing.append(label)
        continue
    for row in rows:
        judgments[story][seat].append(
            {k: row.get(k) for k in ("qid", "label", "kind", "claim", "why", "doubt")}
        )
print("agents with an answer:", len(order) - len(missing), "of", len(order), "| missing:", missing)

round_dir = TUNING_ROOT / run_name / "judging" / round_name
out = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab") / f"judgments_{run_name}_{round_name}.json"
out.write_text(json.dumps(judgments, ensure_ascii=False, indent=1), encoding="utf-8")
print("judgments file:", out)
if baseline:
    s = J.score(out, round_dir / "private" / "key.json", baseline=baseline)
else:
    s = J.score(out, round_dir / "private" / "key.json")
print("warnings:", s.get("warnings"))
print("scores written to:", round_dir / "scores.md")
