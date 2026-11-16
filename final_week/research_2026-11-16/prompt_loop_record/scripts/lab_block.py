# --------------------------------------------------------------------------
# The prompt lab: stories, jobs, preflight, manifest
# --------------------------------------------------------------------------

SPLITS_PATH: Path = SCRIPTS / "tuning_lib" / "splits.json"
HOLDOUT_LOG_NAME = "holdout_use_log.jsonl"
LAB_METRICS: tuple[str, ...] = ("name_use", "n_with_name", "n_requirements", "outside_share", "all_inside_share")


class SplitError(ValueError):
    """The split of development and hold-out stories is wrong, or a story choice is not allowed."""


@dataclass(frozen=True)
class Splits:
    """The development stories, the hold-out stories and the rule that made the split."""

    dev: tuple[str, ...]
    holdout: tuple[str, ...]
    rule: str


def load_splits(path: Path = SPLITS_PATH, *, known_ids: Sequence[str] | None = None) -> Splits:
    """Read the split file (read only) and check it. Raise SplitError on any fault."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise SplitError(f"cannot read the split file: {type(exc).__name__}") from exc
    if not isinstance(data, dict) or set(data) != {"dev", "holdout", "rule"}:
        raise SplitError("the split file must hold exactly the keys dev, holdout and rule")
    dev, holdout, rule = data["dev"], data["holdout"], data["rule"]
    for name, ids, n in (("dev", dev, 10), ("holdout", holdout, 5)):
        if not isinstance(ids, list) or not all(isinstance(i, str) for i in ids):
            raise SplitError(f"{name} must be a list of ids")
        if len(ids) != n or len(set(ids)) != n:
            raise SplitError(f"{name} must hold {n} distinct ids")
    if set(dev) & set(holdout):
        raise SplitError("dev and holdout share an id")
    if not isinstance(rule, str) or not rule.strip():
        raise SplitError("the rule must be a non-empty text")
    if known_ids is not None:
        unknown = sorted((set(dev) | set(holdout)) - set(known_ids))
        if unknown:
            raise SplitError(f"unknown story id(s) in the split file: {', '.join(unknown)}")
    return Splits(tuple(dev), tuple(holdout), rule)


def resolve_stories(spec: str, splits: Splits, *, final_check: bool) -> tuple[tuple[str, ...], bool]:
    """Turn --stories into (ids in a fixed order, used_holdout). Hold-out needs --final-check."""
    order = splits.dev + splits.holdout
    if spec == "@dev":
        ids: list[str] = list(splits.dev)
    elif spec == "@holdout":
        ids = list(splits.holdout)
    else:
        ids = spec.split(",")
        if not all(i.strip() == i and i for i in ids):
            raise SplitError("the story list has an empty item or a space")
        if len(set(ids)) != len(ids):
            raise SplitError("the story list has a duplicate")
        unknown = [i for i in ids if i not in order]
        if unknown:
            raise SplitError(f"unknown story id(s): {', '.join(unknown)}")
        ids = [i for i in order if i in ids]
    used = any(i in splits.holdout for i in ids)
    if used and not final_check:
        raise SplitError("the hold-out stories need --final-check")
    if final_check and not used:
        raise SplitError("--final-check is only for runs that use hold-out stories")
    return tuple(ids), used


def _bytes4(*texts: str) -> int:
    return estimate_prompt_tokens(*texts, method="bytes4")


def plan_lab_jobs(
    sel: Selection,
    versions: Sequence[str],
    *,
    order_seed: int = 1,
    builder: PromptBuilder | None = None,
) -> list[LabJob]:
    """Build, check and order the jobs of a lab run. The versions are mixed inside each group."""
    builder = builder or PromptBuilder()
    if not versions or len(set(versions)) != len(versions):
        raise SelectionError("--versions needs at least one name and no duplicate")
    if sel.stories is None or not sel.stories:
        raise SelectionError("a lab run must name its stories")
    infos = {}
    for name in versions:
        infos[name] = builder.version(name)
        assert_general(name, builder=builder)
    stored = read_study2b_prompts(
        projects=sel.projects, models=sel.models, arms=("B2",), run=1, stories=sel.stories
    )
    by_cell = {(sp.story_id, sp.model): sp for sp in stored}
    if len(by_cell) != len(stored) or len(by_cell) != len(sel.stories) * len(sel.models):
        raise SelectionError("the stored prompts do not match the stories and models of the selection")
    for sp in stored:
        verify_stored_prompt(sp, read_study2b_context(sp.project, sp.model, sp.story_id))
    for story_id, model in sorted(by_cell, key=lambda k: (k[0], MODELS.index(k[1]))):
        builder.verify_v0_old(story_id, model)
    jobs: list[LabJob] = []
    for repeat in range(1, sel.repeats + 1):
        for story_id in sorted(sel.stories):
            for model in sel.models:
                sp = by_cell[(story_id, model)]
                order = list(versions)
                random.Random(f"{order_seed}|{repeat}|{story_id}|{model}").shuffle(order)
                for name in order:
                    built = builder.build(story_id, model, name)
                    info = infos[name]
                    jobs.append(LabJob(
                        config_id=name, step="lab", project=sp.project, model=model, arm="B2",
                        story_id=story_id, repeat=repeat, system=built.system, user_sent=built.user,
                        user_non_doc=built.user_non_doc, doc_context_ref="frozen",
                        doc_context_sha256=built.block_sha256, stored=sp, version=name,
                        version_parent=info.parent,
                        template_sha256=tuple((f, info.template_sha256[f]) for f in TEMPLATE_FILES),
                        passage_changes=tuple(info.passage_changes),
                        passage_block_sha256=built.block_sha256,
                        n_doc_passages=built.n_doc_passages, n_code_hits=built.n_code_hits,
                    ))
    keys = [j.key for j in jobs]
    if len(set(keys)) != len(keys):
        raise SelectionError("two jobs have the same key")
    return jobs


def lab_estimate_cost(jobs: Sequence[Job]) -> tuple[int, int, float]:
    """Estimate (input tokens, output tokens, USD). Input tokens scale with the prompt size."""
    tin = tout = 0
    usd = 0.0
    for job in jobs:
        pin = HOSTED_MODELS.get(job.model)
        a, b = job.stored.local_prompt_tokens, job.stored.local_completion_tokens
        if pin is None or a is None or b is None or job.stored.user_sent is None:
            raise GuardError(f"cannot estimate the cost of {job.model} {job.story_id}: pin or token counts missing")
        scaled = a * _bytes4(job.system, job.user_sent) / _bytes4(job.stored.system, job.stored.user_sent)
        tin += round(scaled)
        tout += b
        usd += scaled * pin.price_in_per_mtok / 1e6 + b * pin.price_out_per_mtok / 1e6
    return tin, tout, usd


def _lab_versions_block(builder: PromptBuilder, versions: Sequence[str]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for name in versions:
        info = builder.version(name)
        out[name] = {
            "parent": info.parent,
            "description": info.description,
            "passage_changes": list(info.passage_changes),
            "template_sha256": dict(info.template_sha256),
            "version_json_sha256": info.version_json_sha256,
        }
    return out


def _lab_configuration_block(builder: PromptBuilder, versions: Sequence[str]) -> dict[str, Any]:
    return {
        "config_id": "lab",
        "source": "prompt versions below scripts/tuning_lib/prompt_versions, with the stored Study 2b passages",
        "retry_rule": RETRY_RULE,
        "parser": PARSER_TEXT,
        "request_template": _request_template(),
        "prompt_versions": _lab_versions_block(builder, versions),
    }


def _lab_resume_mismatches(manifest: Mapping[str, Any], *, sel: Selection, versions: Sequence[str],
                           stories: Sequence[str], spec: str, order_seed: int, max_attempts: int,
                           builder: PromptBuilder) -> list[str]:
    """Differences between a stored lab manifest and the wanted run."""
    bad: list[str] = []
    if manifest.get("step") != "lab":
        return ["step"]
    o = manifest.get("options", {})
    if list(o.get("versions", [])) != list(versions):
        bad.append("versions")
    if sorted(o.get("stories") or []) != sorted(stories):
        bad.append("stories")
    if o.get("stories_spec") != spec:
        bad.append("stories_spec")
    if list(o.get("models", [])) != list(sel.models):
        bad.append("models")
    if o.get("repeats") != sel.repeats:
        bad.append("repeats")
    if o.get("max_attempts") != max_attempts:
        bad.append("max_attempts")
    if o.get("order_seed") != order_seed:
        bad.append("order_seed")
    old_pv = (manifest.get("configuration") or {}).get("prompt_versions") or {}
    now_pv = _lab_versions_block(builder, versions)
    for name in versions:
        a, b = old_pv.get(name) or {}, now_pv[name]
        if a.get("template_sha256") != b["template_sha256"] or a.get("passage_changes") != b["passage_changes"]:
            bad.append(f"version {name} was edited after its first records")
    for model in sel.models:
        pin = HOSTED_MODELS.get(model)
        old = manifest.get("models", {}).get(model)
        if pin is None or old is None or any(old.get(k) != _pin_block(pin)[k] for k in _PIN_COMPARE):
            bad.append(f"pin of {model}")
    return bad


def preflight_lab(
    sel: Selection,
    jobs: Sequence[LabJob],
    versions: Sequence[str],
    run_dir: Path,
    *,
    dry_run: bool,
    resume: bool,
    max_cost_usd: float,
    skip_hash_lists: bool,
    guard: WriteGuard = DEFAULT_GUARD,
    max_attempts: int = 3,
    builder: PromptBuilder | None = None,
    stories_spec: str = "",
    order_seed: int = 1,
    holdout_used: Sequence[str] = (),
) -> list[Check]:
    """Run every check of a lab run before any request. Nothing is written or created."""
    builder = builder or PromptBuilder()
    checks: list[Check] = []

    def c_folder() -> Check:
        guard.check(run_dir)
        if not RUN_NAME_RE.match(run_dir.name) or run_dir.name.casefold() in FORBIDDEN_RUN_NAMES:
            return Check("run folder", "FAIL", "the run name is not allowed")
        exists = run_dir.exists()
        if exists and not resume:
            return Check("run folder", "FAIL", "the run folder exists; use --resume or another --run-name")
        if resume and not exists:
            return Check("run folder", "FAIL", "--resume needs an existing run folder")
        if resume:
            mpath = run_dir / "manifest.json"
            if not mpath.is_file():
                return Check("run folder", "FAIL", "--resume needs manifest.json in the run folder")
            bad = _lab_resume_mismatches(
                json.loads(mpath.read_text(encoding="utf-8")), sel=sel, versions=versions,
                stories=sorted(sel.stories or ()), spec=stories_spec, order_seed=order_seed,
                max_attempts=max_attempts, builder=builder)
            if bad:
                return Check("run folder", "FAIL", "the run differs from the manifest: " + ", ".join(bad))
        return Check("run folder", "PASS", "allowed by the guard")

    checks.append(_check_step("run folder", c_folder))

    def c_hash() -> Check:
        if skip_hash_lists:
            return Check("hash lists (before)", "SKIP", "skipped by --skip-hash-lists (dry run only)")
        results = check_all_hash_lists()
        bad = [n for n, r in results.items() if not r.ok]
        detail = ", ".join(f"{n}: {r.n_listed} listed" for n, r in results.items())
        if bad:
            return Check("hash lists (before)", "FAIL", "not ok: " + ", ".join(bad), data=results)
        return Check("hash lists (before)", "PASS", detail, data=results)

    checks.append(_check_step("hash lists (before)", c_hash))

    def c_procs() -> Check:
        assert_no_other_experiment(list_processes())
        if (run_dir / LOCK_NAME).exists():
            return Check("other processes and lock", "FAIL", "a lock file exists in the run folder")
        return Check("other processes and lock", "PASS", "no other experiment process, no lock file")

    checks.append(_check_step("other processes and lock", c_procs))

    def c_versions() -> Check:
        lines = []
        for name in versions:
            rep = check_generality(name, builder=builder)
            if not rep.ok:
                hits = "; ".join(f"{h.kind} {h.term!r} {h.file}:{h.line}" for h in rep.new_hits[:10])
                return Check("prompt versions", "FAIL", f"{name} has new generality hits: {hits}")
            lines.append(f"{name} ({len(rep.inherited_hits)} inherited hit(s))")
        return Check("prompt versions", "PASS", ", ".join(lines))

    checks.append(_check_step("prompt versions", c_versions))
    pairs = {(j.story_id, j.model) for j in jobs}
    checks.append(Check("v0_old rebuild", "PASS", f"equal to the stored prompt for {len(pairs)} story and model pairs"))

    def c_passages() -> Check:
        for job in jobs:
            if job.n_doc_passages < 1:
                raise PassagesError(f"{job.story_id} {job.model} {job.version}: no documentation passage")
            ctx_block = job.user_sent
            if FALLBACK_CONTEXT in ctx_block and job.doc_context_sha256 == sha256_text(FALLBACK_CONTEXT):
                raise PassagesError(f"{job.story_id} {job.version}: the block is the fallback text")
        return Check("passages", "PASS", f"{len(jobs)} jobs hold at least one documentation passage")

    checks.append(_check_step("passages", c_passages))
    if holdout_used:
        checks.append(Check("hold-out", "WARN", "HOLD-OUT STORIES USED: " + ", ".join(holdout_used)))
    else:
        checks.append(Check("hold-out", "PASS", "no hold-out story"))

    def c_bodies() -> Check:
        n = 0
        for job in jobs:
            pin = HOSTED_MODELS.get(job.model)
            if pin is None:
                raise GuardError(f"no hosted pin for {job.model}")
            body = build_request_body(pin, job.system, job.user_sent)
            if body.get("reasoning") != {"effort": "none"}:
                raise GuardError("reasoning is not switched off in the request")
            prov = body.get("provider", {})
            if len(prov.get("only", [])) != 1 or prov.get("allow_fallbacks") is not False:
                raise GuardError("the provider is not pinned to one endpoint")
            n += 1
        return Check("request bodies", "PASS", f"{n} bodies built, privacy guard passed")

    checks.append(_check_step("request bodies", c_bodies))

    def c_size() -> Check:
        longest = 0
        warn = 0
        for job in jobs:
            est = _bytes4(job.system, job.user_sent)
            longest = max(longest, est)
            if est > MAX_PROMPT_TOKENS_EST:
                raise GuardError(f"prompt of {job.story_id} {job.version} has about {est} tokens (limit {MAX_PROMPT_TOKENS_EST})")
            if estimate_prompt_tokens(job.system, job.user_sent, method="bytes32") > MAX_PROMPT_TOKENS_EST:
                warn += 1
            local = job.stored.local_prompt_tokens
            if local is not None and job.stored.user_sent is not None and job.version != BASELINE:
                scaled = local * est / _bytes4(job.stored.system, job.stored.user_sent)
                if scaled + MAX_ANSWER_TOKENS > LOCAL_WINDOW_TOKENS:
                    warn += 1
        if warn:
            return Check("prompt size", "WARN", f"longest {longest} tokens (bytes4); {warn} prompt(s) are near a limit by a cautious or scaled estimate")
        return Check("prompt size", "PASS", f"longest {longest} tokens (bytes4)")

    checks.append(_check_step("prompt size", c_size))
    for model in sel.models:
        pin = HOSTED_MODELS.get(model)
        if pin is None:
            checks.append(Check(f"pin {model}", "FAIL", "no hosted pin for this model"))
        elif not pin.confirmed:
            checks.append(Check(f"pin {model}", "WARN", f"{pin.provider_tag} is not confirmed by a first call"))
        else:
            checks.append(Check(f"pin {model}", "PASS", f"{pin.provider_tag} confirmed"))
    unconfirmed = [m for m in sel.models if m in HOSTED_MODELS and not HOSTED_MODELS[m].confirmed]
    if unconfirmed and len(jobs) > SMOKE_JOB_LIMIT:
        checks.append(Check("pins confirmed", "FAIL",
                            f"{len(jobs)} generations with unconfirmed pins. Confirm the pins with a small run first."))

    def c_cost() -> Check:
        tin, tout, usd = lab_estimate_cost(jobs)
        if usd > max_cost_usd:
            return Check("cost estimate", "FAIL", f"{usd:.4f} USD is above the cap {max_cost_usd:.2f} USD")
        return Check("cost estimate", "PASS", f"about {usd:.4f} USD ({tin} input, {tout} output tokens; estimate only)")

    checks.append(_check_step("cost estimate", c_cost))
    return checks


def lab_code_hashes(builder: PromptBuilder, versions: Sequence[str]) -> dict[str, str]:
    """Code hashes of the anchor plus every file of the used prompt version folders."""
    out = code_hashes()
    for name in versions:
        folder = builder.version(name).folder
        for path in sorted(p for p in folder.iterdir() if p.is_file()):
            out[f"prompt_versions/{name}/{path.name}"] = hashlib.sha256(path.read_bytes()).hexdigest()
    return out


def build_lab_manifest(
    *, run_name: str, state: str, stop_reason: str | None, started_utc: str, ended_utc: str | None,
    argv: Sequence[str], args: argparse.Namespace, sel: Selection, jobs: Sequence[LabJob],
    estimate_usd: float, hash_before: Mapping[str, Any], hash_after: Mapping[str, Any],
    records: Sequence[Mapping[str, Any]], summary: ExecSummary | None, notes: Sequence[str],
    git: Mapping[str, Any], code: Mapping[str, str], inputs: Mapping[str, Any],
    builder: PromptBuilder, versions: Sequence[str], stories_spec: str, holdout_used: Sequence[str],
    final_check: bool,
) -> dict[str, Any]:
    """The manifest of a lab run. The key 'versions' stays the Python versions."""
    m = build_manifest(
        run_name=run_name, state=state, stop_reason=stop_reason, started_utc=started_utc,
        ended_utc=ended_utc, argv=argv, args=args, sel=sel, jobs=jobs, estimate_usd=estimate_usd,
        hash_before=hash_before, hash_after=hash_after, records=records, summary=summary,
        notes=notes, git=git, code=code, inputs=inputs)
    m["step"] = "lab"
    m["options"].update({
        "versions": list(versions), "stories_spec": stories_spec, "order_seed": args.order_seed,
        "final_check": bool(final_check), "holdout_used": list(holdout_used),
    })
    m["configuration"] = _lab_configuration_block(builder, versions)
    per: dict[str, int] = {}
    for j in jobs:
        k = f"{j.model}/{j.config_id}"
        per[k] = per.get(k, 0) + 1
    m["jobs"]["per_model_arm"] = per
    return m


def lab_input_hashes(jobs: Sequence[Job]) -> dict[str, Any]:
    """SHA-256 of the Study 2b records files that hold the stored passages, and of the split file."""
    cells = sorted({(j.project, j.model) for j in jobs})
    recs = {}
    for project, model in cells:
        p = RTC / "study2b" / project / model_slug(model) / "records.jsonl"
        recs[_rel(p, RTC)] = hashlib.sha256(p.read_bytes()).hexdigest()
    return {
        "study2b_records_sha256": recs,
        "splits_sha256": hashlib.sha256(SPLITS_PATH.read_bytes()).hexdigest(),
    }


def _print_lab_dry_run(sel: Selection, jobs: Sequence[LabJob], versions: Sequence[str]) -> None:
    print(f"dry run: {len(jobs)} generations, {sel.repeats} repeat(s), {len(versions)} version(s)")
    counts: dict[str, int] = {}
    for j in jobs:
        key = f"{j.model} {j.version}"
        counts[key] = counts.get(key, 0) + 1
    for k in sorted(counts):
        print(f"  {k}: {counts[k]}")
    print("order of the first 12 jobs (repeat, story, model, version):")
    for j in jobs[:12]:
        print(f"  {j.repeat} {j.story_id} {j.model} {j.version}")
    tin, tout, usd = lab_estimate_cost(jobs)
    longest = max(_bytes4(j.system, j.user_sent) for j in jobs)
    print(f"estimated tokens: {tin} input, {tout} output")
    print(f"estimated cost: {usd:.4f} USD (estimate only)")
    print(f"longest prompt: about {longest} tokens (bytes4)")


def _lab(args: argparse.Namespace, argv: Sequence[str], *, guard: WriteGuard, runs_root: Path | None,
         client_factory: Callable[[ModelPin], OpenRouterClient] | None,
         sleep: Callable[[float], None], clock: Callable[[], float],
         builder: PromptBuilder | None) -> int:
    """The subcommand 'run'. Return 0, 2 (refused, nothing sent) or 3 (stopped, can be resumed)."""
    root = runs_root or TUNING_ROOT
    run_dir = root / args.run_name
    versions = list(args.versions)
    try:
        builder = builder or PromptBuilder()
        splits = load_splits(known_ids=list(builder.stories()))
        stories, used_holdout = resolve_stories(args.stories, splits, final_check=args.final_check)
        if args.models == ["both"]:
            models = MODELS
        else:
            bad = [m for m in args.models if m not in MODELS or m not in HOSTED_MODELS]
            if bad:
                print(f"[FAIL] --models: {', '.join(bad)} not allowed; choose from {', '.join(MODELS)}")
                return 2
            models = tuple(m for m in MODELS if m in args.models)
        projects = {builder.story(sid).project for sid in stories}
        sel = Selection(tuple(p for p in PROJECTS if p in projects), models, ("B2",),
                        frozenset(stories), args.repeats)
        if BASELINE not in versions:
            print("WARN: no baseline in this run; the report has no comparison")
        jobs = plan_lab_jobs(sel, versions, order_seed=args.order_seed, builder=builder)
    except (PromptError, SplitError, SelectionError, PassagesError, GuardError) as exc:
        print(f"[FAIL] plan: {type(exc).__name__}: {_cut(str(exc), 400)}")
        return 2
    holdout_used = [s for s in stories if s in splits.holdout]
    if used_holdout:
        print(f"HOLD-OUT STORIES USED: {', '.join(holdout_used)} (versions: {', '.join(versions)}, run: {args.run_name})")
    if args.dry_run:
        try:
            _print_lab_dry_run(sel, jobs, versions)
        except GuardError as exc:
            print(f"[FAIL] cost estimate: {exc}")
            return 2
    checks = preflight_lab(
        sel, jobs, versions, run_dir, dry_run=args.dry_run, resume=args.resume,
        max_cost_usd=args.max_cost_usd, skip_hash_lists=args.skip_hash_lists, guard=guard,
        max_attempts=args.max_attempts, builder=builder, stories_spec=args.stories,
        order_seed=args.order_seed, holdout_used=holdout_used)
    print_checks(checks)
    if any(c.status == "FAIL" for c in checks):
        print("refused: a check failed. Nothing was sent.")
        return 2
    if args.dry_run:
        print("key: not read, no network call made")
        return 0

    factory = client_factory
    if factory is None:
        try:
            key = load_api_key()
        except FatalHostedError as exc:
            print(f"[FAIL] key: {_cut(str(exc), 400)}")
            return 2
        factory = lambda pin: OpenRouterClient(pin, key)  # noqa: E731

    hash_before = {}
    for c in checks:
        if c.name == "hash lists (before)" and c.data is not None:
            ts = utc_now()
            hash_before = {n: _hash_summary(r, ts) for n, r in c.data.items()}
    _, _, estimate_usd = lab_estimate_cost(jobs)
    git = git_info()
    code = lab_code_hashes(builder, versions)
    inputs = lab_input_hashes(jobs)
    started = utc_now()
    notes = ["resumed run"] if args.resume else []
    if used_holdout:
        notes.append("hold-out stories used with --final-check: " + ", ".join(holdout_used))
    if BASELINE not in versions:
        notes.append("no baseline in this run; the report has no comparison")

    def manifest(state: str, stop: str | None, ended: str | None, recs: Sequence[Mapping[str, Any]],
                 summary: ExecSummary | None, after: Mapping[str, Any]) -> dict[str, Any]:
        return build_lab_manifest(
            run_name=args.run_name, state=state, stop_reason=stop, started_utc=started, ended_utc=ended,
            argv=argv, args=args, sel=sel, jobs=jobs, estimate_usd=estimate_usd, hash_before=hash_before,
            hash_after=after, records=recs, summary=summary, notes=notes, git=git, code=code, inputs=inputs,
            builder=builder, versions=versions, stories_spec=args.stories, holdout_used=holdout_used,
            final_check=args.final_check)

    def on_start() -> None:
        if used_holdout:
            line = json.dumps({"ts": utc_now(), "run_name": args.run_name, "versions": versions,
                               "stories": holdout_used, "command_line": list(argv)}, ensure_ascii=False)
            assert_no_private_text(line, what="hold-out log line")
            guarded_append_line(root / HOLDOUT_LOG_NAME, line, guard=guard)
        write_manifest(run_dir, manifest("running", None, None, _read_cells(run_dir, jobs), None, {}), guard)

    def finish(summary: ExecSummary) -> None:
        _finalize(summary, run_dir=run_dir, jobs=jobs, manifest=manifest, guard=guard, runs_root=runs_root,
                  run_name=args.run_name, builder=builder)

    summary = execute_detailed(
        jobs, run_dir, workers=args.workers, max_cost_usd=args.max_cost_usd, max_minutes=args.max_minutes,
        max_attempts=args.max_attempts, client_factory=factory, guard=guard, sleep=sleep, clock=clock,
        on_start=on_start, on_finish=finish)
    return summary.exit_code


