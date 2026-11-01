# Master plan — finish the thesis in two weeks

*Written 2 Nov 2026 (Monday). Merges the three council memos, the 25 Oct synthesis, HANDOFF's pending list and the registered plan's deliverables into one schedule. Day 1 = today; Day 14 = Sunday 15 Nov. Nothing in it waits on anyone outside this room.*

---

## What "done" means on Day 14

1. **A complete thesis document** in the university template — all seven chapters of the registered outline, abstract, bibliography, appendices — lean, not padded.
2. **One clean, pre-registered result** on the thesis's real question (ΕΕ3, specificity): across three projects and two current models, does giving the model the project's documentation produce requirements that cite project-specific, documented configuration that the same model cannot produce without it — with a human-checked correctness sample. Whatever direction it points, it is reported.
3. **The honest methodology story**: the 19 May audit, what it invalidated, how the rebuilt pipeline was validated, and why the May idea-21 pilot is superseded.
4. **The handover package**: pushed repos, a real README/user guide, a one-page summary — the material for the single email: "I've completed it, here it is, what now?"

Everything not on this list is cut (see §6).

---

## 1. The result we are going for (Study 2-lite)

One experiment, frozen on Day 2, run on Day 3, no new inference after Day 5.

| | |
|---|---|
| **Stories** | 15 docs-dependent stories: the 5 existing Mastodon probes + 5 new Keycloak + 5 new Bitwarden. Each comes with a **fact sheet** written before generation: the 3–5 documented identifiers / settings / constraints the docs establish for that story (this replaces full ground-truth authoring; semantic F1 was shown to measure phrasing). |
| **Arms** | A no project documents · B RAG (frozen idea-19 retrieval + idea-15 exemplars) · C the same frozen passages + repaired extract-then-cite · D whole corpus in context (Mastodon ≈ 50K tokens, Bitwarden ≈ 22K; Keycloak ≈ 132K is skipped for D and said so). Same system prompt, same exemplars, same 4–6 requirement budget in every arm — arms differ only in what project information they get. |
| **Models** | `qwen3.8:27b` and `gemma4:26b` (installed, digests pinned). Cross-family roles: gemma4 is the code-search agent / token extractor when qwen3.8 generates, and vice versa. Judge `llama3:8b`. Within-model comparisons only. |
| **Repeats** | N = 3. Budget ≈ 15 × 2 × 3 arms × 3 + D on 10 stories × 2 × 3 ≈ **330 generations**, roughly one machine-day on the M4 Max. |
| **Control** | Renamed-identifier Mastodon corpus (swap 8–10 documented keys/defaults for fictitious ones) on 5 stories × 2 models × arms B/C × N = 2 ≈ 40 generations. Shows the model follows the supplied docs rather than memory. First thing to cut if Day 3 runs late. |
| **Primary outcome (pre-registered, notebook §14)** | Fraction of requirements that cite at least one identifier from the story's fact sheet, with the **full rendered prompt** subtracted (not just the story text). Primary contrast **C vs B**; secondary **A vs B** (does documentation help at all) and **B vs D** (retrieval vs pasting everything, with tokens and seconds per story). |
| **Human check** | 60 requirements, stratified by project × arm, blinded, with the fact sheet and the retrieved passages attached. Two reviewers: George + one colleague. Label: *supported & correct project-specific constraint / generic but correct / unsupported or wrong*. Report agreement (κ) and the per-arm rates. Fallback if no colleague: one reviewer, stated as a limitation. |
| **Secondary** | Content-quality judge (llama3:8b) over everything; existing F1 only for the 5 Mastodon stories that have ground truth; token and latency cost per arm. |

Why this and not the bigger designs: Codex's 24-story / 576-generation / 120-item study needs 15 working days by itself; Gemini's four parallel experiments can't be frozen or reviewed in two weeks. This keeps Codex's controls (one instruction set, no leaked vocabulary, frozen retrieval, pre-registered contrast, within-model comparison, stopping rule) at a size one person and one laptop can finish.

---

## 2. Two tracks, fourteen days

**Track M (machine + Claude)** builds and runs the study and drafts chapters from existing material. **Track G (George)** makes decisions, verifies, reviews, labels, edits. The plan assumes roughly 4–6 focused hours a day from George, mostly reading and deciding, not writing from scratch.

| Day | Track M — Claude / machine | Track G — George | Gate at end of day |
|---|---|---|---|
| **1 Mon 2 Nov** | Extend `analyze_idea21_vs_baseline.py`: subtract full rendered prompt, iterate all runs, vocabulary from fact sheets. Draft 10 new stories + fact sheets from the Keycloak and Bitwarden corpora. Write the pre-registration (notebook §14). | **Free disk to ≥ 80 GB** (30 GB free today, 97 % full; the 46 GB of abliterated models in LM Studio are the obvious candidate). Push the root repo (`gh repo create littleg1105/thesis-workspace --private --source=. --remote=origin --push`). Vultr: port 22 stopped answering this week, so the box looks destroyed — confirm in the dashboard that billing stopped. **Decide the thesis language.** | Disk ≥ 80 GB; language decided |
| **2 Tue** | Study-2 driver (arms A–D in one script, from the probe/idea-21 drivers); perturbed Mastodon corpus + swap script; smoke run 1 story × 2 models × 4 arms; throughput measured. Draft **Ch 4 Architecture** and **Ch 5 Implementation** from the code. | Review the 10 new stories and fact sheets against the docs (≈ 2 h). Approve → **dataset frozen**. | Dataset frozen; smoke passes retrieval sanity (no 41-char contexts) |
| **3 Wed** | **Run Study 2** sequentially (one vector store, nothing else running). Meanwhile draft **Ch 6.1 dataset, 6.2 methodology incl. the audit, 6.3 ablation** from the notebook. | Read Ch 4–5 and mark corrections. Ask the colleague for 2 hours on Day 5. | ≥ 60 % of generations done |
| **4 Thu** | Finish runs; run the renamed-identifier control; run the content judge; build the blinded 60-item review sheet. Draft **Ch 2 Background**. | Start the human review (≈ 2 h). | All runs complete |
| **5 Fri** | **FREEZE — no new inference after today.** Analysis: primary/secondary contrasts, per-project tables, cost table, figures. Draft **Ch 3 Related Work**. | Finish the review; colleague labels (2 h); κ computed. 1 hour in Scopus/IEEE Xplore with the search strings in Ch 3 so the related work is defensible. | Results tables exist |
| **6 Sat** | Draft **Ch 6.4–6.6 results** and **Ch 7 conclusions, contributions, limitations, future work** (threat modelling named honestly as future work). | Read Ch 2–3. | — |
| **7 Sun** | Draft **Ch 1 introduction** (motivation, problem, the three research questions, structure) and the **abstract** (Greek + English). | Read Ch 6 closely — this is the chapter the examiners will read. | Full first draft exists |
| **8 Mon 9 Nov** | Assemble everything in the university template; bibliography; figure list; appendices (prompts, story list, fact sheets). Expand README into the **user guide** (Π5.2); clean and push both repos (Π5.3). | Full read of the assembled draft, front to back, marking only what is wrong. | **Complete draft v1** |
| **9 Tue** | Revisions from the read. Optional, only if on schedule: half-day demo populating `threat_mappings` via Ollama structured output on 5 probe stories → three examples in Ch 6 as a demonstrated capability, no statistics. | Second read of Ch 1, 6, 7. | — |
| **10 Wed** | Revisions; consistency pass (numbers in text = numbers in tables; every superseded figure labelled superseded). | Sign off chapter by chapter. | **Draft v2** |
| **11 Thu** | One-page summary for the supervisor; final PDF; repo README check. | Final read. | Handover package ready |
| **12 Fri 13 Nov** | Buffer. | **Send the email.** | — |
| **13–14** | Buffer for overruns only. | | |

---

## 3. Chapter map — what each chapter is built from

Official outline (plan §4, pp. 9–10). Targets are guidance for a lean document, not padding goals.

| Ch | Title | Built from | Target |
|---|---|---|---|
| 1 | Εισαγωγή | `1 - Plan/ThesisProposal.docx`, plan §1–2; rewritten around the two-regime finding and ΕΕ1–ΕΕ3 | 5 pp |
| 2 | Θεωρητικό Υπόβαθρο — SRE, LLMs, RAG (dense, reranking, hybrid, long context), OWASP ASVS | written fresh; the attribution and long-context-vs-RAG surveys from the council sources | 10 pp |
| 3 | Σχετική Εργασία | council source lists (attribution surveys, parametric-vs-context papers, RESCUE, TSE 2026, Neo4j ASVS chatbot) + George's 1-hour database search | 6 pp |
| 4 | Αρχιτεκτονική Συστήματος | `02_ARCHITECTURE.md` (pre-audit, structure still right) + the code: ingestion, retrieval, generation, evaluation, idea-19 retriever, extract-then-cite | 8 pp |
| 5 | Υλοποίηση | `src/`, CLI, schemas, prompt templates, `multi_run.py`, the test suite | 8 pp |
| 6 | Αξιολόγηση και Αποτελέσματα — 6.1 dataset · 6.2 methodology incl. **the audit** · 6.3 ablation (notebook §1–§8) · 6.4 cross-family F1 + content judge + manual read (§9–§10) · 6.5 Study 2 (new) · 6.6 human validation | notebook, HANDOFF, `CLAUDE_PERSONAL_REVIEW_2026-05-23.md`, Study-2 outputs | 20 pp |
| 7 | Συμπεράσματα και Μελλοντική Εργασία | synthesis §4–5; limitations: F1 measures phrasing, contamination, N, judge calibration, keyword expansion in the frozen retriever, threat modelling unimplemented | 5 pp |

Rules for the text: the only RAG numbers cited are post-audit; the May idea-21 lift appears once, labelled a superseded pilot; the §11 probe (0 vs 5–7) and Study 2 carry ΕΕ3; F1 is reported as a secondary, phrasing-sensitive signal with per-run Wilcoxon primary.

---

## 4. Decisions George makes on Day 1 (no supervisor input available)

1. **Language — decided 2 Nov: English**, with a Greek title page and abstract per the template.
2. **Title.** It promises threat modelling the tool never did. Two acceptable outcomes: the Day-9 demo plus honest framing, or an explicit paragraph in Ch 7 and the summary saying the threat-modelling extension was scoped out and why. Not acceptable: silence.
3. **Second reviewer.** Name the colleague today and book two hours on Day 5.
4. **Disk.** Which 50 GB goes.

---

## 5. Stop rules and fallbacks

- Day 2 not frozen → run with Mastodon + Keycloak only (10 stories); Bitwarden becomes future work.
- Day 3 under 60 % → drop the renamed-identifier control, keep arms A–D.
- Day 5 is a hard freeze regardless of results. A null or negative C-vs-B is reported as such; the thesis does not depend on idea 21 winning.
- No colleague by Day 5 → single-reviewer validation, stated plainly in 6.6 and Ch 7.
- A model fails JSON or stalls → re-run that cell once; if it fails again, drop that model and say so (the design is within-model, so one model still yields a result).
- Day 8 without a complete draft → Ch 2 and Ch 3 shrink to 5 and 3 pages; everything else stays.

---

## 6. Explicitly cut

Completing the 4-model matrix for idea 21 · re-pulling `qwen3.6` / `mistral-small` / `qwen3:30b` · embedder or reranker ablation · BM25/"idea 19+" retrieval changes · reasoning-model comparison · "idea 22" schema attribution inside the study · the 24-story / 120-item review · the 30-pair chunk-relevance κ (optional Day 6 evening, 1 h, if energy allows) · NotebookLM re-export · GraphRAG, fine-tuning, agent ensembles · any supervisor contact before the package is ready.

---

## 7. Today

- [ ] George: free disk, push root repo, confirm Vultr billing stopped, pick language, name the colleague.
- [ ] Claude: analyzer fix (full-prompt subtraction, all runs), 10 stories + fact sheets drafted for review, notebook §14 pre-registration written.

Progress is recorded in `coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md` (§14 onward) and the top of `HANDOFF.md`; chapters go in a new `thesis/` folder at the workspace root.
