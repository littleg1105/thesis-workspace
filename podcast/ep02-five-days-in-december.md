# Episode 2 — Five Days in December
*The Null Result — episode 2 of 8*

**NORA:** December thirty-first, 2025. The same date that's printed on the proposal, as it happens. It's one thirteen in the morning, and a file called Examples dot md lands in the test-cases folder. First line, quoting: "Now I'll create the comprehensive final report..."

**THEO:** That's an AI talking to itself.

**NORA:** A deep-research assistant. Fifty numbered web citations, star ratings for documentation quality — Bitwarden five stars, Keycloak five stars. It shortlists ten open-source projects and even proposes a rollout order. Phase one: keycloak, strapi, nextcloud.

**THEO:** And?

**NORA:** One seventeen — four minutes later — keycloak's user stories file exists. One eighteen, keycloak's answer key. One nineteen, strapi. One twenty-one, nextcloud. The exact trio the report recommended. In order.

**THEO:** He's hand-building an evaluation dataset at one in the morning. On New Year's Eve.

**NORA:** And as far as the file dates can tell, he finishes it the same day. The other seven projects' answer keys land that afternoon, around three. The last user stories at twenty to five. Ten projects. One day.

**THEO:** Okay, so that's this episode's question, basically. What can you actually build in five days — and can you trust a single number it gives you?

**NORA:** Watch him find out.

**THEO:** Hang on — five days? You just described one day.

**NORA:** The dataset was the last day. Rewind. December twenty-seventh, quarter to two in the afternoon: git init. Empty repository, named SecReqGen. By that evening the skeleton's up — config, schemas, tests. December twenty-eighth, the entire ingestion side: loaders for markdown, PDF, Word, YAML. A chunker that respects section headings and keeps chunks around five hundred twelve tokens. Metadata tagging, embeddings, a vector database underneath. That's day two.

**THEO:** Day two. I've had tickets open longer than that for a firewall rule.

**NORA:** December thirtieth, the generation side — a hand-rolled client for Ollama, prompt templates, a retriever, the generator itself — plus most of the grading machinery: the matcher, the metrics, the baseline runner. New Year's Eve, the command line to drive it all. Four hundred seventy-four unit tests passing.

**THEO:** Give me the shape of it, though. "RAG pipeline" is doing a lot of work in that sentence.

**NORA:** Five stages. You feed it a project's documentation — chunked, embedded, stored. Then you hand it a user story — "as a user, I want to reset my password" — and it fetches the most relevant chunks of that documentation, staples them into the prompt, and asks a local model to write the security requirements. Then the evaluator grades the output against the answer key.

**THEO:** So it's an exam, run twice. Once closed-book — just the model and whatever it soaked up in training. Once open-book — same model, same question, but it gets to look things up in the project's own docs first. And the thesis question is whether the open-book exam beats the closed-book one.

**NORA:** The exam from last episode — now you've met the machine that runs it.

**THEO:** And it all went up in five days. Cleanly?

**NORA:** (dry) Define cleanly. A chunk of it went to fights that had nothing to do with the thesis. For one: macOS was hiding files from Python.

**THEO:** Hiding — what?

**NORA:** Sequoia's filesystem kept setting a BSD "hidden" flag on the little path files pip creates. And Python, since a security fix, silently skips hidden path files. So a package would install and then refuse to import. No error. Nothing. There's a CPython issue for it — one one three six five nine. George's first fix was flipping the flag off with chflags, and the flag kept coming back. That's an evening, gone. He eventually surrendered and bypassed the whole mechanism with PYTHONPATH.

**THEO:** So the install says fine, the import fails, and no part of the system tells you. I hate silent failure modes. Every bad week I've ever had started with one.

**NORA:** Noted. Fight two: the vector database, ChromaDB, ships with telemetry on. It phones usage analytics to PostHog — a third-party analytics company — and a version mismatch made it spray error logs on every launch. "Failed to send telemetry event ClientStartEvent."

**THEO:** Wait, this deserves its ten seconds. This is a local-first security tool. The entire pitch of running your own model on your own Mac is that nothing leaves the building. And the database underneath it is calling an analytics company by default. If I found that in a vendor assessment it's a written finding. Default-on telemetry in security tooling is—

**NORA:** Anyway—

**THEO:** Anyway. He killed it with one environment variable. But I'm right.

**NORA:** You're right. So that's the machine. Now the dataset — because this is the part I'd defend in front of a committee. Ten real projects, deliberately mixed: an identity server, a password manager, GitLab, a file-sync platform, a chat server, a federated social network, a headless CMS and a classic one, a forum, a monitoring stack. Per project, seven or eight hand-written user stories — seventy-nine total. Then the answer key: two hundred fifty-six ground-truth security requirements. Twenty-four to twenty-nine per project.

**THEO:** Written how? Because this is where evaluation datasets usually go mushy. Generic checklists. "Use strong passwords."

**NORA:** The opposite. The recipe: pull the project's real CVE history from the NVD, the last couple of years. Map each CVE to the user story it broke. Then write the requirement that would have prevented the actual breach.

**THEO:** Give me one.

**NORA:** Keycloak, requirement KC-GT-004: "Redirect URIs must be validated using exact string matching. Wildcard patterns in redirect URIs must be rejected" — or strictly validated, he allows — "to prevent open redirect attacks." Citing CVE-2023-6927.

**THEO:** That one's real. Keycloak let you register redirect URIs with wildcards, and a crafted wildcard means the token from a login flow can get delivered to a domain the attacker controls. Your single sign-on becomes a token vending machine. And the safe reading is exact match, full stop — that's the patch, written as a sentence, before the patch existed.

**NORA:** GitLab's answer key hangs off the nine point nine — the account takeover—

**THEO:** No — you're blending the two GitLab ones. The arbitrary file write through workspaces is the nine point nine. The account takeover is a flat ten. CVE-2023-7028. You could request a password reset and have the reset link delivered to an email address you supplied. No interaction from the victim at all. CVSS ten point zero. You can go years without seeing a ten.

**NORA:** Ten. Stand corrected.

**THEO:** That's the case I was gesturing at last episode, by the way — password reset, the requirement that would've stopped a real breach. This dataset contains the actual breach. Mastodon?

**NORA:** Mastodon's answer key descends from the Cure53 audit — Mozilla paid for it. Arbitrary file write through media processing. Cross-site scripting through link preview cards.

**THEO:** A social network where a media attachment can write files on the server. Sure. Okay, so the answer key is CVE-grounded. Now my suspicious question: who wrote it, and when? Because if a model wrote the answer key, the exam grades a mirror.

**NORA:** The documented answer: George wrote all two hundred fifty-six requirements himself, before any LLM ever saw the user stories. And each one traces to a public CVE record written by independent security researchers. The model gets graded against an external standard, not against itself. That's the defense. And there's a candid footnote in the status report, which I respect: he wrote them with the style of LLM output in mind. Phrased so a language model's answer could plausibly match them.

**THEO:** So the content is independent. The wording is... sympathetic.

**NORA:** Both true, and I'd say both out loud in the defense. Oh — and clock what's missing. The proposal, dated that very same day, promises twenty-five stories from OWASP Juice Shop, the deliberately broken training app. Juice Shop never appears again. Anywhere. It was quietly replaced by ten real projects with real breach history before the paperwork even reached the university.

**THEO:** A better dataset, and also not the one he told them he'd build.

**NORA:** That's the pattern with this project. You only see the pivots in the files. So — machine built, answer key written. Now back up to the one-A.M. session, because he didn't wait for the other seven projects before grading. One forty-nine in the morning, twenty-seven minutes after nextcloud's answer key hits the disk, the first verdicts print. Keycloak: open-book beats closed-book by twenty-two percent. Target met. Strapi: up one hundred seventy-two percent. Target demolished.

**THEO:** And nextcloud?

**NORA:** Minus one hundred. Closed-book scored something. Open-book scored zero — a flat zero. Total failure, same pipeline, same half hour.

**THEO:** One of these things is not like the others.

**NORA:** It gets stranger. Twenty-four minutes later — two thirteen, same night — there's a second summary file. In between, he's cloned the actual repos and ingested real documentation. Five hundred seventy-three chunks, most of them keycloak's official docs. The book gets thicker. He reruns keycloak. The twenty-two percent win becomes a loss — minus two point six.

**THEO:** Same project. Same night. Opposite verdicts. And the only change is we gave the open-book exam a bigger book?

**NORA:** A bigger book made it worse. And the diagnosis in the log that night is genuinely sharp: it's the wrong kind of book. Keycloak's documentation tells you how to configure OIDC. The answer key wants "reject wildcard redirect URIs." Configuration manuals versus breach postmortems. So what comes back from retrieval reads plausible and useless, and the model gets dragged toward it.

**THEO:** I believe that diagnosis, for what it's worth. It's like handing a line cook the appliance manuals and asking for a menu— no, closer: it's the junior engineer handed the admin guide and asked for a threat model. Wrong genre of knowledge.

**NORA:** You believe it. I want it on record that we can't actually know it from this data, because every number we just said is a single run. One roll of the dice per verdict. Hallucination rates in that first batch sat between fifty-five and eighty-six percent — the model free-associating plausible requirements — and all these dramatic swings live inside that noise.

**THEO:** Sure, but the diagnosis isn't a number. It's a mechanism. Somebody read the outputs and found config-manual gravel in them. That's evidence. Not statistics — evidence.

**NORA:** A mechanism inferred from one dice roll is a hunch with confidence. We're going to keep having this argument, I suspect. Park it — because the chaos isn't done. That evening, quarter to ten — because apparently the man did not sleep, or slept and came back for more — a second pass runs all ten projects with the small model, llama3-8B. There's a summary file. I want to read you its header. "Evaluator: Claude Opus 4.5."

**THEO:** The analysis of the AI experiment was written by an AI.

**NORA:** Noted without comment. Five of eleven evaluations met the twenty-percent target — eleven because keycloak got graded twice, thick book and thin. But the real finding hides in a model comparison off to the side. He swapped llama3-8B for a much bigger model — qwen3-30B — and only looked at closed-book scores. Joomla with the small brain: about twenty-six percent. Same closed-book exam, big brain: forty-two.

**THEO:** Hold on. Sixteen points from swapping the brain. Did the open book ever buy that much?

**NORA:** In raw points? Not anywhere in the December data. And that forty-two — the big model's closed book — beat the small model's best open book, which was thirty-nine. The summary leans into it, proposes it as the thesis: "Option B: model capability beats RAG context, recommended." Then, next recommendation, and I quote: use the big model for the final results because "higher absolute metrics look better."

**THEO:** (beat) That sentence should itch. "Looks better" is not a methods section.

**NORA:** File the itch. There's also a threshold sweep in there that tells you how much any of this means. The grader scores a match by semantic similarity, and there's a strictness dial. At fifty-five strictness, the closed-book exam scores fifty-three percent. At eighty-five, the same answers score two. And the open book only wins at exactly one dial setting — zero point eight zero — sandwiched between settings where it loses.

**THEO:** So the verdict depends on where you park a dial.

**NORA:** On to New Year's Day. He goes after retrieval directly — writes a hand-built SECURITY_KEYWORD_MAP, thirty-odd mappings, so a story that says "registration" also searches for PBKDF2, Argon2, key derivation. Plus a sterner prompt: "You MUST reference this documentation," capitals his. Write "keyword map" in the margin somewhere. It comes back.

**THEO:** Ominous. Noted.

**NORA:** Same day, the log describes the correction I'd been waiting for: isolate the projects. Each one evaluated alone, only its own docs in the database. The run stamp on the summary says January fourth, just before eight in the evening — the method entry's dated the first, don't quote me on which mattered. And bitwarden comes back with a banner. In the output, verbatim: "THESIS SUCCESS: RAG shows plus one hundred percent F1 improvement!"

**THEO:** Bitwarden cracked it. Print the poster.

**NORA:** Bitwarden's closed-book F1 was zero. Flat zero. Open-book scored about four percent — and its knowledge base held zero chunks, by the way. An open book with no pages. The improvement formula divides by the baseline — division by zero — so the code catches it and caps the improvement at plus one hundred. Zero to four, reported as a triumph. Same file, gitlab goes nine percent to zero: minus one hundred. An earlier table — phase two — handled the same situation by literally printing "plus inf percent."

**THEO:** Plus infinity. In a results table.

**NORA:** And the very next line of the same output is an error: "Failed to generate for BW-US-008," a Python attribute error. One of bitwarden's eight stories silently produced nothing, and the banner printed anyway.

**THEO:** The victory lap and the stack trace in the same breath. What was the rest of the spread?

**NORA:** Mastodon plus one forty. Keycloak — with its five hundred forty-eight chunks of documentation — minus seventy-two. Every verdict a coin flip, and every coin flip wearing a percent sign. That bitwarden plus-one-hundred, by the way — remember it. It has a career ahead of it.

**THEO:** Here's my actual question though. Does he believe any of this? Because you're describing a machine that generates headlines, and I can't tell whether the man is buying them.

**NORA:** That's the striking part. Read the log and he mostly isn't. The ten-project entry in the same log — dissecting a different bitwarden plus-one-hundred, from the shared-book runs, zero to eight — notes that the knowledge-base search for bitwarden returns zero chunks. The book was five hundred seventy-one chunks of keycloak. His own verdict on his own headline: this "isn't true RAG benefit" — it's prompt engineering plus the model's training data. And his decisions list says: report honest findings, RAG helps some projects and hurts others.

**THEO:** So the code prints THESIS SUCCESS, and the author's log underneath says don't trust it. Same log. Same man.

**NORA:** And one more thing about that grader, since you keep asking whether the tool works. In the partial matches there's a generated requirement: derive the master key with PBKDF2-SHA256, minimum six hundred thousand iterations. The answer key's version says nearly the same words. It scored point seven four. Passing was point eight.

**THEO:** That's the same requirement. Any human reviewer marks that correct. So the scoreboard can miss a right answer.

**NORA:** At this strictness, routinely. Which cuts both ways, and no, we're not resolving your "maybe the tool's better than its score" theory tonight either.

**THEO:** Parked. Twice in one episode. So where does the sprint end?

**NORA:** Two facts, and not in the order you'd want. The last commit is January first, two minutes past one in the afternoon: "Add LLM-as-Judge verification module (WIP)." A second model to grade the first model's homework. The judge.

**THEO:** Huh. The last thing he commits is a machine for doubting the other machine.

**NORA:** Half-builds. It's flagged work-in-progress. And the last sign of life anywhere is that run stamp — January fourth, the isolated evaluation, sitting on disk, uncommitted. Then— nothing. No commit on January second. None the rest of January. None in February. March. April.

**THEO:** The repo goes dark.

**NORA:** Four months. Five days of building, one day of answer keys, a pile of numbers the author himself didn't trust, a keyword map, half a judge. Then silence.

**THEO:** Where'd he go?

**NORA:** That's next time.

---

## Show notes

- Build timeline: first commit 2025-12-27 13:44 (git init); ingestion pipeline 2025-12-28; generation stack (Steps 3.1–3.6) + evaluation framework (Steps 4.1–4.4: matcher, metrics calculator, baseline runner, evaluation pipeline) 2025-12-30; evaluation CLI wired (Step 4.5) 2025-12-31; 474 unit tests + 8 integration tests. Sources: secreqgen git log; `notebookLM_knowledge_base/99_SUPERSEDED_log.md` (Phase 2–4 entries).
- Dataset timestamps (one-day curation inferred from file mtimes — circumstantial): `coded_project/real_test_cases/Examples.md` mtime 2025-12-31 01:13, opens "Now I'll create the comprehensive final report...", 50 numbered citations, star-rated docs, proposed Phase 1 = keycloak/strapi/nextcloud; keycloak `user_stories.json` 01:17 and `ground_truth.json` 01:18; strapi 01:19–01:20; nextcloud 01:21–01:22; remaining seven ground truths 14:59–15:21, last user stories 16:40 same day.
- Dataset totals: 10 projects, 79 hand-written user stories (7–8 per project), 256 CVE-grounded ground-truth requirements (24–29 per project), authored before any LLM saw the stories, but styled with LLM output in mind (both stated on air). Sources: `notebookLM_knowledge_base/45_ground_truth_methodology.md`; `03_thesis_status_report.md` §10.
- Quoted requirement: KC-GT-004 "Redirect URIs must be validated using exact string matching. Wildcard patterns in redirect URIs must be rejected or strictly validated to prevent open redirect attacks" (CVE-2023-6927), in `coded_project/real_test_cases/keycloak/ground_truth.json`.
- CVE anchors used on air: gitlab CVE-2023-7028 (CVSS 10.0 account takeover via password-reset email, no user interaction) and CVE-2024-0402 (CVSS 9.9 arbitrary file write); mastodon Cure53-audit criticals CVE-2023-36460 (file write via media processing) and CVE-2023-36459 (XSS via oEmbed preview cards).
- Yak-shaving: macOS Sequoia APFS set the BSD hidden flag on pip's `.pth` files, which Python silently skips (CPython #113659); `chflags nohidden` fix kept reverting, replaced by PYTHONPATH (`scripts/setup-venv.sh`). ChromaDB 0.4.24 default telemetry to PostHog produced "Failed to send telemetry event ClientStartEvent: capture() takes 1 positional argument but 3 were given"; disabled 2025-12-29 via `CHROMA_TELEMETRY_ENABLED=false`. Source: `99_SUPERSEDED_log.md`.
- Phase 1 (2025-12-31 01:49 — 27 min after the last Phase-1 dataset file; threshold 0.75 / partial 0.60): keycloak +22.1% MET (F1 11.43%→13.95%), strapi +172.7% MET (6.67%→18.18%), nextcloud −100.0% NOT MET (5.13%→0.00%); hallucination rates 55–86%. Source: `coded_project/real_test_cases/phase1_summary.md`.
- Phase 1 final (same night, 02:13; 573-chunk KB: 548 keycloak docs + 23 strapi + 2 system contexts): keycloak flipped to −2.6% NOT MET (10.81% vs 10.53%). Source: `coded_project/real_test_cases/phase1_final_summary.md`.
- Phase 2 (2025-12-31 21:44, header "Evaluator: Claude Opus 4.5"): 5/11 llama3:8b evaluations met the 20% target; gitlab row printed "+inf%"; model comparison qwen3:30b zero-shot joomla 42.31% vs llama3:8b 25.64% (+65%; in percentage points larger than any December RAG delta — best llama3:8b RAG score was joomla 38.71%; strapi's +172.7% remains the largest relative RAG gain); threshold sweep: aggregate baseline F1 53.2% @0.55 → 2.4% @0.85, RAG ahead only @0.80 (+26.8%), losing at 0.75 and 0.85; "Option B: Model Capability > RAG Context (Recommended)" and "higher absolute metrics look better" quoted verbatim. Sources: `coded_project/real_test_cases/phase2_summary.md`; `threshold_analysis.json`.
- Isolated per-project evaluation (methodology log entry dated 2026-01-01; summary JSON timestamp 2026-01-04 19:59, threshold 0.8): bitwarden kb_chunks 0, F1 0.0→0.0435, output banner "✓ THESIS SUCCESS: RAG shows +100.0% F1 improvement!" directly above "[rag] Failed to generate for BW-US-008: 'str' object has no attribute 'get'"; gitlab 9.3%→0.0 (−100%); mastodon 8.3%→20.0 (+140%); keycloak (548 chunks) 13.0%→3.6 (−72%). Partial-match example: PBKDF2-SHA256 600,000-iterations requirement scored 0.736 similarity, below the bar. Source: `coded_project/real_test_cases/isolated_evaluation_summary.json`; `99_SUPERSEDED_log.md`.
- The "isn't true RAG benefit" analysis is the log's 2026-01-01 "Full 10-Project Evaluation" entry, dissecting the shared-KB bitwarden +100% (0.00%→8.00% on the 571-chunk Keycloak-only KB; "KB search for 'bitwarden PBKDF2' returns 0 chunks"); verbatim: "This isn't true RAG benefit - it's prompt engineering + LLM training data." Decisions list includes "Report honest findings: RAG helps some projects, hurts others." Source: `99_SUPERSEDED_log.md`.
- 2026-01-01 "fix": `SECURITY_KEYWORD_MAP` (30 mappings, e.g. "registration" → PBKDF2/Argon2/key derivation) in `src/secreqgen/retrieval/retriever.py`, plus prompt restructure ("You MUST reference this documentation"); log claims bitwarden −31.1% → +14.7% ("46 percentage point swing") — model and threshold both changed between those rows. Source: `99_SUPERSEDED_log.md` (2026-01-01 RAG Pipeline Diagnosis and Fix).
- Last pre-gap commit: 2026-01-01 13:02, "Add LLM-as-Judge verification module (WIP)"; last activity of the sprint is the uncommitted isolated-evaluation run stamp 2026-01-04 19:59; next commit 2026-05-03. All figures in this episode are single-run, pre-methodology-era numbers, later superseded (see the `99_SUPERSEDED_log.md` header table).
