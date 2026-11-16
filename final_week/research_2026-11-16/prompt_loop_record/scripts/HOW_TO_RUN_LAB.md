# How to run the prompt lab

All commands start in `/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen`.
Short form used below:

    export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts TOKENIZERS_PARALLELISM=false

Run output goes to `coded_project/real_test_cases/tuning/<run-name>/`. Never run two runs at once.
The 10 development stories are `@dev`. The 5 hold-out stories are `@holdout`: use them one time at the end, with `--final-check`.

## (a) A new prompt version

1. Make the folder (a byte copy of the parent, no passage change):

       .venv/bin/python -c "from tuning_lib import prompts as P; print(P.new_version('v1_name', 'v0_old', 'One sentence that says what changed.'))"

   Name rule: lower case, digits and underscore, starts with a letter. `v0_old` is reserved.
2. Edit the template files in `scripts/tuning_lib/prompt_versions/v1_name/`
   (`system_prompt.txt`, `rag_user_prompt.txt`, `zero_shot_user_prompt.txt`).
   Keep every `$placeholder`. Use no word of a product, no story id and no long phrase of a story.
3. Optional passage change: edit `passage_changes` in `version.json`, for example `["drop_code_hits"]`
   (known names: `identity`, `drop_code_hits`). Update `description` too.
4. Check generality now (it is also checked by every run):

       .venv/bin/python -c "from tuning_lib import prompts as P; r = P.check_generality('v1_name'); print(r.ok, r.new_hits)"

   `new_hits` must be empty. Hits that v0_old already had are "inherited" and are allowed.

## (b) The dry run (sends nothing, reads no key, writes nothing)

    .venv/bin/python scripts/run_tuning.py run --run-name r1 --versions v0_old,v1_name --stories @dev --repeats 3 --dry-run

Expect `120 generations` (10 stories x 2 models x 2 versions x 3 repeats), all lines `[PASS]`, and the
last line `key: not read, no network call made`. A `[FAIL]` line says what to repair.

## (c) A paid run of two versions on the development stories

Same command without `--dry-run`. Set a cost cap. Expected cost is about 0.43 USD for 120 generations.

    .venv/bin/python scripts/run_tuning.py run --run-name r1 --versions v0_old,v1_name --stories @dev --repeats 3 --max-cost-usd 1.00

Other options: `--models`, `--workers`, `--max-minutes`, `--max-attempts`, `--order-seed`.
After an interruption, repeat the same command with `--resume`. Versions are mixed in one session, so a
drift in the hosted service hits all versions the same way. The run folder name must be new.

Hold-out, one time, at the end (the dry run needs the flag too). A second use of the hold-out stories under
another run name is refused (also in a dry run) unless you add `--holdout-reuse-reason "TEXT"`; the reason is
stored in `holdout_use_log.jsonl` and in the manifest notes:

    .venv/bin/python scripts/run_tuning.py run --run-name final1 --versions v0_old,v_best --stories @holdout --repeats 3 --final-check --dry-run

## (d) The report

The run writes `report.json` and `report.md` at the end. To make them again:

    .venv/bin/python scripts/run_tuning.py report --run-name r1

The report has script measures for each version and model: failed share (final failed generations, all
stories counted), name use, share of requirements with a name outside the old reference (split into names in
the v0_old code hits and names in no given text), share with all names inside, share with no name, parse
failures, cost, and each version against `v0_old` by story (up, equal, down, mean, standard error, sign for
each model). The run stops with an error if a version changes the identifiers that its prompt gives (the
name measure needs one fixed reference).

## (e) Blind judging

Build the batches. The versions and models are mixed. The ids are neutral (`<story>-q01`). The key is private.

    .venv/bin/python -c "
    from tuning_lib import judging as J
    from tuning_lib.paths import TUNING_ROOT
    root = TUNING_ROOT / 'r1'
    d = J.build_batches(root, versions=['v0_old','v1_name'], stories=['BW-S2-001', 'BW-S2-002'],
                        per_cell=4, seed=1, round_name='j1')
    print(d.n_items, d.batch_paths, d.deviations)"

Give the judges ONLY the folder `tuning/r1/judging/j1/batches/` and the evidence file of each story
(`tuning/_judging/evidence/<story_id>.md`). Do not give them `private/`.
Use `allow_short=True` if a cell has fewer than `per_cell` requirements (the gap is written to `design.json`).
Use `exclude_rounds=['j1']` in a later round to draw new requirements.

The judges write one file: `{story_id: {judge_name: [{"qid", "label" (S|G|U), "kind", "claim", "why", "doubt"}]}}`.
For S and G the kind is `none`. For U the kind is one of: unsupported_detail, wrong_purpose_or_case,
name_not_found, wrong_fact, wrong_name_form, not_usable. Each judge covers every qid of each story, once.

Score it (writes `scores.json` and `scores.md` in the round folder):

    .venv/bin/python -c "
    from pathlib import Path
    from tuning_lib import judging as J
    from tuning_lib.paths import TUNING_ROOT
    r = TUNING_ROOT / 'r1' / 'judging' / 'j1'
    s = J.score(Path('/ABSOLUTE/path/to/judgments.json'), r / 'private' / 'key.json')
    print(s['warnings'])"

`scores.md` also lists final failed generations for each version and model (they have no requirement to judge).
The numbers are exploratory (AI judges, standard error over stories). The files say nothing about "better".
Do not open `private/key.json` before the judges have finished.

## Tests

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src TOKENIZERS_PARALLELISM=false .venv/bin/python -m pytest tests/unit/test_tuning_*.py -q -p no:cacheprovider
