# Codex conclusion: finish with one controlled validation study

**Date:** 25 October 2026  
**Constraint:** At most 2–3 weeks of new experiments, then wrap up.  
**Status:** Independent Codex contribution, informed by two in-session research reviews. This is not a joint verdict from the other agents writing in this directory.

## Recommendation

The thesis remains viable. It has a substantial implementation, datasets, raw outputs, a useful retrieval postmortem, and promising exploratory observations. Its main weakness is the strength of the evaluation supporting its conclusions. New models make a small refresh worthwhile; they do not justify restarting the project.

Spend the remaining experiment budget on **one controlled study of correct, evidence-supported, project-specific security requirements**. Repair the comparison, add two current model checkpoints, test on fresh stories, and validate a manageable sample with humans. Start writing the established methodology and limitations immediately. Stop experimentation after three weeks regardless of whether RAG wins.

Proposed research question:

> When does access to project documentation improve the correctness, coverage, and traceability of generated security requirements, compared with the same model without project documents and with the full document collection?

The contribution is a reproducible security-requirements pipeline and evaluation study. Do not claim that extract-then-write is a new general technique, or that the current evidence proves RAG universally improves security quality.

## What state is the thesis actually in?

The latest completed experimental phase documented in [HANDOFF.md](../coded_project/secreqgen/docs/HANDOFF.md) is **25 May 2026**. Chapter 7 remains the stated next deliverable. Older memory files, NotebookLM material, and status reports contain superseded conclusions.

| Component | Assessment |
|---|---|
| Implementation | Substantial: ingestion, retrieval, generation, evaluation, experiment drivers, and persisted raw outputs. Much of the post-audit implementation is still uncommitted in the nested repository. |
| Early experiments | The May 19 audit found 1,278/1,278 inspected retrievals empty. That matrix cannot establish a RAG effect. Earlier runs without raw retrieval evidence must not be assumed valid. |
| Repaired cross-family experiment | Four models × five projects were run. The latest 20 reports contain **0/20 significant primary per-story F1 comparisons**, versus 8/20 secondary per-run comparisons at unadjusted p < .05. This is not proof of no effect; the small datasets and metric limitations restrict interpretation. |
| Project-specific probe | Promising exploratory evidence that document access changes identifier use on five Mastodon stories. It does not yet establish correctness or cross-project generalization. |
| Idea 21 | Implemented and run, but baseline drift, prompt leakage, and incomplete analysis prevent a clean causal claim about quality improvement. |
| Human validation | Still missing for the central requirement-quality claim. The “manual deep read” was Claude-assisted review. The existing 30-pair worksheet concerns retrieved-chunk relevance, not generated-requirement correctness. |

Sources: [retrieval audit](../coded_project/secreqgen/docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md), [lab notebook](../coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md), and the new [artifact audit](codex_evidence_2026-10-25.json). The audit records source paths and hashes for 20 cross-family reports and all five runs from four probe cells. No new inference was run.

## Findings that change the next experiment

1. **Idea 21 does not preserve its baseline.** In `scripts/run_idea21_grounded_citation.py:165–169`, the baseline receives the Idea 21 prompt builder. Its user template removes approximately 100 lines of few-shot examples, while its system template adds citation instructions. This contradicts the runner's comment that the baseline stays unchanged. The historical baseline with examples should be called a **no-retrieval baseline**, rather than strictly zero-shot.

2. **The evaluation vocabulary appears in the prompts.** `data/winning_prompts_idea21/system_prompt.txt:18` supplies `CAS_UID_KEY` and `S3_ALIAS_HOST`; the Stage A prompt also contains Mastodon-specific examples. Both Idea 21 models' no-retrieval outputs contain `CAS_UID_KEY` in all five runs. The analyzer nevertheless calls it “docs-only,” because it subtracts story text, not the complete rendered prompt.

3. **The headline analyzer reads only `run_001`.** `scripts/analyze_idea21_vs_baseline.py:82–96` selects one run, and its comparison combines the older probe baseline with Idea 21 RAG. All-five-run recomputation gives the following descriptive means:

| Probe/model | No-retrieval distinct terms | RAG distinct terms |
|---|---:|---:|
| Original probe / Qwen3 | 0.0 | 7.2 |
| Original probe / Qwen3.6 | 0.2 | 6.6 |
| Idea 21 / Qwen3 | 1.0 | 5.8 |
| Idea 21 / Mistral Small 3.2 | 1.0 | 3.2 |

These retain the existing analyzer's imperfect definition: fixed-vocabulary substring matches absent from the story, unioned across five stories per run. They are **not citation correctness scores**. Qwen's distinct-term mean falls from 7.2 to 5.8 while identifier density rises under another diagnostic; neither alone establishes a quality gain. There is no matching original-probe Mistral control in the inspected artifacts.

4. **Extraction provenance is not enforced.** `generation/grounded_citation.py:262–270` detects tokens absent from retrieved text but only logs them before retaining them. No such absent tokens were observed in the 50 inspected Idea 21 extractions, so this is an implementation weakness, not evidence that those particular runs hallucinated tokens.

5. **Near-perfect relevance scores are not independent correctness validation.** The content judge sees story relevance, not a complete source-backed correctness rubric. Its report covers first-run outputs; individual cells span 92.2–100%, rather than the handoff's 97–100% claim for every cell. Training-data contamination is a plausible hypothesis, not an established explanation for the baseline's performance.

## Models worth trying now

Use **two generator families**, selected before looking at held-out results. These are candidates for the study, not a claim that benchmark rankings establish security-requirements quality.

| Candidate | Purpose and constraint |
|---|---|
| **Qwen3.8-27B** | Current Qwen-family refresh. The official card documents a 27B model, controllable thinking, and long context. Verify the chosen quantization and local runtime on a small smoke test. [Official model card](https://huggingface.co/Qwen/Qwen3.8-27B). |
| **Gemma 4 12B** | A different family and a smaller compute footprint; released June 3, after the last thesis runs. Use text-only inputs and a fixed reasoning configuration. [Google release](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b/). |

These are not matched-size models; compare experimental conditions **within each model**, not architectural superiority between families. Keep the historical Qwen3 checkpoint for a small reproduction smoke test. If a new checkpoint cannot run reliably within one setup day, substitute an already working historical family and document the limitation.

Do not make Mistral Large 4 a dependency: its October 6 announcement describes a preview API, a trillion-parameter model, and weights planned for month-end. That is an optional external reference, not a practical prerequisite for this deadline. [Mistral announcement](https://mistral.ai/news/mistral-large-4/).

Pin checkpoint/digest, quantization, runtime version, context limit, generation settings, reasoning mode, and prompt hashes. A mutable `:latest` tag is insufficient provenance. Actual hardware capacity and throughput still need a local smoke test; no download, upgrade, or paid inference was performed for this review.

## Techniques worth testing

**Verified evidence extraction.** Evolve Idea 21 from token lists to records such as `{document_id, exact_quote, identifier, factual_claim}`. Check quotes against the frozen source and reject unsupported extractions. Link each project-specific factual assertion to evidence. Keep the documented system fact, the security rationale, and the proposed obligation separate: an insecure existing configuration must not become a recommended practice merely because the documentation contains it. Allow legitimate generic requirements and uncertainty; do not force every requirement to name a project token.

**Document-dependence controls.** On a small subset, consistently rename identifiers in clearly labeled synthetic document variants, or remove the necessary evidence. Check whether the output follows the supplied project facts and acknowledges missing information. Keep security policy fixed; do not reward obedience to an unsafe factual contradiction. FaithEval tests unanswerable, inconsistent, and counterfactual contexts; Faithfulness-QA provides a recent entity-substitution approach. Adapt the mechanisms, without claiming they prove what was in a model's training data. [FaithEval, ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/48404cd9ce03946c6b7177691f3267a1-Abstract-Conference.html); [Faithfulness-QA, April 2026 preprint](https://arxiv.org/abs/2604.25313).

**Full-document comparison.** Where the frozen document collection fits, test supplying it directly. This asks whether retrieval adds value beyond simply providing the same information. It is an established comparator, newly practical for more local models, not a new invention. Report token and latency costs. [RAG versus long context, EMNLP 2024](https://aclanthology.org/2024.emnlp-industry.66/).

**Human-calibrated judging.** Supply judges with source evidence, a fixed checklist, and examples of incorrect-but-plausible requirements. Report human agreement and judge error rates. Recent work addresses calibration uncertainty; a July 2026 preprint also demonstrates over-crediting in reference-free judging. These motivate stronger evaluation, not assumptions that another judge will solve the problem. [ICML 2026 reporting method](https://arxiv.org/abs/2511.21140); [July 2026 judge study, preprint](https://arxiv.org/abs/2607.12885).

## One bounded experiment

Prepare **24 fresh held-out stories across three projects**, plus a separate small development set. Mastodon, Keycloak, and Bitwarden are reasonable choices because the corpus and different security domains already exist. This is new-story validation, not evaluation on unseen projects; disclose the project's earlier tuning history.

Within each project, include document-dependent stories, generic security controls, and missing-evidence cases. Define required facts and acceptable security constraints before generation. Audit every prompt component for answer leakage, including examples and system context. Freeze the dataset after development; no tuning against held-out scores.

Compare four conditions:

| Arm | Project information supplied |
|---|---|
| A | No project documents; identical shared task instructions, examples, and architecture context. |
| B | Standard repaired RAG with frozen retrieved passages. |
| C | The same passages plus verified structured evidence extraction. |
| D | The complete bounded document collection, where it fits without truncation. |

Keep common prompts and output budgets identical. Use the same eligible source collection for B/C/D: if retrieval includes code, D must also receive those eligible source files; otherwise use documents alone in all three. Freeze retrieval outputs for B/C so their comparison isolates evidence extraction; record retrieval generation separately. Do not silently truncate D or replace its corpus with answer-selected passages. Lock extraction settings and retain every extraction output.

**Budget:** 24 stories × 2 models × 4 arms × 3 repetitions = **576 story-generation calls**, plus retrieval/extraction/judging overhead. Reserve at most 48 extra generations for two controlled document variants on six stories, two models, and arms B/C. Measure throughput first. If the total does not fit, reduce to 18 stories before freezing the protocol; retain controls and human evaluation.

The primary outcomes should be supported, technically correct project-specific constraints and coverage of the prespecified essential constraints. Evaluators receive the same authoritative evidence for every arm, including A; an uncited but correct requirement is not automatically incorrect. Measure citation traceability separately. Report unsupported assertions, contradictions, appropriate uncertainty, and runtime/token cost separately. Keep embedding F1 and identifier counts as secondary diagnostics.

Create a new requirement-quality annotation sheet. Target 120 stratified requirements for two blinded human reviewers, plus whole-output review for a balanced subset to catch omissions. Reserve separate calibration and validation portions; report small-sample uncertainty. Automated scores on the remaining outputs must be labeled estimates. If a second reviewer is unavailable, use one expert and explicitly limit the claim—AI reviews do not substitute for inter-human agreement.

Average repeated generations within each story before comparing conditions; report each project's results separately and uncertainty conditional on these three projects. Repeated seeds are not additional independent projects. Predeclare the primary contrast C versus B and report A/D comparisons as secondary. With only five nonzero pairs, an exact two-sided Wilcoxon test cannot reach p < .05; collecting more repetitions is not a substitute for broader cases. Avoid significance-driven stopping.

## Schedule and stopping rule

| Working days | Deliverable |
|---|---|
| 1–3 | Preserve the current working tree; repair prompt controls/provenance; verify runtime and relevant tests; prepare a frozen manifest. No broad refactor. |
| 4–5 | Finish held-out stories, evidence/checklists, rubric, development smoke test, and model selection. Freeze the protocol. |
| 6–9 | Run the fixed matrix sequentially with isolated indexes or verified saved contexts. Inspect failures without tuning to outcome scores. |
| 10–12 | Complete blinded review, all-run analysis, uncertainty, and figures. Target stopping new inference here. |
| 13–15 | Buffer only for invalid/missing runs; finalize results and limitations. Stop adding experiments. |

Write methods, the retrieval postmortem, and the evaluation rationale alongside this work. Then finish Chapter 7 and the conclusion using the observed result, including null or negative findings. Preserve May results as exploratory/history where appropriate; do not pool incompatible conditions into the final comparison.

Defer GraphRAG, fine-tuning, broad agent ensembles, sweeping embeddings/chunkers, and completing every historical model matrix. Revisit retrieval only if measured evidence recall is inadequate. The current priority is causal clarity and a finished thesis.

## Review agreement, uncertainty, and conclusion

The two in-session reviews agree that controlled comparisons, source-backed evaluation, and human checks have higher value than a large model sweep. They differ mainly on scope: a three-arm study is cheaper; adding the full-document arm answers an important modern alternative. My recommendation retains four arms and reduces story count if needed to protect the deadline.

**Confidence:** High in the source-level audit and need to repair controls; moderate in the proposed study's ability to show an improvement. The outcome is genuinely open. Confidence is not a measure of consensus with external contributors.

The standalone council CLI could not start: its probes failed and session creation outside the workspace was denied by the sandbox. No cross-model CLI deliberation or viewer was produced. This report uses the independent in-session reviews, inspected local artifacts, and linked primary sources instead; other agents' files remain independent.

**Final position:** Keep the thesis, narrow the claim, run one clean validation study within the agreed 2–3 weeks, and finish. A careful finding about when documentation helps—and when it does not—is a stronger thesis than an unsupported general claim that RAG wins.
