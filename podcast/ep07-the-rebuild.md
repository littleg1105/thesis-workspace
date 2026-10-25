# Episode 7 — The Rebuild
*The Null Result — episode 7 of 8*

**NORA:** Sixteen minutes past midnight, May twentieth. A lab notebook file gets its last table of the night — phase D, generation strategies, complete.

**THEO:** What run is this?

**NORA:** Twenty ideas, racing. George's overnight ablation — chunker variants, BM25 hybrid, a cross-encoder reranker, agents that grep source code. The seventeen retrieval ideas all scored on the same forty story-cells by a judge model from a different family. The three generation ideas raced on their own track.

**THEO:** Same day as the audit. The man finds out his retriever never retrieved anything, and by ten-forty that night he's racing twenty ideas before bed.

**NORA:** Launched 22:38. Crashed seventeen minutes in on the BM25 idea. Relaunched 22:55, and then the stamps march through the night. The standings land with a surprise in second place. Idea ten — "no_keyword_expansion."

**THEO:** Second? The BM25 hybrid took second.

**NORA:** Third, then. Still the surprise. Everything else near the top of that board adds something — idea ten only turns something off.

**THEO:** Turns what off?

**NORA:** The security keyword map. Hand-written, thirty-odd entries, translates user-story words into security vocabulary. "Registration" becomes PBKDF2, Argon2, bcrypt.

**THEO:** The New Year's Day fix. Episode two. One in the morning, January first.

**NORA:** That one. Baseline retrieval scores seven top-one hits out of forty. Turn the map off — fourteen. Removing his own fix doubled the hit rate.

**THEO:** Five months.

**NORA:** The map was appending "Argon2, PBKDF2, bcrypt" to every password story even when the story was about rate limiting. It drowned the actual question in jargon. His January patch had been sabotaging retrieval since the first day retrieval actually ran. Which was yesterday.

**THEO:** Because before the fix there was nothing to sabotage. The bug protected the map from ever getting caught.

**NORA:** Five months of cover, blown in one night.

**THEO:** Okay. So this is the week the open-book exam finally has a book. Which makes the question — what's the book for? Once retrieval actually works, what is RAG good for?

**NORA:** That's the episode. Six days, May nineteenth to the twenty-fifth. There's an answer at the end, and it isn't the answer from any earlier week.

**THEO:** Walk me through the fixes first.

**NORA:** Threshold drops from 0.7 to 0.4 — the audit fix, you know that part. A validation pilot on mastodon right after: eight of eight stories come back with real retrieved content. First time ever. Then the chunker starts stripping YAML front-matter, because front-matter is short and keyword-stuffed and had been winning top-one slots while saying nothing.

**THEO:** Did the strip matter?

**NORA:** Barely, in aggregate — the ablation shows the mechanism was real but the threshold was already catching most of it. Honest entry in the notebook, small effect. Then a cross-encoder reranker over the dense results. And then the corpora, which — this part's embarrassing. Gitlab's knowledge base was one document.

**THEO:** One.

**NORA:** One file. For a platform whose documentation is a small city. By May twentieth it's forty-seven curated files — the security docs, the auth guides, the SSO and SAML material. Mattermost goes from two files to forty-five, converted out of RST with pandoc.

**THEO:** So part of every earlier mattermost verdict was — there was nothing on the shelf even if the librarian had been working.

**NORA:** Hold that thought; mattermost comes back. The winners, first. Retrieval: idea nineteen, the hybrid — rerank the docs, and in parallel a small agent greps the project's actual source code. Eighteen top-one hits out of forty. Best of all seventeen retrieval ideas, and the only one that scored on every project including the sparse ones.

**THEO:** The code-grep half is very practitioner. Docs drift. Code doesn't.

**NORA:** The code agent shipped with my favorite bug of the series, though. It called a subprocess named "rg" — ripgrep. Ripgrep was not installed on that Mac. There was a shell *function* named rg, and shell functions don't exist for subprocesses.

**THEO:** Oh, I've been burned by this exact thing. Your terminal is a costume party. Aliases, functions, wrappers — you type rg for a year, you assume it's a program. Then a script calls it and nobody's home. It's like the pegboard where the outline of the wrench is painted on and the actual wrench—

**NORA:** Anyway—

**THEO:** Plain grep, I assume.

**NORA:** Plain grep with flags, matched to what the ablation script already did. Generation side: idea fifteen wins, few-shot exemplars. Two worked examples in the prompt showing what a real requirement looks like — Argon2id, nineteen mebibytes, the whole parameter block. Hundred percent success rate, and the fastest.

**THEO:** What lost?

**NORA:** Plenty, and I respect the notebook for keeping the bodies. Idea twenty, an agent that reads a table of contents and picks sections to retrieve: worse than baseline. Five hits versus seven. It kept choosing introductions. And chain-of-thought failed every single mattermost story — the model reasoned at length and never emitted requirements.

**THEO:** Showed its work so hard it never handed in the exam.

**NORA:** Documented as negative findings, moved on. So: fix, ablate, enrich, lock idea nineteen plus idea fifteen. Then the big one. Four models, five projects, N of ten each. Twenty cells. About thirty hours of wall time on the Mac, finishing the morning of May twenty-second — 1,636 generated requirements.

**THEO:** Keycloak. I want keycloak first.

**NORA:** (beat) Null. Under all four models.

**THEO:** All four.

**NORA:** qwen3, qwen3.6, gemma4, mistral-small. The anchor. d of one point nine five back in the pilots. Ten out of ten runs. Three pilots in agreement. Hand it real retrieval and the richest corpus in the study — seventy files — and: nothing. Two cells lean mildly positive, but it's a lean, not a verdict — neither clears significance. And the explanation is the one episode five planted. Keycloak's docs are the standard everybody copies — which is exactly the material these models trained on. OIDC, PKCE, redirect URIs — the model already knows. You hand it the book and it shrugs.

**THEO:** The best-documented project is the one RAG can't help. Because being that well-documented is how you end up in the training data.

**NORA:** So keycloak's buried — with honors, three pilots of agreement, and the thing they agreed on was... yeah. The other headline is gitlab. Same corpus, same retrieval, same prompts, and the verdict flips sign with the model. Under gemma4, d of plus three point five five — enormous. Under qwen3, minus one point five three.

**THEO:** The same experiment says big win or real loss depending on whose brain you plug in.

**NORA:** Which is the model-conditionality claim from the sub-test, except now it's measured on actual retrieval instead of an empty context block. And two verdicts replicate on a second model. Bitwarden hurts across families — qwen and mistral. Mattermost helps twice, but both are qwens.

**THEO:** Both qwens. Isn't that Codex's dissent from May? Same family, proves nothing?

**NORA:** It is, and mattermost keeps that asterisk. More fine print while I'm at it: eight of the twenty cells reach a strong verdict on the per-run axis, exactly one on the per-story primary. Flagged. Moving on.

**THEO:** To mattermost. Which pre-audit was the "RAG makes it worse" project. Episode four you told me the docs misled the model, and then you told me to wait.

**NORA:** You waited. The payoff: pre-audit, there were no docs in the context at all. Nothing was misleading anything — that negative was prompt-structure noise. Post-fix, with forty-five real documents on the shelf, mattermost flips positive twice. Asterisk and all, the project everyone felt bad about is the one real retrieval actually rescued.

**THEO:** And bitwarden hurts. Genuinely hurts now, with a working retriever?

**NORA:** Mostly working — hold that. Because what George did next, after those numbers landed, I'd argue mattered more than the thirty-hour run.

**THEO:** Which was?

**NORA:** He read them— no. He *had* them read. He pointed his research assistant at the output — the same AI that ran the experiments. Around nine hundred twenty requirements read sentence-by-sentence against their ground truth — don't quote me to the digit, the review doc says "about" — with the rest skimmed in an aggregate pass.

**THEO:** And?

**NORA:** Finding one: zero bad ones. Not "mostly fine" — zero. No off-topic requirements, no hallucinated APIs, no schema violations, no missing MUSTs. The worst of it: one unusual Argon2 parameter choice, a space in the middle of RS512, a little drift in an optional field.

**THEO:** That's "finding one."

**NORA:** Finding two: bitwarden's cells had zero code chunks. Every model, every run. The code-grep half of the winning hybrid had been looking for a folder named "bitwarden." The folder on disk is "bitwarden-server." So every bitwarden cell in the thirty-hour run had quietly fallen back to doc-only retrieval. The full hybrid never once ran on bitwarden.

**THEO:** (dry) The audit again. In miniature.

**NORA:** Same shape, smaller blast radius — and caught by reading outputs, not by a p-value. All four bitwarden cells got re-run with the path fixed. The verdict survived. Still strongly negative under qwen3. Still under mistral-small. And gemma4, a null before the fix, came back strongly negative too. Three models now, two families. One mercy: qwen3.6 drifted to a mild positive nothing.

**THEO:** Hang on. Three models say RAG made bitwarden worse. What do bitwarden's requirements actually look like?

**NORA:** Baseline: five requirements. PBKDF2 hashing, email verification, zero-knowledge vault. Solid. RAG: six requirements — the same coverage, plus constant-time hash comparison, plus rate limiting on account creation, plus the real iteration count from bitwarden's own docs, six hundred thousand.

**THEO:** That's the better document. Show those two to any security engineer, the RAG one wins.

**NORA:** Post-fix, under qwen3: baseline F1 about zero point one. RAG, zero point zero three. A three-quarters drop — for the better output. The answer key holds about twenty-five requirements. The matcher demands 0.85 similarity. Every extra true thing you say that isn't phrased like the key counts against you. More thorough means more no-match entries.

**THEO:** The scoreboard punishes thoroughness.

**NORA:** So he cross-checked it. An LLM judge — llama3, deliberately a different family from every generator — asked one question per requirement: does this address a real security concern? Ninety-seven to one hundred percent yes. Every cell. Twenty out of twenty, baseline and RAG, all four models.

**THEO:** So five months of F1 was measuring whether the model happened to phrase things like a twenty-five-line answer key.

**NORA:** Phrasing-alignment to a small hand-curated ground truth. Which is a real, reportable thing. It just isn't quality.

**THEO:** I want a moment here. Five episodes I've been asking whether the tool helps an actual security team, and every answer came back as a d_z. Then somebody — some *thing* — finally reads the output the way a security engineer would. And the tool had been writing good requirements the entire time. Both modes. The benchmark was the broken part.

**NORA:** Take the sentence. It has a footnote. The judge behind those ninety-sevens has never been calibrated against a human — there's a thirty-pair worksheet in the docs folder waiting for hand labels, still blank. Pending item two, and the person it's pending on is George.

**THEO:** A blank worksheet doesn't un-read nine hundred twenty requirements.

**NORA:** It doesn't. It un-certifies the judge that scored the other seven hundred. Two legs, one checked. And George followed the logic one more step, May twenty-fourth. If the closed-book output is also excellent, and these projects are famous — mastodon's docs, keycloak's docs, gitlab's docs are all over the public internet — then they're in the training data. The baseline was never really closed-book. The model memorized the library before the exam.

**THEO:** So every comparison so far was open book versus a student who'd memorized the book.

**NORA:** Which means if you want to see what retrieval is *for*, you need an exam the model can't have memorized. So he built one. Five mastodon stories, purpose-written, each answerable only with configuration knowledge that lives in the project docs. Real environment variables — LIMITED_FEDERATION_MODE, CAS_UID_KEY, S3_ALIAS_HOST.

**THEO:** Deploy-time stuff. Admin-guide material. No amount of OWASP knowledge tells you mastodon's CAS attribute key is literally named CAS_UID_KEY. Either you've read that page or you're guessing.

**NORA:** Closed-book: zero. Across the probe, the baselines cite not one project-specific variable. Open-book: five to seven.

**THEO:** Zero versus five. That's the cleanest split this show has ever reported.

**NORA:** "The cleanest RAG-wins demonstration in the entire thesis" — the handoff doc's words, verbatim. And I'll say the quiet part: it's an n of five. Five stories, one project, built in week twenty-something of a twenty-four-week plan.

**THEO:** I don't care.

**NORA:** You should care a little—

**THEO:** I care as a statistician's neighbor. As a practitioner, this is the first result in the series I'd act on. Generic security knowledge, the model already has. Your project's own configuration, it cannot know. Retrieval is how it learns your house. That's a deployment guideline: point RAG at the internal wiki, the runbooks, the config docs — the material that was never on the public internet — and skip it for OWASP boilerplate.

**NORA:** And I keep both hands on the sample size. Five stories is a demonstration, not yet an experiment. This is the disagreement we're not settling today—

**THEO:** We're not.

**NORA:** —so let me at least finish the week, because there's a diagnostic inside the probe that tees up the last experiment. On the CAS story, retrieval brought back twenty-four project variables. The model cited eight.

**THEO:** A third.

**NORA:** A third — "utilization," the docs call it. One generated requirement says, verbatim, "a specific, pre-configured CAS attribute" — while the actual name of that attribute key sat in its context window. The bottleneck had moved. Retrieval was fixed; generation was paraphrasing the specifics back into OWASP-speak.

**THEO:** The model retrieves the answer and then declines to say it out loud.

**NORA:** So the final experiment, May twenty-fifth: idea twenty-one, grounded citation. Two stages. One model reads the retrieved docs and extracts every project-specific token into a checklist; then the generator is required to cite from that checklist by name. Utilization goes from a third to seventy-seven percent on qwen3 — 76.6 if you want the decimal — and just under ninety on mistral-small.

**THEO:** Why mistral-small? That wasn't the plan.

**NORA:** Because at the finish line, two of the four models stopped loading. The installed Ollama build didn't recognize qwen3.6's or gemma4's architecture strings anymore. Mistral-small got substituted, and completing the four-model matrix went onto the pending list.

**THEO:** Last week of the thesis and the garage won't start two of the cars.

**NORA:** Episode four, the council said "scale the analysis, not the dataset." This week is that advice taken one level deeper — don't scale anything. Fix the question. "Does RAG raise F1" became "what can retrieval give the model that training data can't." And that question, the probe answers.

**THEO:** Cleanly. At n of five.

**NORA:** At n of five.

**THEO:** So where does the week end?

**NORA:** One in the morning, May twenty-fifth. 1:04 — the file carries the minute. HANDOFF.md gets its final update. Four phases summarized. The claim reframed around the probe and the grounded-citation result — RAG's measurable benefit lives in project-specific knowledge, and here is the pipeline that makes it reliable. Then a pending list, in priority order. Item one: "Write Chapter 7."

**THEO:** And everything's sitting there for it. Four evaluation layers, the probe, seven figures. The hard part's done — chapter seven is the writing-down part.

**NORA:** (beat) Item one says "Write Chapter 7."

**THEO:** And next episode is the chapter.

**NORA:** Next episode is what happened next. Which is — well. That's next episode.

---

## Show notes

- 20-idea RAG ablation: launched 2026-05-19 22:38, crashed at idea 5 × mastodon (BM25 cache `AttributeError`), relaunched 22:55 after a refactor; phases completed 23:16 / 23:33 / 00:10 / 00:16 (2026-05-20). 17 retrieval-modifying ideas judged on 40 story-cells; generation ideas 13–15 scored separately on 15 cells (3 stories × 5 projects). Full log: `coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md` §5–§7.
- SECURITY_KEYWORD_MAP (written 2026-01-01, `src/secreqgen/retrieval/retriever.py:17-65`): removing it (idea 10, "no_keyword_expansion") lifted top-1 relevant hits from 7/40 (idea 1 baseline) to 14/40 — third place overall behind idea 19 (18/40) and idea 5 `bm25_hybrid_rrf` (15/40). Front-matter strip alone moved aggregate P@k by <+0.01 (lab notebook Phase A findings 2–3; HANDOFF.md top-3 table).
- Ablation winners: idea 19 `hybrid_doc_code_agent` — top-1 18/40, P@k strict 0.335, lenient 0.578; idea 15 few-shot exemplars — 15/15 success, 7.3 s/story. Losers: idea 20 section-nav agent 5/40 top-1 (worse than baseline 7/40); idea 14 chain-of-thought failed 3/3 mattermost stories (reasoning-without-output).
- The `rg` bug: the code agent called `subprocess.run(["rg", ...])` but ripgrep existed only as a shell function on the host; switched to `grep -rEnI` (HANDOFF.md, smoke-test bugs, 2026-05-20 13:14).
- Corpus enrichment 2026-05-20: gitlab 1 → 47 doc files (20 → 537 chunks), mattermost 2 → 45 files (11 → 1,080 chunks, RST→GFM via pandoc 3.9); post-fix validation pilot mastodon × qwen3 × N=2 showed 8/8 stories with real retrieved content (was 0/8).
- Cross-family re-run: 4 models × 5 projects × N=10 = 20 cells, ~30 hr wall time, finished 2026-05-22 08:13, 1,636 generated requirements. 8/20 cells STRONG ± per-run in the §9 table (pre-path-fix); 1/20 significant per-story. Table: `RAG_ABLATION_LAB_NOTEBOOK.md` §9.
- Post-fix verdicts: keycloak null under all 4 models (two non-significant positive trends, p=0.06 gemma4 / p=0.15 mistral-sm); gitlab × gemma4 d_z=+3.553 (p=0.002) vs gitlab × qwen3 d_z=−1.526 (p=0.004); mattermost RAG-helps replicates within the qwen family (qwen3 +1.502, qwen3.6 +1.440) — the same-family caveat from Codex's May dissent applies.
- Bitwarden path bug (found 2026-05-23 during the deep read): driver looked for `repos/bitwarden`, actual dir `repos/bitwarden-server` — all §9 bitwarden cells ran doc-only retrieval, not the idea-19 hybrid. All 4 cells re-run path-fixed: qwen3 F1 0.101 → 0.027, d_z −2.36 STRONG −; gemma4 −1.06 STRONG − (was null); mistral-sm −1.27 STRONG −; qwen3.6 flipped to +0.48 null. Bug cells preserved at `results_compare_runs_winning_*_n10_bug_pure_doc_only/` (lab notebook §10).
- Metric epiphany (2026-05-23): ~920 requirements read sentence-by-sentence by the AI research assistant (`docs/CLAUDE_PERSONAL_REVIEW_2026-05-23.md`; HANDOFF.md four-layers table credits "Manual deep read (Claude)"), zero bad ones found — worst items: an Argon2 parallelism quirk, a `RS51 5` spacing typo for RS512, optional-field drift. llama3:8b content-quality judge scored 97–100% relevant in all 20 cells (`docs/CROSS_FAMILY_CONTENT_QUALITY_2026-05-23.md`); judge κ-calibration still pending — 30-pair worksheet at `docs/judge_calibration_sample.md` unscored (HANDOFF.md pending item 2, user-blocked). The review's up-close bitwarden × qwen3 pair (pre-fix doc-only cell: F1 0.115 → 0.018) shows RAG adding constant-time comparison, account-creation rate limiting, and the documented 600,000-iteration PBKDF2 count — precision penalty, not quality regression.
- Adversarial probe (2026-05-24): 5 mastodon stories requiring docs-only env vars (CAS_UID_KEY, LIMITED_FEDERATION_MODE, S3_ALIAS_HOST, ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH, followers_synchronization). Baselines cited 0 docs-only terms; RAG cited 5–7 — "the cleanest RAG-wins demonstration in the entire thesis" (HANDOFF.md Phase 3). Utilization diagnostic: MT-ADV-001 retrieved 24 CAS_* vars, cited 8 (33%) — `docs/RAG_IMPROVEMENT_RESEARCH_2026-05-24.md`.
- Idea 21 grounded citation (2026-05-25, N=5): Stage-A→Stage-B token utilization 76.6% (qwen3) / 89.6% (mistral-small3.2), up from the 33–50% diagnostic; citation density 60%→76% qwen3 (+16 pp), 52%→70% mistral-small (+18 pp). Caveat: qwen3.6 and gemma4 unloadable on the installed Ollama (architectures `qwen35moe`/`gemma4` unrecognized); mistral-small substituted (HANDOFF.md Phase 4 + caveat).
- HANDOFF.md final update 01:04, 2026-05-25; pending item #1: "Write Chapter 7." (`coded_project/secreqgen/docs/HANDOFF.md`, CURRENT STATE section.)
