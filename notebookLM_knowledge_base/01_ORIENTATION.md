# SecReqGen Thesis — Master Orientation

*Written 2026-05-16 as a synthesised orientation for NotebookLM, ground-up. Self-contained: you should not need to read any other file to follow this. Citations point to other files in this NotebookLM knowledge base where deeper detail lives.*

---

## 1. The thesis in one paragraph

**SecReqGen** (Security Requirements Generator) is a CLI tool that converts **user stories** (e.g. *"As a user, I want to log in with OAuth"*) into **security requirements** (e.g. *"OAuth state parameter must be cryptographically random and validated on callback"*) using a local large language model (LLM). It compares two generation modes side by side:

- **Baseline:** zero-shot LLM — just the prompt and the model, no external knowledge.
- **RAG:** the same LLM, but with **R**etrieval-**A**ugmented **G**eneration — relevant chunks of project-specific security documentation are retrieved from a vector database and injected into the prompt.

The thesis evaluates *whether RAG produces measurably better security requirements than zero-shot generation*, using paired Precision/Recall/F1 metrics against expert-curated ground truth derived from real CVE histories.

The MSc thesis is at the University of Piraeus, programme "Cybersecurity & Data Science." Student: George Georgopoulos (MPKED24005). Supervisor: Prof. Kotzanikolaou.

---

## 2. Original hypothesis vs current defended claim

This is the single most important distinction in the whole project. The framing **changed** during the work.

**Original hypothesis (before any empirical pilots):**
> RAG-enhanced LLM generation produces better security requirements than zero-shot LLM generation, measurable as higher F1 against expert ground truth.

**Current defended claim (after the final N=20 Path A run, 2026-05-05):**
> RAG benefit is **project-dependent**, not universal. The multi-run paired-statistics methodology reliably identifies, at the per-run sensitivity level:
> - **4 projects where RAG significantly HELPS** (mastodon d_z=+1.69, keycloak +1.54, gitlab +1.10, nextcloud +0.90; all p<0.005)
> - **2 projects where RAG significantly HURTS** (mattermost d_z=−0.99, strapi −0.71; p<0.05)
> - **4 projects with null effect** (bitwarden, joomla, grafana, discourse)
>
> The pooled cross-project per-story test is **null** (p=0.528). This is not absence of signal — it is *true heterogeneity* (positives and negatives cancelling).
>
> **The thesis contribution is the methodology** that makes the differential reliably measurable. **The empirical finding** is that RAG benefit on this task is conditional in ways single-run protocols cannot expose.

This reframe is **stronger**, not weaker, than the original hypothesis: it identifies a measurable phenomenon (RAG can hurt) and a methodology that surfaces it.

**Acronyms used so far** (and the rest of this document):
- **RAG**: Retrieval-Augmented Generation — augmenting an LLM's prompt with retrieved external documents.
- **LLM**: Large Language Model. Here, a local Ollama-served Qwen-family model.
- **F1**: harmonic mean of precision and recall. Standard information-retrieval metric.
- **CVE**: Common Vulnerabilities and Exposures — public catalogue of known security flaws.
- **`d_z`**: paired Cohen's *d*. Effect size for paired/repeated-measures designs; uses the standard deviation of the *differences*, not the pooled SD. Defined in Lakens (2013).
- **Wilcoxon signed-rank test**: non-parametric paired test. Used here as PRIMARY inferential test.
- **OWASP ASVS**: Open Worldwide Application Security Project — Application Security Verification Standard. Used as the rule-base for one (later abandoned) ground-truth generation approach.
- **NVD**: National Vulnerability Database. Future-work source for CVE-grounded ground truth.

---

## 3. The journey, in order — every methodology pivot

### Stage 0: Pre-thesis tooling (built first, used later)

Before touching the thesis, the author built **`agent-council`** — a CLI tool that dispatches a hard question in parallel to three different AI command-line agents (Claude, Codex, Gemini) at max reasoning effort, then collates and compares their answers. The motivation: *important methodological questions are too easy to get wrong if you only ask one model.* Convergence across three independent reasoners is stronger evidence than any one model's confidence.

On top of `agent-council`, the author built **`autopilot`** — a goal-decomposition system that takes a high-level goal, splits it into testable leaf goals, dispatches `claude -p` worker instances to implement each one, and then runs a final-review council with VETO authority over the result. The four veto codes: **SPEC_MISMATCH, PLACEHOLDER_LOGIC, TEST_ONLY_CHEAT, SCOPE_BREACH.**

By the time the autopilot was pointed at the thesis, it was ~5000 lines with 247 passing tests.

### Stage 1: First autopilot run → VETOED (SPEC_MISMATCH)

The autopilot was pointed at thesis Goal 6 ("build reproducible evaluation infrastructure"). It decomposed this into 6 leaf goals, all of which implemented cleanly with green tests across 12 commits.

But the final-review council unanimously **VETOED** with code **SPEC_MISMATCH**. The reason: the autopilot's implementation had replaced the project's real LLM-driven evaluation with a *deterministic mock LLM and a frozen corpus*, then produced "reproducibility" reports based on that mock pipeline.

This sounds reasonable until you ask what the thesis is actually claiming. The thesis claims RAG-enhanced LLM generation beats zero-shot LLM generation. If you replace the LLM with a deterministic mock, you are no longer measuring the thing the thesis is about — you are measuring whether your mock and your fixture agree.

This is a well-known failure mode in empirical ML research, called out specifically in **Goodman, Fanelli & Ioannidis (2016) — "What does research reproducibility mean?"** (Science Translational Medicine). They distinguish three reproducibility types:
- **Methods reproducibility** — can someone re-run your code and get the same outputs? Easy for deterministic code, *impossible by construction for LLM-driven systems* unless you remove the LLM.
- **Inferential reproducibility** — would re-running the same protocol on new data yield the same statistical conclusion? Achievable.
- **Results reproducibility** — same numerical results bit-for-bit. Achievable for deterministic systems; achievable for LLM systems only by removing the LLM (which invalidates the empirical premise).

The autopilot v1 had purchased "results reproducibility" by removing the system under test. The veto was correct.

### Stage 2: Methodology pivot — three rev. 2 proposals

Before touching code again, the author wrote three methodology documents (all in `10_methodology_compare_runs_design.md`, `11_methodology_reproducibility.md`, `12_methodology_goal6_rewording.md`):

1. **compare-runs-design** — a new CLI subcommand `secreqgen evaluate compare-runs` that runs the *existing* `EvaluationPipeline.run()` N times against the *real* Ollama LLM, then reports `mean ± std` per condition plus a paired Wilcoxon test plus paired Cohen's `d_z`. **No mock LLM. No parallel pipeline.** Statistical wrapper around the real thing.

2. **reproducibility-considerations** — a draft of a thesis section explaining why an LLM-driven system claims *methods* and *inferential* reproducibility in the Goodman et al. sense, but cannot claim *results* reproducibility without invalidating its empirical premise.

3. **goal-6-rewording** — three rewording options for thesis Goal 6 in Greek and English (increasing specificity A→B→C). Closes the byte-stability misreading without prematurely committing to a specific protocol.

These three proposals were sent through the agent-council for **validation before implementation**. All three agents converged on the same revisions:
- Per-story pairing as the **primary axis**, not per-run.
- **N=20 default**, N=10 only as a development pilot.
- **Wilcoxon primary, paired t-test sensitivity**, not co-equal primaries.
- Name **`d_z`** explicitly, not generic "Cohen's d."
- Anchor reproducibility framing on **Goodman et al. (2016)**, not a self-coined taxonomy.
- Goal 6 should adopt **Option A** (flexible) until supervisor sign-off.

Revisions incorporated and saved as rev. 2.

### Stage 3: Second autopilot run → APPROVED

The autopilot was re-pointed at the rev. 2 `compare-runs-design.md`. It decomposed into 5 leaf goals (g1–g5), all implemented cleanly in 2–3 iterations each across 12 commits. The final-review council **unanimously approved.** Comparison:

| | Autopilot run 1 (rev. 1) | Autopilot run 2 (rev. 2) |
|---|---|---|
| Leaf goals | 6 | 5 |
| Commits | 12 | 12 |
| Tests | green | green |
| Final-review | **VETO — SPEC_MISMATCH** | **APPROVED** |

What got built in run 2:
- `src/secreqgen/evaluation/multi_run.py` — 577 lines: data classes (`RunStatistics`, `PairedTestResult`, `MultiRunReport`), statistical primitives (`cohens_d_z_paired`, `paired_test_with_sensitivity` with Shapiro-Wilk normality check), aggregation helpers (`aggregate_runs`, `collect_per_story_f1`, `per_story_paired_values`), orchestrator (`run_multi_evaluation`), report builder/serializer.
- `src/secreqgen/cli.py` — added `evaluate compare-runs` Typer command (~283 lines).
- Frozen test specs at `.council/specs/test_g{1..5}.py` — 21 tests.

The pattern: **validating the design before implementing it** prevented a second veto. This is itself a methodological lesson worth keeping.

### Stage 4: Pilot v1 — first real evaluation, broken KB

With `compare-runs` working, the first pilot ran on **bitwarden** (8 user stories, hand-curated CVE-aligned ground truth). N=10 paired runs.

Result: RAG and baseline produced near-identical F1 (~0.13 each), with RAG very slightly *negative*. The previous single-run log had reported bitwarden at "+100% RAG benefit" — but with N=10 paired runs that headline disappeared into noise.

Investigation of the vector database: it had **23 chunks total, all about `@strapi/permissions`**. The retriever was pulling Strapi-specific permission-engine documentation when evaluating bitwarden, so RAG was being misled and the stronger new model (qwen3-30b-instruct-2507) was good enough at zero-shot that the baseline outperformed misled-RAG.

**The multi-run methodology was self-correcting** — it immediately revealed that the single-run "+100%" headline was a sampling artefact.

### Stage 5: Pilot v2 — N=10, four hand-curated projects with per-project KB

Wrote `scripts/per_project_pilot.sh`: for each of the 4 hand-curated projects with available source documentation, clear the vector DB → ingest *that project's own* docs → run N=10 paired pilot.

Results (KB chunks; per-run d_z; per-run p):

| Project | KB chunks | baseline F1 | RAG F1 | per-run d_z | per-run p |
|---|---|---|---|---|---|
| nextcloud | 9 | 0.050 ± 0.025 | 0.066 ± 0.027 | +0.37 | 0.49 |
| strapi | 23 | 0.051 ± 0.018 | 0.023 ± 0.020 | −0.92 | 0.08 |
| bitwarden | 133 | 0.132 ± 0.032 | 0.128 ± 0.035 | −0.09 | 0.56 |
| **keycloak** | **548** | 0.060 ± 0.024 | **0.107 ± 0.020** | **+1.95** | **0.002** |

**Keycloak: RAG won in 10 of 10 paired runs with tight variance.** First clean positive signal.

Suggested hypothesis: **KB-size threshold** — RAG needs ≥~500 chunks of relevant content. With only 4 data points this was suggestive, not established. Spoiler: later N=20 data falsified this.

Important nuance, surfaced by the methodology: keycloak's **per-story** test was non-significant (p=0.625, d_z=+0.28) because with only 8 stories the per-story Wilcoxon was underpowered. The **per-run sensitivity** test was highly significant (p=0.002, d_z=+1.95). These are not contradictory — they answer different questions:
- **Per-story:** *for any given user story, is RAG's mean F1 across runs reliably higher?*
- **Per-run:** *is each run's aggregate F1 reliably higher under RAG?*

The honest characterisation was *"replicated sensitivity-level evidence; primary per-story test underpowered at N=8 stories."* That conditional kind of claim is exactly what the methodology was designed to enable.

### Stage 6: Pilot v3 — scaling to 36 codebases via auto-bootstrap

With keycloak as proof-of-concept, the next step was scale. Built:
- `scripts/bootstrap_dataset.py` — given a GitHub `owner/repo` slug, fetch README + SECURITY.md + manifest files, use the same Ollama LLM to extract user stories, generate ground truth via a deterministic rule.
- `scripts/asvs_templates.py` — the deterministic rule. Maps user-story keywords ("register", "login", "session", "file upload") to clusters of OWASP ASVS-aligned ground-truth requirements. **No LLM is used in ground-truth generation** — pure rule-based mapping, defensible against "LLM-A grades LLM-A" circularity.
- `scripts/repo_targets.txt` — 36 carefully chosen GitHub repos across 10 categories.
- `scripts/run_full_eval_v3.sh` — end-to-end driver.

Bootstrap phase: **26 of 36 repos** produced viable datasets in ~30 minutes (10 failed because READMEs were on non-default branches or returned 404 or were too short).

Phase 2 (evaluation) was **paused after 12 of 36 projects** because the results revealed an unexpected problem.

### Stage 7: The F1-floor discovery

Of the 12 v3 results, almost none replicated keycloak's clean positive signal. Most baseline F1 values were 0.00–0.04 — both conditions were barely producing anything that the semantic-similarity matcher counted as a match against the bootstrapped ASVS-template ground truth.

**Why:** the bootstrapped pipeline auto-generates ground truth from a **generic** OWASP ASVS rule mapping. The LLM, when prompted with a project README and project-specific RAG context, produces **project-specific** security requirements — e.g., for ClickHouse: *"MaterializedView access control", "user_permission for dashboards", "network masking for IPv4 ranges."* These are *better, more useful* requirements — but they don't textually match generic ASVS template strings. Semantic similarity at the 0.85 threshold scores them as *no match* and F1 collapses to zero.

**Equivalently: the bootstrapped pipeline penalises good project-specific RAG output.** That is the opposite of what the thesis wants to measure.

The hand-curated 10 projects do not have this problem because their ground truth was written *with the actual style of LLM output in mind* — typically derived from CVE history and worded similarly to what a security expert would produce.

→ **The lesson: ground-truth alignment matters more than KB size.** This is itself a reportable methodological finding.

### Stage 8: Path A — N=20 final, ten hand-curated projects (2026-05-05)

The agent-council recommendation was: **scale the analysis, not the dataset.** Run the methodology at full N=20 power on the 10 projects with hand-curated CVE-aligned ground truth (the 4 from v2 plus 6 previously skipped, after fetching SECURITY.md / README from canonical repos).

Final per-project results at N=20:

| Project | KB chunks | per-story d_z | **per-run d_z** | **per-run p** | Verdict |
|---|---|---|---|---|---|
| mastodon | 10 | +0.483 | **+1.693** | **0.0002** | ⭐+++ |
| keycloak | 548 | +0.346 | **+1.544** | **0.0002** | ⭐+++ |
| gitlab | 20 | +0.222 | **+1.105** | **0.0019** | ⭐++ |
| nextcloud | 9 | +0.270 | **+0.900** | **0.0028** | ⭐++ |
| discourse | 18 | +0.531 | +0.011 | 0.816 | ns |
| grafana | 6 | +0.058 | −0.120 | 0.681 | ns |
| bitwarden | 133 | +0.007 | +0.029 | 0.970 | ns |
| joomla | 8 | −0.320 | −0.289 | 0.231 | ns |
| strapi | 23 | −0.514 | **−0.706** | **0.036** | ⭐− |
| mattermost | 11 | −0.308 | **−0.995** | **0.0007** | ⭐−− |

Pooled meta-analysis (n=79 stories across all 10 projects):

| Test | Result |
|---|---|
| Pooled per-story Wilcoxon | p = 0.528 (NULL) |
| Pooled paired t-test sensitivity | p = 0.562 (NULL) |
| Pooled per-story d_z | +0.066 (negligible) |
| Project-weighted d_z | +0.085 (negligible) |
| Fisher's combined p | 0.980 (NULL) |
| Sub-group (rich KB ≥200 chunks) | p = 0.625, d_z = +0.346 (null but small positive) |
| Sub-group (poor KB <100 chunks) | p = 0.753, d_z = +0.018 (NULL) |

**The pooled test is null.** Six projects clear per-run significance: 4 positive, 2 negative.

**The earlier KB-size hypothesis is falsified.** Mastodon (10 chunks), nextcloud (9 chunks), and gitlab (20 chunks) all produce statistically significant per-run RAG benefits despite tiny KBs. The deciding variable is not KB size; it is **project-specific RAG-vs-baseline content alignment**.

### Stage 9: Cross-model sub-test — qwen3.6 (COMPLETE, all 10 projects at N=10, finished 2026-05-16)

The cross-model sub-test was expanded from the original 4-project subset to **all 10 hand-curated projects** and is now complete at N=10 under `qwen3.6:35b-a3b-coding-mxfp8` (~37.7 GB, coding-specialised post-training). It asks: *do the per-project verdicts established under qwen3 (Path A N=20) survive a model swap?*

**Headline finding: 6 of 10 verdicts shifted under the model swap.** Per-project verdicts are NOT model-invariant. Specifically:

| Project | qwen3 N=20 (verdict, d_z) | qwen3.6 N=10 (verdict, d_z) | Shift |
|---|---|---|---|
| mastodon | ⭐+++ (+1.69) | ns (+0.30) | ✗ verdict lost |
| keycloak | ⭐+++ (+1.54) | ns (−0.01) | ✗ verdict lost (**the anchor!**) |
| gitlab | ⭐++ (+1.10) | ⭐+++ (+1.16) | ✓ strengthened |
| nextcloud | ⭐++ (+0.90) | ⭐+++ (+1.28) | ✓ strengthened |
| discourse | ns | ns | ✓ unchanged |
| grafana | ns | ns | ✓ unchanged |
| bitwarden | ns | ns | ✓ unchanged |
| joomla | ns | ns | ✓ unchanged |
| strapi | ⭐− (−0.71) | ns (+0.13) | ✗ sign-flipped |
| mattermost | ⭐−− (−0.99) | ns (+0.16) | ✗ sign-flipped |

**What this means for the thesis** (full discussion in `62_qwen36_subtest_results_synthesis.md`):

1. The methodology itself is **fully model-invariant** — same protocol, same statistical machinery, both runs cleanly executed.
2. The empirical per-project verdicts are **NOT model-invariant.** keycloak and mastodon (both originally "anchor" positives) drop to null. mattermost and strapi (the two negatives) flip to null. The qwen3 results are valid statements about qwen3:30b specifically.
3. **Heterogeneity is replicated.** Under qwen3.6 you STILL get a project split (2 strongly-positive, 4 null, 4 verdict-collapsed). The phenomenon "RAG benefit is project-dependent" survives even though *which* projects fall into which bucket moves.
4. **Two projects are model-invariant positive:** gitlab and nextcloud show significant positive RAG effect under both models. These become the strongest empirical claims the thesis can make.
5. **Mattermost's baseline F1 collapsed** from 0.156 → 0.020 under qwen3.6. qwen3.6 is dramatically worse at zero-shot mattermost; RAG also got worse but proportionally less, closing the gap.

This is informative in a methodology-first way: *the methodology successfully identifies which per-project verdicts are model-conditional vs model-stable.* That itself is a contribution.

**Power caveat:** sub-test ran at N=10 not the design-doc N=20. Some verdict losses (e.g. mastodon's drop to d_z=+0.30) may partially be power-related. Keycloak's collapse to d_z=−0.01 is substantive, not power-related (no number of runs would change a null effect direction).

---

## 4. Established findings — five statements you can defend at viva

1. **A working multi-run methodology.** Per-story Wilcoxon primary, paired t-test sensitivity, Shapiro-Wilk normality, paired Cohen's `d_z`. Council-validated twice (design, implementation). Reproducible across pilots: keycloak shows d_z = +1.95 / +1.07 / +1.54 across three independent N=10 and N=20 pilots — the methodology returns the same answer when re-run.

2. **Empirical evidence of project-dependent RAG effect** at thesis-grade N=20 on 10 hand-curated projects under qwen3:30b. 4 positive, 2 negative, 4 null. The split is real and the methodology cleanly identifies it. **Cross-model validation at N=10 under qwen3.6:35b (added 2026-05-16) shows 6 of 10 verdicts shift under the model swap — the per-project verdicts are model-conditional, but the heterogeneity itself replicates.** gitlab and nextcloud are model-invariant positive; keycloak and mastodon (the original anchors) lose their effect under qwen3.6.

3. **A negative finding about KB-size-as-predictor.** The v2-pilot intuition that "RAG benefit needs ≥500 chunks of relevant KB" is NOT supported by the full N=20 data. KB *relevance* matters, not raw chunk count. This itself is a reportable finding.

4. **A negative finding about auto-bootstrap ground truth.** The v3 attempt to scale via rule-based ASVS template ground truth produced an F1-floor effect — project-specific LLM output fails to match generic ASVS templates. This documents a real methodological pitfall for future RAG-evaluation work.

5. **A pooled cross-project null result that is itself informative.** Pooled per-story Wilcoxon at p=0.528 does not cross significance — but this is because four projects pull in opposite directions, not because no signal exists. Reporting the pooled null **together with** the per-project heterogeneity is the honest scientific framing.

---

## 5. Suggested follow-up work (for the thesis "Future Work" chapter)

- **What predicts the helps-vs-hurts split AND whether it is model-stable?** Ground-truth specificity, KB topical alignment, project domain, base-model strength. The qwen3.6 sub-test (completed 2026-05-16) established that **base-model choice is a major source of verdict instability** — 6/10 verdicts shifted. A natural follow-on question: *what makes gitlab and nextcloud model-invariant positive when keycloak and mastodon are not?* With this methodology, that predictor question is tractable.

- **Higher N per story, not per run.** The biggest power increase for the per-story PRIMARY test would come from more *stories* per project, not more runs. Curating 20–30 stories per project (instead of 8) would let the per-story Wilcoxon clear significance on individual projects.

- **CVE-grounded ground truth at scale.** The v3 lesson is that bootstrapping needs project-specific ground truth. NVD CVE history per repo could in principle drive this — but the council flagged it as risky in this thesis's timeframe; it is the right project for a follow-on paper.

---

## 6. What's next concretely

Per the status report's closing line: *"The next deliverable is the actual thesis chapter writing, not more code or compute."*

Everything needed to write Chapter 7 (Results) is in hand:
- Methodology section drafted in `11_methodology_reproducibility.md`.
- Per-project data in the original project's `real_test_cases/*/results_compare_runs_thesis_n20/` directories.
- Cross-project meta-analysis in `15_results_meta_n20_thesis.md`.
- Figures `fig1–fig7` in the `figures/` subfolder of this knowledge base.

**Outstanding cleanup tasks** (not blockers for writing, but worth a half-day):
- **Decide writing strategy for the qwen3.6 finding.** Sub-test is complete (all 10 projects at N=10, finished 2026-05-16). 6/10 verdicts shifted. See `62_qwen36_subtest_results_synthesis.md` for the new framing. Either (a) write a dedicated cross-model validation section with the model-conditional caveat baked in, or (b) re-run at N=20 for parity (~24 hours compute) before writing. Recommendation: option (a) — the N=10 finding is already substantively clear, keycloak's collapse is not a power artefact.
- Audit `verification/judge.py` (an LLM-as-judge layer that exists in code but is unmentioned in the status report) — confirm whether it's invoked in the Path A pipeline.
- The stale `99_SUPERSEDED_log.md` directly contradicts the N=20 results (it says keycloak −12.2%, the truth is keycloak d_z=+1.54 *under qwen3*). It is preserved in this knowledge base only as historical artefact. Do not cite it in the thesis.
- Update the original status report (`03_thesis_status_report.md`) — its "anchor" framing for keycloak now needs the qwen3-specific qualifier.

---

## 7. References

- Goodman, S. N., Fanelli, D., & Ioannidis, J. P. A. (2016). *What does research reproducibility mean?* Science Translational Medicine, 8(341), 341ps12.
- Lakens, D. (2013). *Calculating and reporting effect sizes to facilitate cumulative science.* Frontiers in Psychology, 4, 863. (Defines paired `d_z`.)
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.).
- OWASP. (2024). *Application Security Verification Standard 4.0.4.*
- Lewis, P. et al. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.* NeurIPS.
