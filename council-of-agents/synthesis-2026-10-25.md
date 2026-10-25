# Council synthesis — the direction to close the thesis out

*Chair: Claude (Fable 5.1), 2026-10-25, after reading `codex-conclusion-2026-10-25.md`, `gemini-conclusion.md` and `claude-conclusion.md`. Every disputed claim below was re-checked against the source tree today; **✔** marks what I verified, **≈** marks inference. Paths relative to `/Users/georgeg/Documents/Uni Docs/Thesis/`; `secreqgen/` = `coded_project/secreqgen/`.*

---

## 1. The ruling in five lines

1. The thesis is finishable, and the finishing move is **one controlled study plus writing**, not a model tour. All three agents agree on this.
2. **Codex found a real defect that the other two memos missed**: the idea-21 ("extract-then-cite") experiment leaks the probe's answer vocabulary into its own prompts and silently changed its baseline. Its reported lift (+16/+18 pp citation density) **cannot go in the thesis as measured** ✔. The *original* adversarial probe (§11) is clean and stands ✔ — it remains the spine of the thesis.
3. The human-validation step everyone recommended ("label the 30 κ pairs") calibrates the **retrieval** judge, not the content-quality judge ✔. A requirement-correctness review with two blinded humans does not exist yet and must.
4. Adopt Codex's **controls**, Gemini's **probe expansion to three projects**, and Claude's **operational first-aid and write-first ordering**. Reject Gemini's four-experiments-in-two-days breadth and trim Codex's matrix to what one Mac and one person can run in ~2 weeks.
5. **Narrow the claim** (Codex): this is an evaluation study of *when project documentation improves the specificity and correctness of generated security requirements* — answering the plan's registered questions ΕΕ1–ΕΕ3 — not "RAG wins" and not "a new general technique".

---

## 2. Where the three memos agree (take as settled)

| Point | Codex | Gemini | Claude |
|---|---|---|---|
| Commit + push the 75 uncommitted paths today | ✔ | ✔ | ✔ |
| Do **not** re-run the 30-hour 20-cell F1 matrix | ✔ | ✔ | ✔ |
| Expand the docs-only probe beyond Mastodon | 24 fresh stories / 3 projects | +Keycloak +Bitwarden/GitLab | +Keycloak +GitLab |
| A full-corpus-in-context comparator ("why retrieve at all?") | arm D | — | experiment B |
| Counterfactual / renamed-identifier control | document-dependence controls | — | experiment A |
| Finish the 4-model probe/idea-21 cells now Ollama loads them | (fold into study) | ✔ | ✔ |
| Small model refresh only: Qwen3.8-27B (+ one Gemma 4) | ✔ | "late-2026 models" | ✔ |
| Defer GraphRAG, fine-tuning, agent ensembles, embedder sweeps | ✔ | (partly) | ✔ |
| Start writing now, map existing docs onto the official 7-chapter outline | ✔ | ✔ (effort table) | ✔ |

---

## 3. Where they disagree, and how the evidence settles it

**3.1 Is idea 21's current evidence usable?** — *Codex: no. Gemini & Claude: treated §12 as approved.* **Codex is right ✔.**
- `secreqgen/scripts/run_idea21_grounded_citation.py:~168` assigns the idea-21 prompt builder to the **baseline** arm too, with a comment claiming the zero-shot template is "identical to winning_prompts". It is not: `data/winning_prompts/zero_shot_user_prompt.txt` is **124 lines**, `data/winning_prompts_idea21/zero_shot_user_prompt.txt` is **24** — the baseline lost its few-shot exemplars and gained citation instructions ✔.
- `data/winning_prompts_idea21/system_prompt.txt:18` names **`CAS_UID_KEY`** and **`S3_ALIAS_HOST`**; `rag_user_prompt.txt:167` names `CAS_UID_KEY`; the Stage-A extractor prompt in `src/secreqgen/generation/grounded_citation.py:45–47` names `CAS_UID_KEY`, `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`, `S3_ALIAS_HOST`, `/api/v1/follows/synchronize`, `followers_synchronization` — i.e. the answer vocabulary of all five probe stories. The idea-15 templates contain none of these (0 hits) ✔. `scripts/analyze_idea21_vs_baseline.py:73–79` subtracts only terms present in the *story text*, so prompt-supplied terms are scored as "docs-only" ✔.
- Consequence: §12's lift is confounded in both directions and must be re-labelled *exploratory pilot, superseded* — exactly what the May audit did to the pre-audit numbers. The idea itself may still be good; it has not yet been measured cleanly.
- What survives: the **§11 adversarial probe** uses the idea-15 prompts (no probe vocabulary ✔) and Codex's recount over all five runs gives baseline 0.0 / 0.2 vs RAG 7.2 / 6.6 distinct docs-only terms (qwen3 / qwen3.6). That is the cleanest result in the thesis and it just got *stronger*.

**3.2 What does the 30-pair κ worksheet validate?** — *Codex: retrieved-chunk relevance. Gemini & Claude: "the judge".* **Codex is right ✔.** `secreqgen/docs/judge_calibration_sample.md` asks for `relevant / partial / irrelevant` per *(story, chunk)* pair. Scoring it calibrates the retrieval judge used in the ablation chapter (P@k, nDCG@5). The content-quality judge behind the "97–100 % relevant" claim (Codex's recount: 92.2–100 %) has **no** human calibration. Both are needed; only one exists.

**3.3 Does the "winning" retriever contain a known-harmful component?** — *Gemini: yes.* **Yes ✔.** `Idea19Retriever.retrieve_for_user_story` → `SimpleRetriever.retrieve_for_user_story` (`retriever.py:200`) → `_extract_security_keywords` (`:234`, `:252`) → `SECURITY_KEYWORD_MAP` (`:17`). The ablation's idea 10 showed removing that expansion doubled top-1 hits in the dense setting, and idea 5 (BM25 + RRF) was never folded in. **Ruling:** state it as a limitation and future work; do *not* reopen retrieval now (Codex: revisit only if measured evidence recall is inadequate). A retrieval-only re-score costs minutes and can be a Phase-3 extra.

**3.4 How big should the new study be?** — *Codex: 24 stories × 2 models × 4 arms × 3 reps = 576 generations + 120-requirement two-reviewer review, 15 working days. Gemini: four different experiments in days 3–4. Claude: finish started cells + two 3-day experiments.* **Ruling:** one study with Codex's arms and controls, sized to 18 stories (Codex's own fallback), N = 3 (N = 5 only if the throughput test allows), 2 generator families. Gemini's "Idea 22" (schema-constrained attribution), reasoning-model comparison and "Idea 19+" are **out** of the study — they would add confounds and days. Gemini's schema trick is kept only as a *demo* for the threat-modelling title problem (3.6).

**3.5 Which models?** — *Codex: Qwen3.8-27B + Gemma 4 12B. Claude: Qwen3.8-27B optional, complete the locked set. Gemini: unspecified.* **Ruling:** `qwen3.8:27b` (new family refresh, Apache-2.0, ~18 GB) and `gemma4:26b` (already in the locked set, 3.8B active so fast; now loadable). Within-model comparisons only; pin digests, not `:latest` (Codex). Keep `qwen3:30b-a3b…` for a 2-story reproduction smoke only. Note every model must be re-pulled — `~/.ollama/models` is empty ✔ (Claude memo §2.4).

**3.6 The title's "Μοντελοποίηση Απειλών".** — *Gemini: activate `threat_mappings` via JSON-schema output. Claude: supervisor conversation; demo or future work. Codex: silent.* **Ruling:** both. Email the supervisor this week; separately, after the study, populate `threat_mappings` with Ollama structured output on ~5 probe stories and show them qualitatively in Chapter 6 as a demonstrated capability with no statistical claim. Never inside the controlled study.

**3.7 Operational facts only one memo checked.** Vultr box `45.32.156.137` is **up and billing** ✔ (Gemini assumed terminated); Ollama models are **deleted** ✔; two Ollama installs coexist (app 0.32.1, brew 0.34.0; upstream 0.40.11) ✔; no Time Machine destination ✔; GitHub remote last received **2026-01-01** ✔. These go first.

---

## 4. The direction

### Decision A — what the thesis claims
An evaluation study answering the registered research questions (plan p. 5): **ΕΕ1** recall vs documented requirements under ASVS (honest, mostly null, per-run primary); **ΕΕ2** precision/hallucination (new human review + knowledge-conflict rate from the counterfactual control); **ΕΕ3** specificity (the probe, now across three projects, with a long-context comparator). Contributions: a reproducible pipeline; a documented silent-failure audit and what it invalidated; a docs-dependent evaluation design that defeats training-data contamination; and *evidence about when* documentation helps. Extract-then-cite is reported as a pipeline variant evaluated in arm C, with its May pilot disclosed as superseded.

### Decision B — one study ("Study 2"), frozen before it runs
- **Stories:** 18 = per project (Mastodon, Keycloak, Bitwarden) 5 docs-dependent + 1 missing-evidence control; the 5 existing Mastodon probes count. Required facts and acceptable constraints written **before** generation; dataset frozen; no tuning on held-out scores.
- **Arms (same instructions, exemplars and output budget everywhere):** A no project documents · B RAG (idea 19 + 15, retrieval frozen) · C the same frozen passages + **repaired** extract-then-cite · D whole eligible corpus in context (Mastodon ≈ 50K, Bitwarden ≈ 22K tokens fit; Keycloak ≈ 132K — run D only where it fits untruncated, say so otherwise).
- **Repairs that gate the run (day 1–3):** strip every probe/project identifier from all prompt templates and the Stage-A prompt (use exemplars from a non-evaluation project, as idea 15 already does); give every arm the *same* shared instructions; make the analyzer subtract the full rendered prompt, not the story; enforce provenance — drop extracted tokens not verbatim in the retrieved text (`grounded_citation.py:262–270` currently only logs them ✔); record extraction output; pin model digests, quantisation, runtime version, prompt hashes.
- **Controls:** renamed-identifier document variants on 6 stories × 2 models × arms B/C (≤ 48 generations). Security policy fixed — reward following the supplied *facts*, never an unsafe contradiction (Codex's caveat).
- **Models:** `qwen3.8:27b`, `gemma4:26b`; N = 3 (N = 5 if the day-1 throughput test shows headroom). ≈ 432–720 generations plus arm-D prefill: 1–2 days of machine time on the M4 Max.
- **Primary outcome (pre-registered):** supported, technically correct project-specific constraints and coverage of the pre-specified essential constraints, judged with the source evidence in hand. Primary contrast **C vs B**; A and D secondary. Citation traceability, identifier density, embedding-F1: secondary diagnostics only. Average repetitions within story; report per project; no significance-driven stopping.
- **Human validation:** a *new* requirement-quality sheet — 120 stratified requirements, two blinded reviewers (George + one colleague; a second colleague if possible), source evidence attached, calibration vs validation split, agreement reported. Plus the existing 30-pair chunk-relevance κ (≈ 1 h) for the ablation chapter, labelled for what it is.
- **Stop rule:** no new inference after working day 12; days 13–15 are for invalid runs only. Whatever the result, it is reported.

### Decision C — order of work
**Days 0–1 (first aid, no science):** commit + push `secreqgen`; copy `real_test_cases/` off-machine; snapshot + destroy the Vultr box; `brew upgrade ollama` and remove the duplicate app; pull `qwen3.8:27b`, `gemma4:26b`, `mistral-small3.2:24b` (agent/extractor role) and the historical `qwen3:30b…` (≈ 60–80 GB); fix the 6 broken tests so the suite is green; **email the supervisor** (claim paragraph `secreqgen/docs/HANDOFF.md:74–90`, the audit in three sentences, this plan, the title question, the deadline question).
**Days 1–5:** repairs + protocol (above); author the 13 new stories with their fact sheets; throughput test; freeze.
**Days 6–9:** run Study 2 sequentially (one vector store, never two drivers at once).
**Days 10–15:** blinded review, all-run analysis, figures; stop.
**In parallel from day 1 — writing**, in this order because the material already exists: Ch. 4 Architecture and Ch. 5 Implementation (the code is the spec); Ch. 6.1 dataset, 6.2 methodology including the audit, 6.3 ablation; then Ch. 2–3 background and related work (the never-delivered Π1.1 — the largest pure-writing block; the related-work search must be done properly in Scopus/IEEE/ACM, our web checks found no 2025–26 paper combining LLM + RAG + user stories + ASVS ≈). After day 15: 6.4–6.6 results, Ch. 7 conclusions, Ch. 1, user guide, GitHub README.
**≈ Realistic horizon:** 6–8 weeks to a complete draft if this is George's main activity; the binding constraint is writing time, not compute.

### Decision D — explicitly not doing
Re-running the 20-cell F1 matrix · GraphRAG / agentic RAG / fine-tuning · embedder or chunker sweeps before a draft exists (list as future work with the `SECURITY_KEYWORD_MAP` finding) · a reasoning-model bake-off · Gemini's "Idea 22" inside the study · completing every historical model matrix · re-exporting the NotebookLM snapshot before chapters exist.

---

## 5. What to tell the supervisor (one paragraph, in the email)
The pipeline, dataset and a four-model evaluation exist; a May audit found and fixed a silent retrieval failure that invalidated all earlier RAG numbers, and that audit is now part of the methodology; the strongest clean result is that models with project documentation cite project-specific configuration that the same models cannot produce without it (0 vs 5–7 identifiers on docs-only stories); one controlled validation study with human review runs over the next three weeks while chapters are drafted; two decisions are needed from him — whether "threat modelling" stays in the title, and the submission timeline.

---

## 6. Open items only George can close
Deadline/extension status · any draft off-disk · supervisor's awareness of the audit · thesis language (Greek template, English notes) · who the second (and third) human reviewer is · keep or kill the Vultr box.
