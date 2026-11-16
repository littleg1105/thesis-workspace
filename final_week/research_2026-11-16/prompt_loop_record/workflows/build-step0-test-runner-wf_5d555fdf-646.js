export const meta = {
  name: 'build-step0-test-runner',
  description: 'Build step 0: the test runner for hosted runs of the old tool (guard, OpenRouter client, passage reader, parser, measures, runner). Sonnet agents build, one Opus agent reviews, a Sonnet agent applies the fixes. No model runs and no network call.',
  phases: [
    { title: 'Design', detail: 'one agent reads the existing code and writes the interfaces', model: 'sonnet' },
    { title: 'Build', detail: 'five agents, each in its own files, with unit tests', model: 'sonnet' },
    { title: 'Integrate', detail: 'one agent joins the parts and runs all tests', model: 'sonnet' },
    { title: 'Review', detail: 'one Opus agent looks for safety and correctness faults', model: 'opus' },
    { title: 'Fix', detail: 'one agent applies the review', model: 'sonnet' },
  ],
}

const ROOT = '/Users/georgeg/Documents/Uni Docs/Thesis'
const CODE = ROOT + '/coded_project/secreqgen'
const SCRATCH = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_step0'
const DESIGN = CODE + '/scripts/tuning_lib/DESIGN.md'

const CONTEXT = `Workspace: ${ROOT}
Code repository: ${CODE} (its own git repository; Python 3.13 environment in .venv; run Python from that folder as: PYTHONPATH=src TOKENIZERS_PARALLELISM=false .venv/bin/python ...).

THE PROJECT. SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with an LLM and retrieved project documentation. Finished, registered experiments: Study 2 (coded_project/real_test_cases/study2/) and Study 2b (coded_project/real_test_cases/study2b/, run on 15 November 2026 by scripts/run_study2b.py, analysed by scripts/analyze_study2b.py into study2b/analysis_s2b.json). They ran on local models through Ollama (gemma4:26b and qwen3.8:27b). They must never change and never run again.

THE GOAL OF THIS BUILD ("step 0"). A test runner that sends the OLD tool configuration, unchanged, to hosted models through OpenRouter (google/gemma-4-26b-a4b-it and qwen/qwen3.8-27b), and measures the output with scripts. Later steps add new configurations, one at a time, so the runner must take a list of configurations. Its first use is the "anchor run": the stored prompts of Study 2b, arms A2 (no documents) and B2 (documents and instructions), 15 stories, 2 models, are sent to the hosted models 2 times (120 generations). A script computes "name use" as the registered analysis does, and a table compares it with the local values in analysis_s2b.json (limits: 8.0 points for B2, 5.0 points for A2).

BACKGROUND TO READ WHEN YOUR TASK NEEDS IT.
- final_week/research_2026-11-16/research_answers.md: search for the heading "## research:openrouter" (how to pin one provider, switch reasoning off, which request fields to send and not to send, how to record provider and cost, key storage) and "## research:pipeline-map" (how the old generation works: endpoint, options, retries, JSON parsing).
- final_week/tool_improvement_research_2026-11-16.md, sections 5 and 6 (measures, protection of the registered work).
- final_week/research_2026-11-16/review_of_draft1.json: the engineer's "problems" 2, 5, 9 and its "missing" list (the base components, the parser faults, the token limits, the thread safety of the clients).

HARD RULES.
1. New files only. You may create or change files ONLY in: ${CODE}/scripts/tuning_lib/ (a new Python package), ${CODE}/scripts/run_tuning.py, ${CODE}/tests/unit/test_tuning_*.py, and the scratch folder ${SCRATCH}/. Change NO existing file: nothing in src/, no existing script, no prompt folder, no data file, no existing test, no document. No git command that writes (no add, commit, checkout, restore, stash, reset, clean).
2. Never run: run_study2.py, run_study2b.py, analyze_study2.py or analyze_study2b.py with their default output paths, run_cross_family_winning_config.py, run_adversarial_probe.py, run_idea21_grounded_citation.py, an "ingest" command, score_study2_review.py, run_study2_ai_raters.py. Never start a model: no Ollama call, no embedding model, no request to OpenRouter or to any other network service. Each test uses a fake transport. Never read the OpenRouter key: do not run the "security" command, and do not call keyring outside a mocked test.
3. Never open: coded_project/real_test_cases/study2/review_v2/key_do_not_open/, coded_project/real_test_cases/study2/review/, coded_project/real_test_cases/study2_threat/, coded_project/secreqgen/data/threat_prompts/, final_week/reports/_sealed/.
4. Registered data is read-only: coded_project/real_test_cases/study2/, coded_project/real_test_cases/study2b/, coded_project/secreqgen/data/. Never open data/vectordb with ChromaDB (opening it can write).
5. No silent fallback anywhere in the new code. In May 2026 a retriever of this project returned a fixed fallback string with no error, and every experiment was invalid for months. An unexpected state must raise an error with a clear message.
6. If a tool call is refused, do not try a different way. Report it.
7. Tests: run only the new tests, from ${CODE}: PYTHONPATH=src TOKENIZERS_PARALLELISM=false .venv/bin/python -m pytest tests/unit/test_tuning_<name>.py -q . The first import can be slow, because files load from iCloud. Use /bin/ls, not ls.
8. Style: plain Python 3.13. Use only the standard library and what the environment has (httpx, requests, keyring, pydantic, pytest, tiktoken are installed). No new dependency. Type hints. Short docstrings in plain English. A module must be importable with no side effect and with no network access.`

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

// ---------------- Design ----------------
phase('Design')
const design = await agent(`${CONTEXT}

YOUR TASK: write the design of the new package, as the file ${DESIGN}. Five builders will work from it at the same time, each in its own files, so each interface must be exact.

Read first: scripts/run_study2b.py (how it builds the prompts, calls the generator, checks the prompt, writes a record, the record fields), scripts/analyze_study2b.py and scripts/analyze_study2.py (how name use is computed from records; which functions can be imported with no side effect), src/secreqgen/generation/ (the generator, its JSON extraction and parsing, the Ollama client and its options, the response type), one line of coded_project/real_test_cases/study2b/bitwarden/gemma4_26b/records.jsonl, study2b/analysis_s2b.json, and the three background sources named above. You may read the Ollama manifest of the two local models on disk (below ~/.ollama/models/manifests/registry.ollama.ai/library/) to find their default sampling values. Do not call Ollama.

The design must fix:
1. The modules and their public functions and classes, with exact signatures and types:
   - tuning_lib/guard.py : the only two folders where new code may write are coded_project/real_test_cases/tuning/ and coded_project/real_test_cases/final_test/. assert_writable(path) refuses every other path, and by name each path below study2, study2b and secreqgen/data, after symbolic links are resolved. A lock so that only one tuning run works in one run folder. A check that no other experiment script runs (its own pattern list: run_study2.py, run_study2b.py, run_tuning.py, run_final_test.py, run_cross_family_winning_config.py, run_study2_ai_raters.py). check_hash_list(path) for the three registered lists thesis/evidence/study2_registered_hashes_2026-11-14.sha256, thesis/evidence/study2b_hashes_2026-11-16.sha256 and thesis/evidence/vectordb_hashes_2026-11-14.sha256 (paths in the lists are relative to the workspace root; check how each list writes its paths). A privacy guard assert_no_private_text(text): it refuses a text that holds "/Users/", the home folder path or the name of the local account.
   - tuning_lib/openrouter_client.py : a client with the same call surface as the Ollama client that the generator uses, so that the old generator code can run with it. One instance for each worker thread, no shared mutable state. The request: chat completions with the system text and the user text, the model id, one pinned provider (order and only with one tag, allow_fallbacks false, require_parameters true, data_collection deny), reasoning switched off (effort none), each sampling value sent explicitly (the values of the local run: temperature 0.1, 4,096 output tokens, and the default top_p and top_k of the local model if you can read them from the manifest), no HTTP-Referer, no X-Title, no user field, no response_format. Retries with a growing wait for HTTP 429, 5xx and timeouts (a small fixed number), and a clear error for each other failure and for an error object inside an HTTP 200 answer. The reply record: text, generation id, model, provider (as the documentation says it can be read), finish reason, usage with prompt, completion, reasoning and cached tokens, and cost. The client refuses a reply with reasoning tokens above 0. The key comes from the environment variable OPENROUTER_API_KEY, or else from the macOS Keychain with: /usr/bin/security find-generic-password -s openrouter-api-key -a <account> -w . The key is never printed, logged or written to a file. Model and provider configuration is one constant that the main session can edit: propose google/gemma-4-26b-a4b-it with provider tag parasail/bf16 and qwen/qwen3.8-27b with deepinfra/bf16, and mark them "to confirm at the first call".
   - tuning_lib/passages.py : read-only access to the stored prompts and stored passages of Study 2b and Study 2 (which record fields hold the system prompt, the user prompt and the document block), a function that splits a stored document block into its passages and says which are documentation passages and which are one-line code-search hits (find the exact text marks in the stored blocks), and an estimate of prompt tokens.
   - tuning_lib/parse.py : a robust extraction of the JSON answer (the whole text first, then the outer object, then a code fence), the same validation as the old generator, the raw reply always kept, a flag "parsed_by_fallback", and a count of requirements that failed validation (never silent).
   - tuning_lib/measures.py : name use exactly as the registered analysis computes it (import the registered functions if that has no side effect, or else copy them and add a test of equality), the count of requirements with an attributable name for each story, the number of requirements, parse failures, prompt and completion tokens, cost. It must reproduce the stored local rates: for the Study 2b records of arms A2 and B2 it must give the values of analysis_s2b.json (qwen3.8:27b: A2 0.0778 and B2 0.4756; gemma4:26b: A2 0.0400 and B2 0.5533) to 9 decimals of the full values in that file.
   - scripts/run_tuning.py : the runner. Subcommand "anchor": for arms A2 and B2 of Study 2b it takes the stored system prompt and user prompt of run 1 of each story and model, sends each to the hosted model of the same family, N repeats (default 2), parses, and writes records in the Study 2b record form plus the new fields, below coded_project/real_test_cases/tuning/<run name>/<project>/<model folder>/records.jsonl, with a manifest (start, end, configuration, provider pins, versions, git commit of the code repository, hash-list results before and after, total cost). Options: --run-name, --repeats, --workers (default 6), --max-cost-usd (default 1.00; the run stops when the summed cost passes it), --stories (a filter for a small test), --dry-run (builds every request, runs each guard, prints counts, calls nothing and writes nothing), --resume. Each generation mirrors the old retry rule for an unreadable answer (the same prompt again, 3 attempts at most), and records each attempt. A final step "report" writes the comparison table (hosted against local, each model and arm, the difference in points, inside the limit or not, and the difference between the two repeats) as Markdown and JSON in the run folder. A subcommand "run" for later configurations can be a stub that raises NotImplementedError with a clear text.
2. The record schema and the manifest schema, field by field.
3. For each module: the list of unit tests that its builder must write (file tests/unit/test_tuning_<module>.py), with the important cases. Tests never use the network: the client gets a fake transport (httpx.MockTransport or an injected function).
4. What is imported from the registered code and what is copied, with the reason.
5. Anything in the existing code that makes a requirement above impossible. Say it plainly and propose the nearest safe form.

Also create the empty package file ${CODE}/scripts/tuning_lib/__init__.py with one docstring line. Write the design in plain English with exact names. Then answer: "done", "files" (the files you made), "tests" (write "none"), "summary" (300 words at most: the main decisions), "open_points".`, { label: 'design', phase: 'Design', schema: REPORT, model: 'sonnet' })

if (!design || !design.done) {
  return { stopped: 'the design step did not finish', design }
}

// ---------------- Build ----------------
const BUILDERS = [
  { key: 'guard', files: 'scripts/tuning_lib/guard.py and tests/unit/test_tuning_guard.py', extra: 'Test the path rules with temporary folders and symbolic links. Test check_hash_list with a small list that you make in a temporary folder. Then run check_hash_list one time on the three real lists (it only reads) and report the three results. The vector store list has 764 files and can need a minute.' },
  { key: 'openrouter_client', files: 'scripts/tuning_lib/openrouter_client.py and tests/unit/test_tuning_openrouter_client.py', extra: 'Test with a fake transport: the exact request body and headers (no Referer, no title, no user field, provider pin, reasoning off, each sampling value), a retry after 429 and after 500, an error inside an HTTP 200 answer, a reply with reasoning tokens (refused), the usage and cost fields, and that the key never appears in an exception text, in repr() of the client or in a log line. Mock the key reader in each test.' },
  { key: 'passages_parse', files: 'scripts/tuning_lib/passages.py, scripts/tuning_lib/parse.py, tests/unit/test_tuning_passages.py and tests/unit/test_tuning_parse.py', extra: 'For passages: test on the real stored records (read only): for each of the 330 Study 2b records the function that separates the document block must return, with the rest of the prompt, the exact stored user prompt again. Report how many passages are documentation and how many are code-search hits for arm B2. For parse: test a clean JSON answer, an answer with text before and after, an answer inside a code fence, a JSON string that itself holds a code fence, a requirement that fails validation (counted, not silent), and that the old parser and the new one give the same requirements on 50 stored replies if the records hold the raw reply (say so if they do not).' },
  { key: 'measures', files: 'scripts/tuning_lib/measures.py and tests/unit/test_tuning_measures.py', extra: 'The main test: on the stored Study 2b records, arms A2 and B2, both models, your name-use function must give the rates of study2b/analysis_s2b.json (models.<model>.arms.<arm>.rate) to 9 decimals. Also test the per-story values against the per_story field of that file if it has one. Report the four numbers that you computed.' },
  { key: 'runner', files: 'scripts/run_tuning.py and tests/unit/test_tuning_runner.py', extra: 'The other modules are written at the same time by other builders, from the same design. Import them by the names of the design. In your tests, replace the client by a fake that returns a stored reply, and use a temporary folder as the output root (the guard must permit a test root only through an explicit test parameter, as the design says). Test: the anchor plan has 120 generations for 2 repeats (15 stories, 2 models, 2 arms), --stories filters it, --dry-run writes nothing, --resume skips finished generations, the cost limit stops the run, a failed generation is recorded and does not stop the other generations, and the report table has the right arithmetic. If a module of another builder is not on the disk yet when you test, wait and try again a few times before you report it.' },
]

phase('Build')
const built = await parallel(BUILDERS.map(b => () =>
  agent(`${CONTEXT}

YOUR TASK: build one part of the new package: ${b.files}. Read the design first: ${DESIGN}. Follow its signatures exactly, because four other builders write the other modules at the same time and will call yours. Write only your files. If the design is wrong or incomplete for your part, choose the nearest safe form, and say so in "open_points" (do not edit the design file).
${b.extra}
Run your tests until they pass. Answer: "done" (true only if your tests pass), "files", "tests" (the last line of pytest), "summary" (150 words at most), "open_points" (differences from the design, and anything that the integrator must know).`, { label: 'build:' + b.key, phase: 'Build', schema: REPORT, model: 'sonnet' })
    .then(r => ({ key: b.key, ...(r || { done: false, files: [], tests: 'no answer', summary: '', open_points: '' }) }))
))

// ---------------- Integrate ----------------
phase('Integrate')
const integration = await agent(`${CONTEXT}

YOUR TASK: join the five parts of the new package and prove that they work together. The design is ${DESIGN}. The reports of the five builders:
${JSON.stringify(built)}

Steps:
1. Read every new file (scripts/tuning_lib/*.py, scripts/run_tuning.py, tests/unit/test_tuning_*.py). Repair each mismatch between modules (names, types, arguments), in the new files only.
2. Run all new tests together: PYTHONPATH=src TOKENIZERS_PARALLELISM=false .venv/bin/python -m pytest tests/unit/test_tuning_*.py -q
3. Run the anchor plan as a dry run, with no network and no key: PYTHONPATH=src .venv/bin/python scripts/run_tuning.py anchor --run-name dryrun_check --dry-run . It must build 120 requests, pass the privacy guard for each prompt, pass the write-path guard, and write nothing. If --dry-run still needs the key, change it so that a dry run never reads the key.
4. Check that nothing registered changed: from ${ROOT} run /usr/bin/shasum -a 256 -c on thesis/evidence/study2b_hashes_2026-11-16.sha256 and on thesis/evidence/study2_registered_hashes_2026-11-14.sha256 and count the OK lines (18 and 33 expected). In ${CODE} run: git status --short . It must show only new files (lines that start with ??) in scripts/tuning_lib/, scripts/run_tuning.py and tests/unit/test_tuning_*. Report each other line.
5. Run the registered fast tests one time to show that the old code is untouched: PYTHONPATH=src TOKENIZERS_PARALLELISM=false .venv/bin/python -m pytest tests/unit -m "not slow" -q (it can need several minutes; the earlier result was 547 passed, 3 deselected, before the new tests were added). Report the last line.
6. Write ${SCRATCH}/HOW_TO_RUN.md: the exact commands for (a) the dry run, (b) one paid test call with one story for each model (--stories with one id, --repeats 1, --max-cost-usd 0.10), (c) the full anchor run, (d) the report. The main session runs them, not you.
Answer: "done" (true only if steps 2 to 5 pass), "files" (each new file with its number of lines), "tests" (the last lines of steps 2 and 5, the dry-run counts, the hash counts, the git status result), "summary", "open_points".`, { label: 'integrate', phase: 'Integrate', schema: REPORT, model: 'sonnet' })

// ---------------- Review (Opus) ----------------
const REVIEW = {
  type: 'object',
  properties: {
    verdict: { type: 'string' },
    safe_to_run_paid_call: { type: 'boolean' },
    problems: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          severity: { type: 'string', enum: ['blocker', 'should_fix', 'minor'] },
          file_line: { type: 'string' },
          problem: { type: 'string' },
          fix: { type: 'string' },
        },
        required: ['severity', 'file_line', 'problem', 'fix'],
      },
    },
    checked: { type: 'string' },
  },
  required: ['verdict', 'safe_to_run_paid_call', 'problems', 'checked'],
}

phase('Review')
const review = await agent(`${CONTEXT}

YOUR TASK: you are the code reviewer. Read every new file (scripts/tuning_lib/*.py and DESIGN.md, scripts/run_tuning.py, tests/unit/test_tuning_*.py) and ${SCRATCH}/HOW_TO_RUN.md. You change no file. The integrator reported:
${JSON.stringify(integration)}

Look for, in this order:
1. Safety of the registered work: a write path outside coded_project/real_test_cases/tuning/ or final_test/; a code path that can open, change, move or delete a file below study2, study2b, secreqgen/data or thesis/; a resume or cleanup step that deletes; a guard that a caller can skip by mistake; the test-root parameter of the guard used outside tests.
2. The key and privacy: a place where the key can reach a log, an exception text, a record, the manifest, a process list (a command-line argument) or a file; request fields that identify the author or the project; a prompt that is sent without the privacy guard.
3. Honest results: a silent fallback or a broad "except" that hides a failure; a failed generation that is counted as a success or dropped from the denominator; a retry that changes the prompt; a repeat that reuses a cached reply; the measure: does it give the registered rates (the builder reported its four numbers), and does the report compare the right things (hosted A2 with local A2 of the same model family, in percentage points)? Is the comparison with the registered local values fair (same stories, same prompts, the same parser rule)?
4. Correct use of OpenRouter, checked against final_week/research_2026-11-16/research_answers.md (heading "## research:openrouter"): provider pin, reasoning off, parameters, how the provider and the cost are read, error handling. You may open the OpenRouter documentation pages on the web to confirm a field name (general search words only).
5. Thread safety with 6 workers: shared state, file appends, the cost limit, the lock.
6. Tests that do not test what they claim.
You may run the new tests and the dry run. Do not run a paid call, and do not read the key.
Answer: "verdict" (three sentences at most), "safe_to_run_paid_call" (true only if no blocker exists), "problems" (each with file and line, the problem, and the exact fix), "checked" (what you read and ran).`, { label: 'review', phase: 'Review', schema: REVIEW, model: 'opus' })

// ---------------- Fix ----------------
phase('Fix')
let fix = null
const toFix = review && review.problems ? review.problems.filter(p => p.severity !== 'minor') : []
if (toFix.length > 0) {
  fix = await agent(`${CONTEXT}

YOUR TASK: apply the code review to the new package (new files only). The design is ${DESIGN}. The problems to repair (blockers first, then should_fix):
${JSON.stringify(toFix)}

For each problem: repair it as the reviewer says, or, if the reviewer is wrong, say exactly why in "open_points" and leave the code. Add or correct a unit test for each repaired blocker. Then run: all new tests (PYTHONPATH=src TOKENIZERS_PARALLELISM=false .venv/bin/python -m pytest tests/unit/test_tuning_*.py -q), the dry run of the anchor plan (it must still build 120 requests and write nothing), and git status --short in ${CODE} (only new files). Update ${SCRATCH}/HOW_TO_RUN.md if a command changed.
Answer: "done" (true only if each blocker is repaired and the tests pass), "files" (the files that you changed), "tests" (the last pytest line, the dry-run counts), "summary" (one line for each problem: repaired, or not repaired and why), "open_points".`, { label: 'fix', phase: 'Fix', schema: REPORT, model: 'sonnet' })
}

return { design, built, integration, review, fix }
