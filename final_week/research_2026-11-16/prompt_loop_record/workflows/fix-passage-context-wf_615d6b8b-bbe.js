export const meta = {
  name: 'fix-passage-context',
  description: 'Repair the review findings of the new passage changes (hit rules, opening line, test-file rule, options macro, one test limited to development stories), then one independent check on the stored passages',
  phases: [
    { title: 'Fix', detail: 'one Sonnet agent repairs the findings and extends the tests', model: 'sonnet' },
    { title: 'Check', detail: 'one Sonnet reviewer checks each repair and the 20 development blocks', model: 'sonnet' },
  ],
}

const CODE = '/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen'
const RT = '/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases'
const SP = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab'

const RULES = `Hard rules (rules of the study; they are not open to judgment):
- Never run scripts/run_tuning.py with the subcommand "run" unless the flag --dry-run is present. Never run run_study2.py, run_study2b.py or another experiment script. No network call. Do not read, print or search for an API key, and do not call the program "security".
- Stories: the lab has 10 development stories and 5 hold-out stories (file scripts/tuning_lib/splits.json, keys "dev" and "holdout"). Work ONLY with the 10 development stories. Do not read, print, list or search the stored passages, prompts, evidence, fact sheets or answers of a hold-out story. A stored file can hold all stories of a product: read it only through the existing functions with a development story id, and never loop over each story of a file. If a test failure message shows text or a name of a hold-out story, do not use it for a decision, and say in your report that it happened (do not repeat the text or the name).
- Do not open: ${RT}/study2/review_v2/key_do_not_open/, ${RT}/study2_threat/, any folder named "private" below ${RT}/tuning/, and /Users/georgeg/Documents/Uni Docs/Thesis/final_week/reports/_sealed/.
- The registered data is read-only: nothing below ${RT}/study2/, ${RT}/study2b/, ${CODE}/data/ and ${RT}/repos/ can change.
- No git command that writes (no add, commit, checkout, stash, clean, reset, restore). Delete no file.
- If a tool call is refused, do not try a different way. Report it.
- Use /bin/ls, not ls. Run Python only as: cd "${CODE}" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python ...
- The file ${CODE}/CLAUDE.md is out of date: do NOT write to docs/log.md and do not commit.`

const FIXES = `F1. An alternation of literal names. Today a search pattern such as 'S3_HOSTNAME|S3_ALIAS_HOST' is "not literal", so its hits are dropped, although each part is a literal name that the story holds. New rule: split the pattern at "|". If EACH part is a literal code-like name (rule 2a for each part), the pattern is acceptable. The hit is kept only if one part or more is (i) held by the story text (rule F3 below) and (ii) present in the stored hit line as a substring (case-sensitive). A pattern with a part that is not a literal code-like name stays "not literal" (for example a pattern with parentheses, ".*", a backslash, a square bracket, or a plain word such as allowlist).
F2. The line of the kept hit must hold the name. For a single literal pattern too: keep the hit only if the stored hit line holds the pattern as a substring (case-sensitive). If not: reason "file or line not found" is wrong for this case, so add the reason "name not in the line".
F3. "The story holds the name" must mean: not inside a longer name. New rule: cut the story text into tokens, where a token is a longest run of the characters [A-Za-z0-9_.:/-]. Remove the characters . : / - from the start and the end of each token. The story holds the name only if a token is exactly equal to the name. (So "A_B.c" is not held by a story with "A_B.c.d", and "MY_NAME" is not held by a story with "pre-MY_NAME", but it is held by "MY_NAME." at the end of a sentence, by "\`MY_NAME\`" and by "MY_NAME=true".)
F4. A code-like name must also have 4 letters or more ([A-Za-z]) in total. (So "1.2.3", "e.g." and "a.b.c" are not code-like.)
F5. The opening line can be wrong today: the code takes the first keyword line with less indentation above the window, also when that block ended before the hit. New rule (walk up the levels of indentation). Start with level = the indentation of the hit line N and position = N. Repeat, 400 lines up at most in total: go up from the position to the nearest line that is not blank, is not only a comment (after strip() it starts with "#", "//", "*" or "/*") and has LESS indentation than the level. If there is no such line, stop with no opening line. If that line matches the keyword pattern (the present _OPENING_RE), it is the opening line: stop. If not, set level = the indentation of that line and position = that line, and repeat. Show the opening line only when it is above line A (as today). Cut its shown text after 240 characters, as for the other lines.
   Example that must work: the file "  def a\\n    1\\n  end\\n  x\\n  y\\n  z\\n  foo.each do\\n    q\\n    MY_NAME_X\\n    r\\n  end\\n" with the hit at line 9. The nearest line with less indentation is "  foo.each do" (not a keyword line); above it no line has less indentation than 2. So NO opening line is shown ("def a" ended before the hit).
F6. A line that is cut after 240 characters must end with " ..." so that the reader sees the cut.
F7. The test-file rule misses common forms and has one wrong form. New rule. A file is a test file if (a) a folder of its path, in lower case, is one of: test, tests, spec, specs, __tests__, testsuite, testing, e2e, cypress, fixtures, mocks, __mocks__; or starts with "test-" or "test_" or "tests-" or "tests_"; or ends with "-test", "_test", "-tests" or "_tests"; or (b) the file name without its extension ends with Test, Tests, Spec or Specs (this case exactly); or ends with IT where the character before IT is a lower-case letter (LoginIT is a test file, SUBMIT is not); or ends with _test, _tests, _spec, .test, .spec, -test or -spec (lower case); or starts with test_ (lower case); or is test or spec.
F8. The macro opts.printRelevantOptions. Today the rendered line also lists the names of excludedOptions ("Left out of this table: ..."). The published page does not show these names in its table, and the aim of render_markup is the text that a reader of the published page sees. New rule: the line lists the names of includedOptions that are not in excludedOptions, in their order ("Relevant options: a, b"). Names of excludedOptions and of deniedCategories are not shown. If no name is left, the line is "(The published page shows a table of the relevant options here.)". Accept single quotes as well as double quotes for the attribute values.
F9. The test test_render_markup_keeps_the_answer_key_identifiers (tests/unit/test_tuning_prompts.py) runs over ALL stories of a product, also hold-out stories, and its failure message can show a name of a hold-out answer key. Change it so that it reads ONLY the development stories (splits.json, key "dev"). Then check each other test in tests/unit/test_tuning_*.py: LIST (do not change) each test that reads stored passages, prompts or fact sheets of hold-out stories, and say what its failure message would print. Do not open or print hold-out content to find this out: read the test code only.
F10. render_markup leaves "{project_name}" in the numbered header line of a passage (for example "### [1] file.md > Title at {project_name} startup (Relevance: 0.45)"), while it renders the same words in the body. Render this attribute in the header line too. The header must still match the header pattern of split_context, with the same number and relevance.
F11. Tests of the test file: a reviewer found by mutation tests that (a) the removal of the carriage return in shown lines and (b) the drop rule for the closing line of the options macro are not tested. Add tests for both. Add tests for F1 to F8 and F10 (each rule and each example above).`

const fixPrompt = `Workspace: ${CODE} (a Python 3.13 project; the virtual environment is .venv).

Background. The folder scripts/tuning_lib/ is a "prompt lab" that builds prompts from templates and from a stored passage block (documentation passages and one-line code-search hits) for each story and model. One hour ago a builder added to scripts/tuning_lib/prompts.py: a context for passage changes (PassageContext with the product and the story text), the passage change "story_name_hits" (it keeps a code-search hit only for a literal code-like name that the story text holds, not from a test file, and shows it with 3 lines before and after from the local repository plus an "opening line" of the enclosing block), and a render_markup that acts only for the product "keycloak", with a plain line for the macro opts.printRelevantOptions. Its tests are in tests/unit/test_tuning_passage_context.py. Two reviewers checked the work. Their findings are the list below. Read first: scripts/tuning_lib/prompts.py (the parts "story_name_hits" and "render_markup"), scripts/tuning_lib/passages.py (split_context), section 2.4a of scripts/tuning_lib/DESIGN_LAB.md and the test file.

YOUR TASK: repair each point of this list, with tests.

${FIXES}

Then update section 2.4a of scripts/tuning_lib/DESIGN_LAB.md so that it describes the rules as they are now.

CHECKS THAT MUST PASS AT THE END.
- PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python -m pytest tests/unit -q -k tuning   (500 tests pass before your change; none may fail after it).
- This dry run (no network call, no key). Each check line must start with [PASS]:
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts TOKENIZERS_PARALLELISM=false .venv/bin/python scripts/run_tuning.py run --run-name fix_check --versions v0_old,v2_passage_notes,t_minimal_clean --stories @dev --repeats 1 --workers 1 --max-cost-usd 0.40 --max-minutes 5 --dry-run
- git status --short | grep -v '^??'   must print nothing (each file of the lab is untracked; no tracked file can change).

FILES THAT YOU CAN CHANGE: scripts/tuning_lib/prompts.py; scripts/tuning_lib/DESIGN_LAB.md; tests/unit/test_tuning_passage_context.py; tests/unit/test_tuning_prompts.py (only for F9 and where F8 or F10 change the expected text of an existing test; say which lines). Do NOT create or change a folder below scripts/tuning_lib/prompt_versions/.

${RULES}

Code style: type hints, short docstrings in plain words, no em-dash, small functions; keep the present names and style.

YOUR FINAL ANSWER (plain text; it is the report for the main session):
1. For each of F1 to F11: done or not done, and the function and lines that changed.
2. The last line of the pytest run and the result lines of the dry run.
3. A table for the 20 development blocks (10 stories, both models "qwen3.8:27b" and "gemma4:26b"): story, model, hits in the stored block, hits kept, and hits dropped for each reason. Then the full new text of each kept hit (one time for each different hit).
4. For F9: the list of other tests that read hold-out stories, with what a failure would print.
5. Each thing that you could not do or that you are not sure about.`

const checkPrompt = (fixReport) => `Workspace: ${CODE} (Python 3.13, virtual environment .venv).

You are a reviewer. A builder repaired a list of review findings in the "prompt lab" (scripts/tuning_lib/prompts.py; tests in tests/unit/test_tuning_passage_context.py and tests/unit/test_tuning_prompts.py). The passage change "story_name_hits" keeps a code-search hit of a stored passage block only for a literal code-like name that the story text holds, not from a test file, and shows it with 3 lines before and after from the local repository (${RT}/repos/<folder>; the product bitwarden is in the folder bitwarden-server) plus an opening line of the enclosing block. render_markup rewrites template markup of the Keycloak documentation into plain text. Both get a context (product, story text) through apply_passage_changes(block, names, context). The stored block of a story and model is read with tuning_lib.passages.read_study2b_context(project, model, story_id). The 10 development stories are in scripts/tuning_lib/splits.json under "dev" (ids that start with BW are the product bitwarden, KC keycloak, MT mastodon). The models are "qwen3.8:27b" and "gemma4:26b". See how PromptBuilder in prompts.py builds the context.

The list of repairs that the builder had to make:
${FIXES}

The report of the builder:
<<<
${fixReport}
>>>

YOUR TASK. Do not trust the report. Write throwaway scripts into ${SP}/review_fix/ (create this folder; write nothing inside the workspace).
1. For each of F1 to F8 and F10: read the code, then test the rule with your own inputs (use a temporary repository folder through the module attribute that the tests patch). Try the examples of the list and at least three more edge cases for each rule. Is the rule implemented as written? Does a case give a wrong result?
2. F9: read the changed test. Does it read only development stories now? Is the builder's list of other tests complete (read the test code only; do not open hold-out content)?
3. Real data: apply ["story_name_hits", "render_markup"] to the 20 development blocks through apply_passage_changes with the true context. List each stored hit with its pattern, file and decision. For each kept hit, open the file in the repository and compare the shown lines, the line numbers and the opening line with the file. Is the opening line the true start of the method, class or module that holds the hit? Is a kept hit noise? Is a useful hit dropped? Print one full new block for each story that keeps a hit (one model is sufficient) and read it: is anything wrong, cut or misleading for a language model?
4. For the six stories that are not Keycloak: is the result of ["drop_code_hits", "render_markup"] equal to the result of ["drop_code_hits"]? For the Keycloak stories: which template forms are left ("<@", "</@", "\${", "{project_name}", "<#")?
5. Run the lab tests: PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python -m pytest tests/unit -q -k tuning . Run the dry run, where each check line must start with [PASS]:
   PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts TOKENIZERS_PARALLELISM=false .venv/bin/python scripts/run_tuning.py run --run-name review_fix_check --versions v0_old,v2_passage_notes,t_minimal_clean --stories @dev --repeats 1 --workers 1 --max-cost-usd 0.40 --max-minutes 5 --dry-run
   And: git status --short | grep -v '^??'  must print nothing.

Fix nothing in the workspace. Change no file of the workspace.

${RULES}

YOUR FINAL ANSWER: (1) for each of F1 to F11: correct, or wrong with the exact input and the place in the code; (2) the table of hits and decisions for the 20 blocks with your verdict for each kept hit, and the full text of each different kept hit; (3) findings, the most serious first, each with severity (blocker, major, minor); (4) the last line of the pytest run, the dry-run result and the git status result; (5) one sentence: is the code fit for a paid test run, yes or no, and why.`

phase('Fix')
const fixReport = await agent(fixPrompt, { label: 'fix:passage-context', phase: 'Fix', model: 'sonnet' })
if (!fixReport) {
  return { fix: null, check: null, note: 'the builder gave no answer' }
}
phase('Check')
const check = await agent(checkPrompt(fixReport), { label: 'check:passage-context', phase: 'Check', model: 'sonnet' })
return { fix: fixReport, check }
