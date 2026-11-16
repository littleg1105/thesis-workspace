# Round 2 of the prompt loop: patterns behind U and G, and proposals (Opus agent)

Written on 16 November 2026. Read only, except this file. No script of the project was run, no model was called, and no closed file was opened. Part A was written before the file `ideas_main_session.md` was opened.

Short names: pn = v2_passage_notes, core = v2_core, nf = v2_names_first, ef = v2_evidence_first, ce = v2_contrast_example, bc = v2_by_criterion, obl = v2_obligations. Story ids are shortened: BW1 = BW-S2-001, BW2 = BW-S2-002, BW5 = BW-S2-005, KC1 = KC-S2-001, KC2 = KC-S2-002, KC3 = KC-S2-003, KC5 = KC-S2-005, MT2 = MT-ADV-002, MT3 = MT-ADV-003, MT4 = MT-ADV-004.

Two facts about the measurement that matter for each part below:

- The judge does not see `source_references`. It sees only title, description, rationale, acceptance criteria and implementation notes (labelling rules, section 1). A fact that a version puts only in `source_references` can never make an S. This is the main reason why v2_obligations has 65 G: its rule 3 sends each fact about the product to `source_references`.
- The judge evidence is wider than the passage block. A name that the model takes from memory is S when the evidence file has it, and U when it does not. So memory gives Qwen both S and U (see A1, pattern 2).

---

## PART A. My own analysis

### A1. Patterns of U in the seven short versions (75 items)

Each item is in exactly one pattern (the main error that the judge named).

| # | Pattern | Items | Versions | Products | Models | Two example ids | Root cause that I see |
|---|---|---|---|---|---|---|---|
| 1 | Template markup of the documentation used as a real command or syntax (`bootstrapadmin`, `kc.bootstrapadmin`, `kc.start`, `${r"${vault...}"}`) | 25 (26 if KC3-q50 is counted, which has the same error beside its main one) | pn 2, core 6, nf 8, ef 3, ce 3, bc 3, obl 0 | 1 (Keycloak: KC2 18, KC3 7) | gemma 12, qwen 13 | KC-S2-002-q55, KC-S2-003-q17 | **The form of the passage.** The passages show the command only as `\<@kc.bootstrapadmin parameters="service"/\>`. The real name `bootstrap-admin` stands only in the prose of one passage (KC2 passage [4]). In KC3, the placeholder exists only as `${r"${vault.realm-name_alias}"}`: no clean form is in the block at all. The rule "Template markup ... Do not copy it" tells the model what not to write, but gives it nothing to write instead. nf makes it worse: "the name as the text of the documentation writes it" gives 8 of its 13 U. |
| 2 | A name or a detail from the memory of the model, in no passage | 24 | pn 5, core 6, nf 2, ef 4, ce 2, bc 4, obl 1 | 3 (BW 9, KC 12, MT 3) | **qwen 24, gemma 0** | KC-S2-001-q59 (`--proxy-trusted-cidrs`), BW-S2-002-q44 (`AuthorizationException`) | **Memory of the model**, in the field `implementation_notes` (21 of 24 items have the claim there). 16 of 24 are invented names (`--proxy-headers-fallback`, `ForbiddenException`, `AddServices`, `OwnerId`, `S3_ACCESS_KEY_ID`, a "remembered devices" table). 8 of 24 are real facts of the product that the evidence does not show (the `admin` role of the master realm in KC2: 5 items; `/admin/realms/...`; an admin interface for domain allows; a default). The sentence "your only sources of facts" does not stop Qwen. Important: the same memory also gives Qwen S (KC1: `--proxy-trusted-addresses` in 4 S items, ports 9000 and 8080 in 1). |
| 3 | A real name of a passage gets a job that no passage gives it (two passages joined into one claim) | 7 | core 1, nf 2, ef 2, ce 1, bc 1, pn 0, obl 0 | 2 (BW 6, KC 1) | gemma 3, qwen 4 | BW-S2-005-q108, BW-S2-005-q94 | **The content of the passage block.** BW5 passage [1] says that `CustomTokenRequestValidator` issues tokens for `client_credential`. Passage [4], in another section, gives the scope rule as a property of the client request. The model joins them: "the validator assigns the scope from the prefix". The story criterion "validates organization credentials differently" invites the join. KC2-q04 is the same kind: the default client ID `temp-admin` becomes a role. All 7 claims are in `implementation_notes`. |
| 4 | A real name used for a different case (the passage is about another feature, or the story premise is false) | 11 | ef 2, ce 3, bc 3, obl 3, pn 0, core 0, nf 0 | 2 (KC 8, MT 3) | gemma 6, qwen 5 | KC-S2-001-q24, MT-ADV-003-q53 | **A distractor passage and a false story premise.** KC1 passage [1] is about X.509 client certificate lookup and has a table row "NGINX / nginx". Five items make `nginx` a mode of the forwarding headers. Two items give `hostname-admin` the job of issuer URLs or of isolation. In MT3, story criterion 2 says that `S3_HOSTNAME` "points to the bucket/region the storage is hosted in". bc writes one requirement for each criterion, so it follows the false premise (3 items). pn, core and nf have none of these. |
| 5 | A passage in the prompt misread or stretched (negation, an alternative read as a step, a rule read in reverse) | 8 | pn 1, nf 1, ef 2, ce 3, bc 1 | 2 (KC 5, MT 3) | gemma 2, qwen 6 | KC-S2-005-q39, MT-ADV-002-q04 | **Reading errors of the model.** Examples: "the default java.security file is changed ... so no additional configuration is needed" read as "modify java.security"; "If you want to omit the option ... you can set the password policy" read as a way to set the option; "limited mode is based on secure mode" plus "secure mode does not hide HTML" read as "the risk remains". One item (KC-S2-003-q39) is partly strict judging. |

Totals: 25 + 24 + 7 + 11 + 8 = 75. By version: pn 8, core 13, nf 13, ef 13, ce 12, bc 12, obl 4. By model: qwen 52, gemma 23.

What the table says in plain words:

- One defect of the passage block (pattern 1) gives one third of all U (25 of 75). It is one product, but the cause is the form of the input, not the prompt.
- Gemma never invents names (0 of 24). Qwen does, mostly in `implementation_notes`. A prompt rule against memory will act on one model only, and it will also remove some correct Qwen names.
- The step "passage notes" (pn) has no item of patterns 3 and 4 (0 of 18). core also has almost none (1). The designs that force a fixed structure (bc: one requirement per criterion; obl; ef with quotes; ce with an example) have 14 of the 18. This is weak evidence (6 items per story and model), but it points one way.

### A2. Labels of the judge that look wrong to me

I did not judge each item again. These are the cases that I saw while I read. Most of them are inconsistencies between near-identical items.

G that look like S (the same claim got S in another item):

- MT-ADV-004-q84, q85, q89 (pn, gemma), q91 (core, gemma), q98 and q100 (core, qwen): each states the documented effect or risk of the flag (log in with a provider not used before when the e-mail matches; hijack with a new identity). q75, q43, q49 and q09 got S for the same claim. 6 items.
- MT-ADV-002-q48 (pn, gemma), q35 and q37 (core, gemma), q82 (core, qwen): "LIMITED_FEDERATION_MODE disables all public pages and some REST APIs". q69, q73 (pn) and q06 (core) got S for the same sentence. 4 items.
- KC-S2-005-q09 (pn, qwen): RSA 2048 minimum for realm, client and IdP keys, "own choice". KC-S2-005-q40 (core, qwen) got S for the same claim.
- BW-S2-002-q66 (pn, gemma) and q02 (core, gemma): handler registered in the service extensions class, `context.Succeed`. BW-S2-002-q04 (pn, gemma) got S for the same.

Together: 13 of the 74 G of the two leading versions look like S. So about 1 in 6 G is noise of the judge, and it falls mostly on two stories (MT2, MT4). A difference of 7 S between two versions (pn 76, core 69) is inside this noise and inside the sampling error of 120 items.

G that look like U:

- KC-S2-005-q106 and q82 (pn, qwen): "Ensure the java.security file is modified to use FIPS-enabled providers as described in the documentation". The passage says the file is already changed and no more configuration is needed. KC-S2-005-q39 (bc) got U for the same claim.

U that look inconsistent:

- MT-ADV-004-q81 (ef, qwen): "omitted (defaulting to false)" got U. t_drop_hits MT-ADV-004-q26 got S (doubt) for the same default, backed by the repository line `return unless ENV[...] == 'true'`.
- KC-S2-002-q95 (ce, qwen): U, partly because `manage-users` is "only in the repository". KC-S2-002-q28 (pn, qwen) got S with the same `manage-users`. The real difference is the `/admin/realms` prefix, so U is defensible.
- KC-S2-003-q39 (pn, qwen): U with doubt for "or configure a custom resolver", where the passage names "the default key resolver". Strict, but inside the rules.
- The six BW5 items of pattern 3 are strict, but consistent with the rules: the S items of BW5 state the scope rule as a request property, the U items make it a job of the validator.

S that look lenient (not part of the counts, but a risk for future versions):

- v0_old BW-S2-002-q59 and q68 got S only because they say "follow the pattern established in authorization.md": a file name of the documentation counts as a named part. A version that tells the model to write documentation file names in visible fields could raise S for no real reason. Keep file names in `source_references`, which the judge does not see.
- BW-S2-001-q92 (pn, qwen): "a remembered-device login can succeed without a twoFactorToken" got S with doubt. The judge itself wrote for a similar item that the documented bypass uses a token.

### A3. The 74 G requirements of pn and core

Classes: "passage had it" = a passage in the prompt of that story and model gives a name or a value that fits the point, so a specific and supported requirement was possible. "passages silent" = no passage covers the point. "unclear" = a passage touches the point, but only through a code line or a loose fit.

Counts:

| version | model | passage had it | passages silent | unclear | total G |
|---|---|---|---|---|---|
| pn | gemma | 15 | 4 | 2 | 21 |
| pn | qwen | 5 | 9 | 1 | 15 |
| pn | both | 20 | 13 | 3 | 36 |
| core | gemma | 9 | 13 | 2 | 24 |
| core | qwen | 7 | 7 | 0 | 14 |
| core | both | 16 | 20 | 2 | 38 |
| both versions | both | **36** | **33** | **5** | 74 |

| version | product | passage had it | passages silent | unclear |
|---|---|---|---|---|
| pn | Bitwarden | 4 | 8 | 2 |
| pn | Keycloak | 6 | 2 | 1 |
| pn | Mastodon | 10 | 3 | 0 |
| core | Bitwarden | 8 | 10 | 2 |
| core | Keycloak | 0 | 6 | 0 |
| core | Mastodon | 8 | 4 | 0 |

The 36 items of "passage had it" fall into three groups:

- **Used, but the judge gave G** where it gave S to the same claim (see A2): 13 (pn 6, core 7).
- **Used, but misread**: 2 (KC5-q106, q82).
- **Not used**: 21 (pn 12, core 9). Of these, 15 are Gemma and 6 are Qwen. Gemma writes a short requirement that repeats the criterion, often with `implementation_notes: null`, and does not take the fact from a passage that it marked "yes".

The ids of "passage had it", with the passage and the name or fact that was not used:

| ids | version, model | passage | name or fact that a requirement could use |
|---|---|---|---|
| BW-S2-001-q39, q89 | pn, gemma | [4] | `ResourceOwnerPasswordValidator`: the password grant is validated only if the user is not part of an organization that requires SSO (core q16 got S with this) |
| BW-S2-001-q19, q52 | core, gemma | [4] | same as above |
| BW-S2-001-q32 | core, qwen | [4] | same as above |
| BW-S2-001-q61 | core, qwen | [4] | `twoFactorToken`, `ResourceOwnerPasswordValidator`, `password` grant |
| BW-S2-002-q66 | pn, gemma | [1] | used `services.AddScoped<IAuthorizationHandler, ...>` / service extensions class / `context.Succeed`; judge G (q04 S) |
| BW-S2-002-q02 | core, gemma | [1] | same; judge G |
| BW-S2-002-q06 | core, qwen | [4] | `_authorizationService.AuthorizeOrThrowAsync(User, resource, operation)` not used |
| BW-S2-002-q09, q62 | core, gemma | [4] | same as above |
| BW-S2-005-q23 | pn, gemma | [4], [1] | scope `api.organization` when `client_id` starts with "organization"; `CustomTokenRequestValidator` for `client_credential` |
| KC-S2-002-q100, q44 | pn, gemma | [2], [4] | `bootstrap-admin service` (name in the prose of [4]), `--client-secret:env`, client ID default `temp-admin` |
| KC-S2-002-q13 | pn, gemma | [1], [3], [4] | options can come from environment variables; `--password:env`, `--client-secret:env` |
| KC-S2-005-q09 | pn, qwen | [3] | used as an obligation: RSA 1024 does not work, 2048 minimum, Keys tab, HMAC 112 bits, `client-secret-jwt`; judge G (q40 S) |
| KC-S2-005-q106, q82 | pn, qwen | [2] | "java.security is changed in FIPS mode, no additional configuration is needed": misread |
| MT-ADV-002-q48 | pn, gemma | [1] | used "disables all public pages and some REST APIs"; judge G. Not used: `AUTHORIZED_FETCH` |
| MT-ADV-002-q35, q37 | core, gemma | [1] | same; judge G |
| MT-ADV-002-q82 | core, qwen | [1] | same; judge G |
| MT-ADV-003-q40, q49 | pn, gemma | [1], [4] | `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` serve only write, delete and permission operations through the S3 API; reads are anonymous URLs; [4]: an account specific to Mastodon, not the admin account (core q93, q97 got S with this) |
| MT-ADV-003-q77 | pn, qwen | [1], [4] | same |
| MT-ADV-003-q35 | core, gemma | [1], [4] | same |
| MT-ADV-003-q44 | core, qwen | [1], [4] | same |
| MT-ADV-004-q33, q96 | pn, gemma | [1] | the documented effect of `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`; "4.2.6 - added" |
| MT-ADV-004-q60 | pn, qwen | [1] | same |
| MT-ADV-004-q84, q85, q89 | pn, gemma | [1] | used (effect and risk in the rationale); judge G |
| MT-ADV-004-q91 | core, gemma | [1] | used; judge G |
| MT-ADV-004-q98, q100 | core, qwen | [1] | used; judge G |

"passages silent" (33): BW1 device identifier, remembered device, list of 2FA methods (10 items: the device identifier and two-factor documents were not retrieved); BW5 separation of read and write, single entry point (9 items: no passage about the command and query pattern); KC1 management port (5); KC2 OTP removal for gemma, removal of temporary accounts (3); KC5 provider libraries (1); MT4 "an explicit action documented by Mastodon" (7 items: the docs describe no such action; the story premise is false). For these 33 items, G is the correct answer. A prompt change cannot make them S without memory, and memory is where pattern 2 comes from.

"unclear" (5): BW-S2-002-q55 (pn) and q05 (core): `AuthorizeOrThrowAsync` is only in a code line, and no passage says what it throws. BW-S2-005-q65 (pn) and q31 (core): passage [5] says that organization contexts use role-based authorization, a loose fit. KC-S2-002-q104 (pn): passage [1] says the accounts are temporary, but nothing about removal.

One more limit of the input: in 6 of the 10 stories, Gemma gets 4 passages and Qwen 5. The fifth passage is relevant in BW2, BW5 and KC3.

### A4. Lost S in BW1, BW2, MT3 and MT4

Where the S of the old prompt came from (33 S of v0_old in these four stories):

| source | v0_old S | t_drop_hits S | which items |
|---|---|---|---|
| documentation passage on the point of the story | 16 | 24 | BW2: `CipherOperations`, `AddScoped`, multiple handlers; MT3: S3 API for writes, MinIO policy, URL patterns, `S3_PROTOCOL`, `EXTRA_MEDIA_HOSTS`, CSP one week, CORS; BW1 (t_drop only): `twoFactorToken`, SSO check, `authRequest` |
| documentation passage about another feature | 6 | 3 | BW1: passkey registration (`excludeCredentials`, `fido2-net-lib`, challenge) and credential storage; MT4: PKCE (Mastodon as an OAuth server, not as an OIDC client) |
| one-line code-search hit | 10 | 0 | MT4: 6 of 8 (`omniauthable.rb:55` `return unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'`, `reattach_for_auth`, spec file); MT3: 2 (`content_security_policy.rb` puts `S3_ALIAS_HOST` and `S3_HOSTNAME` in the CSP); BW1: 2 (`BaseRequestValidator.cs` "rememberMe token", `AccountController.cs` `twoFactorPolicy`) |
| memory or own inference that the evidence happened to confirm | 1 | 4 | BW2: 404 / `NotFoundException` (v0_old q63, t_drop q37); MT3: `S3_SIGNATURE_VERSION` default v4; MT4: an audit log exists |
| an example inside the old prompt | 0 | 0 | none: the example tokens are invented; the examples set the form only |

What the short versions lose, story by story:

- **BW1** (v0_old 6, t_drop 8, pn 6, core 2): the short versions mark the passkey and credential passages "no" (3 of 4 passages in every pn repeat). The S from these passages is supported, but off the story, and rule 7 of the judge does not punish that. pn keeps all the on-story content. core loses it because it does not use passage [4] (four "not used" items in A3).
- **BW2** (v0_old 8, t_drop 9, pn 9, core 6): no loss for pn. The hits of this story were test class names (`AccountControllerTest`), so they gave nothing. core, nf, ef, bc and obl lose because they do not use the code samples of the documentation (`AuthorizeOrThrowAsync`, `CipherOperations`). ef asks for quotes, and code is hard to quote; obl forbids present facts.
- **MT3** (v0_old 11, t_drop 9, pn 9, core 10): almost no loss. The 2 S from the CSP code hits are gone. bc and ce lose through U (pattern 4 and 5), not through G.
- **MT4** (v0_old 8, t_drop 5, pn 3, core 5): this is the real loss. 6 of 8 old S came from one code hit that is itself a description: the line shows that the flag must be the exact string `true`. Dropping all one-line hits removed it. The rest of the gap is PKCE (another feature) and judge noise (6 G that look like S, see A2).

So the supported content that the short versions do not write comes mainly from (1) code hits for a name that the story itself contains, and (2) passages about other features. The first is worth getting back. The second is not: it raises S only because the judge does not check relevance.

### A5. Proposals

Ordered by the gain that I expect. "Gain" means more S, or fewer U with no loss of S, on new stories of other products.

#### Proposal 1. Clean template markup in the passage block (both bases; I would start from pn)

(i) The change. A rule for the passage block, applied before the prompt is built:

1. A FreeMarker raw string `${r"TEXT"}` becomes `TEXT`.
2. A macro call `<@NS.NAME parameters="ARGS"/>` (also with the escapes `\<@...\>`): if the documentation source has the macro definitions, render the call with them. If not, replace it with a code line that hides the macro name: `<command> ARGS`, and add on the next line: `(The command name is not shown here. Use the command name that the text of the passages gives.)`
3. A link macro with no text (`\<@links.server id="vault"/\>`) becomes `(see the documentation page "vault")`.
4. An attribute such as `{project_name}` becomes the product name from the system context.
5. Then remove the second rule of the system prompt ("Template markup ... Do not copy it into a requirement.").

(ii) Pattern 1: 25 of 75 U (26 with KC3-q50), 1 product, both models, 6 of 7 versions. It also reaches 3 G of pn (KC2-q100, q44, q13), where Gemma left out the command name, likely because the only form in the block was the template form.

(iii) Expected effect: U falls by most of the 25 in all versions (pn: 2 of 8, core: 6 of 13, nf: 8 of 13). Part of them becomes S, because the judge accepts `bootstrap-admin service` with `--client-secret:env` and `${vault.realm-name_alias}` (KC2-q58 and q78 got S with the real form). G falls a little.

(iv) Risk: low. Where no markup exists, nothing changes. If the renderer has no macro definitions, the placeholder `<command>` can make the model write "the dedicated command" (G) instead of the name. Risk of fitting only these 10 stories: the effect in this data comes from one product. On new products, the gain is zero where the documentation has no template markup. But the step costs nothing and cannot add a wrong name.

(v) A test must show: (1) a script check that no `<@`, `${r"` or `{project_name}` is left in any passage block; (2) on KC2 and KC3, at most 1 item of kind wrong_name_form in 24, and S on these two stories not lower than in round 2; (3) no change on the other 8 stories beyond noise.

#### Proposal 2. State the documented fact in the rationale (start from pn)

(i) The change. In Step 2 of pn, add one bullet after "State only what a passage says, and only about the names that it describes.":

> - When a requirement relies on a passage that you marked "yes" or "partly", write in its rationale what that passage says about the product, as a fact, with the passage number: "The documentation states that ... (passage [n])." Use the names and the values of the passage. Never write this for a fact that comes from the user story or from your memory.

(ii) The pattern: "passage had it, not used" (21 of 74 G, 15 of them Gemma, 3 products), and the G where a documented value was written only as an obligation ("RSA keys must be at least 2048 bits": KC5-q09, MT2 and MT4 items, 13 G that the judge labels in an unstable way).

(iii) Expected effect: S rises, mostly for Gemma: I expect 6 to 12 more S of 120 on pn. G falls by about the same. U can rise by 1 to 4, because a misread passage now becomes an explicit claim (the KC5 java.security items would become U, which is the correct label for them).

(iv) Risk: the model can wrap a story criterion in "The documentation states" (rule 9 of the judge makes that a claim, and an unsupported one). The guard sentence is there for this. The output gets a little longer. Risk of fitting only these 10 stories: low. The rule says how to use any passage, and the fact in the rationale is useful to a developer (they see the documented basis). It is not a trick on the judge, as long as the fact is in words and not a file name.

(v) A test must show: S up by at least 5 of 120 against pn in the same round, U not up by more than 2, and in a check of 20 new S items, the stated fact is in the passage of that prompt (not in the story and not from memory).

#### Proposal 3. Bring back code-search hits for a name that the story contains, with neighbour lines (start from pn)

(i) The change. A rule for the passage block, in place of "drop all code hits":

1. Keep a hit only if its search pattern is one literal name that the user story text contains exactly, and the file is not a test file (path with `/test/`, `/spec/`, `Test.` or `_spec.`). Drop each other hit.
2. Show the matched line with 3 lines above and 3 below, and also the nearest line above that starts the enclosing method or class, with line numbers, under the heading `### [k] Source code (not documentation): <path>, lines a to b`.
3. In the system prompt, change the parenthesis of rule 1 from "(a heading, a list entry, a line of source code)" to "(a heading or a list entry)", and add: "A source code excerpt shows what the shown lines do now. You may state that, with the file name, and nothing more."

(ii) The pattern: A4, lost S. In MT4, 6 of 8 old S came from such a hit; in MT3, 2 of 11. In BW1, the hits came from concept patterns (`(mfa|two-factor|2fa|...)`) and gave 3 U and 2 S in v0_old: the rule drops them. 1 product (Mastodon) has hits that the rule keeps in these 10 stories.

(iii) Expected effect: on MT2, MT3 and MT4, 2 to 5 more S of 36, U not higher. On the BW and KC stories, no change (no hit is kept).

(iv) Risk: the model can state more than the shown lines say (for example, what the whole method does). The judge can check only the lines that its own search finds. Risk of fitting only these 10 stories: medium. In this data, only the Mastodon stories name a code identifier in the story text. On new products, the gain depends on whether stories name settings. The rule itself has no product content.

(v) A test must show: a list of the hits kept for each story (expected: only MT2, MT3, MT4); on these three stories S up and U not up against pn; on the other seven, labels equal within noise.

#### Proposal 4. Passage notes also name the criteria that each passage serves (start from pn)

(i) The change. In the output format, each note gets a fourth key: `"criteria"`: the numbers of the acceptance criteria that the passage is about, or an empty array. In Step 2, change the first bullet to: "Use only the passages with "yes" or "partly", and use a passage only for the criteria that its note names."

(ii) The pattern: patterns 3 and 4 (18 of 75 U, 2 products, in 6 of 7 versions, but 0 in pn) and part of "passage had it, not used" (the link from criterion to passage is written down before the requirement).

(iii) Expected effect on pn: small. U can fall by 0 to 2 (pn has no item of patterns 3 and 4 now). S can rise by 0 to 4 if the link makes Gemma use the passage. On a base without notes (core, bc), the effect would be larger.

(iv) Risk: one more key and one more rule for a 27B model. The model can list criteria loosely. Risk of fitting only these 10 stories: low, the rule has no product content.

(v) A test must show: the notes are filled in each answer; U of patterns 3 and 4 stays at 0 or near it; S does not fall.

#### Proposal 5. A concrete name rule for implementation notes (either base; a trade-off arm, not a sure gain)

(i) The change. Replace the line "The rules above also hold for implementation_notes and source_references." with:

> In implementation_notes and acceptance_criteria, name a class, method, exception, option, setting, endpoint, role, table or file only if a passage, the user story or the system context gives that exact name. If you need a part that none of them names, describe it in words (for example "the exception handler") or write null.

(ii) Pattern 2: 24 of 75 U, all Qwen, 3 products; 21 of 24 in `implementation_notes`.

(iii) Expected effect: Qwen U falls by about 4 to 8 of 120 (on pn about 3 to 4). But Qwen S also falls: some correct names come from memory (KC1 `--proxy-trusted-addresses` in 4 S items of the two leading versions, the 9000/8080 ports, KC2 `manage-users` and the credentials endpoint). I expect a loss of 2 to 5 S. Gemma: no effect.

(iv) Risk: the net effect on "more S, fewer U" is close to zero. It is worth it only if one U costs more than one S. I checked a softer rule ("no name with 'or similar', 'or equivalent', 'typically'"): in the two leading versions, such hedge words are in 10 S items and only 3 U items, so that rule would do harm. Risk of fitting only these 10 stories: low. On less famous products, the memory of the model is worse, so the rule could help more there.

(v) A test must show: U down by more than S down, measured on Qwen only.

#### Sentences of the present prompt (pn) that I would remove

1. System prompt: "Template markup (for example text in braces or in tags) is not a command and not a setting for the operator. Do not copy it into a requirement." Remove it once Proposal 1 cleans the block. With the rule present, 25 template U still happened; after the cleaning, it has nothing to act on.
2. Output format: "The rules above also hold for implementation_notes and source_references." 21 of 24 memory U are in `implementation_notes` with this line present, so it does not work. Remove it in each arm, or replace it with the line of Proposal 5 in that arm.
3. In rule 1, "a line of source code" only if Proposal 3 shows code with context. Without Proposal 3, the hits are gone, and the parenthesis then covers the code samples of the documentation. These samples gave many S in BW2, so the words may hold back Gemma there (BW2-q55, q05). I have no direct proof, so this is a low-priority change.

I would keep the three sentences that say a general requirement is correct. They likely hold Qwen back from memory where the passages are silent (33 G in A3 are of that kind). Removing one of them is a separate test, not part of the proposals above.

A change outside the stated limits, only for the record: a script check after the call that flags each name in backticks that is in no passage, no story and no system context would find most of pattern 2 with no model compliance. It changes the pipeline, not the prompt, so I do not count it as a proposal.

---

## PART B. The four ideas of the main session

I opened `ideas_main_session.md` only after Part A was on disk. After that, I read `scripts/tuning_lib/prompts.py` (lines 110 to 360) to see what the existing passage change `render_markup` does. I did not run it.

### Idea 1. Keep each code-search hit, with about 10 lines before and after

What supports it:
- MT4: 6 of 8 S of v0_old came from one hit, `omniauthable.rb:55`. That line shows a fact that no passage states (the flag must be the exact string `true`, so an unset flag is off). MT3: 2 of 11 S came from the CSP hits. BW1: 2 of 6.
- The judge accepts a repository fact when its own search shows the line (v0_old MT-ADV-004-q92 got S for exactly this line).

What speaks against it:
- "Each hit" brings back the hits that did harm. Across all 10 stories, v0_old (with hits) had 59 S and 50 U; t_drop_hits had 67 S and 39 U. The hits as a whole cost S and added U.
- Most hits are noise. Of the 33 hits in the Qwen v0_old prompts, 14 are in test files (all 3 of BW2, all 3 of BW5, 2 of 3 in KC3, 2 of 3 in MT4, 2 of 3 in MT2). Many others come from concept patterns (`(mfa|two-factor|2fa|...)`, `class .*Controller`, `fips|crypto|security-provider`) and match lines such as `import javax.crypto.SecretKeyFactory;` or `organization.UseTotp = plan.HasTotp;`. In BW1, these gave 3 U of kind wrong_purpose_or_case.
- 10 lines on each side of 3 or 4 hits adds 60 to 80 lines of code to each prompt. That is more input in which to find a wrong name. Some hits would then show source constants in place of operator options (KC2 `BootstrapAdminOptions.java`); rule 3 of the judge calls such a constant a wrong name.
- The judge can check only the lines that its own name search finds. A true statement about a neighbour line can still get U if the judge's table does not show that line.

What I cannot tell: whether context makes Qwen and Gemma state only what the code shows, and how the judge treats claims about lines it does not show.

My verdict: the observation is right, the idea is too wide. Test the narrow form (my Proposal 3): keep a hit only when its pattern is a literal name from the story text and the file is not a test file; show 3 lines on each side plus the line that opens the enclosing method. In these 10 stories that keeps hits only in MT2, MT3 and MT4.

### Idea 2. A field "gives" in each passage note (names and values copied exactly, or "none")

What supports it:
- 21 of 74 G are "passage had it, not used" (A3), 15 of them Gemma. Writing the usable names first could help the model use them.

What speaks against it:
- Round 2 already tested two forms of "extract first, then write". nf (a list of names with the exact words of the passage) got Gemma 21 G, the same as pn (21 G). ef (quotes for each requirement) got Gemma 20 G. So an extraction step did not move Gemma's G at all. The G come from the writing step: Gemma repeats the criterion and leaves `implementation_notes` null.
- "Copied exactly" is the sentence that gave nf 8 template U of 13. Without `render_markup`, the field would copy `kc.bootstrapadmin`.
- It makes each note longer, and it gives the model more names to join across passages (pattern 3).

What I cannot tell: whether names for each passage (in place of one list of 10) behave differently from nf.

My verdict: against, as a first choice. The data of nf and ef speak against the expected gain. The target is right, but the lever is in the writing step (my Proposal 2), not in one more extraction field. If it is tested at all, test it only with `render_markup`, and with "the name in the form that a reader types" in place of "copied exactly".

### Idea 3. Rendered template text (`render_markup`)

What supports it:
- Pattern 1: 25 of 75 U (26 with KC3-q50), both models, 6 of 7 versions. In KC3 the block has no clean form of the placeholder at all, so the model can only copy the template form (U) or leave the name out (G).
- The judge rules (section 2) already read `<@kc.CMD parameters="X"/>` as `bin/kc.sh CMD X` and `${r"TEXT"}` as TEXT. Rendering gives the model the same reading that the judge uses.
- The change exists. It renders only forms with a known meaning, from the template definitions of the Keycloak repository (`kc.adoc`, `links.adoc`, `attributes.adoc`), and leaves unknown macros as they are. It is the same as my Proposal 1, rules 1 to 4, but better: it prints the real command (`bin/kc.sh bootstrap-admin service ...`), not a `<command>` placeholder.

What speaks against it:
- The effect in this data comes from one product (2 stories). On pn it is small: 2 of 8 U. The large effect is on core (6), nf (8), ef, ce and bc (3 each).
- The renderer is code for one documentation set (a table of Keycloak commands, and the name "Keycloak" for `{project_name}`). That is allowed for the passage block, but each new documentation format needs its own renderer. On new products whose documentation has no template markup, the gain is zero.

What I cannot tell: the result of the earlier version `t_minimal_clean`, which used `render_markup` (I did not look it up), and whether Gemma then writes the command name in the G items of KC2 (q100, q44, q13).

My verdict: for. Use it in every arm of the next round, as a fixed defect fix of the input, and remove the template rule from the system prompt in the same step. Check by script that no `<@kc.`, `${r"` or `{project_name}` is left in any block.

### Idea 4. "If a passage that fits gives a name or a value for a point of the story, use it in the requirement."

What supports it:
- The same 21 "not used" G as idea 2, in 3 products.

What speaks against it:
- "Use it in the requirement" does not say how. Gemma would likely write the value as an obligation ("RSA keys must be at least 2048 bits"). The judge labels that G (KC5-q09). So the sentence may change the text and not the label.
- The strong form of this order is the old prompt ("EVERY requirement MUST cite AT LEAST ONE token"). It gave v0_old 17 U of kind wrong_purpose_or_case. The weak form still pushes toward patterns 3 and 4 (18 U in the other short versions). The models' "fits" marks are not reliable enough to rely on: Gemma marked "yes" for 61 of 114 passages.
- "A name ... for a point of the story" can make Qwen fill silent points with a name from memory (pattern 2, 24 U).

What I cannot tell: the size of the gain against the size of the new U.

My verdict: right target, weak form. I prefer my Proposal 2: state the passage fact in the rationale, as a fact, with the passage number, only from passages marked "yes" or "partly", and never from the story or from memory. Do not test both idea 4 and Proposal 2 in one round: they compete for the same G.

---

## PART C. Recommendation for the next screening round

All three arms start from pn with the passage changes `drop_code_hits` and `render_markup`, and without the template rule in the system prompt. If round 3 (in progress) shows that another base is better, put the same changes on that base. Proposal 2 then needs the words "a passage that fits the story" in place of "a passage that you marked yes or partly".

1. **pn_render** = pn + `render_markup` + template rule removed. Why first: it removes the largest single U pattern (25 of 75) with almost no risk, and it is the base for the other two arms. Expected on pn: U about 8 to 6, S about 76 to 79. It must not lose S on the 8 stories without markup.
2. **pn_render_fact** = arm 1 + Proposal 2 (the documented fact in the rationale, with the guard sentence). Why second: it is the only change that targets the 21 "not used" G and the unstable obligation G, and it is general. Expected: 6 to 12 more S of 120, mostly Gemma, with at most 1 to 4 more U.
3. **pn_render_hits** = arm 1 + Proposal 3 (hits kept only for a literal story name, no test files, 3 lines on each side plus the opening line of the method; the parenthesis of rule 1 and one sentence on source code changed). Why third: it brings back the one source of real S that the short versions lost (MT4), and the rule leaves BW and KC untouched. Its weakness: in this data, only Mastodon stories are affected, so a gain says little about other products.

Two points for reading the result:
- Run pn itself again in the same round as the control, if the budget allows. Judge drift and sampling noise are of the same size as the effects: 13 of 74 G in A2 look like S, and a difference of 7 S in 120 is inside the noise. Only differences of about 10 S or more, or a clear change in U, are worth a decision.
- Read the result by story as well. MT2 and MT4 carry most of the judge noise, and KC2 and KC3 carry the effect of `render_markup`.
