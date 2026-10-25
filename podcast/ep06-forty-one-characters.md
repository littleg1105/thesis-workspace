# Episode 6 — Forty-One Characters
*The Null Result — episode 6 of 8*

**NORA:** May nineteenth, 2026. A Tuesday. There's a JSON file open on a Mac — one of a hundred and sixty the pipeline wrote that week — and a little script is walking through the cross-family results, computing a statistic that appears in no report and no plan. Average length of the retrieval context. In characters.

**THEO:** Not F1. Not a p-value. Character count.

**NORA:** A sanity number. The kind of thing you compute just to get a feel for the data. And it comes back: forty-one.

**THEO:** Okay.

**NORA:** Next cell — different project, different model. Forty-one. Next cell. Forty-one. Sixteen cells in the matrix, and the average retrieval context length in every one of them is exactly forty-one characters.

**THEO:** Averages don't do that.

**NORA:** Almost never. An average lands on the same whole number sixteen times out of sixteen for one of two reasons. Either the values underneath are identical, or the report is rounding and the truth is hiding in the decimals. Either way, you open the raw files.

**THEO:** So that's the question this time. What were all those experiments actually measuring?

**NORA:** Because by the end of that afternoon, we know what they weren't.

**THEO:** Back up. Why is anyone counting characters on a Tuesday afternoon?

**NORA:** Because of the morning. The cross-family matrix finishes — the sixteen cells we left off on. Four models, four projects, ten paired runs each. Tidy p-values. There's a verdict summary already drafted, and the draft says the keycloak anchor "evaporates outside qwen3."

**THEO:** The complete thesis story. Sitting on disk.

**NORA:** And George looks at it and says — verbatim, it's quoted in the audit doc — "I don't necessarily trust the stats."

**THEO:** No failing test. No number out of place. Just—

**NORA:** A feeling. The most expensive sentence in the whole project, and it's a feeling. So he asks for a manual audit of the raw outputs. Not the aggregates — the actual text the models saw and produced. Step one is getting a lay of the land: pull every retrieval payload out of the archives, average the lengths. Forty-one.

**THEO:** And forty-one means something.

**NORA:** Forty-one is a fingerprint. There's one string in that retriever that's exactly forty-one characters long, and it's the fallback line. Quote: "No relevant security documentation found."

**THEO:** Hang on, let me— "No relevant security documentation found." Thirty-six letters, four spaces, a period. ...Forty-one.

**NORA:** Forty-one. It's the polite shrug — what the retriever says when nothing clears its bar. And this is where the rounding theory dies, because they don't stop at the average. They open individual run files by hand — five of them, three projects, three models. Same string. Every story, every run. Then the full pull: one thousand two hundred seventy-eight retrieval queries in that matrix, and every single one returned this string. Not one document. Not one chunk.

**THEO:** Not once. Twelve hundred tries. In my world a total failure is almost a relief — intermittent means haunted. A hundred percent means one cause.

**NORA:** And that's only what the flight recorder caught — the raw archives go back to May seventeenth and no further. But the threshold is the same threshold since December. The retriever changed around it; the bar never moved. Path A, the sub-test, the phase-one stuff — all of it ran into that bar. Every experiment this project ever ran whiffed exactly the same way.

**THEO:** So the open-book exam.

**NORA:** Never had a book. Five months of "RAG versus baseline," and the RAG condition was the same closed-book exam with a note stapled to the top saying: the library was closed today.

**THEO:** And the books existed. That's the part I can't get past. You told me ingestion worked.

**NORA:** Ingestion worked perfectly. The ingest logs confirm it — anywhere from ten to five hundred forty-eight chunks per project, embedded, indexed, sitting in the vector database. The book was on the shelf.

**THEO:** The librarian just never handed it over. Okay. Why.

**NORA:** One number. The retriever finds the five nearest chunks to the query, then filters: keep anything with similarity of at least zero point seven. That's the config default, set back in December.

**THEO:** Seventy percent similar. Sounds reasonable.

**NORA:** Sounds reasonable, and that's the trap — it's not how this embedding model scores. The audit ran a real query against keycloak's corpus: "OIDC Authorization Code Flow with PKCE." Top hit was a chunk about the Authorization Code flow. Exactly the right document.

**THEO:** Score?

**NORA:** Point five-nine, give or take. And that's what a bullseye looks like for this model on this corpus — genuinely relevant matches top out around point six, maybe point six-five on a very good day. The bar was point seven. The bar was above the ceiling.

**THEO:** So it's not tuned badly. It's unreachable.

**NORA:** Empirically unreachable. Five months of queries, and not one ever crossed it. Every query, the filter empties the list, and an empty list formats to — say it with me — "No relevant security documentation found." No exception raised. No warning logged. As far as the code is concerned, every one of those queries succeeded.

**THEO:** That's the detail that would keep me up at night. In my world we argue about fail-open versus fail-closed — a firewall that fails open is bad, but at least it shows up in the traffic. This thing failed *polite*. It failed with a grammatical sentence. Reassuring, even.

**NORA:** And the sentence went straight into the prompt. The RAG template has a slot for retrieved context, and the whiff string filled the slot. So every "RAG" prompt looked normal. Anyone eyeballing one sees a context section with words in it.

**THEO:** It looks like a working system from every angle anyone was actually looking from.

**NORA:** Which is why it took five months. Until May seventeenth, nothing saved the raw outputs. The pipeline persisted aggregates — F1, the rank test, effect sizes — and discarded everything underneath. You could reproduce the numbers forever. You could never look at what produced them.

**THEO:** The patch. The one you told me to hold onto.

**NORA:** The flight recorder. George asks for it on May seventeenth, almost in passing: write every raw model output and every retrieved context to disk. Two days later it's the only reason any of this is findable — including the three gemma4 cells that had started before the patch landed and got relaunched that same night. No patch, no forty-one, no audit — that bug rides all the way to the defense on two days of margin. The patch is the entire reason this episode exists. Which — small detour. The original flight recorder, the aviation one. David Warren, Australian scientist, nineteen-fifties, proposes recording the cockpit after crashes nobody could explain — and for years nobody wants it. I think the pilot unions called it a spy in the cockpit. An instrument whose only job is telling you what actually happened, and the first reaction was no thanks. Anyway—

**THEO:** Anyway. You know what this rhymes with, though. Episode one. The transcript.

**NORA:** "Thank you very much." Sixty-odd times.

**THEO:** An AI at the most important meeting of the year, confidently producing nothing — and the file saves, the format validates, everything downstream nods along. Same failure shape. Whisper papered over silence with politeness. The retriever papered over failure with a full sentence. And nobody ever—

**NORA:** So. Damage report. What dies on May nineteenth. Path A — the N-of-twenty flagship. Four positives, two negatives, four nulls, all ten projects. Dead as a RAG measurement.

**THEO:** Mastodon's big plus. Keycloak's one point five.

**NORA:** Gone. The qwen3.6 sub-test — six of ten verdicts shifting under the model swap, the entire last episode. Dead as a RAG measurement. And the sixteen-cell cross-family matrix that finished that morning was dead on arrival. It never got to be alive.

**THEO:** And bitwarden's plus-one-hundred was dead before any of this.

**NORA:** Died at N-of-ten with the wrong book in its bag — the twenty-three Strapi chunks. Which, we now know, it never even opened. Wrong book, never read — those chunks sat behind the same unreachable bar as everything else. So here's the eulogy, because I've been keeping a tally: every headline this project ever produced died on contact with a second look. The plus-one-hundred died at a second run. The anchor died at a second model. And now the scoreboard dies at a second glance at a character count.

**THEO:** You have a refrain about this.

**NORA:** Every number on this show dies eventually — yes. This is the dark version, because this time they didn't die one by one. They all died at once, of the same disease. And what makes it sting: these were *good* numbers. P-values under zero point zero one. Directions stable from N-of-ten to N-of-twenty. Verdicts that came back identical every time you re-ran the same model. Run the broken pipeline a hundred more times, you get the same answers a hundred more times.

**THEO:** That's the mock all over again, isn't it. The three A.M. veto. Perfectly reproducible, measuring nothing.

**NORA:** Same shape, worse case — the mock got caught in one night, and this ran for five months. Reproducibility is not validity. You can replicate a wrong measurement forever. Replication tells you your instrument is stable. It cannot tell you your instrument is pointed at the thing you care about.

**THEO:** Okay — wait, though. The verdicts weren't noise. Keycloak beat baseline ten runs out of ten. Something real produced that. If retrieval never returned anything, what was the experiment?

**NORA:** Prompt structure. The one actual difference between the two conditions: the "RAG" prompt was slightly longer, because it carried the whiff string in its context slot. That's it. That was the experimental variable for five months. Add a sentence to a prompt and the model's output shifts — sometimes toward the answer key, sometimes away, differently per project, differently per model.

**THEO:** So the positives, the negatives, last episode's six-of-ten — all of it is "what happens when you staple a note to the exam."

**NORA:** Measured with perfectly good statistics. The audit is careful about this: the verdicts are real statistical signals — of the wrong thing. The math was right the whole time. Wilcoxon doesn't know what a retriever is.

**THEO:** Alright, hold on, because I've had a suspect since you said the word "similarity." The formula. Somewhere in that pipeline a distance becomes a similarity score — one minus distance over two. That's not cosine anything. That's made up. That's your bug — has to be at least part of it.

**NORA:** First suspect the audit hauled in, too. And it's innocent. Chroma, the vector store, returns *squared* L2 distance for this index. For normalized vectors, one minus squared-distance-over-two is exactly cosine similarity. They cross-checked it by hand against raw embeddings and it matched to four decimal places. The docstring was misleading. The formula was right.

**THEO:** Huh. So the line that looked wrong was fine, and the line that looked fine — a default in a config file — was the killer.

**NORA:** A default probably set in thirty seconds, five months earlier. And while they were in the archives, they found something better than a bug. Spookier. Keycloak, story eight — session management. Ten paired runs. In the RAG condition, the model's first generated requirement clears the zero-point-eight-five match bar in ten runs out of ten.

**THEO:** That's the anchor doing anchor things. Consistency.

**NORA:** At similarity zero point eight seven three zero — and then twelve more digits. Identical to all sixteen decimal places. In every one of the ten runs.

**THEO:** Sixteen decimals don't repeat by luck.

**NORA:** They repeat when the text is literally the same. Temperature zero point one, a fixed prompt — the model was emitting the exact same requirement, character for character, run after run. The baseline prompt cleared the bar in two runs of ten. That gap — deterministic lock-in on one side, not on the other — is what the strong-positive keycloak verdict was made of.

**THEO:** So the most reproducible result in the thesis was reproducible because a language model was stuck in a groove.

**NORA:** A groove the whiff string carved. Determinism, not retrieval. Same evening, the fix goes in. Threshold zero point seven becomes zero point four. One line in config, a long forensic comment pointing back at the audit doc, and regression tests — including the one that would have caught all of this: build a tiny corpus, ask a relevant question, assert the answer is not the whiff string.

**THEO:** How big was the test suite while this went undetected? Four hundred something?

**NORA:** Four seventy-four at New Year's. More by May. And none of them asked the one question that mattered: did you ever actually retrieve anything.

**THEO:** A test for everything except the point of the tool.

**NORA:** Then they point the fixed retriever at keycloak's corpus and re-run the audit's test queries. The PKCE query that used to whiff comes back with five chunks. And a deliberately off-topic one — something about quantum chromodynamics — still whiffs. Correctly. The fix is not "lower the bar until everything passes." Then validation, end to end, same night. Eight forty-two: mastodon, two runs. Mastodon's corpus is ten chunks of README, and one story in eight comes back with real documents — which makes that one story, as far as the archives can tell, the first retrieval-augmented generation this system ever performed. The other seven whiff honestly, because the docs simply don't cover those topics.

**THEO:** Honest whiffs. That's new.

**NORA:** Nine oh-seven: keycloak, two runs, the five-hundred-forty-eight-chunk corpus. Eight stories out of eight retrieve real content. Actual sections — redirect URI recommendations, client registration authentication, JWT grant examples. Six to ten thousand characters of document per story.

**THEO:** Against forty-one.

**NORA:** Against forty-one. Real pages in the slot where the shrug used to live.

**THEO:** (dry) Five months in. The tool's first day on the job.

**NORA:** The two-run F1 nudged up about plus point zero three, which is statistically toothless but direction—

**THEO:** Don't. Do not put a number on two runs. Not on this show. Not this episode of all episodes.

**NORA:** ...Fair.

**THEO:** Okay. Framing fight. You've been narrating this day like it's the best thing that ever happened to the thesis.

**NORA:** It might be the best day of the thesis.

**THEO:** It's the day George found out his tool never worked. Not "worked badly." Never once did the thing on the label. If a client had been paying for RAG-enhanced requirements since January, they'd been getting a placebo with a note stapled to it. Where I come from, that's a breach disclosure. Not a triumph.

**NORA:** And where I come from, the instrument caught it. The per-story stats surfaced how thin the signal was. The flight recorder caught the payload. A human's gut pulled the thread, and the whole thing unraveled in one afternoon — root cause, fix, regression tests, validation, all documented by eighteen past nine. Most broken pipelines never get an autopsy that clean. They just get published.

**THEO:** The machinery he built in May catching the bug he wrote in December. You're grading the recovery. I'm grading the five months.

**NORA:** I'm grading what's left standing. The verdicts were never going to be the thesis. The machinery that kills wrong verdicts might be.

**THEO:** And a security team can't ship machinery for killing verdicts. They need the requirements. We're not settling this today, are we.

**NORA:** We haven't settled it in six episodes. Last line of the audit's status section: twenty-one eighteen, May nineteenth. Audit complete. Fix applied. Tests passing. Retrieval validated on the richest corpus, honest on the poorest.

**THEO:** And every empirical chapter of the thesis, as written, invalid.

**NORA:** The defense is months away. What he's got is a fixed threshold, a working retriever — for the first time, an actual open book — and about six days of momentum left in him.

**THEO:** Six days. How do you know it's six?

**NORA:** Because I've seen the last timestamp.

---

## Show notes

- Primary source: `coded_project/secreqgen/docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md`. Trigger: George's verbatim "I don't necessarily trust the stats"; enabled by the Option B raw-outputs patch landed 2026-05-17 (`serialize_individual_result()`, `src/secreqgen/evaluation/multi_run.py:585-598`).
- The whiff: 1,278 of 1,278 archived RAG queries across the 16-cell cross-family matrix (4 models × 4 projects × N=10; 160 raw_runs files on disk) returned the literal string `"No relevant security documentation found."` — 41 characters (36 letters + 4 spaces + period); `avg_chars = 41` in every cell. Confirmed beyond the average by hand-opening 5 individual raw_runs across 3 projects × 3 models (audit doc, Timeline, 05-19 afternoon). Pre-05-17 experiments (Path A N=20, qwen3.6 sub-test, phase 1/2) have no raw archives; their invalidation follows from the unchanged 0.7 threshold — the retriever code changed around it (e.g. the Jan-1 `SECURITY_KEYWORD_MAP`), but the filter bar never moved (audit doc, Timeline + "What this means for the prior empirical results").
- Matrix completeness: the three gemma4 cells that began pre-patch on 05-17 (dirs 15:15 mastodon, 16:04 mattermost, 16:52 bitwarden) were relaunched post-patch that same night — mastodon 23:11, mattermost 23:59, bitwarden 00:48; keycloak × gemma4 first ran 01:39 on 05-18. All 16 cells therefore carry full raw archives. (HANDOFF's note tying 16:52:55 to keycloak is wrong — that directory is bitwarden's interrupted run.)
- Root cause: `RetrievalConfig.similarity_threshold = 0.7` (pre-fix `src/secreqgen/config.py:81-86`), empirically unreachable — real top-hit cosines for relevant matches ~0.45–0.65 (audit examples: 0.586 for "OIDC Authorization Code Flow with PKCE", 0.489, 0.451). Fix applied 2026-05-19: threshold 0.4 (`config.py:80-101`), still configurable via `SECREQGEN_RETRIEVAL_SIMILARITY_THRESHOLD`. Post-fix query checks against keycloak's vectordb: the PKCE query returns 5 chunks (top sim 0.586); "password hashing PBKDF2 Argon2" still whiffs (docs lack those terms — correct behavior); off-topic control "totally unrelated quantum chromodynamics" still whiffs (correct filtering).
- Exoneration: `similarity = 1 − distance/2` (`src/secreqgen/retrieval/vectorstore.py:48`) is correct — Chroma's `l2` space returns squared L2 distance for normalized vectors; manual cosine cross-check matched to 4 decimal places (chroma distance 0.828 → sim 0.586). Only the docstring was misleading.
- Determinism finding: keycloak story 8 (Session Management), qwen3 N=10 — RAG's first generation crossed the 0.85 match threshold in 10/10 runs at similarity 0.8730224370956421 (identical to 16 decimal places); baseline crossed in only 2/10 runs. Temperature-0.1 prompt lock-in, not retrieval, drove the "STRONG +" verdict (audit doc, Evidence 3).
- Invalidated as RAG measurements: qwen3 N=20 Path A (`real_test_cases/*/results_compare_runs_thesis_n20/`), qwen3.6 N=10 sub-test (`.../results_compare_runs_qwen36_latest_n10/`), and the four cross-family N=10 sets (`.../results_compare_runs_{qwen3,qwen36,gemma4,mistral_small_32}_n10/`). Per the audit: real statistical signals of prompt-structure variation, not RAG benefit.
- Fix validation 1 (mastodon × qwen3 × N=2, completed 20:42): 1/8 real retrievals per run (MT-US-007 Federation, 1,288-char context), 7/8 honest whiffs on the 10-chunk README-only corpus — a corpus-inadequacy signal, not a retriever bug, per the audit.
- Fix validation 2 (keycloak × qwen3 × N=2, completed 21:07): 8/8 real retrievals per run against the 548-chunk corpus; contexts 5,985–10,002 chars; example hits `oidc-layers.md > Recommendations > Redirect URIs` (0.59), `client-registration.md > Authentication` (0.56), `jwt-authorization-grant.md > Examples` (0.62). N=2 aggregate F1: baseline 0.068 → RAG 0.097 (Δ +0.029, flagged "statistically toothless" in the audit itself).
- Regression tests: 7 new tests in `tests/unit/test_retriever.py`, incl. `TestRetrievalThresholdRegression.test_relevant_query_does_not_whiff`. The 474 unit-test count dates to 2025-12-31 (episode 2); the suite grew after.
- Timeline anchors (audit doc): cross-family matrix complete morning 2026-05-19 with drafted headline "keycloak anchor evaporates outside qwen3"; payload aggregation + individual-file inspection that afternoon; audit status block written 21:18.
- Ingestion was never the problem: 10–548 chunks per project confirmed by ingest logs (mastodon 10, bitwarden 133, keycloak 548).
- Callbacks: "Thank you very much" — literal count 70 lines, `0 - Stage - Presenting Ideas and Initial Proposal/1stMeeting.log` lines 555–624 (contiguous); said aloud as "sixty-odd" per E1's on-air hedge — the final repetition spans a single 22-second timestamp. Bitwarden "+100%" and the 23 Strapi chunks (E2/E4), revised this episode: never retrieved, same unreachable bar. The autopilot mock veto (E3). The David Warren flight-recorder history is general aviation lore, hedged on air ("I think").
