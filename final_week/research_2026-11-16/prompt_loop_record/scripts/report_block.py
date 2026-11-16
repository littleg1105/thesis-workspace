# --------------------------------------------------------------------------
# The lab report
# --------------------------------------------------------------------------

LAB_NOTES: tuple[str, ...] = (
    "Script measures only. They show where names come from. They do not show whether a requirement is right. The judges do that.",
    "One fixed reference for every version: the documentation passages of the v0_old block, the story and the system text.",
    "The standard error is over stories, not over requirements.",
    "No sentence in this file says that a version is better.",
)


def _read_run_records(run_dir: Path) -> list[dict]:
    records: list[dict] = []
    for path in sorted(run_dir.glob("*/*/records.jsonl")):
        records.extend(read_jsonl(path))
    return records


def run_step(run_dir: Path) -> str | None:
    """The step of a run folder ('anchor' or 'lab'). A folder that mixes steps raises GuardError."""
    steps = {r.get("step") for r in _read_run_records(run_dir)}
    mpath = run_dir / "manifest.json"
    if mpath.is_file():
        steps.add(json.loads(mpath.read_text(encoding="utf-8")).get("step"))
    steps.discard(None)
    if len(steps) > 1:
        raise GuardError(f"the run folder mixes steps: {sorted(steps)}")
    return next(iter(steps)) if steps else None


def _mean_or_none(values: Sequence[float]) -> float | None:
    return sum(values) / len(values) if values else None


def build_lab_report(
    run_dir: Path,
    *,
    fact_sheets: Mapping[str, Sequence[str]] | None = None,
    builder: PromptBuilder | None = None,
    baseline: str = BASELINE,
) -> dict[str, Any]:
    """Score the records of a lab run and compare each version with the baseline, story by story."""
    manifest: dict[str, Any] | None = None
    mpath = run_dir / "manifest.json"
    if mpath.is_file():
        manifest = json.loads(mpath.read_text(encoding="utf-8"))
    records = _read_run_records(run_dir)
    if not records:
        raise GuardError("the run folder holds no records")
    steps = {r["step"] for r in records}
    if steps != {"lab"}:
        raise GuardError(f"a lab report needs lab records only, found steps {sorted(steps)}")
    opts: dict[str, Any] = dict(manifest["options"]) if manifest else {}
    versions = list(opts.get("versions") or sorted({r["config_id"] for r in records}))
    models = [m for m in MODELS if m in (opts.get("models") or {r["model"] for r in records})]
    stories = sorted(opts.get("stories") or {r["story_id"] for r in records})
    repeats = int(opts.get("repeats") or max(int(r["run"]) for r in records))
    max_attempts = int(opts.get("max_attempts") or 3)
    sheets = fact_sheets if fact_sheets is not None else measures.load_fact_sheets()
    base = baseline if baseline in versions else None
    lazy: dict[str, PromptBuilder] = {}
    refs: dict[tuple[str, str], Any] = {}

    def reference(story_id: str, model: str) -> Any:
        key = (story_id, model)
        if key not in refs:
            if builder is None and "b" not in lazy:
                lazy["b"] = PromptBuilder()
            refs[key] = lab_measures.build_reference(story_id, model, builder=builder or lazy["b"])
        return refs[key]

    latest = measures.latest_records(records)
    states = key_states(records)
    cells: list[dict[str, Any]] = []
    per_story: dict[str, dict[str, dict[str, dict[str, Any]]]] = {}
    for version in versions:
        per_story[version] = {}
        for model in models:
            lines = [r for r in records if r["config_id"] == version and r["model"] == model]
            finals = [r for k, r in latest.items() if k[0] == version and k[1] == model]
            ok_recs = [r for r in finals if r.get("error") is None]
            by_story: dict[str, list[dict[str, float]]] = {}
            for rec in ok_recs:
                sid = rec["story_id"]
                if sid not in sheets:
                    raise GuardError(f"no fact sheet for story {sid}")
                score = measures.score_record(rec, sheets[sid])
                check = lab_measures.check_requirements(rec["requirements"], reference(sid, model))
                by_story.setdefault(sid, []).append({
                    "name_use": score.name_use, "n_with_name": float(score.n_with_name),
                    "n_requirements": float(score.n_requirements), "outside_share": check.outside_share,
                    "all_inside_share": check.all_inside_share, "no_name_share": check.no_name_share,
                })
            stories_out: dict[str, dict[str, Any]] = {}
            for sid in sorted(by_story):
                rows = by_story[sid]
                stories_out[sid] = {"n_runs": len(rows)} | {
                    k: sum(r[k] for r in rows) / len(rows)
                    for k in ("name_use", "n_with_name", "n_requirements", "outside_share",
                              "all_inside_share", "no_name_share")
                }
            per_story[version][model] = stories_out

            def cell_mean(metric: str) -> float | None:
                return _mean_or_none([v[metric] for v in stories_out.values()])

            keys = {k for k in latest if k[0] == version and k[1] == model}
            n_failed = sum(
                1 for k in keys if latest[k].get("error") is not None and is_final(states.get(k), max_attempts))
            n_planned = len(stories) * repeats
            ok_with_tokens = [r for r in ok_recs if r.get("prompt_tokens") is not None]
            cells.append({
                "version": version, "model": model, "n_planned": n_planned,
                "n_final_ok": len(ok_recs), "n_final_failed": n_failed,
                "n_not_final": max(0, n_planned - len(ok_recs) - n_failed),
                "parse_failures": {
                    "attempt_lines_failed": sum(1 for r in lines if r.get("error") is not None),
                    "transport_lines": sum(1 for r in lines if r.get("error_kind") == "transport"),
                    "final_failed_keys": sum(1 for r in finals if r.get("error") is not None),
                },
                "requirements_per_answer": _mean_or_none([float(r["n_requirements"]) for r in ok_recs]),
                "name_use": cell_mean("name_use"),
                "n_with_name_per_story": {s: v["n_with_name"] for s, v in stories_out.items()},
                "outside_share": cell_mean("outside_share"),
                "all_inside_share": cell_mean("all_inside_share"),
                "no_name_share": cell_mean("no_name_share"),
                "cost_usd": sum(float(r.get("cost_usd") or 0.0) for r in lines),
                "mean_prompt_tokens": _mean_or_none([float(r["prompt_tokens"]) for r in ok_with_tokens]),
                "mean_completion_tokens": _mean_or_none(
                    [float(r["completion_tokens"]) for r in ok_recs if r.get("completion_tokens") is not None]),
            })

    comparisons: list[dict[str, Any]] = []
    if base is not None:
        for version in versions:
            if version == base:
                continue
            usable = [
                s for s in stories
                if all(s in per_story[v][m] for v in (version, base) for m in models)
            ]
            missing = [s for s in stories if s not in usable]
            for metric in LAB_METRICS:
                diffs: dict[str, float] = {}
                model_diffs: dict[str, list[float]] = {m: [] for m in models}
                for s in usable:
                    a = [per_story[version][m][s][metric] for m in models]
                    b = [per_story[base][m][s][metric] for m in models]
                    diffs[s] = sum(a) / len(a) - sum(b) / len(b)
                    for m, x, y in zip(models, a, b):
                        model_diffs[m].append(x - y)
                ps = paired_summary(list(diffs.values()))
                comparisons.append({
                    "version": version, "baseline": base, "metric": metric, "n_stories": len(usable),
                    "stories_missing": missing, "per_story": diffs,
                    "mean": ps.mean, "se": ps.se, "up": ps.up, "equal": ps.equal, "down": ps.down,
                    "per_model": {
                        m: dataclasses.asdict(paired_summary(model_diffs[m])) for m in models
                    },
                })
    notes = list(LAB_NOTES)
    if base is None:
        notes.append("No baseline in this run: there is no comparison.")
    for c in cells:
        if c["n_final_ok"] < c["n_planned"]:
            notes.append(f"Incomplete cell: {c['version']} on {c['model']} has {c['n_final_ok']} good of {c['n_planned']} planned.")
    pv = ((manifest or {}).get("configuration") or {}).get("prompt_versions") or {}
    return {
        "schema_version": SCHEMA_VERSION, "run_name": run_dir.name, "generated_utc": utc_now(),
        "state": manifest["state"] if manifest else "no manifest", "baseline": base,
        "options": opts,
        "versions": {v: {k: pv[v][k] for k in ("parent", "description", "passage_changes", "template_sha256")}
                     for v in versions if v in pv},
        "models": models, "stories": stories, "repeats": repeats, "cells": cells,
        "per_story": per_story, "comparisons": comparisons, "totals": _totals_dict(records),
        "providers": {m: manifest["models"][m].get("providers_seen") for m in models
                      if manifest and m in manifest.get("models", {})},
        "notes": notes,
    }


def _num(x: float | None, digits: int = 3) -> str:
    return "n/a" if x is None else f"{x:.{digits}f}"


def render_lab_report_md(report: Mapping[str, Any]) -> str:
    """Render the lab report as Markdown. It states numbers and never says that a version is better."""
    o = report.get("options") or {}
    L = [f"# Lab run {report['run_name']}", "",
         f"State: {report['state']}. Generated: {report['generated_utc']}.", "",
         f"- models: {', '.join(report['models'])}",
         f"- stories: {', '.join(report['stories'])}",
         f"- repeats: {report['repeats']}"]
    for model, prov in (report.get("providers") or {}).items():
        L.append(f"- {model}: providers seen {prov}")
    if o.get("holdout_used"):
        L.append(f"- HOLD-OUT STORIES USED: {', '.join(o['holdout_used'])}")
    L += ["", "## Versions", "", "| version | parent | description | passage changes |", "|---|---|---|---|"]
    for name, v in report["versions"].items():
        L.append(f"| {name} | {v['parent'] or '-'} | {v['description']} | {', '.join(v['passage_changes']) or '-'} |")
    L += ["", "## Cells", "",
          "| version | model | good of planned | failed attempt lines | requirements per answer | name use % | outside share % | all-inside share % | cost USD |",
          "|---|---|---|---|---|---|---|---|---|"]
    for c in report["cells"]:
        L.append(
            f"| {c['version']} | {c['model']} | {c['n_final_ok']} of {c['n_planned']} | "
            f"{c['parse_failures']['attempt_lines_failed']} (final failed: {c['n_final_failed']}) | "
            f"{_num(c['requirements_per_answer'], 2)} | {_pct(c['name_use'])} | {_pct(c['outside_share'])} | "
            f"{_pct(c['all_inside_share'])} | {c['cost_usd']:.4f} |")
    L += ["", "## Requirements with an attributable name, for each story", ""]
    cols = [(c["version"], c["model"]) for c in report["cells"]]
    L.append("| story | " + " | ".join(f"{v} {m}" for v, m in cols) + " |")
    L.append("|---|" + "---|" * len(cols))
    by = {(c["version"], c["model"]): c["n_with_name_per_story"] for c in report["cells"]}
    for s in report["stories"]:
        L.append(f"| {s} | " + " | ".join(_num(by[k].get(s), 2) for k in cols) + " |")
    base = report["baseline"]
    for version in report["versions"] or []:
        comps = [c for c in report["comparisons"] if c["version"] == version]
        if not comps:
            continue
        L += ["", f"## {version} against {base}", "",
              "| metric | stories | mean difference | standard error | up | equal | down | sign per model |",
              "|---|---|---|---|---|---|---|---|"]
        for c in comps:
            signs = ", ".join(f"{m} {d['sign'] or 'n/a'}" for m, d in c["per_model"].items())
            L.append(f"| {c['metric']} | {c['n_stories']} | {_num(c['mean'])} | {_num(c['se'])} | "
                     f"{c['up']} | {c['equal']} | {c['down']} | {signs} |")
        if comps[0]["stories_missing"]:
            L += ["", "Stories left out (no value for a model): " + ", ".join(comps[0]["stories_missing"])]
        for metric in ("name_use", "outside_share"):
            c = next(x for x in comps if x["metric"] == metric)
            L += ["", f"Difference by story, {metric}:", "", "| story | difference |", "|---|---|"]
            L += [f"| {s} | {d:+.3f} |" for s, d in c["per_story"].items()]
    t = report["totals"]
    L += ["", "## Counts", "", "| item | value |", "|---|---|"]
    for label, key in [("records (attempt lines)", "n_records"), ("failed attempt lines", "n_attempt_lines_failed"),
                       ("parse retries", "n_parse_retries"), ("transport failed lines", "n_transport_failed_lines"),
                       ("transport retries made by the client", "n_transport_retries"),
                       ("prompt tokens", "prompt_tokens"), ("completion tokens", "completion_tokens"),
                       ("cost (USD)", "cost_usd")]:
        L.append(f"| {label} | {t[key]} |")
    L += ["", "## Notes", ""] + [f"- {n}" for n in report["notes"]]
    return "\n".join(L) + "\n"


def _cmd_lab_report(run_dir: Path, guard: WriteGuard, fact_sheets: Mapping[str, Sequence[str]] | None,
                    builder: PromptBuilder | None) -> int:
    report = build_lab_report(run_dir, fact_sheets=fact_sheets, builder=builder)
    jtext = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    mtext = render_lab_report_md(report)
    assert_no_private_text(jtext, what="report.json")
    assert_no_private_text(mtext, what="report.md")
    safe_write(run_dir / "report.json", jtext, guard=guard)
    safe_write(run_dir / "report.md", mtext, guard=guard)
    print(mtext)
    return 0


