#!/usr/bin/env python3 -I
"""Read-only recount of RAG retrieval_context records in the 16-cell pre-audit cross-family matrix."""
import glob
import json
import os
import sys

ROOT = "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases"
PROJECTS = ["mastodon", "mattermost", "bitwarden", "keycloak"]
MODELS = ["qwen3", "qwen36", "gemma4", "mistral_small_32"]
WHIFF = "No relevant security documentation found."
assert len(WHIFF) == 41

grand = {"run_files": 0, "psr": 0, "with_ctx": 0, "whiff41": 0, "no_ctx": 0, "nonwhiff": []}
rows = []

for p in PROJECTS:
    for m in MODELS:
        cell = os.path.join(ROOT, p, f"results_compare_runs_{m}_n10")
        comps = sorted(glob.glob(os.path.join(cell, "run_comparison_*")))
        for comp in comps:
            report_path = os.path.join(comp, "multi_run_report.json")
            rep = {}
            if os.path.exists(report_path):
                with open(report_path) as fh:
                    rep = json.load(fh)
            run_files = sorted(glob.glob(os.path.join(comp, "raw_runs", "run_*.json")))
            n_psr = n_ctx = n_whiff = n_noctx = 0
            anomalies = []
            story_ids_per_run = []
            for rf in run_files:
                with open(rf) as fh:
                    d = json.load(fh)
                psr = d.get("per_story_results")
                if psr is None:
                    anomalies.append(f"{os.path.basename(rf)}: no per_story_results key")
                    continue
                story_ids_per_run.append([s.get("story_id") for s in psr])
                if len(psr) != 8:
                    anomalies.append(f"{os.path.basename(rf)}: per_story_results has {len(psr)} entries")
                cr = d.get("comparative_results", {})
                for ek in ("baseline_errors", "rag_errors"):
                    ev = cr.get(ek)
                    if ev:
                        anomalies.append(f"{os.path.basename(rf)}: {ek}={ev!r}"[:300])
                for lk in ("user_stories", "baseline_results", "rag_results"):
                    lv = cr.get(lk)
                    if isinstance(lv, list) and len(lv) != 8:
                        anomalies.append(f"{os.path.basename(rf)}: comparative_results.{lk} len {len(lv)}")
                for s in psr:
                    n_psr += 1
                    rr = s.get("rag_result")
                    if not isinstance(rr, dict):
                        n_noctx += 1
                        anomalies.append(f"{os.path.basename(rf)} {s.get('story_id')}: rag_result={type(rr).__name__} keys={list(s.keys())}")
                        continue
                    ctx = rr.get("retrieval_context")
                    if not isinstance(ctx, str):
                        n_noctx += 1
                        anomalies.append(f"{os.path.basename(rf)} {s.get('story_id')}: retrieval_context={ctx!r} rag_keys={list(rr.keys())} error={s.get('error')!r}")
                        continue
                    n_ctx += 1
                    if ctx == WHIFF:
                        n_whiff += 1
                    else:
                        grand["nonwhiff"].append((p, m, os.path.basename(comp), os.path.basename(rf), s.get("story_id"), len(ctx), ctx[:120]))
                    # baseline side sanity
                    br = s.get("baseline_result")
                    if isinstance(br, dict) and br.get("retrieval_context") not in (None, ""):
                        anomalies.append(f"{os.path.basename(rf)} {s.get('story_id')}: baseline has retrieval_context len {len(br['retrieval_context'])}")
            rep_summary = {k: rep.get(k) for k in ("n_runs", "num_runs", "n", "runs", "total_runs", "num_stories", "n_stories", "model", "timestamp", "run_timestamp", "label")}
            rep_summary = {k: v for k, v in rep_summary.items() if v is not None}
            rows.append(dict(project=p, model=m, comp=os.path.basename(comp), run_files=len(run_files), psr=n_psr,
                             with_ctx=n_ctx, whiff41=n_whiff, no_ctx=n_noctx, anomalies=anomalies,
                             report_keys=sorted(rep.keys())[:40], report_summary=rep_summary,
                             story_ids_consistent=(len({tuple(x) for x in story_ids_per_run}) <= 1),
                             story_ids=(story_ids_per_run[0] if story_ids_per_run else None)))
            if run_files:
                grand["run_files"] += len(run_files)
                grand["psr"] += n_psr
                grand["with_ctx"] += n_ctx
                grand["whiff41"] += n_whiff
                grand["no_ctx"] += n_noctx

for r in rows:
    print(f"{r['project']:11s} {r['model']:17s} {r['comp']:36s} runs={r['run_files']:2d} psr={r['psr']:3d} ctx={r['with_ctx']:3d} whiff41={r['whiff41']:3d} noctx={r['no_ctx']} ids_ok={r['story_ids_consistent']}")
    for a in r["anomalies"]:
        print("     ANOMALY:", a)
print()
print("GRAND (only comparisons that have raw_runs):", {k: v for k, v in grand.items() if k != "nonwhiff"})
print("non-whiff contexts:", len(grand["nonwhiff"]))
for x in grand["nonwhiff"][:50]:
    print("   ", x)
print()
print("multi_run_report.json keys (first cell):", rows[0]["report_keys"])
for r in rows:
    print(f"{r['project']:11s} {r['model']:17s} {r['comp']:36s} report_summary={r['report_summary']}")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "recount_rows.json"), "w") as fh:
    json.dump({"rows": rows, "grand": {k: v for k, v in grand.items() if k != "nonwhiff"}, "nonwhiff": grand["nonwhiff"]}, fh, indent=1, default=str)
