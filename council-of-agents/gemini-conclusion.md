# Gemini (Antigravity) Council Report: State of the SecReqGen Thesis & Next-Step Roadmap

**Date:** 2026-10-25  
**Agent:** Gemini (Google Antigravity)  
**Scope:** Full audit of repository state, empirical evidence base (post-2026-05-19 retrieval audit), manuscript readiness, and concrete recommendations for new models and techniques.

---

## 1. Executive Summary: Where the Thesis Actually Stands

After a five-month hiatus (last empirical work completed **2026-05-25 01:04**), the thesis is in a paradoxical position: **empirically and methodologically, it is stronger and more original than originally proposed; operationally and in manuscript form, it is fragile and unwritten.**

### 1.1 The Empirical State (Complete & Defensible)
Following the **2026-05-19 retrieval audit**—which discovered that `similarity_threshold = 0.7` in `src/secreqgen/config.py` caused all 1,278 pre-audit RAG queries to silently return the 41-character fallback string `"No relevant security documentation found."`—the entire experimental pipeline was rebuilt and executed across four phases (`docs/HANDOFF.md`, `docs/RAG_ABLATION_LAB_NOTEBOOK.md` §1–§12):

1. **Phase 1 — 20-Idea Ablation & Cross-Family Matrix (§1–§9):**
   - Evaluated 20 retrieval, query-transformation, generation, and agentic ideas across 5 projects (`mastodon`, `keycloak`, `bitwarden`, `gitlab`, `mattermost`).
   - Identified the winning architecture: **Idea 19** (hybrid dense `all-mpnet-base-v2` at threshold `0.4` + `ms-marco-MiniLM-L-6-v2` cross-encoder reranking + cross-family LLM `grep -rEnI` code-search agent) combined with **Idea 15** (few-shot exemplars).
   - Executed the full **4 models × 5 projects × $N=10$ paired runs** matrix (`qwen3:30b-a3b-instruct-2507-q4_K_M`, `qwen3.6:latest`, `gemma4:26b`, `mistral-small3.2:24b`), producing **20 cells and 1,636 generated requirements**.
2. **Phase 2 — Multi-Layer Quality Validation & The F1 Metric Flaw (§10):**
   - Semantic F1 (`match_threshold = 0.85`) produced mostly null or mixed verdicts (and negative F1 on `bitwarden` even after fixing the `bitwarden-server` repo path bug) because emitting *more* detailed requirements against a small 3–4 item ground truth mathematically penalizes precision.
   - By contrast, cross-family LLM-as-judge (`llama3:8b`, `scripts/judge_content_quality.py`) scored **97–100% content relevance across all 20 cells**, and a manual inspection of ~920 requirements (`docs/CLAUDE_PERSONAL_REVIEW_2026-05-23.md`) found **zero bad or hallucinated requirements**.
3. **Phase 3 — Training-Data Contamination & The Adversarial Probe (§11):**
   - Explained why zero-shot baselines match RAG on standard stories: public documentation for popular OSS projects (Keycloak, Mastodon, GitLab, Bitwarden, Mattermost) is heavily memorized in modern LLM pretraining corpora.
   - Built a 5-story **Mastodon Adversarial Probe** (`real_test_cases/mastodon_adversarial/`) requiring knowledge of docs-only configuration keys (`CAS_UID_KEY`, `LIMITED_FEDERATION_MODE`, `S3_ALIAS_HOST`, `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`, `followers_synchronization`).
   - **Cleanest empirical result in the thesis:** Zero-shot baselines cited **0 docs-only tokens** across both models; RAG cited **5–7 distinct docs-only tokens**.
   - Diagnostic revealed a **generation utilization bottleneck**: retrieval surfaced 24 `CAS_*` variables on `MT-ADV-001`, but the generator cited only 8 (**33% utilization**), paraphrasing the rest into generic OWASP prose.
4. **Phase 4 — Idea 21: Two-Stage Extract-Then-Cite Generation (§12):**
   - Built `src/secreqgen/generation/grounded_citation.py` (`Idea21Generator`) and `scripts/run_idea21_grounded_citation.py`. Stage A uses a cross-family LLM to extract project-specific tokens from retrieved chunks; Stage B injects those tokens with a mandatory citation constraint and citation-aware few-shot exemplars (`data/winning_prompts_idea21/`).
   - **Result ($N=5$ on Mastodon adversarial probe):** Stage-A $\rightarrow$ Stage-B token utilization jumped from **33–50% to 76.6% (`qwen3:30b`) and 89.6% (`mistral-small3.2:24b`)**, and requirement citation density rose from **60% $\rightarrow$ 76% (+16 pp)** on `qwen3:30b` and **52% $\rightarrow$ 70% (+18 pp)** on `mistral-small3.2:24b`.

---

## 2. Critical Risks & Loose Ends Found During Audit

Before running any new models or techniques, five operational and methodological hazards must be addressed:

1. **Uncommitted Working Tree in `coded_project/secreqgen/` (HIGH RISK):**
   - The last commit in `coded_project/secreqgen/` is `c3cfbc8` from **2026-05-03**. Every post-audit change—the `0.7 -> 0.4` threshold fix, CrossEncoder reranker, `grounded_citation.py`, all ablation/probe drivers in `scripts/`, `data/winning_prompts*`, and all May 19–25 documentation—exists **only as uncommitted working-tree changes**.
2. **No Thesis Chapters Written Yet (SCHEDULE RISK):**
   - While `HANDOFF.md` lists *"Write Chapter 7"* as Pending Item #1, there is currently **no drafted thesis manuscript (Chapters 1–7)** on disk—only the blank University of Piraeus template (`0 - Templates and Examples to Follow/Πρότυπο (template) για τη συγγραφή της πτυχιακής εργασίας.docx`) and the 10-page January proposal (`1 - Plan/ThesisProposal.docx`).
3. **Forked Documentation Spine (EXAMINER RISK):**
   - `notebookLM_knowledge_base/`, `.claude_memory/`, `docs/thesis_status_report.md`, and `docs/SecReqGen_Status.pptx` were frozen on **2026-05-16/17**—two days *before* the retrieval audit invalidated their empirical claims.
4. **Broken Unit Test Suite (5 Pre-Audit Failures + 1 Click 8.3 Collection Error):**
   - `conftest.py` passes `mix_stderr=False` to `CliRunner` (removed in Click 8.2+), breaking `tests/unit/test_cli.py`.
   - `test_config.py` still asserts `similarity_threshold == 0.7` (the audit bug!) and 4 tests in `test_retriever.py` assert pre-audit query strings.
5. **Orphaned Thesis-Title Feature (`ThreatAgentMapping`):**
   - The official Greek thesis title in `1 - Plan/Thesis_Plan_GGeorgopoulos_MPKED24005_3-1-2026.pdf` is *"Αυτοματοποιημένη Παραγωγή Απαιτήσεων Ασφαλείας και Μοντελοποίηση Απειλών με χρήση RAG και LLMs στον SSDLC"* (Automated Security Requirements Generation **and Threat Modeling** using RAG and LLMs in the SSDLC), reflecting Prof. Kotzanikolaou's interest. `ThreatAgentMapping` is implemented in `schemas.py`, `generator.py`, and `formatter.py`, but **never requested in any prompt template**, so it is empty in every run.

---

## 3. Strategic Verdict: What Should We Do Now?

> **Core Recommendation:** **Do NOT re-run or replace the 30-hour Phase 1 cross-family matrix (4 models × 5 projects × $N=10$).** That dataset is already complete, audited, manually reviewed, and serves its exact narrative purpose in the thesis (showing that on generic stories over well-known OSS projects, training-data overlap and F1 phrasing sensitivity dominate).
>
> Instead, execute a **strictly time-boxed 3-Phase Plan**:
> 1. **Phase I (Stabilize & Close Pending Loops — 1 to 2 days):** Commit the repo, fix tests, complete the missing 2 models (`qwen3.6` and `gemma4`) on the Adversarial Probe + Idea 21 now that Ollama is upgraded (`v0.34.0`), and compute multi-run Wilcoxon $p$-values on citation metrics.
> 2. **Phase II (Targeted Modern Extensions — 2 to 3 days max):** Test new late-2026 models and high-value RAG/generation techniques **exclusively on an expanded Adversarial Probe suite** (adding Keycloak + GitLab/Bitwarden adversarial stories), where experiments take **minutes rather than days** and directly strengthen the thesis's core contribution.
> 3. **Phase III (Write the Thesis Manuscript):** Convert the rich markdown lab notebooks and reports into the 7 chapters of the University of Piraeus template.

---

## 4. Concrete Action Plan: What to Do & What New Techniques/Models to Try

### Phase I: Immediate Stabilization & Closing the May 2026 Matrix (1–2 Days)

1. **Git Commit & Test Suite Repair (30 mins):**
   - Commit all post-audit code, prompts, scripts, and docs in `coded_project/secreqgen/`, then update the gitlink in the root `Thesis/` repo.
   - Remove `mix_stderr=False` in `coded_project/secreqgen/conftest.py` and update `test_config.py` (`0.7 -> 0.4`) and `test_retriever.py` so the unit test suite passes 100%.
   - Verify that the Frankfurt Vultr instance (`docs/vultr_migration.md`) has been terminated.
2. **Unblock & Complete the 4-Model Adversarial + Idea 21 Matrix (~1.5 hours compute):**
   - **Why it failed in May:** `qwen3.6:latest` (`qwen35moe`) and `gemma4:26b` (`gemma4`) could not load on the May 2026 Ollama binary during Phase 4.
   - **What changed:** The local Ollama client is now **`0.34.0`**. Once the Ollama server is started, verify both models load and run:
     - `scripts/run_adversarial_probe.py --models gemma4:26b,mistral-small3.2:24b --n 5`
     - `scripts/run_idea21_grounded_citation.py --models qwen3.6:latest,gemma4:26b --n 5`
   - **Payoff:** Turns the incomplete 2-model tables in §11 and §12 into a **complete, symmetric 4-model cross-family comparison** (Zero-Shot vs. Idea 15+19 RAG vs. Idea 21 Grounded-Citation RAG).
3. **Upgrade `analyze_idea21_vs_baseline.py` to Multi-Run Paired Statistics (1 hour code, 0 LLM compute):**
   - Currently, `scripts/analyze_idea21_vs_baseline.py` only reads `raw_runs/run_001.json` even though `run_001`–`run_005` exist on disk.
   - Extend it to iterate over all $N=5$ runs and compute **paired Wilcoxon signed-rank tests and Cohen's $d_z$ directly on Citation Density and Docs-Only Token Recall**, plus an expanded vocabulary of Stage-A extracted tokens (`CAS_LOGIN_URL`, `ONE_CLICK_SSO_LOGIN`, `AUTHORIZED_FETCH`, etc.).
4. **Complete the 30-Pair Human $\kappa$-Calibration Worksheet (45 mins human time):**
   - Fill out `docs/judge_calibration_sample.md` and run `scripts/score_judge_calibration.py` to produce Cohen's $\kappa$ for the `llama3:8b` content-quality judge.

---

### Phase II: High-Impact New Techniques & Models to Try (2–3 Days Max)

Rather than boiling the ocean, we should test four specific technical advances on the fast **Adversarial Grounded-Citation Benchmark**:

#### Experiment A: Multi-Project Adversarial Probe (Fixing the $N=1$ Project Vulnerability)
- **The Problem:** Right now, the thesis's strongest empirical claim (Adversarial Probe + Idea 21) is tested on **only 5 stories from 1 project (`mastodon`)**. An examiner can fairly ask whether extract-then-cite only works on Mastodon's `CAS_*` / `S3_*` environment variables.
- **What to Try:** Add **5 adversarial stories for `keycloak`** (targeting `${vault.secretName}`, `realm-management` / `manage-clients` roles, `bindLdapsPort`, BouncyCastle FIPS `PBKDF2-SHA512` constraints, `AuthenticationSessionManager`) and **5 adversarial stories for `bitwarden` or `gitlab`** (targeting `PasswordProtectedKeyEnvelope`, `UserDecryptionOptions.HasMasterPassword`, `IAuthorizationHandler`, `[MASKED]` CI log rules, `CI_JOB_TOKEN` allowlists).
- **Expected Impact:** Expanding from 5 stories (1 project) to **15 stories across 3 distinct software architectures** (Ruby/Rails, Java/Quarkus, C#/.NET or Ruby/Go) makes the primary thesis claim bulletproof.

#### Experiment B: Idea 22 — Grammar-Constrained Schema Attribution & Inline Evidence Quotes (Structured Outputs)
- **The Problem:** Idea 21 relies on a *soft system-prompt rule* (`"Every requirement MUST cite at least one token..."`) and a separate Stage-A LLM call (2× latency), and still suffers from occasional extractor failures (e.g., `MT-ADV-005` on `mistral-small` extracted 0 tokens) or denominator dilution when 26 tokens are extracted.
- **New Technique to Try:** Leverage **Ollama's native JSON-schema grammar constraints (`format=<Pydantic.model_json_schema()>`)** to enforce **Schema-Level Grounded Attribution**:
  - Extend the requirement schema with:
    - `cited_project_identifiers: list[str]` (minimum 1 item required by JSON schema when RAG context is present)
    - `supporting_doc_quote: str` (verbatim substring or file/section citation from retrieved context)
    - `threat_mappings: list[ThreatAgentMapping]` (activates the dormant threat-modeling field in `schemas.py`!)
- **Why This Matters:**
  1. Tests whether **single-stage grammar-constrained attribution** matches or beats **two-stage Idea 21** at **half the latency**.
  2. Eliminates JSON parse errors and the Phase D Chain-of-Thought failure mode (where free-form reasoning starved the JSON output).
  3. Directly fulfills the **"and Threat Modeling"** half of the official thesis title by populating `threat_mappings` in the output!

#### Experiment C: Fixing the Unfinished Phase A Discovery — `Idea 19 + BM25 RRF + No Keyword Expansion` + Modern Embeddings
- **The Problem:** In Phase A (`RAG_ABLATION_LAB_NOTEBOOK.md` §6), the ablation proved two critical retrieval facts that were **never folded back into `Idea19Retriever`**:
  1. **Idea 5 (`bm25_hybrid_rrf`)** was the #1 single retrieval method (`15/40` top-1 vs `13/40` for dense+CE) because security identifiers (`CAS_UID_KEY`, `PKCE`, `S3_ALIAS_HOST`) are exact lexical tokens that dense embeddings dilute.
  2. **Idea 10 (`no_keyword_expansion`)** beat the `SECURITY_KEYWORD_MAP` (`14/40` vs `7/40`) because hardcoded keyword expansion diluted queries.
  - Yet `Idea19Retriever` in `scripts/run_cross_family_winning_config.py` still uses `SimpleRetriever` (dense-only + `SECURITY_KEYWORD_MAP` expansion) + CrossEncoder + code grep!
- **New Technique to Try:**
  1. Combine **BM25 + Dense Reciprocal Rank Fusion (RRF) + Cross-Encoder Reranking + Code Grep** *without* `SECURITY_KEYWORD_MAP` ("**Idea 19+**").
  2. Optionally test **Contextual Chunk Headers** (Anthropic's Contextual Retrieval pattern: prepending `[Project: Keycloak | Doc: fips.md | Section: H1 > H2 > H3]` to each chunk text before embedding and BM25 indexing—zero LLM cost using metadata already extracted by `ArchitectureAwareChunker`) and/or benchmark a modern late-2025/2026 embedding model (e.g., `bge-m3`, `nomic-embed-text-v2-moe`, or `qwen3-embedding`) against legacy 2021 `all-mpnet-base-v2`.

#### Experiment D: Reasoning / Thinking Models vs. Instruction Models on Grounded Generation
- **What to Try:** Benchmark one modern reasoning-capable local model via Ollama (e.g., `qwen3` with thinking enabled or `deepseek-r1` / latest 2026 local reasoning checkpoint) on the 15-story adversarial probe.
- **Hypothesis to Test:** Do reasoning models naturally bridge the **retrieval-to-generation utilization gap** (attending to project-specific tokens in context without needing a separate Stage-A extractor) when their `<think>...</think>` trace is stripped prior to JSON schema parsing?
- **Thesis Value:** Adds a timely late-2026 subsection comparing *Inference-Time Reasoning* vs. *Two-Stage Extract-Then-Cite Prompting (Idea 21)* for grounded security engineering.

---

### Phase III: Writing the Thesis Manuscript (Mapping Existing Docs to the Official TOC)

Do not treat "Write Chapter 7" in `HANDOFF.md` literally in isolation—map the existing documents directly into the **7-chapter structure of the official University of Piraeus Thesis Plan (`1 - Plan/Thesis_Plan_GGeorgopoulos_MPKED24005_3-1-2026.pdf`)**:

| Official Chapter | Content Already on Disk to Adapt | Estimated Effort |
| :--- | :--- | :--- |
| **Ch. 1: Introduction** | `1 - Plan/ThesisProposal.docx`, `docs/initial_thesis_goals.md`, `docs/proposals/goal6_rewording.md` (updated for the post-audit framing in `HANDOFF.md`) | 2–3 days |
| **Ch. 2: Theoretical Background** | Security Requirements Engineering, LLMs, RAG (dense, BM25 RRF, Cross-Encoder, Agentic RAG, Extract-Then-Cite), OWASP ASVS v4/v5 | 3–4 days |
| **Ch. 3: Related Work** | LLMs in Software Security, RAG for Technical Docs, Automated Requirements Generation, LLM-as-Judge & Evaluation Validity (`11_methodology_reproducibility.md`) | 3–4 days |
| **Ch. 4: System Architecture** | `notebookLM_knowledge_base/02_ARCHITECTURE.md` + updated architecture covering Ingestion (`ArchitectureAwareChunker`), Hybrid Doc+Code Retrieval (`Idea19Retriever`), and Two-Stage Grounded Generation (`Idea21Generator`) | 2–3 days |
| **Ch. 5: Implementation** | `src/secreqgen/` modules, CLI commands, Pydantic schemas, prompt templates (`data/winning_prompts_idea21/`), multi-run statistics engine (`multi_run.py`) | 2–3 days |
| **Ch. 6: Evaluation & Results** *(referred to as "Chapter 7" in `HANDOFF.md`)* | **§6.1** Methodology & Multi-Run Paired Design (`10_methodology_compare_runs_design.md`)<br>**§6.2** The 2026-05-19 Retrieval Audit (`RAG_RETRIEVAL_AUDIT_2026-05-19.md` — framed as a core methodological contribution on validity vs. reproducibility)<br>**§6.3** 20-Idea RAG Ablation (`RAG_ABLATION_LAB_NOTEBOOK.md` §1–§8)<br>**§6.4** 4-Model × 5-Project Cross-Family Experiment: F1 vs. LLM Judge (97–100%) vs. Manual Deep Read (`CLAUDE_PERSONAL_REVIEW_2026-05-23.md`)<br>**§6.5** Training-Data Contamination & Multi-Project Adversarial Probe (§10–§11)<br>**§6.6** Idea 21 & 22: Grounded-Citation Generation (§12 + Phase II extensions) | 5–7 days |
| **Ch. 7: Conclusions & Future Work** | Synthesis of the two regimes (generic OWASP stories vs. project-specific configuration stories), threats to validity, and future work | 2 days |

---

## 5. Summary Priority Checklist

1. **[Today]** Commit `coded_project/secreqgen/` working tree + fix the 6 broken unit tests (`conftest.py`, `test_config.py`, `test_retriever.py`).
2. **[Day 1]** Start Ollama (`0.34.0`), run the missing `qwen3.6` and `gemma4` cells for the Adversarial Probe and Idea 21, and update `analyze_idea21_vs_baseline.py` to compute multi-run Wilcoxon $p$-values across all $N=5$ runs.
3. **[Day 2]** Label the 30 pairs in `docs/judge_calibration_sample.md` and run `scripts/score_judge_calibration.py`.
4. **[Days 3–4]** Run the high-leverage **Phase II extensions** on the Adversarial Benchmark:
   - Expand adversarial probe to **Keycloak + Bitwarden/GitLab** (3 projects, 15 stories).
   - Test **Idea 19+** (BM25+Dense RRF + No Keyword Expansion + CE + Code Grep).
   - Test **Idea 22** (Ollama grammar-constrained schema attribution + active `ThreatAgentMapping`).
5. **[Days 5+]** Freeze all code and write the thesis manuscript using the table in Section 4 above.
