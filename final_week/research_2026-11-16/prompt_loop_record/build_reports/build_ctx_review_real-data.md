REVIEW OF story_name_hits AND render_markup (20 dev blocks; dev stories only; nothing in the workspace changed; scratch scripts are in /private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab/review_data/ r1..r5.py, r4.out)

(1) HITS AND DECISIONS. Q = qwen3.8:27b, G = gemma4:26b. 72 hits, 4 kept. I rebuilt every decision from the code and checked the counts: they match the builder table.
- BW-S2-001 Q/G (8 hits), BW-S2-002 Q/G (7), BW-S2-005 Q/G (7): all "not_literal" (patterns such as '(mfa|two-factor|...)', 'class .*Controller', 'grant_type|auth_method|...'). Agree: they are regexes or word lists, and 9 of these 22 hits are in test files anyway.
- KC-S2-001 Q: 'proxy-address-forwarding' x2 and 'hostname-strict-https' x1 = not_in_story. Agree: the story text does not hold these names (the story has hostname-strict as a fact-sheet id, not in the story text). 'management-port|health|metrics' = not_literal. G (4 hits): all regex, not_literal. Agree.
- KC-S2-002 Q/G (3+4), KC-S2-003 Q/G (3+4), KC-S2-005 Q/G (4+4): all not_literal. Agree. KC-S2-005 G 'FIPS|fips' (3 hits) is a plain alternation of two spellings of a word the story holds. Dropping is by rule but low loss (the hits are class-header lines).
- MT-ADV-002 Q: config/initializers/deprecations.rb:29 'LIMITED_FEDERATION_MODE' KEPT; spec/requests/cache_spec.rb:106 and :472 test_file. G: same three, plus 2 hits for 'allow_list|allowlist|approved_domains' not_literal.
- MT-ADV-003 Q/G: 'S3_HOSTNAME|S3_ALIAS_HOST' x3 hits each (content_security_policy.rb:64 and :76, application_helper.rb:276), not_literal. G also 'ActiveStorage|StorageService|MediaAttachment' report.rb:94, not_literal.
- MT-ADV-004 Q: app/models/concerns/user/omniauthable.rb:55 'ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH' KEPT; spec/requests/omniauth_callbacks_spec.rb:42 and :44 test_file. G: same, plus 're-attach|reattach|re_attach' omniauthable.rb:32 not_literal.
Kept-hit verdicts (I opened the real files in repos/mastodon):
- MT-ADV-004 Q and G, omniauthable.rb:55: CORRECT and useful. Lines 52 to 58 and their numbers match the file exactly. "Line 45 starts the enclosing block: def reattach_for_auth(auth)" is the true start of the method (file line 45). This is the best kind of hit: it shows the real default gate (ENV[...] == 'true').
- MT-ADV-002 Q and G, deprecations.rb:29: lines 26 to 31 match the file. No opening line is shown, which is right (the code is top-level `if`). Verdict: correct as to facts but a weak, near-noise hit. It is a deprecation warning about the renamed WHITELIST_MODE, not the behaviour of limited federation. The window shows the name in a message string only, and the heredoc `warn(<<~MESSAGE.squish)` is cut, but nothing is false.
Useful hits dropped: yes, one group. MT-ADV-003 (both models): the story names both S3_HOSTNAME and S3_ALIAS_HOST in its text, and the hits are lines like `host_to_url ENV.fetch('S3_ALIAS_HOST', nil)` in non-test files (content_security_policy.rb:64, :76; application_helper.rb:276). They are dropped only because the pattern is an alternation "A|B" of two literal names. This is the clearest miss of rule 2a. Likewise MT-ADV-004 G 're-attach|reattach|re_attach' (omniauthable.rb:32, the real call site) is dropped; that one is a word list, so acceptable. No noise hit was kept except the weak deprecations.rb one above.

(2) FULL NEW BLOCK, example MT-ADV-004 with qwen3.8:27b (6 passages; 5 doc plus the 1 kept hit). Passage [2] is the changed one:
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
Passages [1], [3] to [6] are the unchanged doc passages renumbered (admin_config.md OmniAuth, spec_oauth.md PKCE, spec_activitypub.md IdentityProof, admin_config.md CAS, spec_activitypub.md W3ID), separated by "\n\n---\n\n". Readability: good. The note says what the text is, the numbers match the real file, the fence is closed, and the header still says "omniauthable.rb:55 > omniauthable.rb:55" as before. Nothing wrong or cut. Small point: the old one-line hit body is replaced, not shown twice. Full blocks for MT-ADV-002 G and the other kept blocks are in the r3.py output (rerun it to print them).

(3) render_markup WITH CONTEXT. Six non-Keycloak stories (BW x3, MT x3, both models, 12 blocks): exactly unchanged (checked byte for byte). Keycloak stories KC-S2-001, -002, -003, -005, both models; both models give the same changes:
- {project_name} to "Keycloak" in body lines: KC-001 7x, KC-002 3x, KC-003 8x, KC-005 12x (e.g. "Configure your network so that Keycloak is isolated"). Also a "Section:" line in KC-002 became "...at Keycloak startup". Product name is never lost or wrong.
- kc.* macros to plain command lines: KC-001 3 (kc.start), KC-002 9 (start, startdev, bootstrapadmin) (e.g. "bin/kc.sh bootstrap-admin service --client-id:env <YourClientIdEnv> --client-secret:env <YourSecretEnv>"), KC-003 1 ("bin/kc.sh start --vault-file=/path/to/keystore.p12 --vault-pass=<value> --vault-type=<value>"). The parameters are kept and the multi-line forms are joined correctly. The mangled link `--hostname <https://my.keycloak.org>` became `--hostname https://my.keycloak.org`.
- links.server macros to guide titles: KC-003 1 line (2 macros: "Using a vault and Configuring Keycloak for production"), KC-005 1 line (2 macros).
- ${r"${vault.realm-name_alias}"} to ${vault.realm-name_alias}: KC-003 1x. Correct (raw string).
- Markdown escape removed: "X-Forwarded-\*" to "X-Forwarded-*" (KC-001 2x), "\<...\>" in commands to "<...>".
- Closing tag line `\</@tmpl.guide\>` dropped: KC-002 1x.
- opts.printRelevantOptions: zero occurrences in all dev blocks, so Part C's new rule was NOT exercised on real data. Only the unit tests cover it.
Commands vs the real kc.adoc (repos/keycloak/docs/guides/templates/kc.adoc): the real text is `bin/kc.[sh|bat] ...` and `bin/kcadm.[sh|bat]`. The rendering writes "bin/kc.sh" (and the code table maps admin to "bin/kcadm.sh"). The command words and parameters are right (start, start-dev, build, bootstrap-admin); only the platform choice differs (see finding 3).
Left after render_markup: no "<@", "</@", "<#", "</#", "\<". Left: "{project_name}" 1x in the passage header of KC-S2-002 ("### [1] ... at {project_name} startup", by design headers are not touched; the "Section:" line below it IS rendered, so the two lines disagree); "${" 1x KC-003 (real vault syntax, in an inline code span, kept on purpose). Commands are now plain lines, not fenced code (the original macro printed a source,bash block), and rendering left two blank lines before a "---" at the end of KC-002 after the dropped tag line.

(4) SIZES (characters), columns: identity | drop_code_hits | render_markup | drop+render | render+story_name | story_name+render | story_name_hits
BW-S2-001 Q 8097|6725|8097|6725|6725|6725|6725 ; G 7923|6725|7923|6725|6725|6725|6725
BW-S2-002 Q 7478|6524|7478|6524|6524|6524|6524 ; G 7209|5704|7209|5704|5704|5704|5704
BW-S2-005 Q 9238|8361|9238|8361|8361|8361|8361 ; G 8401|7199|8401|7199|7199|7199|7199
KC-S2-001 Q 7282|5760|7127|5605|5605|5605|5760 ; G 7291|5760|7136|5605|5605|5605|5760
KC-S2-002 Q 5859|4920|5727|4788|4788|4788|4920 ; G 5914|4506|5782|4374|4374|4374|4506
KC-S2-003 Q 6780|5976|6685|5881|5881|5881|5976 ; G 7079|5562|6984|5467|5467|5467|5562
KC-S2-005 Q 8760|7491|8661|7392|7392|7392|7491 ; G 8970|7491|8871|7392|7392|7392|7491
MT-ADV-002 Q 3723|2990|3723|2990|3491|3491|3491 ; G 4366|2990|4366|2990|3491|3491|3491
MT-ADV-003 Q 8348|7542|8348|7542|7542|7542|7542 ; G 8004|6922|8004|6922|6922|6922|6922
MT-ADV-004 Q 6722|5873|6722|5873|6575|6575|6575 ; G 5410|4335|5410|4335|5037|5037|5037
(Qwen and Gemma blocks are different stored contexts, so their sizes differ.) Both orders give the identical text in all 20 blocks. In principle also: render_markup edits only documentation passages and story_name_hits keeps doc passages whole and reads the hit from the repository file, so the two do not touch each other's text. The order is only a matter of taste; I would put story_name_hits first (it needs the stored line, which render_markup never changes for code hits anyway). Added cost of story_name_hits over drop_code_hits: 0 for 8 of 10 stories; +501 chars (MT-ADV-002 both), +702 (MT-ADV-004 Q), +702 (MT-ADV-004 G).

(5) FINDINGS, most serious first
1. MAJOR (design, not a defect of code): MT-ADV-003 Q and G. Three real, non-test hits that use the literal names the story gives (S3_ALIAS_HOST in content_security_policy.rb:64 and application_helper.rb:276, S3_HOSTNAME in content_security_policy.rb:76) are dropped only because the pattern is the alternation 'S3_HOSTNAME|S3_ALIAS_HOST'. Splitting an alternation of plain names on "|" and testing each part would keep them. As built, story_name_hits equals drop_code_hits for 8 of 10 dev stories (only 2 Mastodon stories change), so a paid test would measure the change on only 2 of 10 stories.
2. MINOR: MT-ADV-002 Q and G. The kept hit deprecations.rb:29 is a deprecation warning about WHITELIST_MODE, which does not explain the mode; the rule cannot tell it from a hit that explains the code. Not wrong, just weak. It adds 501 chars.
3. MINOR: KC-S2-001, -002, -003 both models. Rendered commands say "bin/kc.sh" (and "bin/kcadm.sh"); the source template prints "bin/kc.[sh|bat]". A Windows reader sees a narrower form. Commands are also now unfenced plain lines. No wrong command or option.
4. MINOR: KC-S2-002 both models. "{project_name}" remains in the header line [1] while the Section: line below is rendered to "Keycloak" (inconsistent). Also two blank lines remain at the end of the last doc passage where `</@tmpl.guide>` was dropped.
5. MINOR: KC-S2-003 and KC-S2-005 text "see the Configuring Keycloak and the Using a vault" reads a little odd (guide titles replace the link text). Content is not wrong.
6. NOTE: Part C (opts.printRelevantOptions rendering, including the "Left out of this table:" extension) has zero real occurrences in the 4 dev Keycloak stories, so it is untested against real data; I did not read non-dev stories. The "excludedOptions" deviation looks harmless but is unproven on real stored blocks.
7. Tests: PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python -m pytest tests/unit -q -k tuning gives "500 passed, 550 deselected in 23.84s". `git status --short | grep -v '^??'` prints nothing.
No blocker found. Kept-hit line numbers and opening line are correct; the privacy/not_found paths did not fire.

(6) VERDICT: Yes, fit for a paid test run: no facts are wrong in the 20 blocks, the 4 kept hits and all markup changes match the real files, the order does not matter, and non-Keycloak blocks are byte-unchanged; but expect story_name_hits to change only the 2 Mastodon dev stories (finding 1), and Part C is untested on real data.