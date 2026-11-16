export const meta = {
  name: 'build-passage-context',
  description: 'Build two passage changes for the prompt lab (code hits for a name of the story with neighbour lines; markup rendering limited to its corpus), then two independent reviews',
  phases: [
    { title: 'Build', detail: 'one Sonnet agent writes the code and its tests', model: 'sonnet' },
    { title: 'Review', detail: 'two Sonnet reviewers: one tries to break the code, one checks the result on the stored passages', model: 'sonnet' },
  ],
}

const CODE = '/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen'
const RT = '/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases'
const SP = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab'

const RULES = `Hard rules (rules of the study; they are not open to judgment):
- Never run scripts/run_tuning.py with the subcommand "run" unless the flag --dry-run is present. Never run run_study2.py, run_study2b.py or another experiment script. No network call. Do not read, print or search for an API key, and do not call the program "security".
- Stories: the lab has 10 development stories and 5 hold-out stories (file scripts/tuning_lib/splits.json, keys "dev" and "holdout"). Work ONLY with the 10 development stories. Do not read, print, list or search the stored passages, prompts, evidence or answers of a hold-out story. A stored file can hold all stories of a product: read it only through the existing functions with a development story id (for example read_study2b_context(project, model, story_id)), and never loop over each story of a file.
- Do not open: ${RT}/study2/review_v2/key_do_not_open/, ${RT}/study2_threat/, any folder named "private" below ${RT}/tuning/, and /Users/georgeg/Documents/Uni Docs/Thesis/final_week/reports/_sealed/.
- The registered data is read-only: nothing below ${RT}/study2/, ${RT}/study2b/, ${CODE}/data/ and ${RT}/repos/ can change.
- No git command that writes (no add, commit, checkout, stash, clean, reset, restore). Delete no file.
- If a tool call is refused, do not try a different way. Report it.
- Use /bin/ls, not ls. Run Python only as: cd "${CODE}" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python ...
- The file ${CODE}/CLAUDE.md is out of date: do NOT write to docs/log.md and do not commit.`

const buildPrompt = `Workspace: ${CODE} (a Python 3.13 project; the virtual environment is .venv).

Background. The folder scripts/tuning_lib/ is a "prompt lab". It builds prompts for an LLM that writes security requirements for a user story. A prompt comes from templates (one prompt version = one folder below scripts/tuning_lib/prompt_versions/) and from a stored "passage block" for each story and model: retrieved documentation passages and one-line code-search hits. A version names "passage changes" in its version.json. The function apply_passage_changes(block, names) in scripts/tuning_lib/prompts.py applies them through the registry PASSAGE_CHANGES (now: identity, drop_code_hits, render_markup). The format of a passage block and its parser are in scripts/tuning_lib/passages.py (split_context, Passage, doc_passages, code_passages). Read these two files and scripts/tuning_lib/DESIGN_LAB.md first. A stored code hit looks like this:

### [2] omniauthable.rb:55 > omniauthable.rb:55 (Relevance: 0.55)
### code search hit (pattern: 'ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH')
File: app/models/concerns/user/omniauthable.rb:55
\`\`\`
return unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'
\`\`\`

Why this work. Tests showed that the one-line hits as a whole do harm (most come from wide search patterns or from test files), so the best prompt versions drop each hit. But a hit for a name that the user story itself contains is useful when the model can see what the code does. Also, the present render_markup acts on each product, although its rules belong to one documentation set.

YOUR TASK: three additions, with tests.

PART A. A context for passage changes.
Today a passage change is Callable[[str], str]. Two changes now need the product and the story. Add a small frozen dataclass, for example PassageContext(project: str, story_text: str), and pass it as apply_passage_changes(block, names, context=None) to each change. A change that does not need the context ignores it. A change that needs it raises PromptError when the context is None. Update each caller so that the real prompt building always gives the context (PromptBuilder in prompts.py; check scripts/run_tuning.py too). story_text is the title, the story sentence and the acceptance criteria of the story, as the prompt shows them (see the class Story and PromptBuilder). The prompt of each existing version must stay byte for byte equal (the dry run below proves it for v0_old).

PART B. A new passage change with the name "story_name_hits".
1. Split the block with split_context. Each documentation passage stays unchanged.
2. A code hit is KEPT only if each of these is true:
   a. Its search pattern (Passage.code_pattern) is one literal code-like name: it matches ^[A-Za-z0-9_.:/-]+$, has 4 characters or more, and is code-like: it has an underscore, a dot, a slash, a colon or a dash between two letters or digits, OR a lower-case letter directly before an upper-case letter, OR it consists only of upper-case letters, digits and underscores with one letter or more.
   b. The story text holds the pattern exactly (case-sensitive) and not as a part of a longer name: the character before the match and the character after it are not in [A-Za-z0-9_].
   c. Its file is not a test file. The path is the part of Passage.code_location before the last colon. A test file: a folder of the path is named test, tests, spec, specs or __tests__ (any case); or the file name without its extension ends with Test, Tests, Spec, Specs or IT (this case exactly), or ends with _test, _tests, _spec, .test, .spec, -test or -spec (lower case), or is test or spec.
   d. The file exists inside the repository folder of the product, and the stored hit line is equal to that line of the file after strip(). The repository folder is ${RT}/repos/<folder>; the folder name is the product name, but for bitwarden it is bitwarden-server (look for an existing mapping in scripts/tuning_lib/ and use it if there is one). The resolved path must be inside the repository folder: refuse an absolute path and a path that leaves the folder. Read the file as UTF-8 with errors="replace". Read only.
   Each other hit is dropped.
3. A kept hit is shown with its neighbour lines. Its lines 1 to 3 stay (the numbered header with its relevance, the line "### code search hit (pattern: '...')" and the line "File: path:line"), so that split_context still reads it as a code hit. After them:
   - one line: "Source code, not documentation. Lines A to B of the file. The search found line N."
   - if an opening line exists (see below) and it is above line A, one line: "Line M starts the enclosing block: <the text of that line after strip()>"
   - a fenced block (three backticks) with the lines A to B of the file. Each line starts with its line number, a colon and one space, then the line with its own indentation. Cut a line after 240 characters.
   A and B: 3 lines before and 3 lines after line N, limited to the file.
   Opening line: go up from the line above A, 400 lines at most. Take the first line that is not blank, has less indentation than line N, and matches ^\\s*(?:def|class|module|function|public|private|protected|internal|static|async|override|export|fun|func|sub)\\b . If there is none, write no such line.
4. Number the passages again from 1 in their kept order (as drop_code_hits does). The separator between passages does not change.
5. The requests of the lab pass a privacy guard that refuses a prompt with some markers (find it: search for "privacy" in scripts/tuning_lib/ and scripts/run_tuning.py). If the new lines of a hit hold such a marker, drop that hit. Never weaken the guard.
6. If no hit is kept, the result must be equal to the result of drop_code_hits.
7. The function is deterministic, writes nothing and uses no network.

PART C. render_markup only for its own documentation set.
1. The rules of render_markup come from the documentation toolchain of one product (FreeMarker macros and AsciiDoc attributes of the Keycloak documentation). With a context, render_markup must change a block only when context.project is "keycloak"; for another product it returns the block unchanged. With context None it behaves as today (so the present tests stay valid).
2. The macro opts.printRelevantOptions is not rendered now. Look at each occurrence of it in the stored blocks of the Keycloak DEVELOPMENT stories (KC-S2-001, KC-S2-002, KC-S2-003, KC-S2-005; both models) and at its definition in the local Keycloak repository (${RT}/repos/keycloak/docs/guides/templates/). On the published page the macro prints a table of options. Render a call as ONE plain line that keeps each option name that the call itself lists (for example "Relevant options: hostname, hostname-admin"). If a call lists no name, render the line "(The published page shows a table of the relevant options here.)". Do not invent an option name and do not copy option descriptions from other files.
3. Then count by script which template forms are still in the rendered blocks of the four Keycloak development stories (for example "<@", "</@", "\${", "{project_name}", "<#"). Report each form that is left, with one example line.

TESTS.
- Write the new tests in tests/unit/test_tuning_passage_context.py (pytest). Cover: the context reaches a change; a change that needs the context fails without it; story_name_hits with a temporary repository folder (use monkeypatch for the repository root): a kept hit; a hit dropped for a pattern that is not literal; for a name that the story does not hold; for a name that is only a part of a longer name in the story; for a test file (several forms of 2c); for a missing file; for a line that differs; for a path that leaves the folder; the window at the start and at the end of a file; an opening line that is found and one that is not; the numbering; a privacy marker in a neighbour line; the result is read by split_context with the right kinds; no hit kept gives the result of drop_code_hits; render_markup leaves another product unchanged and renders Keycloak; printRelevantOptions with names and with no name.
- Each existing test of the lab must pass: PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python -m pytest tests/unit -q -k tuning (428 tests pass before your change).
- Then run this dry run. It makes no network call and reads no key. Each check line must start with [PASS]:
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts TOKENIZERS_PARALLELISM=false .venv/bin/python scripts/run_tuning.py run --run-name build_check --versions v0_old,v2_passage_notes,t_minimal_clean --stories @dev --repeats 1 --workers 1 --max-cost-usd 0.10 --max-minutes 5 --dry-run

FILES THAT YOU CAN CHANGE: scripts/tuning_lib/prompts.py; scripts/tuning_lib/paths.py (only for a constant that you need); scripts/run_tuning.py (only the calls that must pass the context); scripts/tuning_lib/DESIGN_LAB.md (add a short section about the context and the new change); tests/unit/test_tuning_passage_context.py (new). An existing test file can change only where the new context argument makes it necessary; say which lines. Do NOT create or change a folder below scripts/tuning_lib/prompt_versions/. Each file of the lab is untracked in git, and no tracked file can change: at the end, the command  git status --short | grep -v '^??'  must print nothing.

${RULES}

Code style: type hints, short docstrings in plain words, no em-dash, small functions. Keep the present names and the present style of prompts.py.

YOUR FINAL ANSWER (plain text, it is the report for the main session):
1. Each file and function that you changed or added.
2. The last line of the pytest run, and the result lines of the dry run.
3. For Part B: a table for the 20 development blocks (10 stories, 2 models): story, model, hits in the stored block, hits kept, and hits dropped for each reason (pattern not literal, name not in the story, test file, file or line not found, privacy marker). Then two examples of a kept hit: the stored passage and the new passage, in full.
4. For Part C: what you found for opts.printRelevantOptions (each occurrence and its rendered line), and the template forms that are left.
5. Each thing that you could not do or that you are not sure about.`

const reviewBreak = (buildReport) => `Workspace: ${CODE} (Python 3.13, virtual environment .venv).

You are a code reviewer. A builder added three things to the "prompt lab" in scripts/tuning_lib/prompts.py: (A) a context object (product and story text) that apply_passage_changes passes to each passage change; (B) a new passage change "story_name_hits": it keeps a code-search hit only when its search pattern is a literal code-like name that the story text holds exactly and its file is not a test file, shows a kept hit with 3 lines before and after from the local repository plus the opening line of the enclosing block, and drops each other hit; (C) render_markup now changes only blocks of the product "keycloak", and it renders the macro opts.printRelevantOptions as one plain line. New tests: tests/unit/test_tuning_passage_context.py. The format of a passage block is in scripts/tuning_lib/passages.py (split_context).

The report of the builder:
<<<
${buildReport}
>>>

YOUR TASK: try to BREAK the new code. Do not trust the report. Read the new code and the new tests. Then test it with your own throwaway scripts. Put each script that you write into ${SP}/review_break/ (create this folder; write nothing inside the workspace). Things to try, and add your own:
- story_name_hits: a path that leaves the repository folder ("../"), an absolute path, a link; a hit at line 1 and at the last line; an empty file; a file with CRLF line ends; a file with bytes that are not UTF-8; a very long line; the same file in two hits; a "File:" location with no line number or with line 0; a pattern with regex characters; a pattern that is a plain word; a story that holds the name only inside a longer name; names next to punctuation or in backticks in the story; a test file in each form; a block with no code hit; a block where no hit is kept (the result must equal drop_code_hits); the numbering; the separator; does split_context read the result, with the same kinds; is the function deterministic.
- The privacy guard: does a neighbour line with a guard marker drop the hit? Is the guard itself unchanged?
- The context: what happens with context None for each change; does each real caller pass the context; is there a path where a version with story_name_hits is built with no context and no error.
- render_markup: is a block of another product returned unchanged (the same string); are the present tests of render_markup unchanged in meaning; does the printRelevantOptions line invent a name.
- Old behaviour: run the lab tests (PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python -m pytest tests/unit -q -k tuning) and this dry run, where each check line must start with [PASS]:
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts TOKENIZERS_PARALLELISM=false .venv/bin/python scripts/run_tuning.py run --run-name review_check --versions v0_old,v2_passage_notes,t_minimal_clean --stories @dev --repeats 1 --workers 1 --max-cost-usd 0.10 --max-minutes 5 --dry-run
- Are the tests real (do they fail when the code is wrong), or do they only repeat the code?
- git status --short | grep -v '^??'  must print nothing.

Fix nothing in the workspace. Change no file of the workspace.

${RULES}

YOUR FINAL ANSWER: a list of findings, the most serious first. For each: severity (blocker, major, minor), what happens, how to reproduce it (the exact input), and the place in the code (file and line). Then: the last line of the pytest run, the dry-run result, and one sentence: is the code safe to use in a paid run, yes or no, and why.`

const reviewData = (buildReport) => `Workspace: ${CODE} (Python 3.13, virtual environment .venv).

You are a reviewer who checks a new feature against REAL data. A builder added to the "prompt lab" (scripts/tuning_lib/prompts.py): (B) a passage change "story_name_hits": it keeps a code-search hit only when its search pattern is a literal code-like name that the story text holds exactly and its file is not a test file, and it shows a kept hit with 3 lines before and after from the local repository plus the opening line of the enclosing block; each other hit is dropped; (C) render_markup now changes only blocks of the product "keycloak" and renders the macro opts.printRelevantOptions as one plain line. Both get a context object (product, story text) through apply_passage_changes(block, names, context). The stored passage block of a story and model is read with tuning_lib.passages.read_study2b_context(project, model, story_id). The 10 development stories are in scripts/tuning_lib/splits.json under "dev" (ids that start with BW are the product bitwarden, KC keycloak, MT mastodon). The two models are "qwen3.8:27b" and "gemma4:26b". See how PromptBuilder in prompts.py builds the context and loads a story.

The report of the builder:
<<<
${buildReport}
>>>

YOUR TASK. Write throwaway scripts into ${SP}/review_data/ (create this folder; write nothing inside the workspace) and check on the 20 development blocks (10 stories, 2 models):
1. story_name_hits: list each stored hit with its pattern, its file and the decision (kept, or dropped with the reason). Do you agree with each decision by the rules above? Is a useful hit dropped (a literal name of the story in a file that is not a test)? Is a noise hit kept? For each kept hit: open the file in the repository (${RT}/repos/<folder>; bitwarden is in bitwarden-server) and compare the shown lines and line numbers with the file. Is the opening line the true start of the method, class or module that holds the hit?
2. Print the full new block of each story and model that keeps one hit or more. Is it easy to read for a language model? Is anything in it wrong, cut or misleading?
3. render_markup with the context: for the four Keycloak development stories, compare the block before and after. List each change in groups (the kind of change and its count, with one example each). Is a real name of the product lost or changed in a wrong way? Is a command now wrong (compare with the real Keycloak command line: bin/kc.sh or bin/kc.[sh|bat])? Which template forms are left? For the six other stories: is the block exactly unchanged?
4. Sizes: the number of characters of each block for identity, drop_code_hits, ["drop_code_hits","render_markup"]... and for ["render_markup","story_name_hits"] and ["story_name_hits","render_markup"]. Do both orders give the same result? If not, which order is right, and why?
5. Run: PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python -m pytest tests/unit -q -k tuning

Fix nothing in the workspace. Change no file of the workspace.

${RULES}

YOUR FINAL ANSWER: (1) the table of the hits and decisions for the 20 blocks, with your verdict for each kept hit; (2) one full new block as an example; (3) the groups of render_markup changes and what is left; (4) the sizes and the answer about the order; (5) findings, the most serious first, each with severity (blocker, major, minor), the exact story and model, and what is wrong; (6) one sentence: are the two changes fit for a paid test run, yes or no, and why.`

phase('Build')
const buildReport = await agent(buildPrompt, { label: 'build:passage-context', phase: 'Build', model: 'sonnet' })
if (!buildReport) {
  return { build: null, reviews: [], note: 'the builder gave no answer' }
}
phase('Review')
const reviews = await parallel([
  () => agent(reviewBreak(buildReport), { label: 'review:break', phase: 'Review', model: 'sonnet' }).then(r => ({ kind: 'break', report: r })),
  () => agent(reviewData(buildReport), { label: 'review:real-data', phase: 'Review', model: 'sonnet' }).then(r => ({ kind: 'real-data', report: r })),
])
return { build: buildReport, reviews: reviews.filter(Boolean) }
