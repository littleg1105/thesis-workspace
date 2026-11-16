1. STATUS PER POINT (all in scripts/tuning_lib/prompts.py unless noted; line numbers are approximate, the file is untracked)
F1 done. New _pattern_names (split at "|", all parts code-like) and _classify_code_hit (~l.160-345): keeps the hit if >=1 part is held by the story and is in the stored line.
F2 done. _classify_code_hit: new reason "name_not_in_line" (added to HIT_REASONS). Checked after "not_found", so a stored line that differs from the file still gives "not_found".
F3 done. New _TOKEN_RE, _story_tokens; _story_holds_name now = exact token match.
F4 done. _is_code_like_name: needs >=4 ASCII letters (const MIN_PATTERN_LETTERS).
F5 done. _opening_line rewritten (walk up levels, 400 lines in total, comments and blanks skipped, only shown if found < first). New helper _is_comment. The F5 example is a test.
F6 done. New _cut (CUT_MARK " ..."), used by _shown and for the opening line.
F7 done. _TEST_FOLDERS extended, new _is_test_folder, _is_test_file_name; _is_test_path uses them. "IT" removed from the cased suffixes and handled apart (lower-case letter before).
F8 done. _render_options, _option_names, _OPTS_MACRO_RE (single quotes accepted; excluded and denied names not shown; fallback line when none left). The comment block above is updated.
F9 done. tests/unit/test_tuning_prompts.py test_render_markup_keeps_the_answer_key_identifiers (~l.828): reads splits.json "dev" only, keycloak dev stories via builder.story(id). Its failure message now prints only dev ids and identifiers. List of other tests in section 4.
F10 done. _render_markup: the header line gets {project_name} -> Keycloak (only when the rules act, i.e. keycloak or no context). Number and relevance are not changed; a test checks split_context.
F11 done. tests/unit/test_tuning_passage_context.py, new "Part D" (about 110 new test cases): F1..F8, F10, plus the two mutation gaps. Mutation checks: I removed the closing-tag drop regex (4 tests fail) and the rstrip("\r") (1 test fails); both are caught now. Note: the CR test works on _shown/_neighbour_lines directly, because _read_repo_lines uses read_text() which turns CRLF into LF, so CR can never come from a file. This means the rstrip("\r") in _shown is dead code in the real path (kept, harmless).
Existing tests changed for the new text (as allowed):
 - test_tuning_passage_context.py: test_code_like_forms (names with <4 letters moved to the "bad" list; good list now has ab.cd, ab/cd, ab:cd, ab-cd, A_1B_CD); test_a_long_line_is_cut (now expects 240 chars + " ..."); test_print_relevant_options_with_a_pair_of_tags_and_escapes (expects "Relevant options: log, log-*", no "Left out"); test_a_path_that_leaves_the_folder_is_dropped (absolute-path file now in a tempfile.TemporaryDirectory(prefix="abs"), because the pytest tmp folder name starts with "test_" and is now a test folder per F7). Import tempfile added.
 - test_tuning_prompts.py: test_render_markup_keeps_headers_code_hits_and_separators (~l.773): expected header now "### [1] a.md > Keycloak \<x\> (Relevance: 0.55)"; test_render_markup_on_all_30_blocks (~l.810): header comparison now applies .replace("{project_name}", "Keycloak") to the old header (it compared headers byte for byte).
DESIGN_LAB.md section 2.4a: rewritten with the new rules (rules 1-5, reasons, opening-line walk, cut mark, render_markup header and options).

2. CHECKS
pytest: "592 passed, 550 deselected in 24.14s" (500 before; none fail).
Dry run, result lines (all start with [PASS]): run folder allowed by the guard; hash lists (before) study2 38 / study2b 18 / vectordb 764; no other experiment process, no lock file; prompt versions v0_old (2 inherited hits), v2_passage_notes (1), t_minimal_clean (1); v0_old rebuild equal to the stored prompt for 20 story and model pairs; passages: 60 jobs hold >=1 doc passage; hold-out: no hold-out story; request bodies: 60 built, privacy guard passed; prompt size longest 7371 tokens; pin qwen3.8:27b and gemma4:26b confirmed; cost estimate about 0.2000 USD. (The dry run wrote a fix_check run folder inside the lab's allowed area; no network call.)
`git status --short | grep -v '^??'` prints nothing.

3. DEV BLOCKS (stored hits | kept | dropped: not_literal / not_in_story / test_file / not_found / name_not_in_line / privacy)
BW-S2-001 qwen 4|0|4/0/0/0/0/0; gemma 4|0|4/0/0/0/0/0
BW-S2-002 qwen 3|0|3/0/0/0/0/0; gemma 4|0|4/0/0/0/0/0
BW-S2-005 qwen 3|0|0/3/0/0/0/0; gemma 4|0|4/0/0/0/0/0
KC-S2-001 qwen 4|0|1/3/0/0/0/0; gemma 4|0|4/0/0/0/0/0
KC-S2-002 qwen 3|0|3/0/0/0/0/0; gemma 4|0|4/0/0/0/0/0
KC-S2-003 qwen 3|0|3/0/0/0/0/0; gemma 4|0|4/0/0/0/0/0
KC-S2-005 qwen 4|0|4/0/0/0/0/0; gemma 4|0|4/0/0/0/0/0
MT-ADV-002 qwen 3|1|0/0/2/0/0/0; gemma 5|1|2/0/2/0/0/0
MT-ADV-003 qwen 3|3|0/0/0/0/0/0; gemma 4|3|0/1/0/0/0/0
MT-ADV-004 qwen 3|1|0/0/2/0/0/0; gemma 4|1|1/0/2/0/0/0
No block has not_found, name_not_in_line or privacy drops. 5 distinct kept hits (each used by both models of its story). Full new text of each:

--- MT-ADV-002
### [2] deprecations.rb:29 > deprecations.rb:29 (Relevance: 0.55)
### code search hit (pattern: 'LIMITED_FEDERATION_MODE')
File: config/initializers/deprecations.rb:29
Source code, not documentation. Lines 26 to 31 of the file. The search found line 29.
```
26: if ENV.key?('WHITELIST_MODE')
27:   warn(<<~MESSAGE.squish)
28:     WARNING: The environment variable WHITELIST_MODE has been replaced with
29:     LIMITED_FEDERATION_MODE. Please update your configuration.
30:   MESSAGE
31: end
```
--- MT-ADV-003 (three hits)
### [2] content_security_policy.rb:64 > content_security_policy.rb:64 (Relevance: 0.55)
### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')
File: app/lib/content_security_policy.rb:64
Source code, not documentation. Lines 61 to 67 of the file. The search found line 64.
```
61:   end
62: 
63:   def s3_alias_host
64:     host_to_url ENV.fetch('S3_ALIAS_HOST', nil)
65:   end
66: 
67:   def s3_cloudfront_host
```
### [4] content_security_policy.rb:76 > content_security_policy.rb:76 (Relevance: 0.55)
### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')
File: app/lib/content_security_policy.rb:76
Source code, not documentation. Lines 73 to 79 of the file. The search found line 76.
```
73:   end
74: 
75:   def s3_hostname_host
76:     host_to_url ENV.fetch('S3_HOSTNAME', nil)
77:   end
78: 
79:   def swift_object_url
```
### [6] application_helper.rb:276 > application_helper.rb:276 (Relevance: 0.55)
### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')
File: app/helpers/application_helper.rb:276
Source code, not documentation. Lines 273 to 278 of the file. The search found line 276.
```
273:   private
274: 
275:   def storage_host_var
276:     ENV.fetch('S3_ALIAS_HOST', nil) || ENV.fetch('S3_CLOUDFRONT_HOST', nil) || ENV.fetch('AZURE_ALIAS_HOST', nil)
277:   end
278: end
```
--- MT-ADV-004
### [2] omniauthable.rb:55 > omniauthable.rb:55 (Relevance: 0.55)
### code search hit (pattern: 'ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH')
File: app/models/concerns/user/omniauthable.rb:55
Source code, not documentation. Lines 52 to 58 of the file. The search found line 55.
Line 45 starts the enclosing block: def reattach_for_auth(auth)
```
52:       # but this is discouraged because any insecure provider will put *all*
53:       # local users at risk, regardless of which provider they registered with.
54: 
55:       return unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'
56: 
57:       email, email_is_verified = email_from_auth(auth)
58:       return unless email_is_verified
```
(The "### [n]" numbers above are the ones from the stored block order; in a built prompt they are renumbered from 1. The hit at application_helper.rb:276 is kept because the story holds S3_ALIAS_HOST as a token and the line holds it.)

4. F9: OTHER TESTS THAT READ HOLD-OUT STORIES (read from the test code only; not changed). For tests that use `assert a == b` on strings, pytest prints both strings in its diff, so a failure would print the stored prompt or block text. Message texts that I name are the explicit ones.
test_tuning_prompts.py:
 - test_v0_old_equals_the_stored_prompts_of_all_30_cases (~l.81): all 30 cases. Message "(story_id, model)"; pytest also prints the two compared prompt strings (system or user) = full prompt text with passages.
 - test_identity_returns_the_same_string (~l.298), test_drop_code_hits_on_all_30_blocks (~l.304), test_drop_code_hits_is_stable... uses only the first block (not hold-out checked; first sorted id is BW-S2-001 = dev), test_build_with_drop_code_hits (~l.380), test_render_markup_is_deterministic_and_idempotent (~l.788), test_render_markup_and_drop_code_hits_commute_on_all_30_blocks (~l.795; message "(story_id, model)" plus both block strings in the diff), test_render_markup_on_all_30_blocks (~l.802; message "(story_id, model)" and a diff of blocks). All of these loop over _all_blocks (15 stories): a failure prints story id, model, and the block text or prompt text in the diff.
 - test_v0_old_is_general_with_inherited_hits and test_check_generality-based tests (~l.495-620): builder.stories() all 15 stories are read; a failure prints GeneralityHit terms (kind, term, count) which can include fact-sheet identifiers or story phrases of any story, hold-out too. _pick_identifier and _pick_phrase (helpers, ~l.504-530) scan all stories' identifiers and story text and the chosen identifier or phrase appears in test ids/messages: a failure message can print a name or phrase from whichever story they pick (the first match, possibly hold-out).
 - test_version_t_minimal_clean_builds_and_is_general (~l.843): reads dev story KC-S2-002 for the build; check_generality reads all stories (see above).
test_tuning_lab_measures.py: test_build_reference_holds_code_hits_apart (~l.169) loops over all builder.stories() until a reference with code hits is found; the assert has no message; it could print ref.code_text and ref.text (reference text of a story) in the diff. Other tests there use next(iter(builder.stories())) = the first sorted story (BW-S2-001, dev).
test_tuning_passages.py: test_all_30_contexts_split_and_round_trip (~l.94-117; message "(project, model, sid)" plus diffs of context text), test_read_prompts_60_verified_and_sorted (~l.121; prompt text diffs, counts 126/108), test_all_330_records_of_study2b_keep_the_prompt (~l.145; prints the sent prompt and the non-doc prompt in the diff).
test_tuning_parse.py: test_parse_equals_old_and_stored_on_50_real_records (~l.145-165) reads the first 50 stored Study 2b records of every project and model (can include hold-out story ids); failure prints story_id and requirement dicts.
test_tuning_measures.py: test_acceptance_arm_rates_equal_local_analysis (~l.221) and test_acceptance_per_story_equals_registered_analyze (~l.256; reads study2/<project>/stories.json and all fact sheets via m.load_fact_sheets): failure prints rate numbers, or the dicts of per-story name_use values keyed by story id (and the compared expected dict), which can include hold-out stories.
test_tuning_runner.py: test_report_on_copied_study2b_records_is_zero_difference (~l.552) copies all Study 2b records (all stories) into a temporary run and builds a report; a failure would print report numbers (no prompt text, but per-story ids possible).
Not hold-out: test_tuning_judging.py, test_tuning_run_versions.py, test_tuning_openrouter_client.py, test_tuning_guard.py (they use dev ids, synthetic data, or both split lists by id only; test_tuning_run_versions prints hold-out story IDs only: DEV_STORY/HOLDOUT_STORY).
No hold-out text appeared in any failure message I saw. The only failure shown during the work was a synthetic test and one that reported a dev-independent header text; I did not look at any block of a hold-out story, and the table above uses only the 10 dev ids from splits.json.

5. UNCERTAIN OR NOT DONE
 - I opened scripts/tuning_lib/splits.json (ids and rule text) to read the dev list; it holds the hold-out IDs (not their content). I did not print them in this report.
 - HIT_REASONS slug for F2 is "name_not_in_line" (the brief said 'name not in the line'). If the main session wants another slug, one place changes in _classify_code_hit and HIT_REASONS.
 - Order of the checks for F2: file/line equality ("not_found") before the name check ("name_not_in_line"). A different order would change the reason only for hits that fail both.
 - F7: "or is test or spec" is kept case-insensitive on the stem (as before); "Test.java" is a test file. F7 folder rule is applied to lower-case folder names and also covers e.g. a pytest tmp folder named "test_..." (see changed test).
 - F4 counts only ASCII letters.
 - F10 is applied only when the rules act (keycloak or no context), like the rest of render_markup.
 - The unused-in-practice rstrip("\r") in _shown stays (see F11 note).
 - Files changed: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/scripts/tuning_lib/prompts.py, /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/scripts/tuning_lib/DESIGN_LAB.md, /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/tests/unit/test_tuning_passage_context.py, /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/tests/unit/test_tuning_prompts.py. A backup of the old prompts.py is in the scratchpad (/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/prompts.bak; it was made after my first patch, so it holds the new code).