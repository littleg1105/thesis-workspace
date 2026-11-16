REVIEW RESULT: no blocker and no major bug that affects the real dev blocks. The old behaviour is intact. I found several minor and moderate defects. I changed nothing in the workspace. My scripts are in /private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab/review_break/ (b1.py to b4.py, and mut/ for the mutation tests). I used only temporary repos and handmade blocks. I read no hold-out story.

FINDINGS (most serious first)

1. MINOR-to-MAJOR (wrong text shown to the model): the "enclosing block" line can be wrong. `_opening_line` takes the first keyword line above the window that has less indent than the hit. It does not check that the block is still open.
   Input: repo file e.rb = "  def a\n    1\n  end\n  x\n  y\n  z\n  foo.each do\n    q\n    MY_NAME_X\n    r\n  end\n", hit at line 9, story names MY_NAME_X.
   Output: "Line 1 starts the enclosing block: def a". But `def a` ended at line 3. The real enclosing block is `foo.each do`, which the keyword list does not match.
   Place: scripts/tuning_lib/prompts.py lines 232-239 (`_opening_line`, `_OPENING_RE` at line 160).
   Effect: the model gets a false claim about the code. It can happen in a paid run. In the 4 real kept hits no opening line was added or it was right (Example 1 is right), so the dev run is not affected.

2. MINOR: the test-file rule misses common forms and has one false hit.
   - Not detected: `testsuite/x.java` (Keycloak repo has a top-level `testsuite/` folder; the repo also has `test-framework/`), `test_foo.py` (Python prefix form), `e2e/`, `cypress/`, `fixtures/`, `mocks/`, `testing/`, `test-utils/`.
   - False hit: any file name whose stem ends in capital "IT", for example `SUBMIT.rb` or `EDIT.md`, counts as a test file (the "IT" suffix rule).
   Place: prompts.py lines 156-157 and `_is_test_path` lines 183-191. The report said "test file in each form"; this list is not complete.

3. MINOR: `_story_holds_name` accepts a name inside a longer dotted, dashed or colon name. The look-around blocks only letters, digits and "_".
   Input: story "A_B.c.d", pattern "A_B.c" returns True. Story "pre-MY_NAME_X" and "MY_NAME_X.foo" return True for "MY_NAME_X". The spec said "not inside a longer name".
   Place: prompts.py line 178-180.

4. MINOR: `_is_code_like_name` accepts text that is not a code name: "e.g.", "1.2.3", "a.b.c", "ab:cd", "user/name" return True (separator between two alphanumerics). The story must still hold the exact text, so the harm is small.
   Place: prompts.py lines 169-175.

5. MINOR: the kept hit line is not checked to hold the search pattern. Only "stored line equals file line (stripped)" is checked. A stored line that does not contain the pattern is kept if the file agrees (tested: pattern MY_NAME_X, line 4 = "d", kept). Low risk, because grep stored it.
   Place: prompts.py lines 279-280.

6. MINOR: non-UTF-8 bytes are read with errors="replace", so the shown lines carry U+FFFD characters (tested with b"x\xff\xfe"). A long line is cut at 240 characters with no "..." mark (tested with 5000 characters). The opening line text is never cut. Place: prompts.py lines 207, 242-243, 232-239.

7. MINOR: printRelevantOptions rule.
   - A call with single quotes (`includedOptions='a'`) gives the "no name" line, so the name is lost (not invented).
   - A duplicate attribute: the first wins (`includedOptions="a" includedOptions="b"` gives "a").
   - The excluded text is joined without punctuation: "Relevant options: a, b Left out of this table: c".
   - A macro inside a code fence or an inline code span is rewritten too (the macro regex runs before the code split). The old kc macros do the same, so it is consistent.
   - It never invents a name. A wildcard stays as listed. `${x}` in a name stays as listed.
   Place: prompts.py lines 427-440, 539-546.
   About the excludedOptions deviation: I think keeping the excluded names is fine, but it shows names that the page does not list in its table. The line says "Left out", which is accurate.

8. MINOR (test gaps, found by mutation tests on a copy):
   - Removing the `.rstrip("\r")` in `_shown` leaves all 72 tests green. The CRLF case is not tested for the shown lines (the stored compare is .strip(), so CRLF works in code; my own test with a CRLF file kept the hit and split_context read it).
   - Removing the drop rule for the closing line `</@opts.printRelevantOptions>` leaves all 72 tests green. That rule is not tested.
   - The mutation `if n_hits_kept == 0` removal gives the same output (equal code path), so it is harmless.
   - 13 other mutations (path leaves folder, stored-line check, guard call, guard exception, neighbour count, indent test, name boundary, project test, line range, trailing newline, test file check, numbering, context passing) were each caught by a test. So the tests are mostly real.

WHAT I TESTED AND IT HELD
- Path "../secret.txt", absolute "/etc/passwd", symlink that points outside: all "not_found". Symlink that stays inside the repo: kept (fine).
- Line 1, last line, line 0, missing number, "-1", Arabic digit, empty file, one-line file without newline: correct (0 and missing, -1, Arabic digit, empty file are "not_found"; "01" is accepted as 1).
- CRLF, long line, non-UTF-8: do not crash. A markdown file with "```", a header-like line and "---" in the neighbour lines cannot break split_context, because every shown line has the "N: " prefix.
- The same file in two hits: both kept, numbering 1..3, deterministic (two runs equal).
- Hit not kept: the output equals `_drop_code_hits` (tested with a pattern that is not literal). A block with no hit: output equals the input. Numbering renumbers after a dropped hit.
- Privacy: a neighbour line with "/Users/" or a guard marker drops the hit ("privacy"). A marker 4 lines away (outside the window) does not drop it (correct). A marker in the opening line drops it. guard.py is untracked, so I cannot diff it; `assert_no_private_text` reads the same as the report says.
- Context None: identity, drop_code_hits, render_markup work as before; story_name_hits raises PromptError (loud). The only caller of apply_passage_changes outside tests is PromptBuilder.build (prompts.py line 960), which always passes the context. No silent path.
- render_markup: another product returns the same object (`is b` True); with None the rules still apply. The existing render_markup tests keep their meaning (the unknown-macro test changed to `opts.other`, which is fair).
- Unknown repo folder: "not_found", no crash.

RUN RESULTS
- pytest last line: "500 passed, 550 deselected in 23.14s"
- Dry run: all lines [PASS] except the last: "[FAIL] cost estimate: 0.2000 USD is above the cap 0.10 USD" and "refused: a check failed. Nothing was sent." This is the same as the builder reported (the estimate is 0.20 USD for 60 generations; the cap in the given command is too low, not a code fault). v0_old rebuild: equal to the stored prompt for 20 story and model pairs. Request bodies: 60 built, privacy guard passed.
- `git status --short | grep -v '^??'` printed nothing.

VERDICT: Yes, the code is safe to use in a paid run (with a cap of at least 0.30 USD), because the privacy guard, the path limits, the loud error without context and the old prompts all hold, and in the dev blocks only 4 hits are kept; but fix finding 1 (false "enclosing block" line) and finding 2 (add `testsuite`, `test_` prefix) before any version that relies on story_name_hits for a result you will quote.