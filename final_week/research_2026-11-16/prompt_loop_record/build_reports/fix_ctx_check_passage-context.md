REVIEW OF THE F1-F11 REPAIRS (prompts.py, test_tuning_passage_context.py, test_tuning_prompts.py)
Scripts: /private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab/review_fix/ (probe1.py, probe2.py, probe3.py, real.py, mutrun.sh). Nothing in the workspace was changed. I used only the 10 dev ids. No test failure message showed hold-out text.

(1) VERDICT PER POINT
F1 correct. Tested: 2-part and 3-part alternations; a part with parentheses, ".*", a backslash, a square bracket, a plain word, an empty part ("A||B") and a part with <4 letters all give "not_literal". A held part that is not in the line gives "name_not_in_line". No held part gives "not_in_story". Held in the story and in the line is KEPT. (_classify_code_hit l.324-352, _pattern_names l.192.)
F2 correct. A single pattern missing from the stored line gives "name_not_in_line", and the match is case-sensitive. The order is "not_found" first, then "name_not_in_line"; that is fine.
F3 correct. 16 cases all as the rule says: "A_B.c" is not held in "A_B.c.d"; "pre-MY_NAME", "MY_NAME_X", "MY_NAME/other" and "a.MY_NAME" are not held; "MY_NAME." and backticks, "MY_NAME=true", "(MY_NAME)", "MY_NAME:" and "MY_NAME-" are held. A name that starts or ends with . : / - can never match (the token edge is stripped). That is harmless, because the hit is then dropped.
F4 correct. 1.2.3, e.g., a.b.c, AB_C and v1.2.3.4 are not code-like. ab.cd, ABCD and a1b2.c3d4 are. Only ASCII letters count, as the builder said.
F5 correct. The example gives None. Also correct: a keyword at the second level (found), comments skipped for "#", "//", "*" and "/*", a whitespace-only line, tabs, and a keyword inside the window (None). The budget is right: a keyword 400 lines up is found, 401 gives None; across levels, 400 in total is found and 401 gives None. A long opening line is cut to 240 + " ..." (244).
F6 correct. 240 characters stay as they are; 241 become 240 + " ...". CR is removed in _shown.
F7 correct. About 75 paths checked against my own expectations, with 0 mismatches. Examples: LoginIT yes, SUBMIT no, SubmitIT yes, LOGINIT no, IT no, Latest/Contest/Manifest no, a/Testing/ yes, foo-tests/ yes, test2/ no, foo.TEST.js no, foo.Spec.js yes, Test.java yes. A "Test_foo.py" stem is not a test, as the rule says (only lower-case "test_").
F8 correct. Included minus excluded, in order. Single quotes work. The fallback line works when no name is left, when excluded covers all, and when includedOptions is missing. deniedCategories is not shown. "\*" is unescaped. Multi-line attributes and a spaced "=" work. The closing-tag line is dropped. Small edge cases only (minor, see 3).
F9 correct. The changed test reads splits["dev"] only, skips non-keycloak stories, and its failure message prints only (dev id, model, identifier). The builder's list of other tests that read hold-out data is mostly right. It misses one test: tests/unit/test_tuning_judging.py::test_item_text_real_requirements (l.83). It reads the first 20 requirements of the stored Study 2b records of any story (files sorted by path) and asserts ITEM_FORM.match(text), so a failure would print a requirement text, hold-out too. Also, test_tuning_prompts.py l.46 (fixture stored_b2) loads all 15 stories, and tests that use it print story id, model and prompt text on failure; the builder named these already. The rest of the builder's list matches the code I read: test_tuning_prompts loops over _all_blocks, the generality tests, test_tuning_lab_measures l.169, test_tuning_passages, test_tuning_parse, test_tuning_measures l.221 and l.256, test_tuning_runner l.556.
F10 correct. "{project_name}" is rendered in the header; the number and the relevance are unchanged; split_context reads the result; another product is unchanged. Only a header with a non-1 number fails, because split_context needs 1..n (my probe error, not a bug).
F11 mostly correct. Mutation checks I ran on a copy of prompts.py, test_tuning_passage_context.py only: caught by a test are the removal of rstrip("\r"), the closing-tag drop regex, F1, F2 (2 variants), F3 (2 variants), F4, F6, F7 (IT and folder-end), F8 (excluded names and single quotes), F10, F5 comment skip and F5 level-walk. NOT caught (test gaps, minor): (a) F5 "found < first" changed to "found <= first" (an opening line that is exactly the first shown line); (b) OPENING_SEARCH_LINES 400 changed to 399 (the 400-line boundary is not tested).

(2) HITS AND DECISIONS, 20 DEV BLOCKS (qwen / gemma)
All stored hits, with pattern, file and decision:
- BW-S2-001: 8 hits (4 and 4), all not_literal. Patterns are regexes with parentheses, e.g. "(mfa|two-factor|...)". Includes a test file; the not_literal reason comes first.
- BW-S2-002: 3 + 4 hits, all not_literal ("class .*Controller", "(authorize|...)", "(create|...)"). Most hits are in test files or generated files.
- BW-S2-005: qwen 'grant_type|auth_method|credential_type' x3 in a test factory: not_in_story. Gemma 4 hits: not_literal.
- KC-S2-001: qwen 'proxy-address-forwarding' x2 and 'hostname-strict-https': not_in_story; 'management-port|health|metrics': not_literal. Gemma 4 hits: not_literal.
- KC-S2-002 (3 + 4), KC-S2-003 (3 + 4), KC-S2-005 (4 + 4): all not_literal.
- MT-ADV-002 (both models): LIMITED_FEDERATION_MODE at config/initializers/deprecations.rb:29 KEPT; spec/requests/cache_spec.rb:106 and :472 test_file. Gemma also 'allow_list|allowlist|approved_domains' x2 not_literal (a plain word).
- MT-ADV-003 (both models): 'S3_HOSTNAME|S3_ALIAS_HOST' at app/lib/content_security_policy.rb:64, content_security_policy.rb:76 and app/helpers/application_helper.rb:276, all KEPT. Gemma also 'ActiveStorage|StorageService|MediaAttachment' app/models/report.rb:94: not_in_story.
- MT-ADV-004 (both models): ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH at app/models/concerns/user/omniauthable.rb:55 KEPT; spec/requests/omniauth_callbacks_spec.rb:42 and :44 test_file. Gemma also 're-attach|reattach|re_attach' omniauthable.rb:32: not_literal.
Counts equal the builder's table. There are 5 different kept hits.

Verdict per kept hit, checked against the files in the repository:
- deprecations.rb:29: line numbers 26-31 and the text are exact; the enclosing "if" is inside the window, so no opening line is shown (correct). It is useful (it says WHITELIST_MODE was renamed to LIMITED_FEDERATION_MODE); not noise.
- content_security_policy.rb:64, :76: lines 61-67 and 73-79 are exact. The enclosing def is in the window, so no opening line. Both are real code that uses the story's variables; useful.
- application_helper.rb:276: lines 273-278 are exact. It holds S3_ALIAS_HOST (the story holds it). Useful, a little broader (it also names S3_CLOUDFRONT_HOST and AZURE_ALIAS_HOST).
- omniauthable.rb:55: lines 52-58 are exact. The opening line "Line 45 starts the enclosing block: def reattach_for_auth(auth)" is the true start of the method (file line 45; the method continues past line 58). Useful: it shows the guard condition.
No useful hit is dropped by a wrong rule. The regex hits are dropped on purpose. One possible loss: omniauthable.rb:32 (the 're-attach|reattach|re_attach' hit), dropped as not_literal.

Full text of each different kept hit (in a built prompt "### [n]" is renumbered; the lines below are as in the stored order; the stored block text is as in the builder's report and I confirmed it is identical to what I generated):
MT-ADV-002:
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
MT-ADV-003 (three hits, headers "### [2] content_security_policy.rb:64", "### [4] content_security_policy.rb:76", "### [6] application_helper.rb:276", each followed by "### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')"):
File: app/lib/content_security_policy.rb:64 / "Lines 61 to 67 ... found line 64" / lines 61-67: "  end", blank, "  def s3_alias_host", "    host_to_url ENV.fetch('S3_ALIAS_HOST', nil)", "  end", blank, "  def s3_cloudfront_host".
File: app/lib/content_security_policy.rb:76 / Lines 73-79: "  end", blank, "  def s3_hostname_host", "    host_to_url ENV.fetch('S3_HOSTNAME', nil)", "  end", blank, "  def swift_object_url".
File: app/helpers/application_helper.rb:276 / Lines 273 to 278: "  private", blank, "  def storage_host_var", "    ENV.fetch('S3_ALIAS_HOST', nil) || ENV.fetch('S3_CLOUDFRONT_HOST', nil) || ENV.fetch('AZURE_ALIAS_HOST', nil)", "  end", "end".
MT-ADV-004:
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
I read the full MT-ADV-004 block: it is well formed, numbering 1..6, documentation passages untouched, nothing cut. Minor for a model: blank source lines show as "54: " with a trailing space.

(3) FINDINGS (most serious first)
1. MINOR (process, not code): the three versions in the dry run (v0_old, v2_passage_notes, t_minimal_clean) have passage_changes [], [drop_code_hits] and [drop_code_hits, render_markup]. No version in that run uses story_name_hits. The dry run therefore does not exercise the new hit code. The unit tests and my real-data run do.
2. MINOR: the F11 tests do not catch "found <= first" in _opening_line (l.~300), nor a change of OPENING_SEARCH_LINES from 400 to 399. Add a test for an opening line that is exactly line "first", and for the 400/401 boundary.
3. MINOR: test_tuning_judging.py::test_item_text_real_requirements can print a requirement text of any story (hold-out too) on failure. It is missing from the F9 list.
4. MINOR (F8): an open tag and its closing tag on one line ("<@opts.printRelevantOptions ...></@opts.printRelevantOptions>") leaves "</@opts.printRelevantOptions>" in the text after the rendered line, because the drop rule needs a whole line. Duplicate names in includedOptions are listed twice ("a, a, b"). A macro inside a code fence is rendered too (same as the older kc macro rule). All are unlikely in the real Keycloak pages.
5. MINOR: the "rstrip" of CR in _shown cannot be reached from a file (read_text turns CRLF into LF); the test works on _shown directly. The builder said this already; it is harmless.
6. Task 4: the six non-Keycloak stories (BW x3, MT x3): ["drop_code_hits","render_markup"] equals ["drop_code_hits"] for both models (no difference found). Keycloak: no "<@", "</@", "<#", "</#" or "{project_name}" is left in any of the 14 blocks. One "${" is left in KC-S2-003 (both models): "resolver): `${vault.realm-name_alias}`." That is a real inline-code example, not template markup, and is correct to keep.

No blocker and no major finding.

(4) RUN RESULTS
pytest last line: "592 passed, 550 deselected in 22.88s" (command: -m pytest tests/unit -q -k tuning; I added -p no:cacheprovider).
Dry run: all 12 check lines start with [PASS] (run folder, hash lists 38/18/764, no other process, prompt versions, v0_old rebuild equal for 20 pairs, passages, hold-out "no hold-out story", request bodies 60 with privacy guard passed, prompt size 7371 tokens, pins qwen3.8:27b deepinfra/bf16 and gemma4:26b parasail/bf16, cost about 0.2000 USD; "key: not read, no network call made").
git status --short | grep -v '^??': prints nothing.

(5) Yes, it is fit for a paid test run: every repair F1-F10 matches the rule text in my own edge-case tests and in the 20 dev blocks (5 different kept hits, all true to the files, with correct opening line), the 592 tests and the dry run pass; the open points are minor test gaps, and note that none of the three dry-run versions uses story_name_hits.