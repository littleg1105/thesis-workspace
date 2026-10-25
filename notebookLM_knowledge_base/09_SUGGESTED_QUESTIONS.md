# Suggested Questions to Ask NotebookLM

*Once you've uploaded this knowledge base to NotebookLM, these are good starting questions. They're grouped by what kind of help you need.*

---

## If you want to re-orient quickly

- *"In one paragraph, what is this thesis about?"*
- *"What is the current defended claim, and how does it differ from the original hypothesis?"*
- *"Give me a timeline of every methodology pivot, in order."*
- *"What did the autopilot VETO say, and why was it the right call?"*
- *"What is the difference between the per-story Wilcoxon test and the per-run sensitivity test? When do they disagree, and which one is primary?"*

## If you're preparing for a supervisor meeting

- *"In 3–4 sentences, what should I tell my supervisor about where the thesis is?"*
- *"What questions might Prof. Kotzanikolaou ask, and what are the best answers grounded in these documents?"*
- *"What are the strongest claims I can defend at viva? List them with the evidence."*
- *"What contradictions exist between these documents? Specifically — does the old log.md disagree with the thesis status report?"*

## If you're writing the thesis chapter

- *"Outline Chapter 7 (Results) based on these documents."*
- *"Draft a methodology section anchored on Goodman, Fanelli & Ioannidis (2016)."*
- *"What does the data say about the relationship between knowledge-base size and RAG effect size?"*
- *"For each of the 10 hand-curated projects in the N=20 Path A run, summarise the per-run d_z, the per-run p-value, and the verdict."*
- *"Write a 'Limitations' section based on these documents."*
- *"What is the appropriate framing of the pooled null result (p=0.528)?"*

## If you're trying to understand the code

- *"Walk me through the SecReqGen pipeline from a user story to a final F1 score."*
- *"What does multi_run.py do, in plain English?"*
- *"What is Cohen's d_z and why is it more appropriate than Cohen's d for this experiment?"*
- *"What is the role of the verification/judge.py module, and is it active in the current pipeline?"*

## If you want to dig into the empirical findings

- *"Why does Mastodon show a strong positive RAG effect with only 10 KB chunks, while Bitwarden with 133 chunks shows no effect?"*
- *"What is the F1-floor effect, and how did it kill the v3 auto-bootstrap pipeline?"*
- *"What is the difference between the ground truth used for the hand-curated 10 projects vs the auto-bootstrapped 26 projects?"*
- *"Compare keycloak's results across the three independent pilots that included it (v2 N=10, v3 N=10, Path A N=20). Are they consistent?"*

## If you want to dig into the cross-model sub-test (qwen3.6, completed 2026-05-16)

- *"What did the qwen3.6 cross-model sub-test find, and how does it change the thesis's empirical claims?"*
- *"Which projects show model-invariant verdicts — i.e. produce the same verdict under both qwen3:30b and qwen3.6:35b?"*
- *"Why did keycloak's RAG effect disappear under qwen3.6?"*
- *"What happened to mattermost's baseline F1 under qwen3.6 (it dropped from 0.156 to 0.020 — what does that mean)?"*
- *"How should the thesis Results chapter present a finding that depends on model choice?"*
- *"What is the difference between 'methodology is model-invariant' and 'verdicts are model-invariant'? Why does this distinction matter for the thesis?"*
- *"If 6 of 10 verdicts changed, why is this still a positive finding for the thesis?"*

## If you want a podcast / audio overview

NotebookLM's "Audio Overview" feature works well on this knowledge base. Try:
- *"Generate an audio overview targeted at someone who has never heard of this thesis."*
- *"Generate an audio overview targeted at a supervisor who needs the technical methodology in detail."*

## If you want a mind map

- *"Generate a mind map of all the pivots in the project, anchored on the original hypothesis."*
- *"Generate a mind map of the technical architecture."*

## If you want a study guide

- *"Generate a study guide for defending this thesis at viva, with anticipated questions and rehearsed answers."*

## If you want a timeline

- *"Generate a chronological timeline of the project, with dates, milestones, and outcomes."*

---

## Questions that will produce contradictory / confusing answers (and why)

These questions touch the stale `99_SUPERSEDED_log.md` file, which has pre-pivot numbers that contradict the final ones. NotebookLM may surface both — which is itself useful for noticing the contradiction:

- *"What were the results for keycloak?"* — log.md says "−12.2% RAG hurt"; status report says "d_z=+1.54, p=0.0002 RAG significantly helped." The truth is the status report. Log.md is pre-methodology-pivot.
- *"Did bitwarden show a +100% RAG benefit?"* — single-run log.md headline; falsified by N=10 and N=20 runs.

If NotebookLM gives you both answers without flagging the contradiction, you have a useful prompt to ask: *"Which of these results is from before the methodology pivot, and which is from after? Which should I cite in the thesis?"*

---

## What NotebookLM will NOT know (limits of this knowledge base)

- The raw `multi_run_report.json` files are not in this knowledge base — only the synthesised meta-analysis. If you need a specific story-level F1 value for project X run Y, you'll need to go back to the original repo.
- The autopilot's own source code is not here — only descriptions of what it did.
- Greek-language documents are included as `.md` snapshots; if NotebookLM's Greek handling is shaky, ask in English by referencing English-named files (e.g., `04_initial_thesis_goals.md`).
- The actual Ollama model weights / Python source are not here — `02_ARCHITECTURE.md` describes the code in prose instead.
- Anything that happened *after* the snapshot date 2026-05-16 — re-export the knowledge base if you do more pilots.
