# Episode 4 — It Depends
*The Null Result — episode 4 of 8*

**NORA:** May third, twenty twenty-six. The multi-run machinery got its sign-off at 12:54 — and by that same afternoon, per the folder dates, it's chewing on real data. First target: the project with the best headline in the entire repo.

**THEO:** Bitwarden. The plus one hundred percent.

**NORA:** The January-fourth number. "THESIS SUCCESS" in the log, exclamation mark included. So the new protocol goes in for confirmation. Ten paired runs — on a new model, incidentally. The 82-billion-parameter cerebras build George actually wanted turned out to be flat broken in Ollama. Error message: "does not support generate."

**THEO:** Great start.

**NORA:** So it's qwen3-30B from the very first pilot — picked in a quick literature review, partly for continuity with the December experiments. The protocol: closed-book, open-book, ten times each, proper matched pairs.

**THEO:** And?

**NORA:** Both conditions land at essentially the same score — about 0.13 F1 apiece, open-book a hair under if anything. The plus hundred doesn't shrink. It dissolves. There was never anything there.

**THEO:** Huh.

**NORA:** That's not the good part. The good part: George opens the vector database to see what bitwarden's retrieval had actually been reading. The entire library for the open-book exam. Twenty-three chunks.

**THEO:** Twenty-three out of...?

**NORA:** Out of twenty-three. That's all of it. And every one of those chunks is documentation for a single npm package. @strapi/permissions.

**THEO:** That's a different project. That's a different project IN THIS STUDY.

**NORA:** A password manager sat its open-book exam with a book about a Node CMS's permissions plugin. How long it had been like that, the files don't say. Nobody noticed, because the grade barely moved either way.

**THEO:** (beat) So the best result this thesis ever produced was a capped formula sitting on top of the wrong book.

**NORA:** Noise, on contamination, capped by arithmetic. Which sets up the actual question — the one this whole project exists to answer. Does RAG actually help? Asked properly this time: paired runs, real stats, clean books.

**THEO:** Does he get an answer?

**NORA:** He gets an honest one, in three days flat. Whether it's a satisfying one — that's going to be our argument today.

**THEO:** Start with the books, then. You can't test open-book with the wrong book on every desk.

**NORA:** Right. Small driver script, per_project_pilot.sh. For each project: wipe the vector database. Ingest that project's own documentation, nothing else. Then run the ten paired runs. A clean room per project.

**THEO:** Which honestly should have been the design from day one.

**NORA:** Should have. Nobody disputes it now. Four of the ten projects had usable documentation on hand — nextcloud, strapi, bitwarden, keycloak.

**THEO:** Okay. Clean books. What do the four say?

**NORA:** Chunk counts first, because they'll matter. Nextcloud's book is nine chunks. Strapi twenty-three. Bitwarden a hundred and thirty-three. Keycloak, five hundred and forty-eight.

**THEO:** That's a huge spread.

**NORA:** Sixty-to-one, roughly. And the results seem to line up with it. Nextcloud, small positive, nothing significant. Strapi leans negative, not significant. Bitwarden with its own clean book: flat. And then keycloak.

**THEO:** The five-hundred-chunk book.

**NORA:** Ten paired runs, and the open-book condition wins all ten. Not on average — run by run, every single paired comparison. The rank test gives p equals 0.002. Effect size, d of one point nine five.

**THEO:** You keep saying d like I know it. Is one point nine five... good?

**NORA:** One explanation, once, and then I get to just say the numbers. Paired d — d_z in the reports — is how many standard deviations of day-to-day noise the improvement is worth. The runs bounce around on their own; d asks whether the lift is bigger than the bounce. Point two is small. Point eight is large. Anything past one is enormous.

**THEO:** And this is nearly two.

**NORA:** The report allows itself one flex: "There is no run where RAG underperforms. That is what a real positive RAG signal looks like." From this moment, keycloak is the anchor. The result you show the supervisor first.

**THEO:** It makes security sense, too. Keycloak's an identity server — OAuth flows, token signing, redirect URIs. The dangerous mistakes live in details, and the details live in dense official docs. If the open book helps anywhere, it should be there.

**NORA:** One footnote, planted deliberately: the pre-registered primary test on keycloak — the per-story one — is quiet. p of 0.625. Eight stories is not much statistical power. Park it; it comes back at the end.

**THEO:** Parked.

**NORA:** Meanwhile a hypothesis is born, straight out of that four-row table. The one project with five-hundred-plus chunks wins big; everything at or below a hundred and thirty-three does nothing or worse. So: RAG needs a big knowledge base. Call the bar five hundred chunks.

**THEO:** Sounds completely plausible.

**NORA:** Four data points of plausible. Note the birthday — May third. It matters for the obituary.

**THEO:** Obvious next move, then, if big books win—

**NORA:** Scale. Thirty more keycloaks. That same evening — the folder dates cluster around nine p.m., May third — a bootstrap pipeline: hand it a GitHub slug, it fetches the README and SECURITY.md, has the model extract user stories, then generates the answer key with a deterministic rule — story keywords mapped to OWASP ASVS templates. No LLM touches the ground truth. That's the anti-circularity defense.

**THEO:** How many repos?

**NORA:** Thirty-six targeted. Twenty-six come out viable, in about thirty minutes.

**THEO:** Thirty minutes. The hand-built ten ate his New Year's Eve — per the file dates, anyway.

**NORA:** And the failures leave tombstones — empty folders still sitting in real_test_cases. ghost, gitea, neo4j, zitadel. Repos whose READMEs were missing or too short. There's also a bootstrapped project folder just called "server."

**THEO:** Named after which project?

**NORA:** Almost certainly nextcloud. The target list has exactly one slug ending in slash-server — nextcloud slash server — and the script took the last path segment as the name. The folder itself never says. So nextcloud is in that directory twice: once under its own name, hand-built, and once anonymous, machine-made. A dataset that doesn't know its own name, in a study about whether machines understand what a project needs—

**THEO:** Anyway—

**NORA:** Anyway. The evaluation grinds overnight into the fourth — clickhouse just before one a.m., laravel past eight in the morning — through the bootstrapped repos plus a couple of the hand-built ones as controls. Twelve projects in, George pauses it. Deliberately. The numbers are broken in a diagnosable way.

**THEO:** Broken how?

**NORA:** A floor. Baseline F1 between 0.00 and 0.04 almost everywhere — both conditions scoring essentially nothing. And the cause is the machine-made answer key. Concrete case: ClickHouse. The model, with ClickHouse's real docs in front of it, writes "MaterializedView access control." A project-specific requirement, arguably a good one. The template answer key holds generic strings like "implement strong password hashing." The matcher wants 0.85 similarity. No match. Zero credit.

**THEO:** Hang on. The more specific the answer, the worse the grade?

**NORA:** The bootstrapped pipeline penalises good project-specific output — that's near-verbatim from the report. The exact opposite of what the thesis is trying to measure. Twelve evaluations in, paused, written up honestly: a negative finding about auto-generated ground truth.

**THEO:** A day of work and a pile of compute for a dead end.

**NORA:** A dead end reported honestly is a finding — it goes in the thesis. And inside the wreckage, one thing replicates: keycloak, hand-curated, re-run under the identical v3 protocol. d of one point one, p 0.002 again. The anchor holds while the neighborhood floods.

**THEO:** Wedged, then. Four good projects is too few. Thirty-six machine projects is garbage.

**NORA:** So he asks the council. May fourth. And the recommendation comes back in a phrase that becomes the project's motto: scale the analysis, not the dataset.

**THEO:** Meaning don't fix the bootstrap.

**NORA:** Meaning take the ten hand-curated projects — the New Year's Eve ten, real CVEs behind every answer key — and run the full protocol on all of them at N twenty. Twenty paired runs per project, per-project clean book. The plan gets a name: Path A.

**THEO:** Ten projects, twenty paired runs each, on a Mac pushing thirty to fifty tokens a second. How long is that?

**NORA:** The council says go on the fourth; thesis-grade results exist on the fifth. Call it a day of compute, give or take — the timestamps bracket it without itemising it.

**THEO:** And?

**NORA:** Four positive. Two negative. Four null. That split is the thesis.

**THEO:** Names. Give me the positives.

**NORA:** Mastodon, d of one point six nine — the biggest effect in the study. Keycloak, one point five four. Gitlab, one point one. Nextcloud, point nine. All four under p 0.005 on the per-run test.

**THEO:** Nextcloud? The minus-one-hundred-percent disaster from the New Year's chaos?

**NORA:** Same project, same eight stories, now a clean significant positive — under an actual per-project book and a real protocol. Make of that what you like.

**THEO:** And the negatives. Because that's the part that would keep me up at night. The tool actively hurting.

**NORA:** Mattermost: d of minus one, p 0.0007. Strapi, minus point seven. Statistically significant harm. Hand the model the book, it does worse on the exam.

**THEO:** Explain that to me. Genuinely — how does reading the documentation make you worse at writing security requirements?

**NORA:** Best available answer, as of May fifth: the docs mislead it. The answer key is CVE-derived — write the requirement that would've stopped the actual breach. Mattermost's docs are admin-and-configuration material — how to set up, how to— operator stuff. The model reads the retrieved context and drifts toward what the docs discuss, away from what the answer key rewards. The book is on the wrong subject for this exam.

**THEO:** I've watched humans do exactly that. Hand a junior the wrong runbook and they'll follow it off a cliff — confident, well-cited, wrong. Retrieval as a liability. That should scare RAG vendors more than it does.

**NORA:** It's a theory, though — I want that flagged. The methodology can see THAT it hurts: twenty runs, tight p-value. WHY it hurts is a question the thesis explicitly fences off as future work.

**THEO:** Fine. And the big-book hypothesis? Five hundred chunks to clear the bar?

**NORA:** Dead on arrival of the very next table. Mastodon — the single biggest positive in the study — has a knowledge base of ten chunks.

**THEO:** Ten? I thought mastodon was the nine-chunk one.

**NORA:** Nine is nextcloud. Grafana's six. Mastodon is ten. And at the other end, bitwarden's clean book — a hundred and thirty-three chunks, all genuinely bitwarden this time — produces a perfect null. p of 0.97.

**THEO:** So thirteen times the book, nothing. A thirteenth of the book, biggest effect in the study.

**NORA:** Hypothesis born May third, dead May fifth. A lifespan of about forty-eight hours. Every number in this story dies eventually; the hypotheses just die faster than the headlines.

**THEO:** Discourse, grafana, joomla — those are the other nulls?

**NORA:** With bitwarden, yes. Four nulls, reported as flatly as the stars.

**THEO:** Before you unpark that footnote — I can hear you reaching for it — one detour. The actual scores. Not the deltas. The scores.

**NORA:** (dry) You've found the uncomfortable drawer.

**THEO:** It's my job to find the uncomfortable drawer.

**NORA:** Keycloak, the anchor: baseline lands around 0.06 F1, open-book around 0.11. Don't quote me past the second decimal — the aggregates wobble a little depending on which file you read. That's the celebrated doubling.

**THEO:** Eleven percent of the answer key. And the hallucination rate?

**NORA:** Roughly three-quarters of generated requirements, project depending — the reports log 0.72 to 0.79. But that word is doing crooked work. The bar is 0.85 semantic similarity against CVE-derived requirements — deliberately brutal. Below 0.70, a requirement gets branded hallucination even when it's perfectly sensible and just not in the key. And between 0.70 and 0.85 there's a dead zone: near-perfect answers, zero credit.

**THEO:** So "seventy-five percent hallucination" mostly means "wrote things the answer key didn't ask for."

**NORA:** Mostly. Some of it is surely genuine nonsense — nobody has read every line of output. The instrument is a strict ruler measuring small things. Nobody claimed the scores are high. The differences are real; that was always the whole claim.

**THEO:** Security teams don't ship differences. But go on — the footnote.

**NORA:** The fine print, and I insist on it every time because the thesis itself puts it in bold: the pre-registered primary test is null.

**THEO:** Null-null? After all of that?

**NORA:** The primary is the per-story rank test, pooled — all seventy-nine stories across the ten projects, eight per project, strapi runs one short. The question: story by story, does open-book reliably beat closed-book? Pooled p: 0.528.

**THEO:** Point five three.

**NORA:** Point five two eight. A coin flip's cousin. Pooled effect size, plus 0.066 — negligible. Fisher's combined p across projects, 0.98. As null as this show's title. And that's the keycloak footnote coming back, same shape at project scale: quiet per-story, loud per-run.

**THEO:** Then where do the famous numbers live? The one point six nines, the minus one?

**NORA:** Every one of them lives on the per-run axis — which the methodology itself, in writing, before the runs, labeled the sensitivity check. Per-story asks: is this specific user story reliably better open-book? Eight stories per project — chronically underpowered. Per-run asks: is each run's aggregate score better under RAG? Twenty pairs, far less noise. It sees what the primary can't. So yes — every verdict anyone quotes comes off the secondary instrument. Declared secondary in advance, reported as exactly that: the thesis being honest at its own expense. And then it makes the move I admire. The pooled null is itself the finding. Four projects pull hard positive, two pull hard negative; pool them and they cancel to nothing. Run only the pooled test — which is effectively what single-number papers do — and you'd conclude RAG does nothing. The truth is RAG does opposite things in different places, and averaging is how you hide that.

**THEO:** Hm.

**NORA:** So. Does RAG help? It depends on the project. Measured, replicated at the sensitivity level—

**THEO:** It depends. Nora. "It depends" is what every consultant I have ever paid said right before the invoice arrived. A CISO asks: should we put RAG in the requirements pipeline? The thesis answers: depends on the project. That's not an answer. That's a shrug with error bars.

**NORA:** A shrug with p-values, which is more than the literature was offering. The single-run papers say "RAG works," full stop. This says: it helps a lot on four projects, it significantly hurts on two, here's the split, here's the protocol that exposes it, and single runs cannot see any of this. "RAG can make your security requirements worse" — that sentence alone earns the degree. You'd want it on your desk before deploying, no?

**THEO:** I'd want to know WHICH projects, in advance. "It depends" without the "on what" is half a finding. Does the thesis know what it depends on?

**NORA:** Honestly? No. KB size is falsified. What remains is a phrase — "content alignment" — which is a description wearing a predictor's coat. The thesis flags helps-versus-hurts prediction as future work and fences it off. "Beyond the scope I'm targeting for the MSc" — that's in the supervisor pitch, verbatim.

**THEO:** So the deliverable is a rigorous "it depends, and we don't yet know on what."

**NORA:** The deliverable is a method that turns "it depends" from a shrug into a table with p-values. You're not going to like this until it predicts something, are you.

**THEO:** I'll like it when a security team can hand it a project and get back a yes or a no. Park it.

**NORA:** Parked. And credit where due — as of May fifth, this holds together better than anything the project has produced. The status report lists five statements you can defend: the working methodology, the heterogeneity table, two honest negative findings — KB size, and the bootstrap — and the informative null. There's a scripted supervisor pitch, four sentences, plain English. Seven figures rendered for the eventual results chapter.

**THEO:** And the anchor holding it all down.

**NORA:** Keycloak is the reproducibility poster child. Three pilots, run independently across three days: d of one point nine five, then one point one, then one point five four. Same project, same answer key, same verdict, three times. Methodology gives the same answer when you re-run it — that's the sentence the whole thing stands on.

**THEO:** Three pilots. All on the same model, though.

**NORA:** All on qwen3-30B. Every verdict in this episode is one model's opinion, three times over.

**THEO:** Someone should probably check a second one.

**NORA:** (beat) Someone does.

---

## Show notes

- Pilot v1 (bitwarden, N=10, 2026-05-03): the prior "+100% RAG benefit" headline (from `docs/log.md`; the 2026-01-04 isolated eval scored F1 0.0 → 0.043, capped formula) dissolved to ~0.13 F1 in both conditions, RAG slightly negative. Vector DB inspection: 23 chunks total, all `@strapi/permissions` docs. Source: `coded_project/secreqgen/docs/thesis_status_report.md` §7.
- Model swap in pilot v1: `bartowski-cerebras_glm-4.5-air-reap-82b-a12b` failed in Ollama ("does not support generate"); replaced by `qwen3:30b-a3b-instruct-2507-q4_K_M` via mini literature review, matching the architecture of the prior December (phase-2) `qwen3:30b` runs. All pilots in this episode — v1 included — ran on this model. Source: `thesis_status_report.md` §7.
- Pilot v2 (2026-05-03, N=10, `scripts/per_project_pilot.sh`): KB chunks nextcloud 9 / strapi 23 / bitwarden 133 / keycloak 548. Keycloak: baseline F1 0.060±0.024 → RAG 0.107±0.020; per-run Wilcoxon p=0.0020, d_z=+1.947, RAG won 10/10 runs; per-story primary p=0.625, d_z=+0.28 (underpowered at 8 stories). Source: `thesis_status_report.md` §8.
- Pilot v3: 36 repos targeted, 26 bootstrapped in ~30 min on the evening of 2026-05-03 (folder mtimes cluster 21:00–22:00; failures left empty folders: ghost, gitea, neo4j, zitadel). The mis-named `server` folder (21:16) is the nextcloud/server slug — the only `/server` entry in `scripts/repo_targets.txt` (line 40); the bootstrap used the last path segment as the folder name. Evaluation ground overnight into 2026-05-04 (clickhouse 00:55, directus 02:43, kratos 07:31, laravel 08:24); paused after 12 of 36 projects — the 12 include hand-curated keycloak and bitwarden as controls — on the F1 floor effect (baseline F1 0.00–0.04). ClickHouse example: "MaterializedView access control" scored as no-match at the 0.85 threshold. Keycloak v3 replication: d_z=+1.069, p=0.002. Sources: `thesis_status_report.md` §9–10; `notebookLM_knowledge_base/45_ground_truth_methodology.md`; `scripts/repo_targets.txt`; `real_test_cases/` folder mtimes.
- Council recommendation 2026-05-04: "scale the analysis, not the dataset" → Path A, N=20 paired runs on all 10 hand-curated projects, per-project KB. Completed 2026-05-05. Source: `thesis_status_report.md` §11.
- Path A per-run verdicts (d_z / Wilcoxon p): mastodon +1.693 / 0.0002; keycloak +1.544 / 0.0002; gitlab +1.105 / 0.0019; nextcloud +0.900 / 0.0028; discourse +0.011 / 0.816; grafana −0.120 / 0.681; bitwarden +0.029 / 0.970; joomla −0.289 / 0.231; strapi −0.706 / 0.036; mattermost −0.995 / 0.0007. Sources: `thesis_status_report.md` §11; `notebookLM_knowledge_base/60_results_path_a_reports.md`.
- Pre-registered PRIMARY test (pooled per-story, n=79 stories): Wilcoxon statistic 401.0, p=0.52775; pooled d_z=+0.066; paired t-test sensitivity p=0.562; Fisher's combined p=0.98038. Source: `notebookLM_knowledge_base/15_results_meta_n20_thesis.md`.
- KB-size hypothesis (born pilot v2: ~500-chunk threshold) falsified by Path A: mastodon 10 chunks → largest positive; nextcloud 9 and gitlab 20 both significant positives; bitwarden 133 → null (p=0.970). Report conclusion: "The deciding variable is not KB size; it is project-specific RAG-vs-baseline content alignment." Source: `thesis_status_report.md` §11.
- Absolute scores: keycloak N=20 mean F1 ≈0.057 baseline → ≈0.114 RAG (v2/synthesis tables round to 0.060 → 0.107 — aggregates differ slightly between files); hallucination rates 0.72–0.79; match threshold 0.85, partial band 0.70–0.85 yields zero credit. Sources: `thesis_status_report.md` §8, §11; `notebookLM_knowledge_base/32_code_evaluation_metrics.md`; `notebookLM_knowledge_base/60_results_path_a_reports.md`.
- Dataset underneath it all: 79 hand-written user stories (8 per project; strapi 7) and 256 CVE-grounded ground-truth requirements across the 10 curated projects. Source: `notebookLM_knowledge_base/45_ground_truth_methodology.md`.
- Defense scaffolding as of 2026-05-05: five defendable statements; scripted supervisor pitch ending "beyond the scope I'm targeting for the MSc"; figures at `docs/figures/fig{1..7}_*.png` (e.g. `fig1_v2_baseline_vs_rag.png`, `fig6_n20_per_run_dz.png`). Source: `thesis_status_report.md` §12.
- Keycloak reproducibility chain (all under qwen3:30b-a3b-instruct-2507-q4_K_M): d_z=+1.947 (pilot v2, N=10) / +1.069 (pilot v3, N=10) / +1.544 (Path A, N=20), all per-run significant. Sources: `thesis_status_report.md` §12; `real_test_cases/keycloak/results_compare_runs_*/`.
