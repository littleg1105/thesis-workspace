export const meta = {
  name: 'build-prompt-lab',
  description: 'Build the prompt test bench: a prompt builder that reproduces the old prompt byte for byte, prompt versions, a run command for old against new on chosen stories, and the blind judging helpers. Sonnet agents build, one Opus agent reviews. No model runs.',
  phases: [
    { title: 'Design', detail: 'one agent fixes the interfaces', model: 'sonnet' },
    { title: 'Build', detail: 'three agents, each in its own files', model: 'sonnet' },
    { title: 'Integrate', detail: 'one agent joins the parts and runs all tests', model: 'sonnet' },
    { title: 'Review', detail: 'one Opus agent looks for faults', model: 'opus' },
    { title: 'Fix', detail: 'one agent applies the review', model: 'sonnet' },
  ],
}

const ROOT = '/Users/georgeg/Documents/Uni Docs/Thesis'
const CODE = ROOT + '/coded_project/secreqgen'
const SCRATCH = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab'
const DESIGN = CODE + '/scripts/tuning_lib/DESIGN_LAB.md'

const CONTEXT = `Workspace: ${ROOT}
Code repository: ${CODE} (its own git repository; Python 3.13 environment in .venv; run Python from that folder as: PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src TOKENIZERS_PARALLELISM=false .venv/bin/python ...).

THE PROJECT. SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with an LLM and retrieved project documentation. Registered, finished experiments: Study 2 (coded_project/real_test_cases/study2/) and Study 2b (coded_project/real_test_cases/study2b/, made by scripts/run_study2b.py). They must never change and never run again.

WHAT EXISTS SINCE TODAY (written this morning, untracked, tested): the package scripts/tuning_lib/ (DESIGN.md, paths.py, guard.py, openrouter_client.py, passages.py, parse.py, measures.py, records.py), the runner scripts/run_tuning.py with the subcommands "anchor" (sends the stored Study 2b prompts to hosted models through OpenRouter; it ran today, 120 generations) and "report", a stub subcommand "run", and tests/unit/test_tuning_*.py (236 tests pass). Read scripts/tuning_lib/DESIGN.md first: it explains the guard (writes only below coded_project/real_test_cases/tuning/ and final_test/), the records, the measures and the runner.

THE GOAL OF THIS BUILD ("the prompt lab"). The author wants to improve the tool by a loop: take 10 stories where the tool fails, change the prompt, run old against new, judge, and repeat, with care against overfitting. 5 other stories are kept apart and are used one time at the end. For this loop we need four things:
(1) A prompt builder that builds the full prompt of the OLD tool again, byte for byte, from a template folder and the stored passages. Then a new prompt version is a copy of the template folder with edits, and optional changes of the passage block.
(2) Prompt versions as folders, with a check that a new version holds no word of a product or of a story (a guard against overfitting).
(3) A real "run" subcommand: several prompt versions on a list of stories, both models, several repeats, the versions mixed in one session, and a report with script measures and with old against new for each story.
(4) Helpers for blind judging: a builder of batches (requirements of all versions mixed, with neutral ids and a private key), and a scorer that turns the judges' labels into numbers for each version.

FACTS THAT YOU NEED.
- The OLD tool is arm B2 of Study 2b: template folder coded_project/secreqgen/data/winning_prompts_s2b/rep (system_prompt.txt, rag_user_prompt.txt, zero_shot_user_prompt.txt), and the stored passages of each story and model in coded_project/real_test_cases/study2b/<project>/<model folder>/retrieval_frozen.json. Each B2 record in .../records.jsonl holds prompt_system, prompt_user_non_doc and prompt_user_sent: the exact prompts that were sent. scripts/run_study2b.py shows how they are built (read it; never run it; importing it loads the embedder and the vector store, so copy small helpers and do not import it).
- Each stored passage block has documentation passages and one-line code-search hits. tuning_lib/passages.py can split them.
- The split of the stories: ${SCRATCH}/dev_holdout_split.json (10 development stories "dev", 5 hold-out stories "holdout", with the rule that made the split).
- The blind batches of this morning's judging were made by the script ${SCRATCH}/build_batches_of_the_s2b_check.py (it built the item text in the same form as the review: read it and reuse its text function). The evidence file that a judge reads for a story is coded_project/real_test_cases/tuning/_judging/evidence/<story_id>.md (15 files exist).
- The name rules of the review are in scripts/study2_names.py (function extract_names; copy what you need, do not import and do not change it).

HARD RULES.
1. You may create or change files ONLY in: ${CODE}/scripts/tuning_lib/ (also new sub-folders), ${CODE}/scripts/run_tuning.py, ${CODE}/tests/unit/test_tuning_*.py, and the scratch folder ${SCRATCH}/. Change NO other file: nothing in src/, no other script, nothing in data/, no other test, no document. No git command that writes.
2. Never run: run_study2.py, run_study2b.py, the analyze scripts with their default output paths, run_cross_family_winning_config.py, an "ingest" command, score_study2_review.py, run_study2_ai_raters.py. Never start a model: no Ollama call, no embedding model, no request to OpenRouter or to any network service. Each test uses a fake client. Never read the OpenRouter key (no "security" command, no keyring call outside a mocked test). Do not run "run_tuning.py anchor" or "run_tuning.py run" without --dry-run.
3. Never open: coded_project/real_test_cases/study2/review_v2/key_do_not_open/, coded_project/real_test_cases/study2/review/, coded_project/real_test_cases/study2_threat/, coded_project/secreqgen/data/threat_prompts/, final_week/reports/_sealed/.
4. Registered data is read-only: coded_project/real_test_cases/study2/, .../study2b/, coded_project/secreqgen/data/. Never open data/vectordb. Do not delete or change anything below coded_project/real_test_cases/tuning/ (it holds the runs anchor1 and smoke1 of today and the evidence files).
5. No silent fallback: an unexpected state raises an error with a clear message.
6. If a tool call is refused, do not try a different way. Report it.
7. Tests: from ${CODE}: PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src TOKENIZERS_PARALLELISM=false .venv/bin/python -m pytest tests/unit/test_tuning_*.py -q -p no:cacheprovider . Use /bin/ls, not ls.
8. Style: plain Python 3.13, the standard library and what the environment has. No new dependency. Type hints. Short docstrings in plain English. A module is importable with no side effect and no network access.`

const REPORT = {
  type: 'object',
  properties: {
    done: { type: 'boolean' },
    files: { type: 'array', items: { type: 'string' } },
    tests: { type: 'string' },
    summary: { type: 'string' },
    open_points: { type: 'string' },
  },
  required: ['done', 'files', 'tests', 'summary', 'open_points'],
}

phase('Design')
const design = await agent(`${CONTEXT}

YOUR TASK: write the design of the prompt lab as the file ${DESIGN}. Three builders work from it at the same time, each in its own files, so each interface must be exact. Read first: scripts/tuning_lib/DESIGN.md, scripts/run_tuning.py (how "anchor" plans jobs, runs them, writes records and the manifest, and how "report" works), scripts/tuning_lib/passages.py, records.py and measures.py, scripts/run_study2b.py (how the arm B2 prompt is built from the template folder, the story, the system context and the stored passages; which class of src/secreqgen/generation/ fills the templates), and the two scratch inputs named above.

The design must fix:
A. scripts/tuning_lib/prompts.py
   - A prompt version is a folder scripts/tuning_lib/prompt_versions/<name>/ with the three template files and a file version.json (name, parent version, one sentence that says what changed, and a list of passage changes by name).
   - v0_old is a byte copy of data/winning_prompts_s2b/rep, with no passage change.
   - build_prompt(story id, model, version) returns the system prompt and the user prompt. For v0_old it must give the stored prompt_system and prompt_user_sent of the B2 record of that story and model, byte for byte, for all 30 cases (15 stories, 2 models). Say exactly how the story, the system context and the stored passages are loaded, and which registered code is imported or copied (the prompt builder of src/secreqgen/generation/ may be imported if that has no side effect).
   - Passage changes are pure functions on the stored passage block, in a registry: "identity" and "drop_code_hits" (remove the one-line code-search hits, keep each documentation passage byte for byte, and number the passages again from 1). More can come later.
   - check_generality(version): a new version must not hold, in a template file, a product name (keycloak, bitwarden, mastodon, any letter case), an identifier of a fact sheet of any story, or the id of a story. It compares with v0_old, so that words which v0_old holds already are reported but do not fail. It returns the hits. The runner refuses a version with new hits.
   - A helper new_version(name, parent, description) that copies the parent folder, for the main session to edit by hand afterwards.
B. scripts/run_tuning.py, subcommand "run" (replace the stub; do not change the behaviour of "anchor")
   - run --run-name X --versions v0_old,v1 --stories @dev (or @holdout, or a list of ids) --repeats 3 --models both --workers 6 --max-cost-usd 1.00 --max-minutes 60 [--dry-run] [--resume].
   - The stories file is scripts/tuning_lib/splits.json (a copy of the scratch split file, made by this build). "@holdout" is refused unless the option --final-check is given, and each use of the hold-out stories is written into the manifest and printed.
   - Jobs: story x model x version x repeat. The order mixes the versions, so that old and new run in the same minutes. The record holds config_id = the version name, the hashes of the three template files, the passage changes, and the full prompts that were sent.
   - The same guards, the same cost and time caps, the same retry rule and the same record checks as "anchor". A story with no documentation passage after a passage change stops the run with an error.
   - report for such a run: for each version and model: name use (the registered measure of measures.py), the count of requirements with an attributable name for each story, requirements for each answer, parse failures, cost; and two new script measures that use ONE fixed reference for every version (the documentation passages of the v0_old block of that story and model, the story text and the system text): the share of requirements with one or more code-like names that are outside this reference, and the share whose code-like names are all inside it. Then, for each version against v0_old: the difference for each story (story value = mean over models and repeats), its mean, its standard error, the number of stories up, equal and down, and the sign for each model. Markdown and JSON.
C. scripts/tuning_lib/judging.py
   - build_batches(run folder, versions, stories, per_cell, seed, round name): for each story it draws per_cell requirements for each (version, model), spread over the repeats, builds the item text in the form of the review (reuse the text function of the scratch script), mixes them, gives neutral ids, and writes below <run folder>/judging/<round>/: batches/<story_id>.json (only story_id, project, n_items, items with qid and text), private/key.json (qid to version, model, repeat, requirement index) and design.json. A requirement is never drawn two times. Writes go through the guard.
   - score(judgments file, key file): the judgments file is JSON {story_id: {judge name: [ {qid, label, kind, claim, why, doubt} ]}} that the main session writes. It gives, for each version and each model and for each story: the counts and shares of S, G and U for each judge and for the mean of the judges, the agreement of the judges, and each version against v0_old by story (differences of the U share and of the S share: mean, standard error, stories up, equal, down). It writes scores.json and scores.md into the same round folder.
D. For each module: the unit tests that its builder must write, with the important cases. No test uses the network or the key.
E. Anything that makes a point above impossible, with the nearest safe form.
Also in this step: create scripts/tuning_lib/splits.json as a copy of the scratch split file (keys dev and holdout and the rule), and create the folder scripts/tuning_lib/prompt_versions/v0_old/ with byte copies of the three template files and its version.json. Check the copies with a hash.
Answer: "done", "files", "tests" (write "none"), "summary" (300 words at most), "open_points".`, { label: 'design', phase: 'Design', schema: REPORT, model: 'sonnet' })

if (!design || !design.done) return { stopped: 'the design step did not finish', design }

const BUILDERS = [
  { key: 'prompts', files: 'scripts/tuning_lib/prompts.py and tests/unit/test_tuning_prompts.py', extra: 'The main test: build_prompt for v0_old gives the stored prompt_system and prompt_user_sent of all 30 B2 records of Study 2b byte for byte. Test drop_code_hits on all 30 stored blocks: no code-search hit is left, each documentation passage text is unchanged, the numbers run from 1. Test check_generality with a temporary version that holds a product name, a fact-sheet identifier and a story id (three hits), and one with a clean general sentence (no hit). Report the number of documentation passages that each story keeps after drop_code_hits (minimum and maximum).' },
  { key: 'run', files: 'scripts/run_tuning.py (the subcommand "run" and its report) and tests/unit/test_tuning_run_versions.py', extra: 'Do not change the behaviour of "anchor": every existing test must still pass. Import prompts.py by the names of the design (another builder writes it now; if it is not on the disk when you test, wait and try again a few times). Tests with a fake client and a temporary output root: the plan for 2 versions, 10 stories, 2 models and 3 repeats has 120 jobs; the versions are mixed in the order; @holdout is refused without --final-check and is written into the manifest with it; --dry-run writes nothing and reads no key; --resume skips finished jobs; a version with a generality hit is refused; the report arithmetic for old against new on invented records (mean, standard error, stories up, equal and down, the sign for each model), and the two measures with the fixed reference. Also repair these small points of the earlier code review, each with a test where it is easy: the run lock must be held until the final manifest and the report are written; a report must not crash when one model and version has no good record (it gives a row with no value and a count of failures); transport retries are stored in the record and are not counted as parse retries.' },
  { key: 'judging', files: 'scripts/tuning_lib/judging.py and tests/unit/test_tuning_judging.py', extra: 'Tests on invented run records in a temporary root: the batch files hold only the permitted fields; no version name, model name or repeat is in a batch; the key covers each qid; the draw is the same for the same seed and different for another seed; no requirement is drawn two times; per_cell larger than the number of requirements takes all of them and says so in design.json; score gives the right counts on a small hand-made case (two versions, two judges), the right agreement, and the right differences by story.' },
]

phase('Build')
const built = await parallel(BUILDERS.map(b => () =>
  agent(`${CONTEXT}

YOUR TASK: build one part of the prompt lab: ${b.files}. Read the design first: ${DESIGN}. Follow its signatures exactly, because two other builders write the other parts at the same time. Write only your files. If the design is wrong or incomplete for your part, choose the nearest safe form and say so in "open_points" (do not edit the design file).
${b.extra}
Run your tests until they pass, and run all tests tests/unit/test_tuning_*.py one time at the end. Answer: "done" (true only if your tests pass), "files", "tests" (the last pytest line), "summary" (150 words at most), "open_points".`, { label: 'build:' + b.key, phase: 'Build', schema: REPORT, model: 'sonnet' })
    .then(r => ({ key: b.key, ...(r || { done: false, files: [], tests: 'no answer', summary: '', open_points: '' }) }))
))

phase('Integrate')
const integration = await agent(`${CONTEXT}

YOUR TASK: join the three new parts and prove that they work together. The design is ${DESIGN}. The reports of the builders:
${JSON.stringify(built)}

Steps:
1. Read each new or changed file. Repair each mismatch between the modules, in the permitted files only.
2. Run all tests: PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src TOKENIZERS_PARALLELISM=false .venv/bin/python -m pytest tests/unit/test_tuning_*.py -q -p no:cacheprovider
3. Make a first new prompt version only as a mechanical test of the path: with new_version make "t_drop_hits" from v0_old, with the passage change drop_code_hits and no change of the template text. Then run the dry run: PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src .venv/bin/python scripts/run_tuning.py run --run-name dryrun_lab --versions v0_old,t_drop_hits --stories @dev --repeats 3 --dry-run . It must plan 120 jobs, build each prompt, pass the privacy guard and the generality check, read no key and write nothing. Report the longest prompt in estimated tokens for each version.
4. Check the hold-out rule: the same dry run with --stories @holdout must be refused, and with --final-check it must be accepted (dry run only).
5. Run the old "anchor" dry run one time, to show that it still works: scripts/run_tuning.py anchor --run-name dryrun_check --dry-run
6. Check that nothing registered changed: from ${ROOT} run /usr/bin/shasum -a 256 -c on thesis/evidence/study2b_hashes_2026-11-16.sha256 and thesis/evidence/study2_registered_hashes_2026-11-14.sha256 and count the OK lines (18 and 38 expected). In ${CODE} run git status --short : it must show only untracked lines for scripts/run_tuning.py, scripts/tuning_lib/ and tests/unit/test_tuning_*.py. Check that coded_project/real_test_cases/tuning/ still holds anchor1, smoke1 and _judging with their files (list the folder names; delete nothing).
7. Write ${SCRATCH}/HOW_TO_RUN_LAB.md: the exact commands for (a) a new prompt version, (b) the dry run, (c) a paid run of two versions on the development stories, (d) the report, (e) building judging batches for a run and scoring a judgments file. The main session runs the paid commands, not you.
Answer: "done" (true only if steps 2 to 6 pass), "files" (each new or changed file with its number of lines), "tests" (the pytest line, the dry-run counts, the hash counts, the git status result), "summary", "open_points".`, { label: 'integrate', phase: 'Integrate', schema: REPORT, model: 'sonnet' })

const REVIEW = {
  type: 'object',
  properties: {
    verdict: { type: 'string' },
    safe_to_run_paid_call: { type: 'boolean' },
    problems: { type: 'array', items: { type: 'object', properties: { severity: { type: 'string', enum: ['blocker', 'should_fix', 'minor'] }, file_line: { type: 'string' }, problem: { type: 'string' }, fix: { type: 'string' } }, required: ['severity', 'file_line', 'problem', 'fix'] } },
    checked: { type: 'string' },
  },
  required: ['verdict', 'safe_to_run_paid_call', 'problems', 'checked'],
}

phase('Review')
const review = await agent(`${CONTEXT}

YOUR TASK: you are the code reviewer of the prompt lab. You change no file. Read ${DESIGN}, scripts/tuning_lib/prompts.py, judging.py, the folder prompt_versions/, splits.json, the new parts of scripts/run_tuning.py (the subcommand "run" and its report), the new tests, and ${SCRATCH}/HOW_TO_RUN_LAB.md. The integrator reported:
${JSON.stringify(integration)}

Look for, in this order:
1. Honest comparison of old against new: does v0_old give exactly the stored prompts (run the test yourself)? Is each version built from the same stored passages of the same story and model? Are the versions mixed in the job order? Are failed generations kept in the denominator? Is each measure computed against one fixed reference for every version (never against the changed passages of a version)? Is the arithmetic of the comparison by story correct (mean, standard error with n-1, counts up, equal, down)?
2. Guards against overfitting: can the hold-out stories be run or judged by mistake? Is each use recorded? Does check_generality find a product name, a fact-sheet identifier and a story id, in any letter case, and can a version pass the runner without the check?
3. Blind judging: can a batch show the version, the model or the repeat (in a field, in the order of the items, in an id)? Is the key outside the batch folder? Is the draw fixed by the seed? Does the scorer keep the two judges apart and handle a missing label loudly?
4. Safety of the registered work and of today's runs: a write path outside tuning/ and final_test/; a path that changes study2, study2b, data/ or the folders anchor1, smoke1 and _judging; a resume or a cleanup that deletes.
5. The key and privacy: nothing new can print or store the key; each prompt goes through the privacy guard.
6. The "anchor" subcommand: did its behaviour change? Run its tests and its dry run.
You may run the tests and the dry runs. Do not run a paid call and do not read the key.
Answer: "verdict" (three sentences at most), "safe_to_run_paid_call" (true only if no blocker exists), "problems" (file and line, the problem, the exact fix), "checked".`, { label: 'review', phase: 'Review', schema: REVIEW, model: 'opus' })

phase('Fix')
let fix = null
const toFix = review && review.problems ? review.problems.filter(p => p.severity !== 'minor') : []
if (toFix.length > 0) {
  fix = await agent(`${CONTEXT}

YOUR TASK: apply the code review to the prompt lab (permitted files only). The design is ${DESIGN}. The problems to repair (blockers first):
${JSON.stringify(toFix)}

For each problem: repair it as the reviewer says, or, if the reviewer is wrong, say exactly why in "open_points" and leave the code. Add or correct a unit test for each repaired blocker. Then run all tests (tests/unit/test_tuning_*.py), the dry run of the versions v0_old and t_drop_hits on @dev (120 jobs, nothing written), the anchor dry run, and git status --short in ${CODE} (only untracked new files). Update ${SCRATCH}/HOW_TO_RUN_LAB.md if a command changed.
Answer: "done" (true only if each blocker is repaired and the tests pass), "files", "tests", "summary" (one line for each problem), "open_points".`, { label: 'fix', phase: 'Fix', schema: REPORT, model: 'sonnet' })
}

return { design, built, integration, review, fix }
