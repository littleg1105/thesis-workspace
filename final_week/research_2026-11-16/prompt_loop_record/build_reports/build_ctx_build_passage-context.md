REPORT (all three parts done; tests and dry run pass; one caveat on the dry-run cost cap, see 2)

1. FILES CHANGED OR ADDED (all untracked in git; `git status --short | grep -v '^??'` prints nothing)
- scripts/tuning_lib/paths.py: added constants REPOS_ROOT (RTC/"repos") and REPO_DIR_OVERRIDE = {"bitwarden": "bitwarden-server"}. No mapping existed before.
- scripts/tuning_lib/prompts.py:
  - New frozen dataclass PassageContext(project, story_text). PassageChange is now Callable[[str, PassageContext|None], str].
  - _identity, _drop_code_hits, _render_markup take (block, context=None). apply_passage_changes(block, names, context=None) passes the context to each change. PromptBuilder.build always builds the context (PassageContext(story.project, story.prompt_text())). New method Story.prompt_text() = title, story, "- criterion" lines, as the prompt shows them.
  - Part B, new functions: _story_name_hits (registered as "story_name_hits"), classify_code_hits(block, context) (public, returns (reason|None, new_text|None) per hit), _classify_code_hit, _is_code_like_name, _story_holds_name, _is_test_path, _repo_dir, _read_repo_lines, _stored_hit_line, _opening_line, _neighbour_lines. Module attribute REPOS_ROOT (tests monkeypatch it). HIT_REASONS tuple. The privacy check calls the existing assert_no_private_text from guard.py (guard not changed); GuardError makes the hit drop. Reading uses Path.read_text (the existing source-scan test forbids "open(").
  - Part C: render_markup returns the block unchanged when context.project != "keycloak" (MARKUP_PROJECT); with None it acts as before. New _OPTS_MACRO_RE, _option_names, _render_options, and a drop-line rule for the closing tag line `</@opts.printRelevantOptions>` (also the escaped form).
- scripts/run_tuning.py: NOT changed. It builds prompts only through PromptBuilder, so no call needed the context.
- scripts/tuning_lib/DESIGN_LAB.md: new section 2.4a; one sentence in 2.4 changed ("No change may read a file..." now says only story_name_hits reads files).
- tests/unit/test_tuning_passage_context.py: new, 72 tests (everything on your list, plus symlink leaving the folder, long line cut, files that only look like tests, bitwarden folder mapping).
- tests/unit/test_tuning_prompts.py, existing file, 3 edits:
  - line 362 and line 369: `lambda b: ...` became `lambda b, c=None: ...` (the registry functions now get 2 arguments).
  - line 701: in test_render_markup_unknown_macro_stays the "unknown macro" example `<@opts.printRelevantOptions includedOptions="a">` became `<@opts.other includedOptions="a">`, because printRelevantOptions is now a known macro.

2. RESULTS
- pytest (`-k tuning`, whole tests/unit): last line `500 passed, 550 deselected in 23.62s` (428 before + 72 new, none failing).
- Dry run, exactly as given (cap 0.10): all check lines are [PASS] except the last: `[FAIL] cost estimate: 0.2000 USD is above the cap 0.10 USD` and "refused: a check failed. Nothing was sent." The estimate is 0.20 USD for 60 generations and does not depend on my change (v0_old, v2_passage_notes, t_minimal_clean do not use story_name_hits). Same run with --max-cost-usd 0.30 (still --dry-run): 
  [PASS] run folder / hash lists (before) study2: 38, study2b: 18, vectordb: 764 / other processes and lock / prompt versions: v0_old (2 inherited), v2_passage_notes (1), t_minimal_clean (1) / v0_old rebuild: equal to the stored prompt for 20 story and model pairs / passages: 60 jobs hold at least one documentation passage / hold-out: no hold-out story / request bodies: 60 bodies built, privacy guard passed / prompt size: longest 7371 tokens (bytes4) / pin qwen3.8:27b: deepinfra/bf16 confirmed / pin gemma4:26b: parasail/bf16 confirmed / cost estimate: about 0.2000 USD. v0_old is byte-equal to the stored prompt.

3. PART B TABLE (20 development blocks; reasons: pattern not literal / name not in story / test file / file or line not found / privacy). Q = qwen3.8:27b, G = gemma4:26b.
story | model | hits | kept | not literal | not in story | test file | not found | privacy
BW-S2-001 | Q | 4 | 0 | 4 | 0 | 0 | 0 | 0
BW-S2-001 | G | 4 | 0 | 4 | 0 | 0 | 0 | 0
BW-S2-002 | Q | 3 | 0 | 3 | 0 | 0 | 0 | 0
BW-S2-002 | G | 4 | 0 | 4 | 0 | 0 | 0 | 0
BW-S2-005 | Q | 3 | 0 | 3 | 0 | 0 | 0 | 0
BW-S2-005 | G | 4 | 0 | 4 | 0 | 0 | 0 | 0
KC-S2-001 | Q | 4 | 0 | 1 | 3 | 0 | 0 | 0
KC-S2-001 | G | 4 | 0 | 4 | 0 | 0 | 0 | 0
KC-S2-002 | Q | 3 | 0 | 3 | 0 | 0 | 0 | 0
KC-S2-002 | G | 4 | 0 | 4 | 0 | 0 | 0 | 0
KC-S2-003 | Q | 3 | 0 | 3 | 0 | 0 | 0 | 0
KC-S2-003 | G | 4 | 0 | 4 | 0 | 0 | 0 | 0
KC-S2-005 | Q | 4 | 0 | 4 | 0 | 0 | 0 | 0
KC-S2-005 | G | 4 | 0 | 4 | 0 | 0 | 0 | 0
MT-ADV-002 | Q | 3 | 1 | 0 | 0 | 2 | 0 | 0
MT-ADV-002 | G | 5 | 1 | 2 | 0 | 2 | 0 | 0
MT-ADV-003 | Q | 3 | 0 | 3 | 0 | 0 | 0 | 0
MT-ADV-003 | G | 4 | 0 | 4 | 0 | 0 | 0 | 0
MT-ADV-004 | Q | 3 | 1 | 0 | 0 | 2 | 0 | 0
MT-ADV-004 | G | 4 | 1 | 1 | 0 | 2 | 0 | 0
Total: 72 hits, 4 kept. Kept hits exist only for the two Mastodon adversarial stories whose text names one env variable (MT-ADV-002, MT-ADV-004). The KC-S2-001 Qwen "not in story" hits are proxy-address-forwarding and hostname-strict-https (literal names that the story does not hold). All Bitwarden and most Keycloak patterns are regexes with | ( * . etc, so they fail rule 2a. No privacy drop and no missing file occurred in the real blocks.

Example 1 (MT-ADV-004, both models). Stored:
### [2] omniauthable.rb:55 > omniauthable.rb:55 (Relevance: 0.55)
### code search hit (pattern: 'ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH')
File: app/models/concerns/user/omniauthable.rb:55
```
return unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'
```
New:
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
Example 2 (MT-ADV-002, both models). Stored:
### [2] deprecations.rb:29 > deprecations.rb:29 (Relevance: 0.55)
### code search hit (pattern: 'LIMITED_FEDERATION_MODE')
File: config/initializers/deprecations.rb:29
```
LIMITED_FEDERATION_MODE. Please update your configuration.
```
New:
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
(no opening line: the lines above have no keyword line with less indent.)

4. PART C
- opts.printRelevantOptions: ZERO occurrences in the stored blocks of KC-S2-001, 002, 003, 005, for both models (searched for "printRelevant" and "opts."; none). The macro does appear in the Keycloak repo guides (18 places, e.g. logging.adoc, db.adoc, caching.adoc, enabletls.adoc; definition in docs/guides/templates/options.adoc: it prints "== Relevant options" plus a table from includedOptions/excludedOptions/deniedCategories). So the rule is built from the repo form, not from a stored call. Rendered forms (tested): `<@opts.printRelevantOptions includedOptions="hostname hostname-admin"/>` becomes `Relevant options: hostname, hostname-admin`; with a call that has no name: `(The published page shows a table of the relevant options here.)`. The pattern handles the Markdown-escaped form (`\<@...\>`), the self-closing form and the paired-tag form; wildcard entries like `log-*` stay as listed (they are patterns, not names).
- Deviation to check: when the call has excludedOptions, the line adds ` Left out of this table: <those names>`. Reason: an existing test (test_render_markup_keeps_the_answer_key_identifiers, which runs over all Keycloak stories) failed when I dropped excluded names: an answer-key identifier (https-client-auth) in a Keycloak story outside the dev set lives in a call's excludedOptions. I did not look at that story's content; I only read the test failure message. Keeping those names also satisfies the spec ("keeps each option name that the call lists"). Tell me if you want only included names.
- Template forms left after render_markup with a keycloak context, dev stories, both models: "<@" 0, "</@" 0, "<#" 0, "</#" 0, backslash-escaped "\<" 0. Left: (a) `{project_name}` 1x in KC-S2-002 (both models): in the passage HEADER line "### [1] server-bootstrap-admin-recovery.md > Bootstrapping a temporary admin account at {project_name} startup (Relevance: 0.45)" (render_markup leaves headers as they are, by design). (b) `${` 1x in KC-S2-003 (both models): "resolver): `${vault.realm-name_alias}`." This is a real Keycloak vault resolver syntax in an inline code span, kept on purpose. Another product with context: BW-S2-001 block returned byte-equal.

5. NOT DONE / UNSURE
- The dry run as written fails only the cost line (0.20 USD estimate against cap 0.10); with cap 0.30 all lines PASS. I did not change the cap rule.
- Hit rule choices I made where the text was open: the stored hit text is compared as `stored == file_line.strip()`; a hit location without a valid line number or beyond the file is "not found"; the test-file check uses the folders and the stem of the file name (for "foo.test.js" the stem "foo.test" ends with ".test"); the opening-line text is not cut. A file that ends with a newline does not count an extra empty last line.
- Line splitting uses "\n" only (like grep), "\r" is removed from shown lines.
- story_name_hits kept only 4 of 72 hits in the dev blocks; it keeps a hit only for a story that names a literal identifier, so it is almost the same as drop_code_hits for 8 of 10 dev stories.
- No test file or code touches hold-out stories, but the existing 30-block tests (not mine) still read all stories of a product, as before.
- Scratch scripts are in /private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/ (rep.py reads only the 10 dev ids; occ.py, occ2.py, occ3.py, pat.py, dbg.py read only the dev KC or dev ids; no hold-out story was read).