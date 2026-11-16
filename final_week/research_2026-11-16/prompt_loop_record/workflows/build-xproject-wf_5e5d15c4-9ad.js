export const meta = {
  name: 'build-xproject',
  description: 'Build the test on a product outside the study (search step, generation step, evidence files for the judges) as new files of the prompt lab; then one independent review',
  phases: [
    { title: 'Build', detail: 'one Sonnet agent writes the new scripts and their tests', model: 'sonnet' },
    { title: 'Review', detail: 'one Sonnet reviewer checks the safety guards and tries to break the code', model: 'sonnet' },
  ],
}

const CODE = '/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen'
const RT = '/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases'
const SP = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab'

const RULES = `Hard rules (rules of the study; they are not open to judgment):
- A paid run of the lab is active while you work. So: do NOT change, move or delete any existing file. You only ADD new files (the list is below). No tracked file can change: the command  git status --short | grep -v '^??'  must print nothing at the end.
- Never start a real run: do not run scripts/run_tuning.py with "run" unless --dry-run is present; do not run the new scripts without their --dry-run option; never run run_study2.py, run_study2b.py, run_cross_family_winning_config.py or another experiment script. Do not call Ollama. No network call. Do not read, print or search for an API key, and do not call the program "security".
- The registered data is read-only and must never change: everything below ${RT}/study2/, ${RT}/study2b/, ${CODE}/data/ (the vector store ${CODE}/data/vectordb is there) and ${RT}/repos/. Your code can write only below ${RT}/tuning/.
- Stories of the study: the lab has 10 development stories and 5 hold-out stories (scripts/tuning_lib/splits.json). Do not read, print, list or search the stored passages, prompts, evidence, fact sheets or answers of a hold-out story, and do not open ${RT}/tuning/h1_holdout/ (a run in progress). If a test failure message shows text of a hold-out story, do not use it, and say in your report that it happened (do not repeat the text). Run the existing tests with:  -q --tb=no  first; ask for a traceback only for a test of your own new test file.
- Do not open: ${RT}/study2/review_v2/key_do_not_open/, ${RT}/study2_threat/, any folder named "private" below ${RT}/tuning/, and /Users/georgeg/Documents/Uni Docs/Thesis/final_week/reports/_sealed/.
- No git command that writes. Delete no file.
- If a tool call is refused, do not try a different way. Report it.
- Use /bin/ls, not ls. Run Python only as: cd "${CODE}" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python ...
- The file ${CODE}/CLAUDE.md is out of date: do NOT write to docs/log.md and do not commit.`

const buildPrompt = `Workspace: ${CODE} (a Python 3.13 project; the virtual environment is .venv).

Background. SecReqGen writes security requirements for a user story with an LLM and with passages that a search step takes from the product documentation and source code. The folder scripts/tuning_lib/ with the script scripts/run_tuning.py is a "prompt lab": it builds prompts from prompt versions (folders below scripts/tuning_lib/prompt_versions/), sends them to two hosted models through an OpenRouter client (scripts/tuning_lib/openrouter_client.py), reads the answers (parse.py), and writes records (records.py) into run folders below ${RT}/tuning/<run name>/<project>/<model folder>/records.jsonl. A judging module (judging.py) then draws requirements from the records of a run for blind judges. Until now the lab works only for the three products of "Study 2" (mastodon, keycloak, bitwarden): the stories come from ${RT}/study2/<project>/stories.json, and the passage block of each story and model was stored earlier in ${RT}/study2b/<project>/<model folder>/retrieval_frozen.json.

The author of the thesis ordered a test on a product that the tuning never used: mattermost. Its data: ${RT}/mattermost/user_stories.json (key "user_stories": 8 stories with id, title, story, acceptance_criteria), ${RT}/mattermost/system_context.yaml, the documentation folder ${RT}/mattermost/docs (45 Markdown files) and the source code in ${RT}/repos/mattermost. No stored passage block exists for it. The old study built its passage blocks in scripts/run_study2.py (read its function run_cell, the part "Retrieval stack (idea 19) + freeze", and its main(): the embedder, the vector store, _ingest_project, SimpleRetriever with CrossEncoderReranker, Idea19Retriever, the agent client, and the keys of an entry of retrieval_frozen.json). Idea19Retriever and _ingest_project live in scripts/run_cross_family_winning_config.py.

Read first: scripts/tuning_lib/DESIGN_LAB.md, scripts/tuning_lib/paths.py, guard.py, prompts.py (PromptBuilder, Story, PassageContext, apply_passage_changes, load_version), passages.py (split_context, read_study2b_context), openrouter_client.py, parse.py, records.py, judging.py (build_batches and how it reads the records of a run), and in scripts/run_tuning.py how the subcommand "run" plans jobs (plan_lab_jobs, Selection), executes them (workers, retries, cost cap, time cap, resume), writes records and the manifest, and which checks it makes before a run.

YOUR TASK: add the test on an outside product as NEW files. Change no existing file.

PART 1. scripts/tuning_lib/xproject.py (new module, shared code).
- XPROJECT_ROOT = TUNING_ROOT / "_xproject". A product allow-list with one entry now: "mattermost" (its documentation folder, its repository folder; take the documentation folder from the dict PROJECTS of run_cross_family_winning_config.py and check that it exists).
- load_xstories(project): the stories of ${RT}/<project>/user_stories.json as objects with story_id, project, title, story, acceptance_criteria, and the same prompt_text() as the class Story of prompts.py. A story id that is a development or hold-out story of the lab must be refused.
- Reading a frozen passage block: XPROJECT_ROOT/<project>/<model folder>/retrieval_frozen.json, same entry keys as Study 2b (context, context_sha256, n_chunks, query_text, ...). Check the hash, refuse the 41-character fallback text, and check with split_context that the block holds one documentation passage or more.
- XProjectBuilder: builds the system prompt and the user prompt of one generation for (story id, model, version) in the SAME way as PromptBuilder.build does (version folder templates through SecurityRequirementsPromptBuilder(prompts_dir=...), apply_passage_changes with PassageContext(project, story.prompt_text()), the system context from ${RT}/<project>/system_context.yaml, the same checks that the block is in the prompt one time). Reuse the code of prompts.py by import or by a subclass; do not copy what you can import.
- write_evidence_files(project): for each story one Markdown file ${RT}/tuning/_judging/evidence_x/<story id>.md for the judges. Content: a title line "# Evidence for story <id>"; the product; the absolute path of the documentation folder; the absolute path of the repository folder; a part "Story block" with the story sentence and its numbered acceptance criteria; a part "System description" with the text of system_context.yaml; and this note: "This product has no fact sheet and no documentation excerpts in this file. Check each project-specific claim of an item by search: first the documentation folder, then the repository folder." Use the write guard of the lab (guard.py) for each write.

PART 2. scripts/xproject_retrieve.py (new script): the search step for an outside product, with the SAME search configuration as Study 2.
- Arguments: --project (allow-list), --models (default "qwen3.8:27b,gemma4:26b"), --dry-run.
- For each generator model the code-search agent is the OTHER model, as in the dict CROSS_FAMILY of run_study2.py (copy the mapping; do not import run_study2).
- Steps of a real run: (1) refuse if another experiment process is active (see how run_tuning.py checks "other processes and lock" and reuse it if you can import it); (2) check the three hash lists of the registered data before the run (reuse the function of the lab); (3) build the embedder as run_study2.py does, and a NEW vector store with persist_directory = XPROJECT_ROOT/<project>/vectordb. HARD GUARD, with a test: the resolved persist directory must be inside ${RT}/tuning/ and must not be inside ${CODE}/data/; if not, stop before any object of the vector store is made. Never use cfg.vectorstore.persist_directory. (4) _ingest_project(docs_dir, embedder, vectorstore) on the new store; stop if no chunk is ingested. (5) For each model and story: SimpleRetriever with the config values of SecReqGenConfig() (top_k, similarity_threshold), CrossEncoderReranker(), rerank_candidates=30; Idea19Retriever(doc_retriever=..., agent_llm=OllamaClient(model_name=<agent model>, temperature=0.1, max_tokens=400, timeout=600.0, num_ctx=16384, structured_output=False), project=project); result = retriever.retrieve_for_user_story(story); context = retriever.format_result_for_prompt(result). Stop with an error if cfg.retrieval.similarity_threshold is not 0.4. (6) Write XPROJECT_ROOT/<project>/<model folder>/retrieval_frozen.json with the same entry keys as run_study2.py writes, and a manifest.json beside it (project, models and their agent models, config values, docs folder, number of chunks, the value of the environment variable PYTHONHASHSEED, the Ollama version, start and end time). An existing frozen file is never overwritten: the script stops and says so. (7) Print for each story and model: number of documentation passages, number of code hits (use split_context), characters, and a warning if the context is the fallback text. (8) Check the three hash lists again after the run.
- The script must refuse to start a real run if PYTHONHASHSEED is not "0" (the search text of the old code depends on the hash seed), and it sets TOKENIZERS_PARALLELISM=false, HF_HUB_OFFLINE=1 and TRANSFORMERS_OFFLINE=1 in its own process before it imports the embedding code.
- --dry-run: all checks, the guard of the persist directory, the list of stories and models, no model load, no Ollama call, no write.
- You must NOT run this script without --dry-run. The main session runs it.

PART 3. scripts/xproject_run.py (new script): the generations on the hosted models for an outside product.
- Arguments: --project, --run-name (a new folder below ${RT}/tuning/; refuse a name that exists unless --resume), --versions (comma list of prompt versions), --repeats, --models, --workers, --max-cost-usd, --max-minutes, --dry-run, --resume.
- It must send EXACTLY the kind of request that the lab sends: the same client code, the same model pins and sampling values, the same provider rules, the same privacy guard on each prompt, the same retries, the same reading of the answer (parse.py), and it must write records with the SAME fields as the records of a lab run (step "lab", config_id = version name, project, model, story_id, arm "B2", run = repeat number, attempt, prompt_system, prompt_user_sent, raw_reply, requirements, n_requirements, error fields, cost and token fields), into ${RT}/tuning/<run name>/<project>/<model folder>/records.jsonl, so that tuning_lib.judging.build_batches(run_dir, versions=..., stories=<the 8 story ids>, per_cell=..., seed=..., round_name=...) works on the run with no change. REUSE the functions of run_tuning.py and tuning_lib by import wherever they accept your builder object (plan_lab_jobs takes a builder); write new code only for what cannot be reused. Explain in your report what you reused and what you wrote.
- Checks before a run (print one line for each, "[PASS]" or "[FAIL]", as the lab does): the run folder is allowed by the guard; the three hash lists; no other experiment process; each version loads; each job has a frozen block with a documentation passage; each request body passes the privacy guard; the prompt size; the model pins; the cost estimate against the cap. NOT made for an outside product: the check that v0_old equals a stored prompt (no stored prompt exists), the split of development and hold-out stories, the lab report with name measures (no fact sheet exists).
- --dry-run: each check, no key read, no network call. A real run reads the key in the same way as the lab does. You must NOT make a real run.
- At the end of a run: a manifest.json in the run folder (state, options, versions with their template hashes and passage changes, counts, cost, hash lists before and after), and a short report.md (for each version and model: good answers of planned, failed attempts, requirements for each answer, cost). No name measures.

PART 4. Tests: tests/unit/test_tuning_xproject.py (new). Use temporary folders and monkeypatch for each root. Cover: the story loader (and its refusal of a lab story id); the frozen block reader (hash, fallback text, no documentation passage); XProjectBuilder gives the same prompt as PromptBuilder when both get the same story, block, system context and version (build one case with synthetic data in a temporary folder, or compare on a development story by pointing the XProjectBuilder at a copy of the stored data in a temporary folder); the guard of the persist directory (inside tuning: accepted; inside data: refused; outside both: refused; a symbolic link that leaves tuning: refused); the refusal to overwrite a frozen file; the refusal when PYTHONHASHSEED is not "0"; the evidence file content; a dry run of xproject_run.py on a synthetic product in a temporary folder with a fake frozen file (no network); the record fields of a fake generation against the fields that judging needs (use a fake client that returns a fixed answer; no network); build_batches works on the fake run.
- Then run all lab tests:  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python -m pytest tests/unit -q --tb=no -k tuning   (592 pass before your change; none may fail).
- Then run:  PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python scripts/xproject_retrieve.py --project mattermost --dry-run   and give its output.

NEW FILES THAT YOU CAN CREATE: scripts/tuning_lib/xproject.py, scripts/xproject_retrieve.py, scripts/xproject_run.py, tests/unit/test_tuning_xproject.py, and scripts/tuning_lib/DESIGN_XPROJECT.md (one page: what each part does and how to run it). Nothing else.

${RULES}

Code style: type hints, short docstrings in plain words, no em-dash, small functions, the style of the lab.

YOUR FINAL ANSWER (plain text; it is the report for the main session):
1. Each new file, with its main functions.
2. What you reused from run_tuning.py and tuning_lib by import, and what you wrote new, with the reason.
3. The last line of the pytest run, and the output of the dry run of xproject_retrieve.py.
4. The exact commands for the main session: the real search run, the dry run and the real run of xproject_run.py for the versions v0_old and v3_pn_render_fact_hits with 3 repeats, and the call that writes the evidence files.
5. Each thing that you could not do, that you are not sure about, or that differs from the lab (for example a record field that you could not fill).`

const reviewPrompt = (buildReport) => `Workspace: ${CODE} (Python 3.13, virtual environment .venv).

You are a code reviewer. A builder added NEW files to a "prompt lab" (scripts/tuning_lib/, scripts/run_tuning.py) so that the lab can test a product outside its study (mattermost): scripts/tuning_lib/xproject.py (story loader, frozen passage block reader, XProjectBuilder, evidence files), scripts/xproject_retrieve.py (the search step: it ingests the product documentation into a NEW vector store and stores one passage block for each story and model, with a local Ollama model as code-search agent), scripts/xproject_run.py (generations on hosted models through the OpenRouter client of the lab, with lab-format records), tests/unit/test_tuning_xproject.py, and scripts/tuning_lib/DESIGN_XPROJECT.md. The registered data of the thesis must never change: ${RT}/study2/, ${RT}/study2b/, ${CODE}/data/ (the registered vector store is ${CODE}/data/vectordb) and ${RT}/repos/. New code can write only below ${RT}/tuning/.

The report of the builder:
<<<
${buildReport}
>>>

YOUR TASK. Do not trust the report. Read each new file in full. Write throwaway scripts only into ${SP}/review_xproject/ (create this folder; write nothing inside the workspace). Check, and try to break:
1. SAFETY OF THE REGISTERED DATA (the most important point). Follow each path that the search script can write to or clear. Can any input, option, environment variable (for example SECREQGEN_VECTORSTORE__PERSIST_DIRECTORY), symbolic link or relative path make it open, clear or write the registered vector store or another registered folder? Is the guard of the persist directory checked BEFORE a vector store object is made and before _ingest_project (which clears the store that it gets)? Does anything use cfg.vectorstore.persist_directory? Test the guard function with your own cases.
2. No overwrite: can a second start overwrite a frozen file, a record file or a manifest of an earlier run? Is each write made through the write guard of the lab?
3. Same request as the lab: compare the request that xproject_run.py builds with the request of the lab run (the body, the model pins, the sampling values, the provider rules, the headers, the privacy guard, the retries, the key handling). List each difference. Is the key read only in a real run, and never printed or stored?
4. Same search as Study 2: compare the search step with scripts/run_study2.py (function run_cell and main): embedder, ingest, SimpleRetriever arguments, reranker, rerank_candidates, Idea19Retriever arguments, agent client arguments, the cross-family mapping, the keys of the frozen entry. List each difference.
5. Same prompt as the lab: does XProjectBuilder give byte for byte the prompt that PromptBuilder gives for the same inputs? Is the test for this a real test?
6. Records and judging: do the records hold each field that judging.build_batches and judging.score read? Run the builder's fake-run test and read it.
7. The checks before a run, the cost cap, the time cap and --resume: do they work as described? What happens when a frozen block is missing for one story?
8. The evidence files: content and paths.
9. Run:  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python -m pytest tests/unit -q --tb=no -k tuning  ; then  PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python scripts/xproject_retrieve.py --project mattermost --dry-run  ; then  git status --short | grep -v '^??'  (must print nothing); and check with  /bin/ls ${RT}/tuning/  that no new folder was made by a dry run.

Fix nothing in the workspace. Change no file of the workspace.

${RULES}

YOUR FINAL ANSWER: findings, the most serious first, each with severity (blocker, major, minor), what happens, the exact input or line, and the place in the code. Then the results of point 9. Then one sentence for each of these: is it safe for the registered data to run the search step, yes or no; is it safe to make the paid run, yes or no.`

phase('Build')
const buildReport = await agent(buildPrompt, { label: 'build:xproject', phase: 'Build', model: 'sonnet' })
if (!buildReport) {
  return { build: null, review: null, note: 'the builder gave no answer' }
}
phase('Review')
const review = await agent(reviewPrompt(buildReport), { label: 'review:xproject', phase: 'Review', model: 'sonnet' })
return { build: buildReport, review }
