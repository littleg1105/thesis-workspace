# Examiner's read of `presentation/script_draft.md`

Reviewer: Claude Fable 5.1, 2026-11-02, in the role of the most demanding committee member (security professor and data-science professor in one). Standard: `presentation/evidence_pack.md` (EP) and the WORDING RULES at the end of `presentation/master_outline.md`. Beyond the pack I opened, read-only, the two prompt-template sets (`coded_project/secreqgen/data/winning_prompts/` and `winning_prompts_idea21/`), `tests/unit/test_prompt_leakage.py:80-112`, `scripts/analyze_adversarial_probe.py:16-85`, `real_test_cases/mastodon_adversarial/user_stories.json`, `real_test_cases/bitwarden/ground_truth.json:24`, `docs/RAG_ABLATION_LAB_NOTEBOOK.md` (NB) §0 header, §11 and §14, `docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md` header and Diagnosis, the `secreqgen` git log, `MASTER_PLAN_2026-11-02.md` and `council-of-agents/synthesis-2026-10-25.md`. I counted the script's spoken words with `awk`. No experiment script, pipeline, model or vector store was run; no Study 2 result file was opened; no existing file was modified.

Two things the earlier passes did not catch, which is why they lead this review:

- **The two arms do not differ only in the documentation block.** `diff winning_prompts/zero_shot_user_prompt.txt winning_prompts/rag_user_prompt.txt` shows, besides the "Project Security Documentation" block (rag lines 102-110), a different instruction list (rag 120-135 vs zero-shot 112-118): the documented arm is told "FIRST, derive requirements from the security documentation above", "Use SPECIFIC values when available (e.g., "600,000 iterations" not "sufficient iterations")", and is given three worked "EXAMPLES of documentation-derived requirements", the first of which reads `Require "PBKDF2-SHA256 with minimum 600,000 iterations"`. That string is the Bitwarden ground-truth item BW-US-001 GT-2 ("processed through PBKDF2-SHA256 with minimum 600,000 iterations", `bitwarden/ground_truth.json:24`). The baseline template carries none of this. The leakage test cannot see it: `IDENTIFIER_RE` matches UPPER_SNAKE keys, `/api/v…` paths and lower_snake names longer than five characters, not phrases. The Study 2 (idea-21) set is cleaner: the EXAMPLES block is gone and "600,000 iterations" sits in both arms (`rag:175`, `zero_shot:159`), but arms A and B/C/D still differ in their instruction lists and arm A is told "when none is provided, generate standard OWASP-grounded requirements" (`zero_shot:3`).
- **The spoken script is 2,606 words.** At the declared 130 words per minute that is 20:03, before the two-second pause on S07, the builds, and the sixteen-digit number read aloud on S06. The delivery notes' "18:55 + 1:05 reserve" only holds at 138 wpm. At a realistic 120 wpm for a non-native speaker reading numbers it is 21:43. The hard limit is 20:00.

---

## 1. The fifteen statements most likely to draw fire

Ordered by danger. Each: where · quoted text · why it draws fire · safer wording that keeps the point.

**1. S05 headline and script.** "Two arms that differ only in the project documentation they receive" · "One block differs: the documented arm gets up to eight passages, documentation and code interleaved; the other gets none."
Why: false, as verified above. The committee will ask to see the two templates (they will be in the implementation chapter's appendix), and will find a second block of differing instructions plus a worked example that is a Bitwarden ground-truth sentence. This is the same defect class the talk makes a virtue of catching in idea 21, sitting in the main templates. It also confounds the Bitwarden F1 negatives (the documented arm is instructed toward specific values and MUST-phrasing; the baseline is not).
Safer headline: "Two arms that share prompt, examples and story; the documented arm also gets up to eight passages and the instruction to use them."
Safer script: "Both get the same system prompt, the same two generic examples, byte for byte, the same story and the same four-to-six budget. The documented arm then gets up to eight passages, documentation and code interleaved, and an instruction block that tells it to derive requirements from those passages first and to use specific values. The baseline gets neither. So the treatment is documentation plus the instruction to use it; keep that in mind when F1 comes up."
Propagate to S16 ("Four arms; only the project information differs" → "identical system prompt, examples and budget; the arms differ in the project information supplied and in the instruction to use it") and add a dated clarification addendum under NB §14 before any result is read (§14 permits dated deviations).

**2. S13 script (and B2, B5, Q7).** "Bitwarden. Ground truth: PBKDF2-SHA256 with at least six hundred thousand iterations. The documented arm wrote that plus a server salt of at least sixteen bytes. Equally correct, more specific, cosine 0.77 to 0.83. Zero."
Why: "the documented arm wrote that" because its template instructs it to, verbatim (`rag_user_prompt.txt:130`). An examiner holding the templates will say the example demonstrates prompt echo, not documentation use, and B5's "verified real project tokens: bitwarden … PBKDF2-SHA256 600,000 iterations" verifies a template string. The PKCE pair (0.806) is clean and sufficient.
Safer: keep the PKCE pair; replace the Bitwarden pair with MT-US-001 (EP §7.5): "Mastodon. Baseline: username validation, partial at 0.84. Documented arm: a username regex, partial at 0.82, and pending-state-until-verification, partial at 0.72. Three correct requirements, zero true positives." Delete the PBKDF2 item from B5's token list and from B2/Q7's "PBKDF2 with an explicit 600k iterations". Keep the precision-penalty sentence.

**3. S12 script and on-slide, S19.** "The chapter reports per-run as primary; I disclose that it was promoted after per-story came out null." · side panel "per-run promoted for the chapter after per-story came out null (disclosed)" · grid coloured by per-run STRONG verdicts.
Why: S05 says "Repeats are not new cases"; S12 then reports as primary the test that treats ten near-deterministic repeats at temperature 0.1 as cases. That is pseudo-replication, and a data-science examiner will say so in one sentence. "Promoted after the primary came out null" is a textbook description of outcome switching; disclosure does not make it inferentially valid. The talk's own claim (F1 shows no consistent advantage) does not need the per-run test.
Safer script: "The primary test in the code pairs by story: zero of twenty cells significant. Pairing by run instead treats ten near-identical repeats as cases; it gives eight of twenty at unadjusted p below 0.05, and I report it as a sensitivity check, not as evidence. What the grid shows is the direction and size of the per-run effect, nothing more."
Safer on-slide: "per-story (cases), primary: 0 / 20 significant · per-run (repeats, not cases), sensitivity: 8 / 20 unadjusted, 3 after Bonferroni". Replace the words STRONG +/− with "RAG higher / RAG lower (per-run d_z)". Make the same change in the chapter: the draft is not written (PLAN Day 8), so the "per-run primary" text rule can still be reversed, and should be.

**4. S16 and S17 script.** "Study 2 was pre-registered before any run." · on-slide "pre-registered 2 Nov 2026" · S17 "Nothing was tuned after the first full run started."
Why: the registration is a notebook section committed by the candidate to his own repository (`4ca9166`, 2 Nov 00:35); the smoke failed around 02:13; the `json_mode` addendum was committed at 02:25:43 (`70805e2`), sixteen seconds before the first full cell started (02:25:59); that addendum is dated "2026-11-03" (NB §14, also in `run_cross_family_winning_config.py:148`); two of the three story sets were still DRAFT when the first full cell started. "Pre-registered" to a committee means an external, time-stamped registry.
Safer script: "Study 2's design, outcome, contrasts, predictions and stop rules were written down and committed before the first full run, in a dated notebook section. It is a self-registration in my own repository, not an external registry; every later change is a dated addendum, and I will show you the one that exists." S17: "No prompt, retrieval setting or threshold changed after the first full run started. The one change before it, dropping JSON mode after the smoke test failed, is a dated addendum that applies to every arm."
Fix the date typo in both places before the thesis is printed; an examiner who sees an addendum dated after the run it governs will not accept "typo" from the podium.

**5. S15 script.** "I wrote five Mastodon stories that depend on documented configuration" · "stories I wrote myself from the corpus I had ingested" · caveat strip "stories written by the author".
Why: the notebook sentence "I built 5 user stories" (NB §11) is written in the voice of the notebook's maintainer, which NB:7-8 names as Claude; Study 2's ten new stories are recorded as Claude-drafted (`study2/README.md`, EP §10.1). If the committee reads the notebook, "I wrote" becomes a misattribution in a talk that stakes itself on honesty. Unless George personally typed them, the sentence must change.
Safer: "Five Mastodon stories, drafted with my assistant from the corpus I had ingested and approved by me, each depending on documented configuration." Caveat strip: "stories drafted by the author and his assistant from the ingested corpus".

**6. S08 script.** "Five hypotheses, one survived." · "The distance formula was right; I checked it by hand, 0.828 to 0.586, and that pair is now a test."
Why: the audit's "What I checked" and the reproducer are the assistant's work (AUDIT header: "Triggered by the user's instinct"). A committee member can ask George to derive the check at the board; if he cannot, "I checked it by hand" collapses.
Safer: "Five hypotheses were tested; one survived. The distance formula was right: for unit vectors the squared distance is two times one minus the cosine, so 0.828 gives 0.586, and that pair is now a regression test." And rehearse the derivation.

**7. S08 headline and script.** "a one-line fix guarded by seven tests" · "guarded by seven regression tests".
Why: the one end-to-end test that would have caught the bug is marked slow and skipped in the default suite (EP §5.6, `test_retriever.py:538-544`); the `SimpleRetriever` constructor still defaults to 0.7. "Guarded" overstates what runs on every commit.
Safer: "guarded by seven regression tests, one of them an end-to-end test that is slow and runs only when called explicitly; a latent 0.7 default remains in an unused constructor."

**8. S14 headline and script.** "For generic mechanisms, the models already know the textbook answer" · "The models already know the textbook answer."
Why: the chip on the same slide says HYPOTHESIS. The Keycloak null is offered as support, but S13 has just argued F1 is at its floor and cannot detect much; a null at the floor is uninformative. The headline asserts what the chip withholds.
Safer headline: "On generic mechanisms, the no-documentation baseline already writes textbook answers with correct parameters." Script: "The baseline already writes the textbook answer here. Whether that is training-data overlap is plausible, not established. A null F1 on Keycloak tells me little by itself, because F1 is at its floor; what tells me something is reading the baseline's output."

**9. S11 script and B5.** "Claude's close read of about nine hundred and twenty requirements found zero off-topic, zero fabricated interfaces or classes, zero schema violations." · B5 "None of these are hallucinated."
Why: an AI reader asserting "zero fabricated" over 920 requirements without a provenance check against the prompts is weak, and B5's verified list includes a template string (item 2). The committee will ask how fabrication was verified.
Safer: "Claude's close read of about nine hundred and twenty requirements flagged none as off-topic or fabricated and found no schema violations. It checked tokens against the documentation, not against the prompts, so it is a plausibility read, not a provenance check." Remove the PBKDF2 entry from B5.

**10. S19 on-slide and script.** "ΕΕ2 Precision / hallucination — MODERATE · UNCALIBRATED — judge at ceiling (92.2–100%), AI read, neither human" · "both arms sit at ceiling relevance with no fabrication found, but that evidence is uncalibrated".
Why: a relevance judge at ceiling is uninformative for precision or hallucination; it measures topicality. Calling that "moderate" evidence for ΕΕ2 invites "moderate by what standard?".
Safer: "ΕΕ2 — INDIRECT · UNCALIBRATED · PENDING: the existing instruments measure topicality, not false positives; the human review is the first direct measurement, and it says [__]."

**11. S09 script and on-slide.** "In Goodman, Fanelli and Ioannidis's terms, methods and results reproducibility held; inferential reproducibility failed."
Why: in that paper, inferential reproducibility is whether independent analysts draw the same conclusions from the same data. They would have; the inference was perfectly reproducible and wrong. Results reproducibility requires an independent study, which never happened (the re-runs are the same pipeline). What failed is a manipulation check: the treatment was never delivered. A statistician who knows the paper will correct the mapping.
Safer: "In Goodman, Fanelli and Ioannidis's terms, methods reproducibility held: re-running gave the same numbers. What failed is something no reproducibility criterion covers: the treatment was never delivered. Only a manipulation check finds that, which here meant reading what the model was given."

**12. S09 script.** "the same habit has caught every silent failure since".
Why: "every" is unknowable, and the five-item strip reads to a sceptic as a litany of bugs rather than a method. Q12 already concedes "I will not claim none remain"; S09 should not claim the opposite first.
Safer: "the same habit has caught each silent failure found since, in every case before a number from it was reported: …". That second clause is true for all five and is the point worth making.

**13. S06 script and caption; S07 script.** "with p-values below 0.01 across the matrix" · "Not one chunk had ever reached a model".
Why: the audit says "multiple" verdicts at sub-0.01, not all cells; "ever" extends the inspected 1,278 queries to the earlier pilots, which the audit itself marks "presumably". The small print corrects it, but the spoken line is what the committee hears.
Safer: "with several cells at p below 0.01" · "Not one chunk had reached a model in any of the sixteen cells. The two earlier pilots had no archive; I infer the same, and I say inferred."

**14. S15 headline and script.** "cited project identifiers rose from about 0 to about 7" · "All are in the documentation; none is invented."
Why: seven is the number of distinct identifiers unioned across five stories per run (about 1.4 per story), counted by case-sensitive substring over a fixed 19-term list (`analyze_adversarial_probe.py:18-27`) that includes `CAS_IMAGE_KEY` and `CAS_DISPLAYNAME_KEY`; two of qwen3's five run_001 citations are an avatar attribute and an e-mail attribute. A security examiner will ask whether citing an avatar setting is a security requirement.
Safer headline: "On docs-dependent Mastodon stories, the documented arm cited about 7 distinct documented identifiers across five stories per run; the baseline about 0." Script: "All are in the documentation; none is invented; not all are security settings, `CAS_IMAGE_KEY` is an avatar attribute, which is one more reason this counts identifier use, not correctness."

**15. S18 and S20 script.** "Two reviewers, agreement kappa [__]" · "blinded to arm and model" · "Expert validation: pending, through the Study 2 review."
Why: the two reviewers are the candidate and an unnamed colleague; the registered deliverable was validation by two to three security professionals; and an arm whose output carries no project identifiers (A) or is dense with them (C) is inferable from content, so "blinded" is partial.
Safer S20 row: "Expert validation by 2–3 professionals → NOT DELIVERED; replaced by a 60-item internal review, myself and one colleague, stated as a limitation." S18: "arm and model labels hidden; the arm can sometimes be inferred from the content, which I state."

---

## 2. Overclaims and undersold strengths

### 2.1 Overclaims not already covered in §1

- **S21 "retrieval findings: BM25 strongest single idea; keyword expansion harmful; hybrid doc + code hits on every project"** as *contributions*. They come from a one-run-per-cell ablation with no confidence intervals that was never repeated on the enriched corpora (B4 says so). Keep them, but as "observations from a single-run ablation", and do not let the close slide promote them above the main results.
- **S21 "the documented audit and its reproducibility-versus-validity method."** "Method" is grand for "archive raw outputs and read them before trusting a p-value". Call it a practice: "the documented audit and the raw-artefact check that came out of it."
- **S03 "not a new technique"** sits beside S16/S20's extract-then-cite "mechanism", which the EP lists as contribution 6. Pick one register: either extract-then-cite is a pipeline variant under evaluation (keep S03), or it is a contribution (then S03 is wrong). Recommend the former everywhere.
- **S17 reading rule "a null C minus B means no added benefit established under this design."** Correct, but the slide's pre-written headline (b) says "extraction added no measurable benefit", which reads as a finding of no benefit. Use "no benefit was detected at n = 5" in the headline.
- **S07 "Six result sets, withdrawn"** spoken as a triumph. Withdrawing six result sets is the correct act; the tone should be plain, not heroic. Say it once, on the slide; do not voice it.
- **S05 "hand-written ground-truth requirements"** without saying who wrote them or from what. The committee will ask (see §4). State provenance on the slide: "3–4 ground-truth requirements per story, curated from each project's documentation by [me / me with my assistant]".
- **Q3 "threshold 0.3 was also tried in the ablation and was no better."** At 0.3 the one-run ablation gave 8 of 40 top-1 against 7 at 0.4 (EP §6.3): marginally better, within one story. Say "a one-story difference in a single-run ablation".

### 2.2 Real strengths the talk undersells, with concrete fixes

- **The auditability record.** Every Study 2 record stores the full non-documentation prompt verbatim; every manifest pins model digests, prompt SHA-256 and dataset SHA-256; retrieval is frozen and stored; every May run since 17 May stores output and retrieval context. The main deck gives this one 24px line on S09. A reviewer can re-derive every number without trusting the candidate, which is the strongest answer to "why trust anything after the audit". Fix: add one spoken sentence to S16: "Every record stores the exact prompt, the passages, the model digest and the dataset hash; a reviewer can recompute every number here from the archive without trusting me." Add the same as a line in the S19 ΕΕ cards' footer or on S21 under Contributions.
- **The prompt-leakage tests.** A unit test that fails the build if any prompt names any configuration key, endpoint path or feature name occurring in any evaluated corpus (`test_prompt_leakage.py`: 15-identifier denylist, corpus-wide scan, exemplar parity) is a genuinely good artefact and the direct answer to the circularity attack. It appears only in B8 and as "leakage tests" on S21. Fix: one sentence on S16 after the disclosure line: "Since October a test fails the build if any prompt names any configuration key, endpoint or feature name that occurs in any evaluated corpus." State its scope honestly (keys, paths and names; not phrases, see §1 item 1).
- **The pre-registered predictions.** The §14 section commits to three falsifiable predictions (B − A > 0 in every project; C − B open, a null is a finding; D − B similar citation at ≥ 10× tokens). S16 cites them only in Sources. Showing them on the slide, before S17, is what makes "whatever direction it points is reported" credible. Fix: a three-line "Predictions, written 2 Nov" strip on S16; S17 then reads each result against its prediction.
- **The two-regime design as a prediction, not a post-hoc story.** The NB §6.5 insight (well-known topics need no retrieval; project idiosyncrasies do) predates the probe and Study 2; both were designed to test it. S14 presents it as an explanation of a null. Fix: headline S14 as a prediction, "Two regimes: documentation should matter only where the story needs the project's own configuration. The probe and Study 2 test that prediction," and keep the chip HYPOTHESIS on the contamination clause only.
- **The dataset deviation.** The DEVIATION chip on S05 reads as an apology. The reason is a strength: ΕΕ2 and ΕΕ3 ask about organisational and architectural knowledge, which requires real projects with real documentation and source code. Fix: "The proposal registered Juice Shop and synthetic stories; ΕΕ2 and ΕΕ3 ask about a project's own knowledge, so I replaced them with five real projects, their documentation and their source."
- **The negative results.** CoT failing on Mattermost, the TOC agent worse than baseline, keyword expansion harmful, code search not rescuing Bitwarden: a committee trusts a candidate who reports these. They are all in backups. One spoken clause on S21 ("and several things that did not work, which the backups list") costs four seconds and buys credibility.
- **The October retraction of the candidate's own best number.** S20 says it in one line. It is the second-strongest honesty exhibit after the audit and deserves its own sentence on S16: "I withdrew the May pilot myself, before anyone outside had seen it, because its prompts named the answer vocabulary."

---

## 3. Argument structure

**Does each act earn the next?**

- Act I (S01–S05) earns Act II: S04 plants the silent branch and S05 fixes the arms. But Act III's F1 argument rests on S05's "differ only" claim, so §1 item 1 must be fixed before the structure is sound; otherwise the Bitwarden negatives on S12 have an unstated second cause.
- Act II (S06–S09) earns Act III only with a bridge that is missing. S09 ends on "manifests … are now routine" and S10 opens "Five instruments". Add one sentence at the top of S10: "Everything from here on is post-audit: every run archived, every retrieval checked for the forty-one characters before a number was read."
- Act III (S10–S15) is internally coherent: judge at ceiling → F1 null → F1 is phrasing → two regimes → probe. Two links are missing. (a) S12 never says that the cross-family F1 matrix is the registered ΕΕ1 instrument, run as registered; without that sentence the committee asks "why spend thirty hours on a metric you call wrong?" Add: "This is the instrument the proposal registered for ΕΕ1; I ran it as registered and report it as it came out." (b) The word "hallucination" appears on S03 and is defined only on S20. S10's F1 row should say in passing "the pipeline's hallucination-rate field is a no-match rate, not fabrication", so S20 is a recap, not a surprise.
- Act III earns Act IV through S15's last sentence. Good.
- Act IV (S16–S18) earns Act V. If Study 2 is pending at the defence, 1:55 of placeholders is a lot; keep the design-only fallback to 25 s and give the time to S19.
- Act V is right: answers, ledger, close. S20's NOT DELIVERED row is the bravest thing in the deck and should stay exactly as blunt.

**Slides that can be cut or merged without loss.**

- **Merge S10 and S11.** Both say the judge is uncalibrated and the read is an AI's. Fold the ceiling numbers (92.2–100%, 13/5/2) and the AI-read card into the instruments table as the judge and read rows; move the strip plot to B5. Saves about 55 s and 110 words, and removes a slide whose only message is a ceiling effect, which a committee reads as "uninformative instrument".
- **S13 drops to one pair** (after §1 item 2): PKCE plus the rule card, 90 words.
- **S09 loses the Goodman mapping sentence** or keeps only the safer version in §1 item 11. The strip of five catches stays, re-captioned per §1 item 12.
- Do not cut S14; reframe it (§2.2).

**Timing.** Current script 2,606 words: 20:03 at 130 wpm, 21:43 at 120. Proposed cuts: S04 153 → 125 (drop the ingestion mechanics: "chunks it by heading hierarchy, embeds each chunk with a sentence-transformer, SBERT"; the diagram carries them), S05 140 → 120 after rewording, S07 145 → 125 (drop the spoken "Six result sets, withdrawn" and the spelled-out numbers: say "twelve hundred and seventy-eight of twelve hundred and seventy-eight"), S09 102 → 85, S10+S11 260 → 150, S12 152 → 135, S13 130 → 90, S15 186 → 160, S16 152 → 135, S17 153 → 140. Total ≈ 2,300 words: 17:40 at 130 wpm, 19:10 at 120, with a real reserve. Also: do not read "0.8730224370956421" aloud on S06; say "at exactly the same similarity, to sixteen decimal places, the value on the screen". Reading sixteen digits takes eight seconds and sounds like a party trick.

**The signature moment.** Effective, and honest as long as S06's eyebrow and chip are visible from the first frame. Two cautions. First, the three-build hero sequence on S07 dramatises the candidate's own failure; Greek faculty committees tend to respect sobriety more than theatre. Keep the column build and the 41 / 1,278 numbers; drop the separate "0 chunks" hero and voice it instead. Second, the turning point "The model still generated requirements. But the retrieval treatment was absent." is the best sentence in the script; protect it by cutting the sentence before it ("Not one chunk had ever reached a model …") to the safer, shorter form in §1 item 13.

**One structural question the talk does not ask itself.** The ledger shows the registered June deadline missed by five months and the supervisor on the committee. Nothing in the script says what the supervisor knew and when; the audit's "communication to supervisor" section was a plan, and the memory record says no interim contact was made. A committee member will ask. The honest answer belongs in the delivery notes as a prepared sentence, not improvised: "I did not report the audit in May; I stopped work for five months and chose to present the complete record once it was complete. That was my decision and I take its cost."

---

## 4. The academic-integrity angle

**What the record says, which the committee may read.** The lab notebook's maintainer is "Claude (acting as research assistant)" (NB:7-8); its first person is the assistant's, including "I built 5 user stories" (NB §11). The audit report's diagnosis ("What I checked", five hypotheses, the reproducer) is in the same voice; its trigger is attributed to "the user's instinct". The ~920-requirement close read and the qualitative reads are Claude's (EP §4.6). Study 2's ten new stories and all fact sheets are Claude-drafted for George's review (`study2/README.md`). The October defect in idea 21 was found by an AI reviewer (Codex) in a three-model council chaired by Claude (`synthesis-2026-10-25.md` §1.2). The code: 24 commits implementing "Phase N Step N.N" between 27 and 31 December 2025, then ten commits in 47 minutes on 3 May 2026 with messages like "bootstrap test_g3 spec into orchestrator worktree", all under one git author; the nested `CLAUDE.md` is a Claude Code instruction file. The evidence pack and this deck were produced by AI models under George's direction. None of this is improper if declared; all of it is dangerous if discovered.

**Where the script's first person conflicts with the record.** S08 "I checked it by hand"; S15 "I wrote five Mastodon stories", "stories I wrote myself"; S14 "So I split the problem into two regimes" (the insight is NB §6.5, assistant-written; the decision to organise the thesis around it is George's, so "I" survives only as a decision verb); Q13 and S09 "the October review found this" without saying the review was three AI systems; S21's one sentence arrives in the last twenty seconds, after the contributions have been claimed in the first person. Q19 says "the ten new Study 2 stories were drafted by it for my review", which makes S15's "I wrote" the five older ones look selective.

**What a committee will suspect, and why.** Not that AI was used; that the candidate cannot account for his own artefacts. Examiners test ownership by asking for derivations and by opening files, not by asking "did an AI help". The specific suspicion the current script invites is that the honesty narrative itself is generated polish, because the division-of-labour sentence is positioned as a footnote.

**How the script should handle it.**

1. **Say it early, specifically, once in full.** Move the division-of-labour statement from S21 to the end of S05 (or the top of S10), in this form: "A note on how this was built. The code, the lab notebook, the qualitative reads and the draft stories were produced with an AI assistant, Claude, working under my direction; three other AI systems reviewed the pilot in October. Every decision you will hear, the threshold fix, the retractions, the model roles, the corpus choices, the study design and its stop rules, was mine, and the notebook records which is which." Keep a one-line reprise on S21.
2. **Sweep every first-person verb.** "I checked" → "the check is now a test"; "I wrote five stories" → "drafted with my assistant, approved by me"; "I split" → "I organised the results into two regimes"; "the October review" → "a review I commissioned from three AI systems; I verified the defect in the templates myself." Where George did the thing (asking for the raw outputs, the retractions, the fix decision, the corpus-equity call, reviewing the fact sheets), keep "I".
3. **Put a written AI-use declaration in the thesis** (preface or Chapter 5): a table of artefact → produced by → verified by, mirroring EP §4.6 and B10. Check the University of Piraeus and department rules on generative-AI use before the defence and file whatever declaration they require; say on S20's ledger that the declaration exists.
4. **Be able to perform the core checks live.** The cosine-from-squared-L2 identity; the three Wilcoxon floors (2/32, 2/256, 2/1024); opening a `raw_runs/run_001.json` and pointing to `retrieval_context`; the one-line 41-character check; the leakage test's regex and its limits; one probe story with its fact sheet; what d_z is. The committee will probe two of these; answering one from memory ends the authorship question.
5. **Name the AI reads as instruments, never as validation**, which the script already does well (S10, S11, Q8). Add to S10: "both AI instruments can be wrong in the same direction as the generators, which is why the human review exists."
6. **Answer "how much did the AI do" with two lists, not a sentence** (see §5, Q19 rewrite), and end with "every artefact is in the repository with its provenance; I am ready to be examined on any of it."
7. **The deck itself.** If asked, say the slides and script were drafted with AI assistance, fact-checked against the notebook and sources by three independent AI reviews, and edited and rehearsed by me. Do not volunteer it; do not deny it.
8. **The one thing that must not happen:** the committee hearing "I wrote five Mastodon stories" and later reading "I built 5 user stories" in a notebook whose header says the author is Claude.

---

## 5. Follow-up questions after the three weakest Q&A answers

The three weakest answers are Q3 (was 0.4 tuned), Q10 (isn't the baseline already RAG) and Q19 (how much did the AI do). Q7 and Q9 are runners-up and get a line each at the end.

### Q3 — "Was 0.4 tuned, and is 0.7 really gone?"

Why the current answer is weak: "it does not touch F1 scoring" is evasive (the gate changes what the model sees and therefore F1); "threshold 0.3 was no better" is a one-story difference in a single-run ablation; "set from observed similarities" concedes it was chosen post hoc on the evaluated corpora with no held-out set, but the answer does not own that.

Rewritten answer (84 words): "Yes: 0.4 was set after looking at the data, from the observed top hits 0.586, 0.489 and 0.451, on the same corpora I then evaluated. There was no held-out corpus and no sweep; I state both. It is a gate on what reaches the prompt, not an outcome, and the results I rely on cannot be manufactured by it: the probe and Study 2 count identifiers verified against the documentation, and F1 on the main set came out null per story with the gate open."

Follow-ups and best answers:

1. *"Why 0.4 and not 0.45 or 0.3? What changes?"* — "The lowest observed relevant hit was 0.451 and the Keycloak validation hits sat between 0.48 and 0.62, so 0.4 is roughly the highest value that keeps every relevant hit I saw. At 0.3 the single-run ablation gave 8 of 40 top-1 against 7, one story. Above the gate the cross-encoder reranker and the top-5 cap do most of the work, so the gate's exact value matters less than whether it is reachable. I did not sweep it."
2. *"Why did a 0.7 gate never fail a test before May?"* — "There was no end-to-end retrieval test, only unit tests with mocked stores, and the fallback is a string, not an exception. The end-to-end test now exists; it is slow and runs only when called explicitly. I will not pretend the default suite runs it."
3. *"Relevant passages topping out around 0.55–0.60 suggests the embedding model is a poor fit, not that the threshold was wrong."* — "Both can be true. all-mpnet-base-v2 compares a sentence-length query with paragraph-length chunks, so every cosine is low; that is why the cross-encoder reranker exists. The ablation found BM25 with rank fusion beat dense retrieval on top-1, so a better fit exists; I froze the retriever for comparability and list embedder choice as future work."
4. *"If 0.4 were wrong the other way and admitted irrelevant passages, where would it show?"* — "As unsupported or off-topic citations: the probe verified every cited identifier against the documentation, Study 2 reports unsupported identifiers per arm, the human review labels unsupported-or-wrong, and the judge's relevance did not drop in the documented arm. Those are the numbers that would move."
5. *"Who reviewed the threshold change? Is your review process just you?"* — "One person and an AI assistant; there was no second engineer. That is why the thesis leans on artefacts a reviewer can check without trusting me: archived prompts and retrieval contexts for every run, pinned digests and hashes, and tests pinned to the frozen contract."

### Q10 — "These models have read these projects' documentation. Isn't your baseline already RAG?"

Why the current answer is weak: it leans on the Keycloak F1 null, which S13 has just declared uninformative; it ends on an optional control that may read "[not run]"; and after §1 item 1 it must also admit that the baseline template is never told to cite configuration keys while the documented one is.

Rewritten answer (90 words): "For generic mechanisms I assume so: the baseline writes RFC 9106 Argon2id parameters with no documentation. How much of each project's documentation is in the models I cannot establish; contamination is plausible, not established. The designed answer is the docs-dependent stories: identifiers that appear in no prompt and only in the documentation, cited by the documented arm and not by the baseline. That shows the documents were used, not that they were unknown. The renamed-identifier control, swapping documented keys for fictitious ones, is the direct test; [it showed __ / I did not run it, and say so]."

Recommendation: run the control. About forty generations, roughly a machine-hour, before the 6 Nov freeze, with a dated §14 addendum. It is the cheapest insurance in the thesis against its strongest attack.

Follow-ups and best answers:

1. *"If the models had memorised `CAS_UID_KEY`, what would the probe have shown?"* — "A non-zero baseline. qwen3.6's baseline cited one documented term in one of five runs, 0.2 on average; that is the memorisation floor I observed. A memorised corpus shows as baseline citations the prompt did not supply; on these five stories that is near zero for both models."
2. *"Isn't the baseline's zero partly instructed? The documented template tells the model to use specific values; the baseline's does not."* — "Partly, yes, and I state it: the treatment is documentation plus the instruction to use it. Two things bound the worry. The identifiers the baseline would need are in no prompt, so no instruction produces them without memory. And in Study 2 that instruction difference is held constant between B and C, which is why C − B is the primary contrast and B − A is secondary."
3. *"You offer the Keycloak F1 null as evidence of contamination, and you also say F1 cannot detect anything. Which is it?"* — "The null is not evidence of contamination and I should not lean on it. The evidence is qualitative: the baseline's Keycloak output already names PKCE S256, RS256 and JWKS validation. The F1 null is consistent with contamination and with a floor effect and cannot separate them."
4. *"Why not a private or post-cutoff corpus?"* — "The notebook lists three remedies: private documentation, post-cutoff content, docs-dependent stories. I had no private corpus and no way to verify a model's cutoff against a public one; docs-dependent stories were the remedy one person could execute and verify. A project released after the models' training is the cleanest next step."
5. *"Your Study 2 models are newer than your May models; they are more likely to have seen these projects. Doesn't that weaken Study 2?"* — "On the memorisation axis, possibly, and arm A measures it per model and per project: the attributable identifiers arm A cites are the memorised-or-guessed fraction, reported as the floor for B − A. If arm A already cites most of a project's fact sheet, B − A will be small and I will say that the model knew the corpus."

### Q19 — "How much of this did you do, and how much did the AI assistant do?"

Why the current answer is weak: it is honest but generic; it omits the code, the audit diagnosis, the probe stories and the three-model October review; and it is contradicted by the script's own first person on S08 and S15.

Rewritten answer (99 words): "More than in most theses, and it is recorded. Claude, as a research assistant under my direction, wrote most of the code with me reviewing it, maintained the lab notebook, performed the qualitative reads, drafted the probe and Study 2 stories, and carried out the audit's differential diagnosis after I asked for the raw outputs. Three independent AI systems re-audited the pilot in October; I verified the defect in the templates myself. The decisions were mine: the raw-output request, six retractions, the threshold fix, the model roles, the corpus choices, the study design and its stop rules, every review. Every artefact is in the repository with its provenance; examine any of it."

Follow-ups and best answers:

1. *"Then explain the retriever's fallback path and why it is still silent."* — "`SimpleRetriever.retrieve` filters dense hits by the threshold; when nothing passes, `format_context` returns the forty-one-character string; the module has no logger, so nothing is written. It is still silent today: I left the retriever untouched for Study 2 comparability and moved the check to the driver, which prints every retrieval context length before a run is trusted. Making the fallback raise is a one-line change I would make after the freeze."
2. *"Who wrote the forty stories and the ground truth, and from what?"* — Answer with the truth; the sources do not name the author. If assistant-drafted: "Drafted by the assistant from each project's documentation and curated by me, three to four items per story. That provenance is one reason F1 against them measures phrasing, and why Study 2 replaced ground truths with fact sheets written before generation."
3. *"Did the AI find the idea-21 leak, or did you?"* — "An AI reviewer found it, in a three-model review I commissioned in October; the other two models and I had missed it. I verified it line by line in the templates and the analyzer, and I decided the retraction. I count that as the method working: independent readers of the artefacts, not trust."
4. *"Does the university require a declaration of generative-AI use? Have you made one?"* — "[Confirm the regulation before the defence.] The thesis carries a declaration listing what the assistant produced and what I did, with the notebook as the audit trail; the division of labour is also on the slide you saw."
5. *"If the assistant wrote the notebook and the reads, how do we know the honesty narrative is yours?"* — "The decisions that make it honest are dated and mine, and each cost me a result I wanted: asking for the raw outputs on 19 May, retracting six result sets that evening, retracting my own best number in October, and pre-registering a study in which a null is allowed. An assistant can draft prose; it cannot take those decisions for me."

### Runners-up

- **Q7 (Bitwarden harmful).** Opens with "yes" and explains it from the pure-doc bug cell (the script's S13 already labels that cell). Rewrite the opening: "Harmful to the F1 score, under three of four models; not shown harmful to the requirements." Add the template confound from §1 item 1: the documented arm is instructed toward specific values and MUST-phrasing, which widens the phrasing gap on a 3–4-item ground truth.
- **Q9 (circularity).** Says "The five probe stories were written by me"; see §1 item 5. Add the base-rate point the examiner is really making: "Docs-dependent stories are a deliberately selected regime, not a sample of backlogs; the claim is conditional, 'when the story needs the project', and I do not know the base rate of such stories in real backlogs. That is future work."
- **Q1 (threat modelling).** Add one sentence on whether the title will be amended: "I will ask the department whether the registered title can be amended; if not, the abstract and conclusions state the scope-out in the first paragraph."

---

## 6. Before the defence: a short checklist in priority order

1. Fix S05/S16 and the pre-registration wording for the instruction-block difference; add a dated §14 addendum; replace the S13 Bitwarden pair; purge the PBKDF2 token from B2/B5/Q7 (§1 items 1–2).
2. Make per-story the primary F1 test in the talk and the chapter; recolour the S12 grid; delete "promoted" (§1 item 3).
3. Sweep first-person verbs; move the division-of-labour sentence to S05/S10; add the thesis declaration; check the university's AI-use rule (§4).
4. Correct the "2026-11-03" addendum date in NB §14 and `run_cross_family_winning_config.py:148` (§1 item 4).
5. Run the renamed-identifier control before 6 Nov (§5, Q10).
6. Cut the script to about 2,300 words and rehearse with a stopwatch at 120 wpm (§3).
7. Re-derive 1,278 versus 1,280 by counting `per_story_results` entries across the sixteen pre-audit cells' `raw_runs`; it is a five-minute count that closes an open item the talk currently admits it cannot explain.
8. Name the second reviewer; if none, change S18/S20 to the single-reviewer wording now rather than at the podium.
9. Rehearse the live derivations listed in §4 item 4.
