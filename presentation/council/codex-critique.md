**Use P3 as the base for the merged deck.** It best distinguishes the observed specificity result from unestablished correctness and generalisation claims. Borrow P2’s delivery buffer and prompt-comparison design, and P1’s engineering detail and scope ledger.

I reviewed all three anonymously against the same evidence snapshot. No files were created or modified.

References below use **EP** for [the evidence pack](</Users/georgeg/Documents/Uni Docs/Thesis/presentation/evidence_pack.md>) and **Brief** for [the design brief](</Users/georgeg/Documents/Uni Docs/Thesis/presentation/council/BRIEF.md>). Proposal line references refer to [P1](</Users/georgeg/Documents/Uni Docs/Thesis/presentation/council/review/P1.md>), [P2](</Users/georgeg/Documents/Uni Docs/Thesis/presentation/council/review/P2.md>) and [P3](</Users/georgeg/Documents/Uni Docs/Thesis/presentation/council/review/P3.md>). Scores, timings and word-count calculations are review judgements or design specifications, not experimental results.

**1. Scores**

| Criterion | P1 | P2 | P3 |
|---|---|---|---|
| **Evidence fidelity** | **4/10.** Many correct figures, but unverified smoke numbers, unsupported causal claims and overinterpretations compromise the account. | **6/10.** Mostly accurate tables, but reverses the null result in one takeaway and overclaims contamination resistance and Study 2’s reach. | **9/10.** Consistently bounded claims and correct result labels; the probe eligibility example needs correction. |
| **Narrative strength** | **6/10.** Clear acts, but extensive forensics and F1 detail delay the strongest surviving finding. | **7/10.** Strong audit reveal and coherent progression; too many dense explanations compete with the central argument. | **9/10.** Concrete opening, clear evidence boundaries and a conclusion that survives pending or null validation. |
| **Technical depth for the committee** | **8/10.** Rich architecture, retrieval and statistical detail, although some explanations exceed what was demonstrated. | **8/10.** Strong prompt anatomy, complete statistical series and useful worked examples; several interpretations need repair. | **8/10.** Best treatment of measurement and inference; needs a more detailed architecture/model-role backup. |
| **Honesty about limitations** | **5/10.** Names the major limitations, then sometimes cancels them with “proves,” “suffices,” “defeats” and completed-work language. | **7/10.** Good disclosure of scope, AI review and the statistical-axis change; contamination and future validation remain overstated. | **9/10.** Keeps title, calibration, contamination, small samples and authorship limits attached to the claims they constrain. |
| **Committee-question coverage** | **7/10.** Broad hostile-question coverage, but several prepared answers would create additional vulnerabilities. | **8/10.** Comprehensive questions and useful backup routing; answers need tighter claims about power and contamination. | **9/10.** Direct, defensible answers, including baseline terminology, ASVS mapping and null interpretation. |
| **Buildability as 16:9 slides** | **3/10.** Small typography, incompatible vertical dimensions and overloaded result tables require substantial redesign. | **5/10.** Exact chart data help construction, but several slides are effectively appendix pages. | **8/10.** Mostly readable compositions with clear visual instructions; a few reporting and backup details remain unfinished. |
| **Timing realism for 20 minutes** | **3/10.** Allocates the full limit without reserve; two hard-slide scripts exceed the claimed pace and slide density adds pressure. | **5/10.** Explicit reserve is valuable, but the sample scripts substantially exceed the stated speaking rate. | **8/10.** Concise notes and deliberate hard-slide pacing are credible; an explicit shared reserve would improve reliability. |

**2. Factual errors, unsupported interpretations and rule violations**

I group repeated instances of the same problem rather than treating each repetition as a separate discovery.

All three correctly use **92.2–100%**, rather than the superseded **97–100%**, and explicitly identify the approximately **920-requirement read as Claude’s AI review**. None should be accused of making those particular mistakes. All also meet the requested main-slide and backup-slide count ranges and provide three full scripts within the character limit. [EP §4.5–4.6, §7.6–7.7; Brief:31,38–39]

**Problems shared by P1 and P2**

1. **The source-file count is stale.** P1:75 says “`32 .py files`”; P2:60 says “`32 files`.” The verified count is **33 Python source files**. This is explicitly corrected in the pack. **Authority:** EP §3.1; §18.2, correction 3.

2. **The central claim exceeds the measured result.** P1:49 says documentation helps “**only when answers live outside pretraining**”; P1:401 says the probe tests “**without pretraining leakage**”; P1:468 says the evaluation “**defeats it**.” P2:21 says knowledge “**exists nowhere but in that documentation**”; P2:240 calls the probe and fact-sheet outcome “**immune**” to contamination. The probe measures observed identifier use after prompt subtraction. It does not establish what was absent from training, and the renamed-identifier control remains optional and unperformed. The nonzero all-run baseline also matters. **Authority:** EP §7.8, §8.3–8.6, §10.2, §12.

3. **Generic adequacy becomes an unsupported deployment conclusion.** P1:329 says “**Generic OWASP story → Zero-shot local LLM suffices**.” P2:111 says “**documentation does not make requirements better in general**.” Neither sufficiency nor general absence of benefit was established. The baseline also contains examples, so “parametric memory alone” and “without any help” in their core messages are inaccurate descriptions of the experimental input. **Authority:** EP §3.2, §7.8, §11–12. Say that the existing evaluation did not establish a general correctness advantage.

4. **Study 2 does not remove all probe limitations.** P1:407 promises “**Closing those exact four gaps**”; P2:192 says “**remove each of those four limits**.” Study 2 adds projects and a planned human check, but retains two models, five stories per project and author/assistant-created cases. It mitigates some limitations; it does not eliminate limited diversity or researcher selection. **Authority:** EP §8.6, §10.1–10.2, §12.

5. **A superseded Bitwarden example is overextended to the final results.** P1:173 connects “**Retrieving repo code + docs yields 6 thorough controls**” directly to \(d_z=-2.36\). P2:166 calls “**six good requirements against five**” the “**whole mechanism behind the three bitwarden negatives**.” The five-versus-six worked example comes from the **qwen3 pure-documentation bug cell**, which had no code chunks. It cannot establish that exact mechanism for all three path-fixed negative cells. The supported conclusion is that extra unmatched requirements **can** impose a precision penalty. **Authority:** EP §7.2, §7.4; `CROSS_FAMILY_QUALITATIVE_READ_2026-05-22.md:62–70`.

6. **The stated F1 range excludes actual cells.** P1:168 and P2:87 use “**0.02–0.16**” as the experiment’s dynamic range. That wording survives in an older qualitative summary, but the authoritative path-fixed table includes **0.000** and **0.005**. Its rounded cell means extend from **0.000 to 0.150**. Do not present the older summary as the observed range of the final table. **Authority:** EP §7.2, particularly the GitLab, Mattermost and Bitwarden rows.

7. **The substantive result sequence leads with F1 despite the brief’s instruction.** P1 presents the F1 matrix and its explanation on S08–S09 before the content evidence on S10. P2 does the same on S12–S13 before S14. An earlier evaluation-methods slide does not fully repair that emphasis. Put the content evidence first, with its limitations, and identify F1 as the secondary layer. P1 should also state the chapter’s per-run-primary convention explicitly on its main F1 slide, rather than principally explaining it in backup. **Authority:** Brief:22; EP §7.5; §17, correction 17.

8. **Future completion is sometimes narrated as an established event.** P1:476 says all stories “**were frozen … before running**”; P1:373 and :500 say George “**performed blinded human labelling**” or was “**conducting the human review**.” P2:242 says the new cases were “**reviewed by me … before the freeze**.” At the snapshot, Keycloak and Bitwarden remained drafts and no human correctness review existed. Their assumption of completion before the defence is permissible, but these sentences need explicit completion gates; they are not current evidence. **Authority:** EP §10.1, §10.3, §4.6.

**Additional P1 findings**

1. **Incorrect ablation arithmetic and unit of analysis.** “**20 ideas × 5 projects × 8 stories = 40 cells**” at P1:120 is false. Forty is the number of project–story combinations, not that entire product. Moreover, the generation-wrapper phase used a different subset. **Authority:** EP §6.1, §6.4.

2. **Incorrect selection chronology.** S06 claims the ablation selected the configuration “**after corpus enrichment**” (P1:117). The ranking preceded enrichment, and the full ranking was never repeated on the enriched corpora. **Authority:** EP §6.6–6.8.

3. **An invented similarity band.** The chart specifies an “**off-topic zone (<0.25)**” (P1:113). No verified cutoff of 0.25 is provided. The pack specifically instructs the deck to show observed similarities instead of generalised band labels. Likewise, saying the embeddings “**peak around 0.48–0.62**” generalises a validation snapshot. **Authority:** EP §5.3; §17, correction 22.

4. **Prompt-length causation is overstated.** “**shifted prompt length just enough … to lock Qwen-three**” (P1:389; also :97) describes a mechanism that was not isolated experimentally. The audit establishes a different prompt and reproducible threshold crossings, not a controlled causal effect of length rather than wording or other prompt structure. **Authority:** EP §5.2–5.4; `AUDIT:114–117`.

5. **The displayed precision equation is not the implemented equation.** “**Precision = TP / (TP + Valid Extra RAG Controls)**” (P1:175) replaces all false positives with one illustrative subset. Use \(TP/(TP+FP)\), then explain that unmatched valid extras may enter FP. **Authority:** EP §3.2, §4.3, §15.

6. **A measured text pair is changed inside a quotation.** The script associates 0.806 with “**Enforce Proof Key for Code Exchange for Public Clients**” (P1:396). The measured string was “**Enforce PKCE for Public Clients**.” Expanding the acronym orally is fine, but separate the definition from the exact text whose embedding was scored. **Authority:** EP §5.6; `AUDIT:78–85`.

7. **One diagnostic becomes a population claim.** “**generators cited only 33% of retrieved tokens**” (P1:224) generalises one CAS-story observation under qwen3. Its body gives the narrower evidence, but the headline must do so too. **Authority:** EP §8.5.

8. **Pending result headlines assume favourable outcomes.** S14 already says “**Documentation grounds identifiers across 3 projects**” (P1:238); S15 says “**RAG increases supported project-specific constraints**” (P1:258). Blank magnitudes do not make those directions neutral. Both documentation and extraction contrasts, and the human labels, remain unknown. **Authority:** Brief:23; EP §10.2–10.4.

9. **A null is interpreted as equivalence and sufficiency.** “**it proves standard hybrid RAG … suffices**” (P1:484), “**a null cleanly proves**” (P1:514), and “**the May lift was wholly artefactual**” following a null/negative C−B (P1:255) are unsupported. A small null comparison does not prove equivalence, sufficiency or the exact decomposition of an earlier confounded effect. Say “this study did not establish an additional benefit.” **Authority:** EP §10.2, §12.

10. **Explicitly unverified smoke figures are used as evidence.** P1:440 cites “**4,772 chars in Study 2’s Mastodon manifest**”; P1:488 uses “**~5.5K-token targeted retrieval**.” Those derive from the smoke figures expressly marked **UNVERIFIED**, which must not appear on slides. The former is also misattributed to the manifest. **Authority:** EP §10.3; §18.3.

11. **The cost claim adds an unmeasured latency advantage.** “**roughly an order-of-magnitude lower token and latency cost**” (P1:488) is not an observed result. The pre-registration predicts a token relationship; it does not establish either cost outcome, and it does not supply that latency ratio. **Authority:** EP §10.2–10.4.

12. **May archival is described as more complete than it was.** “**every post-audit run archives the exact rendered prompt**” (P1:440) is unsupported. The documented May archive stores generated requirements, retrieval context, match decisions and metrics. Study 2 explicitly adds the full non-documentation prompt. **Authority:** EP §3.2, §5.4, §10.2; `evaluation/multi_run.py:585–598`; `generation/schemas.py:103–122`.

13. **Retry count and manifest value are wrong.** “**json_mode = none, 3 retries**” (P1:368; also :253) should describe **prompt-only JSON handling with up to three attempts**, not three additional retries. The manifest records a descriptive prompt-only value, not the literal value `none`. **Authority:** EP §3.2, §10.1; `scripts/run_study2.py:250`.

14. **Corpus snapshots and enrichment status are blurred.** “**5 enriched OSS corpora**” (P1:324) incorrectly includes Bitwarden, whose enrichment was skipped. B02’s “**audit-time vs post-enrichment**” table uses Mastodon’s **248** chunks (P1:343), which is a **Study 2 ingest** count, not a verified cross-family enrichment count. Label every snapshot. **Authority:** EP §4.1, §6.7, §12.

15. **Unsupported model-size and date specifications enter the slide text.** “**4 24B–30B local families**” (P1:300) is not established for the full listed generator set, including `qwen3.6:latest`. “**November 2026**” as the title-slide date (P1:55) is not a verified defence date. Use the documented model tags and a defence-date placeholder. **Authority:** EP §2.1, §3.3, §7.1; Brief:8.

16. **Reasons for deviations are invented.** “**eliminated framework opacity**” (P1:300) and threat modelling being “**deliberately left unprompted when rebuilding retrieval validity took priority**” (P1:306) are not recorded decisions in the cited evidence. The pack establishes the deviation and the required scope-out, not those retrospective motivations. **Authority:** EP §2.1–2.3.

17. **Human agreement is presented as calibration.** “**Calibrated Slice in Study 2 ([κ = __])**” (P1:285) is misleading. Agreement between the planned human reviewers is not automatic calibration of the existing content judge, and κ is not a correctness score. **Authority:** EP §4.6, §10.2.

18. **The superseded lift appears more than once.** It appears on S07 as “**+16 / +18 pp**” (P1:133) and again in the prepared question at P1:479. The brief permits at most one appearance. Explain the confound elsewhere without repeating the lift. **Authority:** Brief:21; EP §9.3, §13.

19. **The proposed complete ablation table promises unavailable common measures.** B02 requests all ideas with “**top-1 /40, P@k strict, P@k lenient, runtime/latency**” (P1:343). Those measures do not exist uniformly across all phases; generation wrappers have success/count/time evidence. Use phase-specific tables or explicit “not measured” entries. **Authority:** EP §6.3–6.4, §6.8; §17, correction 29.

20. **Freezing retrieval does not establish May–November comparability.** P1:492 says it kept the probe and Study 2 “**strictly comparable**.” That conflicts with the correctly stated restriction elsewhere in P1: models and runtime handling changed, so Study 2 is not numerically comparable with May. **Authority:** EP §10.5, §12.

21. **Two smaller citation/count errors remain.** P1:13 cites “**EP §17 #48**” for unknown supervisor awareness; item 48 concerns log ordering. Use EP §5.8 or §18.3. B01 calls the optional demonstration a “**3-story qualitative demo**” (P1:338); the pack describes approximately five probe stories and three illustrative examples. **Authority:** EP §2.1, §17, §18.3.

22. **The signature-moment rationale makes an unsupported field-wide claim.** “**silently afflicts published LLM papers everywhere**” (P1:536) is not evidence supplied by this thesis. Present it as a demonstrated failure mode in this pipeline. **Authority:** EP §5.8, §11; Brief:14.

**Additional P2 findings**

1. **The takeaway reverses the result.** “**F1 is null in 0 of 20 cells**” (P2:25) means no cells were null. The intended claim is **0 of 20 cells significant on the per-story test**. **Authority:** EP §7.3; §17, correction 2.

2. **Nonsignificance becomes no movement.** “**documentation moves F1 in 0 of 20 cells on the per-story test**” (P2:86) is false wording. The table contains numerical differences; the test detected no significant differences on that axis. **Authority:** EP §7.2–7.3.

3. **The dataset headline implies unsupported real-world story provenance.** “**Five real open-source projects … not synthetic stories**” (P2:65) conflates real project corpora with independently observed user stories. The cases and reference requirements were curated, and the probe was author-written. State the origin of the documentation separately from case construction. **Authority:** EP §4.2, §8.6, §12.

4. **A corpus-specific failure becomes a universal embedding limit.** “**a cosine threshold this embedding model never reaches**” (P2:77; also :228) overstates the evidence. The threshold rejected the observed queries in this pipeline; the pack does not say the model can never produce a cosine above it. **Authority:** EP §5.3.

5. **A fallback is incorrectly treated as proof of malfunction.** “**any 41 means retrieval is broken**” (P2:124) directly contradicts the valid empty retrievals for unrelated queries and the sparse Mastodon corpus. The invariant should detect unexpected or systematic fallback use, not prohibit legitimate abstention. **Authority:** EP §5.7.

6. **The probe script incorrectly classifies a prompt-supplied username format.** After naming “**the at-uid-at-domain username format**,” P2:178 says “**None of those names are in the story**.” The acceptance criteria explicitly contain `@uid@domain`, and the analyzer includes acceptance criteria when finding prompt terms. This particular confusion is also present in the pack’s prose example; the cited source resolves it. **Authority:** `coded_project/real_test_cases/mastodon_adversarial/user_stories.json:13`; `scripts/analyze_adversarial_probe.py:40–45`.

7. **A partial match is called a non-match.** P2:168 says the matcher calls the PKCE pair “**a non-match**” at 0.806. Its classification is **PARTIAL**, with zero true-positive credit. Those are distinct implementation categories. **Authority:** EP §3.2, §5.6.

8. **Template length becomes exemplar-block length.** “**lost the 124-line exemplar block**” (P2:108) is inaccurate. The **whole idea-15 zero-shot template** had 124 lines; the drifted template had 24. **Authority:** EP §9.3–9.4.

9. **The result branches still assume success.** The supposedly positive branch is triggered by “**C − B ≠ 0**” but says extraction “**added**” an improvement (P2:105); nonzero includes negative values. Both branches also begin “**Documentation raised citation**.” Provide neutral branches for positive, negative, mixed and unresolved documentation contrasts. Filling a preregistered table should not automatically promote the substantive claim to “ESTABLISHED.” **Authority:** Brief:23; EP §10.2–10.4.

10. **The audit reveal deliberately withholds the status label.** S07’s purpose is to “**let the committee believe a result before it is dismantled**” (P2:72), while showing “STRONG +” without an explicit withdrawn/superseded label. The audit story may use these numbers, but their status must remain visible from the first frame. The reveal should concern the missing retrieval payload, not whether the speaker was presenting valid findings. **Authority:** Brief:20; EP §5.5, §13.

11. **The clock-recovery instruction can arrive too late.** P2:43 says that if a checkpoint is missed, S05 and S14 become one-sentence slides. By the S16 checkpoint, both have already been delivered. Assign prospective cuts at each checkpoint. This is a timing-plan defect rather than an empirical error. **Authority:** P2:43 and the slide order; Brief:8.

**P3 findings**

1. **Its probe eligibility illustration uses an identifier outside the fixed vocabulary.** M12 labels `/api/v1/follows/synchronize` an “**Eligibility example**” and calls the diagram an “**eligibility illustration**” (P3:375–381). That endpoint is documented, but it is **not in the original analyzer’s 19-string `DOC_TERMS` list**. It works as M02’s motivation example, not as an example of a counted eligible probe term. Replace it with `CAS_UID_KEY` or `CAS_CA_PATH`, while retaining the prompt-supplied contrast. **Authority:** EP §4.3, §8.1–8.2; `scripts/analyze_adversarial_probe.py:18–27`.

2. **The dataset-deviation disclosure lacks its reason.** B08 says “**Real project corpora replaced the registered recipe**” (P3:889), but does not explain why, and its scope ledger omits the registered model/framework changes. The pack specifically calls for stating the dataset deviation with reasons. Add the need for real project documentation corpora and list the model/framework deviation in backup. **Authority:** EP §2.3. This is an omission, not a false result.

**Reporting and format gaps**

- **None explicitly reserves Study 2’s secondary Mastodon F1 output.** P1 promises “**exact pre-registered outputs**” on S14; P2 promises to “**report Study 2 whatever it says**”; P3 B07 says “**Human review and secondary judge results reported separately**.” The reserved report should also include the specified secondary F1 for the five Mastodon stories with ground truth. P1 additionally lacks contrast p-values and observed pair/nonzero counts in its main result template; P2 lacks the supported-count and reduced-sample reporting fields. These can be backups, but should not disappear. **Authority:** EP §10.4; Brief:23.

- **P1’s vertical dimensions do not fit its canvas.** “**96px outer margins**” plus zones of “**130px**,” “**790px**” and “**52px**” (P1:427) require **1,164 pixels** if the margins apply vertically, exceeding 1,080. Its S14 also combines a nine-column table with a six-cell plot. P2 S18 similarly combines six arm panels, contrasts, human review and diagnostics. Both conflict with the brief’s minimal text and one-idea requirement. **Authority:** Brief:29,38; P1:244–254,427; P2:105.

- **Some headlines are not assertions.** P2 explicitly specifies “**Title (no assertion)**” and closes with “**Contributions, limits, and what comes next**.” P1 ends with the imperative “**Use local RAG …**.” Add an evidence-based assertion while preserving the registered titles as formal title text. **Authority:** Brief:29.

- **First-use acronym discipline is incomplete in P1 and P2.** P1 uses OWASP on its opening visual before its later definition and introduces terms such as CE, TOC, JSON and STRIDE without complete first-use treatment. P2 introduces JSON and the TOTP/MIME/UUID exemplars without expansion, and delays OIDC despite its earlier appearance. Their promises to define every acronym are not fulfilled by the supplied content. **Authority:** Brief:9; P1:16,57,123–126,328; P2:60,63,78,221.

- **Their visual rules contradict their own chart specifications.** P1 says uncalibrated items “**can never wear Teal**” (P1:429), yet uses its RAG colour for the uncalibrated judge plot. P2 says “**Axes start at 0**” while specifying a 0.90–1.00 relevance plot, and “**At most one build**” while describing a two-click reveal. These are resolvable specification conflicts: define colour as treatment identity and state when a labelled zoomed axis is appropriate. **Authority:** P1:189,428–429; P2:93,217–219,269.

- **The backup specifications are uneven.** P1’s backups generally omit explicit speaker key points; several P2 backups are inventories rather than complete purpose/visual/speaker-point specifications. P3 is substantially more complete. **Authority:** Brief:38.

The timing evidence is particularly clear. Counts below use whitespace-separated words in the supplied spoken text; reading identifiers and decimal values aloud can take longer.

| Proposal | Three difficult scripts | Required pace | Assessment |
|---|---|---|---|
| **P1** | 191 / 177 / 187 words in 75 / 70 / 80 seconds | About 153 / 152 / 140 words/minute | Its claimed 174 / 162 / 185 counts and approximately 135-word pace understate the first two scripts. |
| **P2** | 200 / 195 / 228 words in 65 / 65 / 80 seconds | About 185 / 180 / 171 words/minute | All exceed its stated 140–150-word pace, before pauses and builds. |
| **P3** | 173 / 175 / 175 words in 90 / 85 / 90 seconds | About 115 / 124 / 117 words/minute | Leaves credible room for explanation and visual inspection. |

P1’s slide allocations sum to 20:00. P2’s content sums to 18:25, with 1:35 reserve. P3’s allocations sum to 20:00, but its complete supplied notes total approximately 1,849 words, making deliberate pauses feasible. The brief’s 4,000–7,000-word proposal target is an **aim**, so exceeding it is not itself a non-negotiable violation.

**Two source-level cautions**

These should be corrected without treating faithful repetition of the pack as invented evidence:

- P2:233 says “**Eight stories cannot reach p < 0.05 unless all eight agree**”; P1’s S08 explanation suggests the same. This is inherited from EP §16 Q8, but it confuses the minimum attainable p-value with the significance threshold. All signs agreeing produces the minimum; it is not necessary for significance. Exact enumeration with eight untied nonzero differences and only the smallest rank opposing gives \(p=4/256=0.015625\). Keep the verified floors; remove the universal “all eight” claim.
- P1:214 and P2:180 describe exclusion from **any/all story prompts**. The original cited analyzer subtracts terms from the **corresponding story’s title, narrative and acceptance criteria**, then unions eligible output terms across stories. Use that operational wording unless a different recount implementation is explicitly identified. This does not justify changing the published counts. **Authority:** `scripts/analyze_adversarial_probe.py:40–45,64–82`.

**3. Five ideas from each proposal to retain**

**From P1**

1. **The architecture with explicit model roles.** It helps the committee distinguish retrieval, generation and judging rather than hearing “an LLM pipeline” as a single opaque component.
2. **The observed-similarity number line.** Showing real hits below the old threshold explains the audit mechanically. Remove the invented off-topic band.
3. **The corpus-enrichment comparison.** It makes documentation adequacy a visible experimental condition, rather than treating retrieval tuning as the whole method.
4. **The worked matching/precision example.** Concrete text and accounting explain why F1 cannot carry the security-quality claim. Use a post-audit example and the correct formula.
5. **The registered-versus-delivered ledger.** It provides an accountable way to discuss threat modelling, hallucination measurement, expert validation, datasets and models.

**From P2**

1. **An explicit delivery reserve and clock checkpoints.** Retain the idea, with cuts assigned to slides still ahead.
2. **The reveal of the actual retrieval payload.** This is memorable evidence. Keep its withdrawn status visible throughout.
3. **The side-by-side prompt anatomy.** Showing shared examples and the differing project-information block makes the comparison understandable quickly.
4. **Stable arm colours and literal-token typography.** Grey/blue should identify conditions, while monospace distinguishes actual system strings from explanatory prose.
5. **Questions mapped to concrete backups.** The committee should be able to move from a challenge to a relevant table or reproducer immediately.

**From P3**

1. **The narrow core claim.** Increased identifier use is defensible; improved correctness remains open.
2. **The documented endpoint as the opening motivation.** It distinguishes a generic security concern from a project-specific detail without pretending to show an experimental output.
3. **Separate evidence layers.** Relevance, reference matching, identifier use and correctness must retain separate interpretations.
4. **The all-run probe chart and explicit aggregation.** “Union across stories, mean across runs” prevents denominator confusion and preserves the small nonzero baseline.
5. **Neutral Study 2 placeholders and restrained null wording.** The defence remains coherent for positive, negative, mixed or unavailable results.

**4. Recommended merged design**

The core message should be:

> **In a focused Mastodon probe, project documentation increased project-identifier use in generated security requirements; the thesis does not yet establish improved security correctness or broad generalisation.**

Use P3’s first-person voice and evidence boundaries. Bring P1’s engineering detail into one clear architecture slide and backups. Use P2’s pacing discipline.

| Act | Slides | Purpose | Budget |
|---|---|---|---:|
| **I. Question and comparison** | 1–5 | Motivate project-specific knowledge, state the research questions and explain the experimental arms | **4:00** |
| **II. Establish valid document access** | 6–8 | Explain the audit, recovery checks and corpus preparation | **3:00** |
| **III. What the evidence establishes** | 9–13 | Present content evidence, secondary F1 and the focused probe | **6:00** |
| **IV. Controlled validation** | 14–17 | Explain extraction, frozen passages, pending contrasts and human review | **4:00** |
| **V. Answers and accountability** | 18–20 | Answer ΕΕ1–ΕΕ3, disclose scope and close | **2:00** |
| **Shared delivery reserve** | Throughout | Pauses, builds, transitions and recovery from minor delays | **1:00** |
| **Total** | **20 main slides** | | **20:00** |

The scripted content therefore targets 19 minutes. Rehearse with the reserve distributed across the talk.

| # | Main-slide assertion headline | Time | Essential content and evidence |
|---|---|---:|---|
| 1 | **SecReqGen evaluates when project documentation changes security requirements** | 0:25 | Registered Greek and English titles, identity, logo placeholder and acronym expansions. EP §2.1. |
| 2 | **A project endpoint requires different evidence from a generic security concern** | 0:40 | Follower-synchronisation motivation, explicitly labelled a documentation example. EP §8.2. |
| 3 | **Recall, hallucination reduction and specificity require separate evidence** | 0:45 | ΕΕ1–ΕΕ3; state immediately that threat modelling was not implemented. EP §2.2–2.3. |
| 4 | **Both arms share examples; retrieved project material is the experimental difference** | 1:20 | Pipeline, baseline branch, document/code inputs and generator–agent–judge roles. EP §3.2–3.3. |
| 5 | **Ten repeats still examine the same eight stories per project** | 0:50 | Five projects, four generators, forty stories; distinguish runs from cases. EP §4.2–4.4, §7.1. |
| 6 | **All 1,278 inspected retrievals contained only the fallback** | 1:20 | Exact string, count, old threshold and withdrawal. No pre-audit performance chart. EP §5.2–5.5. |
| 7 | **Recovery checks restored document access, with residual risks disclosed** | 0:50 | Threshold change, relevant and unrelated queries, tests and latent default. EP §5.6–5.7, §3.5. |
| 8 | **Corpus enrichment preceded the broad comparison; the ablation ranking remains exploratory** | 0:50 | GitLab and Mattermost file-count changes; selected configuration and ranking limitation. EP §6. |
| 9 | **Relevance, identifier use and reference matching answer different questions** | 1:15 | Evaluation-layer table and post-audit 0.84 username example. EP §4.3–4.6, §7.5. |
| 10 | **Neither automated review establishes a calibrated quality advantage** | 1:00 | Correct relevance range, run_001 scope, judge identity, AI-read attribution. EP §7.6–7.7. |
| 11 | **F1 changes direction across models and projects** | 1:05 | Simple sign matrix; per-run primary within secondary F1; original axis and multiplicity disclosure. EP §7.2–7.3, §12. |
| 12 | **Prompt subtraction removes echoed identifiers, not possible training familiarity** | 1:00 | Fixed vocabulary, corresponding-story subtraction and a genuinely eligible example. EP §8.1, §8.6. |
| 13 | **Documentation increased identifier use in five Mastodon stories** | 1:40 | All-run means, aggregation rule, first-run inset and correctness/generalisation boundary. EP §8.3–8.6. |
| 14 | **Extract-then-cite remains a hypothesis after the confounded pilot** | 0:45 | One-story utilisation diagnostic; mechanism; one superseded-pilot disclosure without lift values. EP §8.5, §9. |
| 15 | **Study 2 compares extraction using identical frozen passages** | 1:30 | A/B/C/D, primary C−B, secondary B−A and D−B, models, repeats and skipped Keycloak D. EP §10.1–10.2. |
| 16 | **Study 2’s contrasts remain pending and will be reported in either direction** | 1:00 | Six project–model rows; empty contrast fields; effect sizes, observed pairs and tests supplied alongside results. EP §10.4. |
| 17 | **Human correctness review is planned; agreement and arm rates remain pending** | 0:45 | Sixty items, planned reviewers, three labels, κ and single-reviewer fallback. EP §10.2. |
| 18 | **Specificity has exploratory support; recall and hallucination claims remain unresolved** | 0:50 | Explicit answer and strength for each registered question. EP §2.2. |
| 19 | **Delivered scope omits threat modelling and the registered expert validation** | 0:40 | Scope ledger, hallucination-field meaning and human/AI attribution. EP §2.3, §4.6. |
| 20 | **The contribution is an auditable evaluation with a bounded specificity finding** | 0:30 | Working pipeline, inspectable evidence and the measured finding. EP §11. |

On slide 16, retain **C−B as the primary contrast in both visual hierarchy and speech**. Do not let a favourable B−A result displace the preregistered primary question.

If Study 2 remains unfinished, present its design and pending status. If completed, replace placeholders only from the frozen analysis and separate human-review outputs. A null should be described as failure to establish an added benefit under this design, not equivalence.

Use ten backups:

1. **Audit reproducer and recovery boundary:** observed similarities, distance conversion, tests, legitimate fallbacks, count discrepancy and remaining engineering hazards. EP §5, §12.
2. **Architecture and experimental contracts:** exact model roles/tags, retrieval parameters, prompt parity, archival fields and ASVS category version. EP §3.
3. **Exploratory ablation:** selected counts with phase-specific metrics, enrichment chronology, uncalibrated judge and retained keyword expansion. EP §6.
4. **Complete authoritative F1 table:** path-fixed cells, both pairing axes, effect sizes and p-values. EP §7.2.
5. **Matching mechanics:** MATCH/PARTIAL/NO_MATCH, greedy matching, reference consumption and the misleading `hallucination_rate` field. EP §3.2, §4.3.
6. **Statistical limits:** cases versus repeats, post-hoc axis promotion, exact floors, multiplicity and no equivalence claim. EP §4.4, §12.
7. **Judges and human review:** distinct calibration tasks, AI-read scope, planned human labels/κ, and secondary judge/F1 reporting. EP §4.6, §7.6–7.7, §10.4.
8. **Probe provenance and contamination:** vocabulary, prompt subtraction, aggregation, author-created cases and optional renamed-identifier control. EP §8, §10.2.
9. **Full Study 2 reporting template:** arm fractions, supported/unsupported counts, contrasts, observed sample sizes, errors, measured tokens and latency, plus runtime and registration deviations. EP §10.4–10.5.
10. **Registered commitments and attribution:** title, expert validation, hallucination metric, dataset/model/framework deviations and responsibility for the work. EP §2.3, §4.6.

The **single signature moment** should be slide 6:

> Show the literal fallback string. Reveal “1,278 / 1,278 inspected retrievals.” Then reveal the observed relevant hit below the old threshold and the statement “Earlier RAG findings withdrawn.”

The spoken turning point is: **“The model still generated requirements, but the retrieval treatment was absent.”**

This gives the audit its force without temporarily presenting withdrawn results as valid findings. The later probe chart supplies the substantive payoff; it should not compete as a second theatrical climax.

**5. The three committee questions most likely to hurt—and the best answers**

**1. “Your title promises threat modelling, and your proposal promises hallucination measurement and expert validation. What did you actually deliver?”**

> “The implemented system generates security requirements. It does not perform threat modelling: the mapping field exists, but the prompts never request it and the outputs leave it empty. I disclose that scope deviation explicitly.
>
> “The existing `hallucination_rate` field measures reference non-matches, not fabrication, so I do not present it as the registered hallucination measure. The promised expert validation is also incomplete at this evidence snapshot. Study 2 plans a narrower blinded correctness check, which would not retrospectively fulfil every original commitment.
>
> “What I defend is the implemented local pipeline, the documented audit and evaluation, and exploratory evidence that document access increases project-identifier use in the Mastodon cases.”  
> **Evidence:** EP §2.1–2.3, §8.4, §11–12.

This answer should concede the omissions before explaining the contribution. Do not invent a historical reason for each deviation.

**2. “An uncalibrated model judges the outputs, another AI reads them, and your main positive metric counts strings. Where is the evidence of better security requirements?”**

> “There is not yet independent evidence establishing a security-correctness improvement. The content judge reports 92.2–100% relevance across cell–arm values, but it assessed run_001 and has no human calibration. The approximately 920-requirement qualitative read was performed by Claude.
>
> “The probe supports a narrower result. Mean distinct eligible identifiers per run, unioned across the five stories, changed from 0.0 to 7.2 for qwen3 and from 0.2 to 6.6 for qwen3.6. That measures use, not correct use. A genuine configuration key can appear in a wrong requirement.
>
> “Study 2’s planned human review addresses that missing distinction with supported-and-correct, generic-but-correct and unsupported-or-wrong labels. Its results are pending. Reviewer κ will describe agreement, not automatically validate the model judge.”  
> **Evidence:** EP §4.5–4.6, §7.6–7.7, §8.3–8.6, §10.2.

**3. “After an invalid benchmark, you changed the primary test and wrote favourable cases yourself. Why should we trust the remaining inference?”**

> “Those are real limitations, and I separate recovery of the experiment from strength of inference. I withdrew the earlier RAG findings. Archived payloads, relevant-query checks, negative-query checks and regression tests establish that the identified retrieval failure was corrected; they do not prove that the whole system is defect-free.
>
> “For the broad F1 experiment, I disclose the reporting change. The original per-story analysis found no significant cells. The per-run analysis found eight of twenty at an unadjusted threshold, with three remaining under Bonferroni correction. Repeating the same eight stories does not create new independent cases, so I keep F1 secondary and do not claim general superiority.
>
> “The focused probe uses author-written cases from public documentation. Prompt subtraction addresses echoing, not possible training familiarity or selection bias. Study 2 predefines its contrasts and freezes the passages shared by B and C, but five paired stories per project–model comparison still impose severe inferential limits. I will report the differences and uncertainty honestly, including a null or negative result. Independent cases and broader human evaluation remain necessary.”  
> **Evidence:** EP §5.5–5.7, §7.3, §7.8, §8.6, §10.2, §12.