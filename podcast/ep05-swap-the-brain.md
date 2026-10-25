# Episode 5 — Swap the Brain
*The Null Result — episode 5 of 8*

**NORA:** May seventh, 2026. There's a new design document in the docs folder — sub_test_qwen36 — and near the top there's a table. Four projects, one row each, with a column explaining why each one made the cut. I want to read you the keycloak row verbatim.

**THEO:** Go ahead.

**NORA:** "The anchor — strongest reproducibility. Three independent pilots agree. If the verdict survives the model swap here, it survives anywhere."

**THEO:** Huh.

**NORA:** "It survives anywhere."

**THEO:** That's a sentence written by a man two days off the best week of his academic life.

**NORA:** Two days exactly. Path A wrapped on the fifth. Keycloak has just posted plus one point nine five, plus one point oh seven, plus one point five four — three separate pilots, same project, same direction. At this point keycloak has stopped being a result to George. It's a load-bearing wall.

**THEO:** And this document is the plan to lean on it.

**NORA:** The plan to swap the brain. Keep everything — the stories, the answer keys, the rank test, the thresholds — and change exactly one flag: the model. Which sets up the only question this episode cares about. Do the verdicts belong to the projects — or to the model that graded them?

**THEO:** Because if it's the model, then last episode's scoreboard is a product review of one specific brain.

**NORA:** One brain. So — the plan.

**THEO:** What was the plan, on paper?

**NORA:** Four projects at N twenty, picked like a police lineup — one suspect per category. Keycloak, the anchor. Mastodon, the biggest positive in the study, sitting on a knowledge base of ten chunks — the doc explicitly wants to know whether the small-book-big-effect paradox is model-specific. Mattermost, the strongest negative — and the doc genuinely asks whether the new model will "fix, reverse, or amplify" the harm, which I find charming. And bitwarden, the null with the best closed-book score, as the headroom probe: if a stronger brain aces the closed-book exam, does the open book have anything left to give?

**THEO:** One of each. That's a well-built lineup.

**NORA:** The model was named too. Qwen3.6, the coding build, pushing thirty-eight gigabytes. George smoke-tested it at roughly eighty tokens a second — for scale, the thesis model chugs along at thirty to fifty on his Mac. Estimated cost of the sub-test: six to twelve hours. The doc even prices the all-ten-projects version at about a day of compute — and declines it. Budget discipline, in writing.

**THEO:** Reads like a pre-registration. I'm almost proud.

**NORA:** Hold that feeling. Eight days pass. And what actually launches on May fifteenth is all ten projects. At N ten. On a model tag that says "qwen3.6:latest".

**THEO:** Hang on — the doc said four at twenty.

**NORA:** Scope more than doubled, depth halved. And I flag this because nobody else will: no document records the change. Anywhere. The design doc says four-at-twenty. Every result folder on disk says qwen36_latest_n10. There is no memo in between. You only catch it by holding the two files next to each other.

**THEO:** Compute, presumably. Ten at ten costs about what four at twenty costs.

**NORA:** Presumably. Don't quote me. There's a second drift too, and it's the brain itself. The plan names the specific coding build; every executed report just records "latest". Which build that tag resolved to that week, I cannot tell you from the files. So on this show it's "qwen3.6", full stop, and the uncertainty stays on the record.

**THEO:** Can I have ten seconds on colon-latest?

**NORA:** You may.

**THEO:** Every supply-chain postmortem I've ever read has a colon-latest in it somewhere. Pin your versions. You wouldn't ship nginx:latest to production, and this is the experiment a degree hangs on, and the tag is a moving pointer, which technically makes the whole thing unrepeatable, because next month "latest" is a different—

**NORA:** anyway—

**THEO:** Anyway. It ran.

**NORA:** May fifteenth into the sixteenth, overnight, mostly unattended — there's a little script called heartbeat_poller whose entire job is to grep the logs and tell George which project is mid-run while he sleeps. The report timestamps march right through the night: mastodon at 2:18 in the morning, mattermost at 4:19, bitwarden at 6:22. By the end of the sixteenth there's a comparison table.

**THEO:** Give me the anchor first.

**NORA:** The anchor is gone. Keycloak under qwen3.6: d of minus zero point zero one.

**THEO:** Minus— that's zero. That's a coin standing on its edge.

**NORA:** Closed-book, the mean F1 is forty-six thousandths. Open-book, forty-five. The two conditions differ by one part in a thousand, and the p-value is north of point nine.

**THEO:** Hang on, though. Ten runs instead of twenty. Maybe you just turned the volume down and can't hear the signal anymore?

**NORA:** First thing I checked, and the synthesis document kills it in one line. More runs sharpen a direction; they can't invent one. Mastodon's drop — sure, maybe partly a power issue, its effect is still positive. But minus point-oh-one has no direction to sharpen. Keycloak under the new brain isn't "positive but faint." There is nothing there.

**THEO:** "It survives anywhere."

**NORA:** It did not survive the first swap. And the wider table: six of ten verdicts shifted. Six of ten — sixty percent of the scoreboard moved, and the one deliberate change was the brain taking the exam. Same disclaimer as last episode, by the way: these are all per-run verdicts, the sensitivity axis. That's where every famous number in this thesis lives.

**THEO:** What moved?

**NORA:** Mastodon, the study's biggest positive — plus one point six nine falls to plus point three, not significant. And both negatives just evaporate.

**THEO:** The negatives disappearing sounds like good news. The open book stopped hurting people.

**NORA:** Said like a man about to be disappointed. Mattermost.

**THEO:** Mattermost — that was the old model's worst closed-book project, right?

**NORA:** Its best. Best in the study. Baseline F1 around point one six under qwen3.

**THEO:** Best. Fine — the one exam the model already aced with the book shut. Which is why the book could only drag it down.

**NORA:** Under qwen3.6, that baseline collapses to point zero two.

**THEO:** That's almost ninety percent of it, gone.

**NORA:** The new brain is dramatically worse at closed-book mattermost. The open-book condition got worse too — just less. So the gap closes, and the "RAG hurts" verdict vanishes. Strapi does the same dance: baseline point zero five down to point zero one, significant harm to null.

**THEO:** So the fighter didn't improve. The other guy stopped showing up. Completely different sport.

**NORA:** The synthesis is straight about it. The negative half of the heterogeneity claim didn't replicate, the mechanism is deflating, and it goes in the thesis anyway.

**THEO:** Who survived?

**NORA:** Two. Gitlab: plus one point one goes to plus one point one six — the p loosens to about point-oh-four, ten runs being ten runs. And nextcloud: point nine climbs to plus one point two eight, with the p tightening — both survivors tightened, actually— no. Correction. Only nextcloud tightened. I said why gitlab didn't one sentence ago. Ignore me.

**THEO:** Nextcloud. (beat) Nora, that's the intern.

**NORA:** It's the intern.

**THEO:** Episode two. New Year's, phase one, single run: nextcloud scores minus one hundred percent. The worst number this project ever printed. The hire you'd have let go in December. And now — under two different brains — it's one of exactly two results in this entire thesis that holds. The intern nobody rated is quietly running the company.

**NORA:** On a knowledge base of nine chunks, mind you.

**THEO:** Nine! And keycloak — five hundred forty-eight chunks, three pilots of glory — is a coin flip. Did anyone open the hood on that? What did the collapse look like up close?

**NORA:** George did. One story — KC-US-001. Run it closed-book, run it open-book, put the outputs side by side. Both conditions produced the same six requirements.

**THEO:** The same six.

**NORA:** The same six. Paraphrased, not word for word — but the same six ideas. The model already knew everything the book was going to tell it.

**THEO:** And from my side of the desk, that tracks. Keycloak is OIDC. PKCE, redirect URIs, token lifetimes, session policies — the most standardized material in all of security. There are RFCs. There are conference talks about the RFCs. There are blog posts summarizing the conference talks. A modern model has eaten every word of that during training. Handing it the keycloak manual is handing a cardiologist a pamphlet about hearts.

**NORA:** Which turns into a hypothesis worth writing down. Maybe the ceiling isn't the project at all. Maybe it's how much of the project's world was already inside the model before anyone opened a book. File that one — it comes back.

**THEO:** What about the four nulls?

**NORA:** All four stayed null. Discourse, grafana, bitwarden, joomla — unmoved. So the replication scorecard reads: positives, two of four. Negatives, zero for two. Nulls, four for four.

**THEO:** (dry) The instrument's most reproducible product is nothing.

**NORA:** Reproducibly nothing, across two brains. I'd put it on a mug. — And this is where you say the thing you've been chewing on since the table came up.

**THEO:** Since episode one, honestly, but sharpened now. Put me back on a security team. Two weeks ago the answer was "RAG helps, depending on the project." Annoying, but workable — pilot it per project, keep what wins. Now the answer is "depends on the project and on which model you bought." A verdict that flips when the vendor ships a new brain is a shrug with error bars. What do I procure? What line goes in the budget?

**NORA:** And I'd flip every word of that. The literature is full of single-run, single-model papers announcing "RAG improves X by twenty percent." George's protocol is the only instrument in this story that caught its own verdicts being model-conditional — same stories, same statistics, two brains, clean differential. The measurement grew a second axis, and it earned it honestly. That's the contribution.

**THEO:** The instrument improved. The answer got worse.

**NORA:** The answer got conditional.

**THEO:** A security team can't deploy a conditional.

**NORA:** Then we still disagree about what "works" means. Parked?

**THEO:** Parked.

**NORA:** So. The weekend of May sixteenth and seventeenth. Three things happen in about thirty-six hours, and at the time, the third one looks like the smallest. Thing one: George freezes the story. The NotebookLM knowledge base — fifty-seven documents, seven figures, the whole polished narrative: methodology-first, heterogeneity, six-of-ten shifts — exported as the canonical snapshot. Dated the sixteenth. Or the seventeenth — the files disagree by a day.

**THEO:** The official portrait, in amber.

**NORA:** Thing two: he convenes the third council. Same three-model panel that vetoed the mock at three in the morning back in episode three — the session stamp says May seventeenth, 9:48 A.M. The vote: stop experimenting, start writing. Two of the three say skip any third model. And on the way out, the council flags one over-claim: the status report said the negative effects were "entirely model-specific" — off a sample of two projects and two models. Soften it, they say. It gets softened.

**THEO:** Two of three say write and nothing else. And George does...?

**NORA:** He sides with the dissent. Codex, quoted in the handoff file: "the obvious attack is external validity — qwen3 versus qwen3.6 is within-family."

**THEO:** Meaning he swapped his Toyota for a newer Toyota and has been calling it a study of cars.

**NORA:** So that same afternoon George queues two genuinely foreign brains. Gemma4 at twenty-six billion parameters, mistral-small at twenty-four. Different lineages, different labs. He launches the run — and kills it almost immediately, because the driver script had "qwen36" hardcoded all the way through it. Cue bash surgery to make the driver model-agnostic, a matching fix to the heartbeat poller, relaunch. A chewed-up midday. Which was also, for the record, the day a plan to rent a cloud GPU from Vultr quietly died — no stock in any suitable European region. The Mac soldiers on at its thirty to fifty tokens a second.

**THEO:** And thing three?

**NORA:** Thing three, almost in passing — logged in the handoff notes right under the bash refactor. George asks for one more patch. Up to this point, compare-runs kept only the aggregate statistics. It threw the model's actual words away. Every requirement ever generated in this thesis — gone the moment it was scored.

**THEO:** Wait. Everything we've talked about for four episodes — the verdicts, the effect sizes — and none of the underlying text exists?

**NORA:** Only the numbers survived. The patch changes that. From May seventeenth on, every run writes a JSON to disk: every generated requirement, every match decision, every retrieved context. One file per run, raw_runs slash run number. His stated reason, quote: so the F1 numbers can be audited and qualitative quotes extracted for Chapter 7.

**THEO:** That's a logging patch.

**NORA:** It lands mid-flight, which tells you nobody thought it was historic. The gemma4 pilot is already running when it merges — the first three projects go through with no raw outputs at all, because their processes had loaded the old code. The keycloak run that kicks off at 16:52:55 is the first experiment in this entire project where the outputs are kept. Everything after that gets archived automatically.

**THEO:** It's a logging patch, Nora.

**NORA:** It's a flight recorder. Hold onto that.

**THEO:** Fine. So the foreign brains cook through the eighteenth...

**NORA:** And on the other side there's a matrix. Four models by four projects — sixteen cells, each with its paired runs and its tidy p-value. And it has texture. Mastodon, freshly dead under qwen3.6, comes roaring back under mistral-small — d of one point seven, significant. A second family where the open book wins. The qwen swap, remember, never even left the first one.

**THEO:** Then the thesis is... done, basically. Methodology: built, vetoed, rebuilt, validated. Results: conditional on project and model, two invariant survivors, a cross-family matrix to answer the external-validity attack. The last council yelling "go write." What's left is a keyboard.

**NORA:** That's the state of the disk on May nineteenth. And George sits down in front of it — sixteen cells, tidy p-values, a finished story — and says, verbatim, it's preserved in the project record—

**THEO:** Says what?

**NORA:** "I don't necessarily trust the stats."

---

## Show notes

- Sub-test design doc (2026-05-07): 4 projects — keycloak, mastodon, mattermost, bitwarden — at N=20 on `qwen3.6:35b-a3b-coding-mxfp8` (~37.7 GB; smoke test ~80 tok/s). Keycloak rationale quoted verbatim: "If the verdict survives the model swap here, it survives anywhere." Compute estimates: 4 projects ≈ 6–12 h; 10 projects ≈ 24 h (declined). Source: `notebookLM_knowledge_base/17_subtest_qwen36_design.md`
- Actual execution 2026-05-15/16: ALL 10 projects at N=10, model recorded as `qwen3.6:latest` in every report JSON; folders `coded_project/real_test_cases/<proj>/results_compare_runs_qwen36_latest_n10/`. No document records the 4@20 → 10@10 change or which build the `latest` tag resolved to. Overnight timestamps: mastodon 02:18:46, mattermost 04:19:51, bitwarden 06:22:29, keycloak 08:33:36 (all 2026-05-16). Source: `notebookLM_knowledge_base/61_results_qwen36_subtest_reports.md`
- Verdict shifts (per-run sensitivity axis; per-story Wilcoxon remains the pre-registered primary): 6/10 shifted. keycloak +1.54 (p=0.0002) → −0.01 (p=0.922; F1 0.046 vs 0.045); mastodon +1.69 (p=0.0002) → +0.30 (p=0.375); mattermost −0.99 (p=0.0007) → +0.16 ns (baseline F1 0.156→0.020, RAG 0.083→0.025); strapi −0.71 (p=0.036) → +0.13 ns (baseline 0.051→0.012); gitlab +1.10 (p=0.0019) → +1.16 (p=0.037); nextcloud +0.90 (p=0.0028) → +1.28 (p=0.002); nulls unchanged (discourse, grafana, bitwarden, joomla). Replication rates: positives 2/4 (50%), negatives 0/2, nulls 4/4. Sources: `notebookLM_knowledge_base/62_qwen36_subtest_results_synthesis.md`; `coded_project/secreqgen/docs/HANDOFF.md` (verdict tables)
- Keycloak ceiling-effect spot check: story KC-US-001 produced the same 6 requirements (paraphrased) under both conditions. KB sizes cited: keycloak 548 chunks, nextcloud 9, mastodon 10. Source: `coded_project/secreqgen/docs/thesis_status_report.md` (live cross-model sub-test section, §8 KB table)
- Nextcloud arc: phase-1 single run (2025-12-31) scored −100% "NOT MET"; under qwen3.6 it is d_z=+1.28, p=0.002 — with gitlab, one of only two model-invariant positives. Sources: `coded_project/real_test_cases/phase1_summary.md`; `notebookLM_knowledge_base/62_qwen36_subtest_results_synthesis.md`
- NotebookLM knowledge base frozen as canonical snapshot: 57 docs + 1 PDF + 7 figures; dated 2026-05-16 in some files, 2026-05-17 in others. Source: `notebookLM_knowledge_base/00_START_HERE.md`
- Third council `council-20260517-094844` (2026-05-17, 09:48:44): stop experimenting, start writing; 2-of-3 against a third model (Gemini: run it in parallel with writing); Codex dissent quoted verbatim: "the obvious attack is external validity (qwen3 vs qwen3.6 is within-family)"; ordered softening of the over-claim "negative effects are entirely model-specific" (N=2 negative projects, 2 models). Source: `coded_project/secreqgen/docs/HANDOFF.md` ("The three councils")
- Raw-output archival patch, 2026-05-17: `evaluation/multi_run.py` gains `serialize_individual_result`; `cli.py` writes `raw_runs/run_NNN.json` per run (full generations, match decisions with similarity scores, retrieval context). Stated purpose: "so the F1 numbers can be audited and qualitative quotes extracted for Chapter 7." Landed mid-flight: gemma4 mastodon/mattermost/bitwarden have no raw outputs; gemma4/keycloak (started 16:52:55) is the first archived run. Source: `coded_project/secreqgen/docs/HANDOFF.md` ("What just changed — raw-output archival patch")
- Cross-family launch fumble: first attempt interrupted very early because `run_thesis_n20_qwen36.sh` was qwen36-specific; replaced by model-agnostic `scripts/run_cross_model_pilot.sh` + heartbeat_poller fix, then relaunched. Source: `coded_project/secreqgen/docs/HANDOFF.md` ("bash refactor")
- Cross-family runs (gemma4:26b, mistral-small3.2:24b on the 4-project subset) landed 2026-05-18 → 16-cell matrix (4 models × 4 projects). Post-freeze texture: mastodon × mistral-small3.2 d_z=+1.714, p=0.002, F1 0.116→0.163 — a second model family (after qwen3) where mastodon's open-book win is significant. Source: `coded_project/real_test_cases/mastodon/results_compare_runs_mistral_small_32_n10/` multi_run_report.json
- Vultr GPU migration planned 2026-05-17, paused: GPU stock depleted across suitable EU regions; reserved-capacity request filed; experiments stayed on the Mac (~30–50 tok/s). Source: `coded_project/secreqgen/docs/vultr_migration.md`
- Closing line verbatim: "I don't necessarily trust the stats." Source: `coded_project/secreqgen/docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md` (opening note)
