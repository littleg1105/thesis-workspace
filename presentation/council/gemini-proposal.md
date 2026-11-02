# SecReqGen MSc Defence Presentation & Script Design

**Designer:** Gemini 4 Argon  
**Candidate:** George Georgopoulos (ΜΠΚΕΔ24005), MSc Cybersecurity & Data Science, University of Piraeus  
**Supervisor:** Prof. Panayiotis Kotzanikolaou  
**Primary Source:** [`evidence_pack.md`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/evidence_pack.md) (`EP`), cross-checked against [`BRIEF.md`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/council/BRIEF.md), [`RAG_RETRIEVAL_AUDIT_2026-05-19.md`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md) (`AUDIT`), [`RAG_ABLATION_LAB_NOTEBOOK.md`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md) (`NB`), and [`MASTER_PLAN_2026-11-02.md`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/MASTER_PLAN_2026-11-02.md) (`PLAN`).

---

## 0. Explicit Assumptions & Grounding Rules

1. **Defence Timing Relative to Study 2:** Today is `2026-11-02` (`EP:10`). Study 2 is running now and freezes on `2026-11-06` (`EP §10.2`; `PLAN:47`). By defence day, Study 2 tables will be populated; in this design, every Study 2 cell uses explicit bracketed placeholders (`[__]`) matching [`analyze_study2.py`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/scripts/analyze_study2.py#L143-L226) (`EP §10.4`), and the narrative stands intact even if the primary contrast `C − B` is null (`EP §10.2`; `NB:1421`).
2. **Supervisor Prior Knowledge:** Because the sources do not confirm whether the May audit memo was ever sent (`EP §5.8`; `EP §17 #48`) and supervisor contact occurs in a single handover package on `2026-11-13` (`EP §1.3`; `PLAN:54`), the deck assumes zero prior insider context from the committee while remaining concise enough not to bore the supervisor after reading the thesis.
3. **Threat-Modelling Scope Resolution:** Of the two permitted paths for the registered title's threat-modelling promise (`EP §2.1`; `PLAN:80`), the main deck adopts the **explicit scope-out** on `S17` (explaining that [`ThreatAgentMapping`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/schemas.py#L86-L100) exists in code while prompts target `SecurityRequirement`, leaving threat modelling as future work), with `B01` holding a ready slot if the optional Day-9 three-example qualitative demo runs.
4. **Chapter Numbering:** All slides follow the registered outline—**Chapter 6** for Evaluation & Results and **Chapter 7** for Conclusions & Future Work (`EP §2.3`; `PROPOSAL:p9`; `PLAN:63-71`).
5. **Acronym Discipline:** Every acronym is defined on first appearance on slides and in spoken prose.

---

## 1. Core Message & Three Week-Later Takeaways

### One-Sentence Core Message
> **Local Large Language Models (LLMs) already generate valid generic security requirements from parametric memory alone, so Retrieval-Augmented Generation (RAG) adds measurable value specifically when requirements depend on project-specific configuration—a boundary we isolated only after auditing and fixing silent pipeline and evaluation failures.** (`EP §1.1`; `HANDOFF:96-110`; `AUDIT:424-451`)

### Three Takeaways the Committee Will Remember a Week Later
1. **The Two-Regime Empirical Boundary:** On generic Open Worldwide Application Security Project (OWASP) stories, four open-weight LLM families already achieve `92.2%–100%` judged relevance without documentation (`EP §7.6`); RAG's distinct contribution is **project-specific grounding**—surfacing `5–7` docs-only configuration identifiers (`7.2` and `6.6` all-run means) where no-documentation baselines cite `0` (`0.0` and `0.2` means) (`EP §8.3`; `NB:1044-1052`; `CODEX:44-45`).
2. **Reproducibility Is Not Validity:** A single unreachable cosine threshold (`0.7` vs observed `0.48–0.62` hits) caused `1,278 of 1,278` pre-audit RAG queries to silently return a `41`-character fallback string while still producing deterministic `p < 0.01` statistical verdicts (`EP §5.2–5.4`; `AUDIT:14-33`, `424-451`). Archiving full prompts and retrieved payloads per run is mandatory for trustworthy LLM evaluation.
3. **Reference-Similarity Metrics Penalise Thorough Security Engineering:** Semantic F1 against `3–4`-item ground truths at a `0.85` match cliff measures phrasing alignment rather than security validity (`0/20` cells significant per-story; `3/4` Bitwarden models `STRONG −` per-run because retrieved context adds valid extra controls that inflate "false positives") (`EP §7.3–7.5`; `NB:894-909`). Domain-specific evaluation requires prompt-subtracted identifier provenance and blinded human review (`EP §10.2`).

---

## 2. The Narrative Arc & Minute Budget (20:00 Hard Limit)

| Act | Slides | Time | Cumulative | Narrative Purpose |
|---|---|---|---|---|
| **Act I: Problem, Tool & Upfront Thesis** | `S01`–`S03` | **3:00** (180s) | `03:00` | Define the Secure Software Development Life Cycle (SSDLC) bottleneck, state registered questions ΕΕ1–ΕΕ3, present the [`secreqgen`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/cli.py#L17-L30) pipeline, and state the Two-Regime answer upfront. |
| **Act II: Methodological Forensics & Rebuild** | `S04`–`S07` | **4:00** (240s) | `07:00` | Earn deep trust early: expose the `41`-character retrieval failure (`2026-05-19`), prove `reproducibility ≠ validity`, walk through the 20-idea ablation + corpus enrichment, and disclose the retracted May Idea-21 pilot (`2026-10-25`). |
| **Act III: Broad Cross-Family Evaluation (Regime 1)** | `S08`–`S11` | **4:30** (270s) | `11:30` | Present the `4 × 5 × N=10` matrix across three layers: why semantic F1 is mostly null/bidirectional, why both arms hit ceiling relevance (`92.2%–100%`), and how training-data overlap explains Regime 1. |
| **Act IV: Docs-Dependent Specificity & Study 2 (Regime 2)** | `S12`–`S15` | **5:00** (300s) | `16:30` | Isolate project-specific configuration knowledge via the Mastodon adversarial probe (`0` vs `5–7` identifiers), diagnose the `33%` utilisation bottleneck, and report pre-registered Study 2 (`A/B/C/D` + `60`-item blinded human review). |
| **Act V: Synthesis, Scope Accounting & Close** | `S16`–`S19` | **3:30** (210s) | `20:00` | Grade ΕΕ1–ΕΕ3 explicitly by evidence strength, confront registered-vs-delivered deviations head-on (including title threat modelling), state validity limits, and close on practical takeaways. |

---

## 3. Slide-by-Slide Plan (19 Main Slides + 8 Backup Slides)

### Act I — Problem, Tool & Upfront Thesis (3:00 / 180s)

#### `S01` — Bilingual Title & Core Framing (45s)
- **Assertion Headline:** *Project documentation grounds local-LLM security requirements only when answers live outside pretraining* (`EP §1.1`)
- **Purpose:** Fulfil formal Greek/English University of Piraeus defence requirements while framing the talk immediately as an empirical boundary study rather than a tool sales pitch.
- **Exact On-Slide Content:**
  - `[Placeholder box top-left, 140×60px: University of Piraeus / Dept. of Informatics Emblem]`
  - **Registered Title (EL):** Αυτοματοποιημένη Παραγωγή Απαιτήσεων Ασφαλείας και Μοντελοποίηση Απειλών με χρήση RAG και LLMs στον SSDLC (`EP §2.1`; `PROPOSAL:p1`)
  - **English Title:** Automated Generation of Security Requirements and Threat Modelling using Retrieval-Augmented Generation (RAG) and Large Language Models (LLMs) in the Secure Software Development Life Cycle (SSDLC) (`EP §2.1`)
  - **Metadata Footer:** George Georgopoulos (ΜΠΚΕΔ24005) · MSc Cybersecurity & Data Science · Supervisor: Prof. Panayiotis Kotzanikolaou · November 2026 (`EP §2.1`)
  - **Scope Note Pill:** *Empirical focus: security requirement specificity & evaluation validity (threat modelling scoped on Slide 17)* (`EP §2.1`; `PLAN:80`)
- **Visual:** Clean typographic title canvas on `#F8FAFC` background; left vertical `#0F172A` structural bar; subtle two-column mini-diagram on right contrasting **Parametric Memory (Generic OWASP)** vs **Retrieved Project Docs (Config Keys & Endpoints)**.
- **Speaker Key Points:** Greet committee; state English presentation language alongside registered Greek title; define SSDLC, RAG, and LLM; flag immediately that this thesis asks *when* project documentation changes generated security requirements—and previews that the title's threat-modelling clause is addressed transparently in Act V.

#### `S02` — Problem, Research Questions & Two-Regime Preview (70s)
- **Assertion Headline:** *Agile sprints outpace manual security review, motivating three questions with a two-regime answer* (`EP §1.1`, `§2.2`, `§2.3`)
- **Purpose:** Ground the engineering motivation, introduce registered questions ΕΕ1–ΕΕ3 verbatim in meaning, and give the committee a mental map of the results upfront.
- **Exact On-Slide Content:**
  - **Motivation (Proposal Context):** Agile teams ship every `2–4 weeks` (`50–100` user stories/sprint; `30–60 min`/story manual review asserted in proposal) (`EP §2.3`; `PROPOSAL:p3`). Four pain points: manual bottleneck, generic AI advice, fragmented docs, zero traceability.
  - **ΕΕ1 (Recall):** Comparable recall against OWASP Application Security Verification Standard (ASVS) ground truth? → *Preview: Mostly null on phrasing-based F1 (`0/20` per-story).* (`EP §2.2`)
  - **ΕΕ2 (Precision & Hallucinations):** Fewer false positives and hallucinations than zero-shot? → *Preview: Both arms at relevance ceiling (`92.2%–100%`, uncalibrated); human check in Study 2.* (`EP §2.2`)
  - **ΕΕ3 (Specificity):** More implementation-specific requirements citing real configs? → *Preview: Yes on docs-dependent stories (`0` vs `5–7` identifiers).* (`EP §2.2`)
- **Visual:** Left 35%: vertical funnel card with `Lock` and `Users` icons showing sprint bottleneck. Right 65%: three horizontal cards for **ΕΕ1**, **ΕΕ2**, **ΕΕ3** with colour-coded preview badges (Slate for null/secondary, Amber for caveated/pending, Teal for established specificity win).
- **Speaker Key Points:** Define Security Requirements Engineering (SRE) and OWASP ASVS; distinguish proposal assertions (`30–60 min`/story) from empirical measurements; walk through ΕΕ1, ΕΕ2, and ΕΕ3; state the overarching Two-Regime finding so the committee knows where every experiment fits.

#### `S03` — `SecReqGen` System Architecture & Role Separation (65s)
- **Assertion Headline:** *SecReqGen pairs local Ollama models with family-separated retrieval, generation, and evaluation* (`EP §3.1–3.4`)
- **Purpose:** Show the software engineering artefact (~10,359 lines of Python) and explain how model roles are separated to avoid closed-loop self-preference bias.
- **Exact On-Slide Content:**
  - **CLI Pipeline (`secreqgen` v0.1.0, `10,359` LoC across `32` `.py` files):** (`EP §3.1`; `cli.py:17-30`)
    1. **Ingest:** [`ArchitectureAwareChunker`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/ingestion/chunker.py#L61-L99) (`h3` cap, `512` tok) → Sentence-BERT (`all-mpnet-base-v2`, `768-d`) → ChromaDB (`EP §3.2`)
    2. **Retrieve (Idea 19):** Dense top-`30` (`threshold = 0.4`) → Cross-Encoder (`ms-marco-MiniLM-L-6-v2`) top-`5` + cross-family LLM `grep` code agent → `≤8` interleaved chunks (`EP §3.2`)
    3. **Generate (Idea 15):** Identical `2` generic ASVS few-shot exemplars in both arms → [`OllamaClient`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/llm_client.py#L79-L119) (`temp = 0.1`) → `4–6` Pydantic [`SecurityRequirement`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/schemas.py#L53-L83) items (`ASVS V1–V14`) (`EP §3.2`, `§15`)
    4. **Evaluate:** Paired no-retrieval baseline vs RAG + full `raw_runs/run_NNN.json` archival (`EP §3.2`)
  - **Role Separation:** Generator (`qwen3`, `qwen3.6`, `gemma4`, `mistral-small3.2`) ≠ Code/Extractor Agent (other family) ≠ Judge (`llama3:8b`) (`EP §3.3`).
- **Visual:** Horizontal 4-stage SVG pipeline diagram (`Database` → `Search` + `Code` → `Lock` → `Chart`) with a bottom swimlane bar showing **Model Family Separation** ("what to retrieve" decided independently of "what to write").
- **Speaker Key Points:** Define CLI and Sentence-BERT (SBERT); note everything runs locally via Ollama for data privacy; clarify that because both arms share two generic ASVS formatting exemplars, our "baseline" is strictly a **no-documentation baseline** (`EP §7.8`; `CODEX:36`).

---

### Act II — Methodological Forensics & Rebuild (4:00 / 240s)

#### `S04` — The 2026-05-19 Retrieval Audit (Signature Sequence, Part 1) (75s)
- **Assertion Headline:** *Before 19 May, 1,278 of 1,278 RAG queries returned a 41-character fallback—yet yielded p < 0.01 verdicts* (`EP §5.2`, `§5.4`, `§5.8`)
- **Purpose:** Deliver the defence's unforgettable methodological revelation: deterministic, statistically significant LLM benchmarks can be 100% invalid unless raw prompts and retrieved contexts are audited.
- **Exact On-Slide Content:**
  - **Inspected Pre-Audit Matrix (`16` cells: `4` models × `4` projects × `10` runs):**
    - **`1,278 / 1,278`** inspected RAG queries returned `0` chunks (`avg_chars = 41`) (`EP §5.2`; `AUDIT:14-18`, `71-74`)
    - Literal payload injected into every RAG prompt: `"No relevant security documentation found."` (`41` chars) (`EP §5.2`; `retriever.py:324-325`)
  - **How Illusion Produced `STRONG +` (`keycloak × qwen3`, Story 8, 10 runs):**
    - Baseline crossed `0.85` match cliff in **`2 / 10`** runs; "RAG" crossed in **`10 / 10`** runs at identical cosine **`0.8730224370956421`** (`EP §5.4`; `AUDIT:92-117`)
    - Cause: 41-char notice altered prompt length, locking `temp = 0.1` decoding into a phrasing that cleared `0.85`.
  - **Action Taken:** Retracted all **`6` pre-audit result sets** (`EP §5.5`; `AUDIT:486-500`). Caught only because the `2026-05-17` [`serialize_individual_result()`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/evaluation/multi_run.py#L585-L598) patch archived raw contexts (`EP §5.1`).
- **Visual:** Two-part build SVG. Left card ("What the Stats Reported"): crisp green/red table showing reproducible `p < 0.01` verdicts and the `10/10` vs `2/10` Story 8 dot strip at `0.8730`. Right card ("What the LLM Actually Saw", highlighted in `#DC2626` crimson border): monospace terminal box displaying `"No relevant security documentation found."` (`41 chars`) × `1,278`.
- **Speaker Key Points:** *(Full word-for-word script provided in Section 4 below.)*

#### `S05` — Root Cause, Validation & Goodman et al. Framing (Signature Sequence, Part 2) (60s)
- **Assertion Headline:** *Lowering cosine threshold 0.7 → 0.4 restored real retrieval while preserving off-topic rejection* (`EP §5.3`, `§5.6–5.8`)
- **Purpose:** Show disciplined differential diagnosis (testing 5 hypotheses, proving vector math was innocent, isolating the threshold) and connect the incident to formal philosophy of science.
- **Exact On-Slide Content:**
  - **Differential Diagnosis (`5` hypotheses tested, `1` confirmed):** Chroma squared-$L_2$ conversion `1 − d/2` verified exact (`0.828` $L_2^2 \rightarrow$ **`0.586`** cosine); bug was [`RetrievalConfig`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/config.py#L86-L101) `similarity_threshold = 0.7` (`EP §5.3`; `AUDIT:186-254`).
  - **Observed `all-mpnet-base-v2` Top Hits on Keycloak (`548` chunks):**
    - OpenID Connect (OIDC) + Proof Key for Code Exchange (PKCE): **`0.586`** (`0 → 5` chunks)
    - Session management: **`0.489`** (`0 → 5` chunks); Authentication: **`0.451`** (`0 → 5` chunks)
    - Off-topic ("quantum chromodynamics"): still whiffs (`0` chunks) (`EP §5.7`; `AUDIT:326-337`).
  - **End-to-End Validation (`N=2`):** Keycloak (`548` chunks) **`8/8`** real retrievals (`0.48–0.62` sim, `5,985–10,002` chars); Mastodon README-only (`10` chunks) **`1/8`** real retrieval (`EP §5.7`; `AUDIT:341-388`) + **`7` regression tests** (`EP §5.6`).
  - **Methodological Principle:** Goodman, Fanelli & Ioannidis (2016)—*methods* and *results* reproducibility held; *inferential* reproducibility failed (`EP §5.8`; `AUDIT:424-451`).
- **Visual:** Horizontal number-line SVG (`0.0` to `1.0` cosine similarity): shaded grey off-topic zone (`<0.25`), teal cluster plotting real Keycloak query dots (`0.451`, `0.489`, `0.586`, band `0.48–0.62`), new vertical green gate at **`0.40`**, and old red wall at **`0.70`** labelled *"0/1,278 passed"*.
- **Speaker Key Points:** Explain why sentence-to-paragraph dense embeddings peak around `0.48–0.62` rather than paraphrase-level `0.85`; highlight how `1/8` retrieval on Mastodon's `10`-chunk README vs `8/8` on Keycloak's `548` chunks revealed a second rule: RAG is bounded by corpus richness; cite Goodman et al. (2016).

#### `S06` — Post-Audit 20-Idea Ablation & Corpus Enrichment (60s)
- **Assertion Headline:** *A 20-idea ablation selected hybrid doc+code retrieval and few-shot prompts after corpus enrichment* (`EP §6.1–6.7`)
- **Purpose:** Condense the post-audit engineering rebuild into concrete, reusable RAG design findings without overclaiming single-run exploratory rankings.
- **Exact On-Slide Content:**
  - **Ablation Scope (`20` ideas × `5` projects × `8` stories = `40` cells, `1` run/cell, `llama3:8b` chunk judge):** (`EP §6.1`)
    - **Pure Retrieval:** Best Matching 25 (BM25) + dense + Reciprocal Rank Fusion (RRF) hit **`15/40`** top-1 (`0.398` lenient Precision at $k$, P@k); Cross-Encoder reranking hit best strict P@k (**`0.260`**, `13/40` top-1) (`EP §6.3`; `NB:204-217`).
    - **Structural Surprise:** Removing `SECURITY_KEYWORD_MAP` query expansion doubled top-1 (**`7 → 14 / 40`**)—appending generic crypto terms diluted lockout/session queries (`EP §6.3`; `NB:229-236`).
    - **Agents & Generation:** **Idea 19** (CE docs + `mistral-small3.2` code `grep`) reached **`18/40` (`45%`)** top-1 (caveat: pre-enrichment GitLab/Mattermost); **Idea 15** few-shot hit **`15/15`** schema validity in `7.3 s`/story vs Chain-of-Thought (CoT) `10/15` (`EP §6.4`; `NB:312-381`).
  - **Corpus Enrichment (`2026-05-20`):** GitLab `1 → 47` docs (`20 → 537` chunks), Mattermost `2 → 45` docs (`11 → 1,080` chunks) → Idea 19 Normalised Discounted Cumulative Gain at 5 (nDCG@5) = **`0.897`** and **`0.864`** (`EP §6.7`; `NB:595-624`).
- **Visual:** Left: horizontal bar chart of top-1 relevant hits (`/40`) for Baseline (`7`), TOC Agent (`5`), CE Rerank (`13`), No Keyword Map (`14`), BM25+RRF (`15`), and Hybrid Doc+Code Idea 19 (`18`, hatched bar noting pre-enrichment caveat). Right: before/after chunk count callout cards for GitLab (`20 → 537`) and Mattermost (`11 → 1,080`).
- **Speaker Key Points:** Define BM25, RRF, P@k, CoT, and nDCG@5; highlight two transferable lessons—exact security acronyms favour lexical/reranked search over diluted query expansion, and near-empty corpora (`11–20` chunks) make any retrieval metric degenerate; note honestly that `1` run/cell has no confidence intervals and `llama3:8b` κ (`30` pairs) remains unscored (`EP §6.8`).

#### `S07` — Second Integrity Catch: Retracting & Repairing the May Idea-21 Pilot (45s)
- **Assertion Headline:** *An October audit caught prompt leakage in a May citation pilot—repaired and locked behind 485 unit tests* (`EP §9.2–9.4`)
- **Purpose:** Disclose the **superseded** May Idea-21 pilot once, transparently, showing that the same raw-artifact scepticism caught a subtle prompt confound and turned it into a clean pre-registered test in Study 2.
- **Exact On-Slide Content:**
  - ** Badge: `SUPERSEDED PILOT — METHODOLOGICAL DISCLOSURE ONLY` **
  - **May 2026 Two-Stage Extract-Then-Cite Pilot (`Idea21Generator`):** Reported `+16 / +18 pp` citation density (`76.6% / 89.6%` utilisation)—**retracted `2026-10-25`, never cited as a finding** (`EP §9.2–9.3`; `NB:1327-1329`; `HANDOFF:15-19`).
  - **Four Defects Found by Raw Prompt Inspection:**
    1. **Prompt Leakage:** `8` target answer tokens (e.g. `CAS_UID_KEY`, `S3_ALIAS_HOST`) appeared as prompt examples → baseline cited mean `1.0` token without docs (`EP §9.3`; `CODEX:38`, `46-47`).
    2. **Baseline Drift:** Zero-shot template had shrunk **`124 → 24` lines**, dropping few-shot exemplars (`EP §9.3`; `NB:1322-1325`).
    3. **Analyzer Scope:** Evaluated `run_001` only across mixed arms (`EP §9.3`; `CODEX:40-49`).
    4. **Unfiltered Stage A:** Non-verbatim tokens were logged, not dropped (`EP §9.3`; `CODEX:51`).
  - **Commit `832f881` Repairs:** Fictitious prompt tokens, byte-identical exemplars (`166` vs `182` lines), hard verbatim filter in [`Idea21Generator`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/grounded_citation.py#L264-L281), `15`-term denylist + corpus scan in [`test_prompt_leakage.py`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/tests/unit/test_prompt_leakage.py#L48-L64) (**`485` unit tests passing**) → cleanly re-tested as **Study 2 Arm C** (`EP §9.4`).
- **Visual:** Split "Defect → Contract Guard" diagnostic card (`Warning` icon in `#D97706` amber on left, `Check` icon in `#0D9488` teal on right), visually echoing the May audit lesson: *inspect rendered prompts, enforce invariants in tests*.
- **Speaker Key Points:** Explain that scientific rigour meant auditing our own best-looking pilot in October; briefly state prompt leakage and baseline drift; emphasize that those May numbers are discarded and the repaired mechanism faces a fair, pre-registered test in Study 2 Arm C.

---

### Act III — Broad Cross-Family Evaluation: Generic Stories & Measurement Limits (4:30 / 270s)

#### `S08` — Cross-Family F1 Matrix (4 Models × 5 Projects × N=10) (70s)
- **Assertion Headline:** *Across 20 model-project cells, semantic F1 is 0/20 per-story and splits 4 positive vs 4 negative per-run* (`EP §7.1–7.3`)
- **Purpose:** Report the primary cross-family benchmark (`~30 h` compute, path-fixed Bitwarden) with complete statistical transparency across both pairing axes.
- **Exact On-Slide Content:**
  - **Design:** `4` families (`qwen3:30b`, `qwen3.6`, `gemma4:26b`, `mistral-small3.2:24b`) × `5` enriched projects × `8` stories × `N=10` paired runs (`20` cells; Bitwarden rows path-fixed `2026-05-23`) (`EP §7.1–7.2`).
  - **Pairing Axis Summary (Two-Sided Wilcoxon Signed-Rank):**
    - **Per-Story (`n=8` pairs, floor `p ≈ 0.008`):** **`0 / 20`** cells at `p < 0.05` (lowest `p_story = 0.25`) (`EP §4.4`, `§7.3`; `codex_evidence_2026-10-25.json:3068`).
    - **Per-Run (`N=10` pairs, unadjusted `p < 0.05`):** **`8 / 20`** cells (`4 STRONG +`, `4 STRONG −`); **`3`** survive Bonferroni (`0.05/20 = 0.0025`, floor `p = 0.00195`) (`EP §7.3`).
  - **Key Patterns ($d_z$ per-run):**
    - **Bitwarden:** `3/4 STRONG −` (`qwen3 -2.36*`, `gemma4 -1.06`, `mistral -1.27`; `qwen3.6 +0.48` null) (`EP §7.2`).
    - **Mattermost:** `2/4 STRONG +` (`qwen3 +1.502*`, `qwen3.6 +1.440`) (`EP §7.2`).
    - **GitLab (Model-Flipping):** `gemma4 +3.553*` (`0.000 → 0.067`, fragile) vs `qwen3 -1.526` (`0.059 → 0.024`) (`EP §7.2`, `§7.4`).
    - **Keycloak (`70` docs, largest corpus):** `0/4` significant (`-0.055` to `+0.915`) (`EP §7.2`, `§7.4`).
    - **Mastodon:** `1/4 STRONG +` (`qwen3 +1.812`), `3` null (`EP §7.2`). *(`*` = Bonferroni floor `p = 0.00195`)*
- **Visual:** `5 × 4` SVG heatmap/dot-matrix grid (rows: Mastodon, Keycloak, Bitwarden, GitLab, Mattermost; columns: `qwen3`, `qwen3.6`, `gemma4`, `mistral-sm`). Each cell prints `BL → RAG F1` and `per-run d_z`, shaded Teal (`STRONG +`, `p < 0.05`), Coral/Red (`STRONG −`, `p < 0.05`), or neutral Slate (`null`/`trend`), with a bold dot marking the `3` Bonferroni survivors.
- **Speaker Key Points:** Walk the committee through the two Wilcoxon axes honestly—disclosing why `n=8` stories lacked power unless all `8` moved together, why per-run is reported without claiming proof of universal gain, and highlight the three puzzles on the board: Bitwarden looks negative, GitLab flips sign by model, and Keycloak (richest docs) is completely null.

#### `S09` — Why Semantic F1 Misleads: Threshold Cliffs & Precision Penalties (70s)
- **Assertion Headline:** *At a 0.85 cosine cliff against 3–4 ground-truth items, retrieving more security detail lowers F1* (`EP §7.4–7.5`, `§12`)
- **Purpose:** Explain mechanistically why F1 measures phrasing convergence rather than security quality, resolving the Bitwarden `STRONG −` and GitLab flip puzzles with concrete requirement text.
- **Exact On-Slide Content:**
  - **[`SemanticMatcher`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/evaluation/semantic_matcher.py#L89-L134) Mechanics:** `MATCH ≥ 0.85` = True Positive (TP); `PARTIAL 0.70–0.85` = **`0` TP**; `NO_MATCH < 0.70` = False Positive (FP); dynamic range compressed to `F1 = 0.02–0.16` (`EP §3.2`, `§14`).
  - **Mechanism 1 — Specificity Drops Below `0.85`:**
    - `KC-US-001`: `"Enforce PKCE for Public Clients"` vs Ground Truth (GT) `"Authorization Code PKCE Enforcement"` → cosine **`0.806`** → **`0` TP** (`EP §5.6`, `§14`; `AUDIT:78-86`).
    - `BW-US-001`: RAG adds `"and a server-generated salt of at least 16 bytes"` to `"PBKDF2-SHA256 with minimum 600,000 iterations"` → cosine drops to **`0.77–0.83`** → **`0` TP** (`EP §7.5`; `CLAUDE_PERSONAL_REVIEW_2026-05-23.md:148-152`).
  - **Mechanism 2 — The Precision Penalty (`bitwarden × qwen3`):**
    - Retrieving repo code + docs yields `6` thorough controls (adding constant-time hash comparison & rate limiting) against a `4`-item GT → extra valid controls count as `FP`, driving $d_z = -2.36$ (`EP §7.4`; `NB:899-909`).
    - Note: pipeline's `hallucination_rate` (`FP / total`) is this **GT no-match rate, not fabrication** (`EP §2.2`, `§12`; `metrics.py:139-223`).
- **Visual:** Top half: two paired text-comparison strips showing exact requirement strings and a gauge needle falling just short of the `0.85` cliff (`0.806` and `0.77–0.83`). Bottom half: equation graphic `Precision = TP / (TP + Valid Extra RAG Controls)` illustrating how `6` thorough controls against `3–4` GT items mechanically depresses F1.
- **Speaker Key Points:** *(Full word-for-word script provided in Section 4 below.)*

#### `S10` — Content-Quality Judge & AI Qualitative Read (65s)
- **Assertion Headline:** *Both arms achieve 92.2%–100% judged relevance with zero fabricated APIs—subject to calibration caveats* (`EP §7.6–7.7`)
- **Purpose:** Show that generated security requirements are domain-relevant and schema-valid across all four model families, while scrupulously stating that neither layer is human-calibrated yet.
- **Exact On-Slide Content:**
  - **Layer 2 — Automated Content Judge (`llama3:8b`, `temp = 0.0`, `run_001`, `1,636` requirements across `20` cells):** (`EP §7.6`)
    - Cell-arm relevance range: **`92.2%–100%`** (`0.922–1.000`; both arms at ceiling) (`EP §7.6`; `CODEX:53`).
    - Model means (Baseline / RAG): `qwen3` `1.000 / 0.983` · `qwen3.6` `0.982 / 0.995` · `gemma4` `0.997 / 0.963` · `mistral-sm` `0.998 / 0.975` (`13` cells RAG slightly lower, `5` tied, `2` higher) (`EP §7.6`).
  - **Layer 3 — AI Qualitative Read (Claude research assistant, `~920` requirements close-read):** (`EP §7.7`)
    - **`0`** off-topic requirements · **`0`** fabricated APIs/classes · **`3–4`** minor quirks (e.g. `gemma4` Argon2id `parallelism=4` vs RFC 9106 `1`; `"RS51 5"` typo) (`EP §7.7`).
    - Verified real project tokens in RAG: `CAS_UID_KEY`, `${vault.secretName}`, `PasswordProtectedKeyEnvelope`, `Admin Mode`, `CMMC AC 3.1.4` (`EP §7.7`).
  - **Mandatory Caveats:** Judge has **no human Cohen's $\kappa$ calibration** (`run_001` only); deep read is an **AI review, not human validation** (`EP §4.5–4.6`, `§7.6–7.7`).
- **Visual:** Left: paired horizontal dot-and-range plot (`0.85` to `1.00` x-axis) showing Baseline vs RAG relevance means for the 4 model families clustered tightly at the `0.96–1.00` ceiling. Right: five project token pills verified against source repos + prominent amber `Caveat` callout box (`Users` icon: *"First human correctness review is Study 2"*).
- **Speaker Key Points:** Contrast the compressed `0.02–0.16` F1 scores with near-ceiling domain relevance; explicitly correct any loose reading by noting `92.2%–100%` is uncalibrated `llama3:8b` and the `920`-item close read was performed by Claude as AI assistant, not a human security engineer; point out the qualitative difference that *did* emerge: RAG outputs cite genuine project tokens.

#### `S11` — Regime 1 Diagnosis: Pretraining Overlap on Public Open-Source Projects (65s)
- **Assertion Headline:** *On generic stories for public open-source systems, pretraining already supplies OWASP best practices* (`EP §7.8`)
- **Purpose:** Crystallise **Regime 1** of the thesis's Two-Regime finding and motivate why testing RAG fairly requires a contamination-resistant design.
- **Exact On-Slide Content:**
  - **Training-Data Overlap Hypothesis:** Mastodon, Keycloak, Bitwarden, GitLab, and Mattermost are prominent public repositories present in web-scale pretraining corpora (`EP §7.8`; `NB:917-928`; `CODEX:53`).
  - **Observed No-Documentation Baseline Capabilities:**
    - `mastodon × qwen3` baseline emits exact RFC 9106 Argon2id parameters (**`19 MiB` memory, `2` iterations, `parallelism = 1`**) without docs (`EP §7.8`; `NB:930-941`).
    - `keycloak × qwen3.6` baseline emits `PKCE S256`, `RS256`, JSON Web Key Set (`JWKS`) validation, and exact redirect-URI matching zero-shot (`EP §7.8`).
    - Result: Keycloak (`70` files, `548` chunks) has **zero significant F1 cells** (`0/4`)—generic headroom is near zero (`EP §7.4`, `§7.8`).
  - **Methodological Consequence:** Standard OWASP user stories test *parametric memory*. Testing RAG requires stories whose answers live **only in project-specific configuration documentation** (`EP §7.8`; `NB:960-978`).
- **Visual:** Two-regime conceptual split diagram. **Left Box — Regime 1 (Generic Security Mechanisms):** User Story ("Add user login") → LLM Parametric Memory (`Argon2id 19MiB`, `PKCE S256`) → *RAG adds verification, not new controls*. **Right Box — Regime 2 (Project-Specific Configuration, highlighted in Teal):** User Story ("Configure corporate SSO / CDN media") → Parametric Memory = `0` keys → *Retrieved Docs supply exact env vars & endpoints*.
- **Speaker Key Points:** Frame contamination accurately as a *plausible hypothesis* supported by exact RFC/OIDC zero-shot recall (`EP §7.8`; `CODEX:53`); explain why public open-source generic stories are the exact regime where RAG helps least; pivot directly into Act IV (Regime 2).

---

### Act IV — Regime 2: Docs-Dependent Specificity & Study 2 (5:00 / 300s)

#### `S12` — The Adversarial Probe: Docs-Only Identifier Grounding (80s)
- **Assertion Headline:** *On docs-dependent Mastodon stories, RAG cites 5–7 project-only identifiers where baselines cite zero* (`EP §8.1–8.4`)
- **Purpose:** Present the thesis's cleanest established empirical result for ΕΕ3, showing prompt-echo subtraction and exact identifier counts across both `run_001` and all-run means, alongside explicit scope caveats.
- **Exact On-Slide Content:**
  - **Design (`2026-05-24`):** `5` Mastodon configuration stories (`MT-ADV-001` Central Authentication Service [CAS] Single Sign-On [SSO], `002` `LIMITED_FEDERATION_MODE`, `003` Simple Storage Service [S3] / Content Delivery Network [CDN] `S3_ALIAS_HOST`, `004` OIDC re-attach, `005` `/api/v1/follows/synchronize`) × `2` models (`qwen3`, `qwen3.6`) × `N=5` paired runs (`EP §8.1–8.2`).
  - **Prompt-Echo Subtraction:** Fixed `19`-term `DOC_TERMS` list minus any identifier present in any story prompt (`EP §8.1`; `NB:1033-1042`, `1200-1201`).
  - **Distinct Docs-Only Identifiers Cited:**
    - `qwen3`: Baseline **`0`** (`run_001`) / **`0.0`** (`5`-run mean) vs RAG **`5`** (`run_001`) / **`7.2`** (`5`-run mean) — e.g. `CAS_UID_KEY`, `CAS_CA_PATH`, `S3_PROTOCOL` (`EP §8.3`; `NB:1044-1052`; `CODEX:44-45`).
    - `qwen3.6`: Baseline **`0`** (`run_001`) / **`0.2`** (`5`-run mean) vs RAG **`7`** (`run_001`) / **`6.6`** (`5`-run mean) — adds `CAS_DISABLE_SSL_VERIFICATION`, `CAS_CALLBACK_URL` (`EP §8.3`).
  - **Secondary F1 Paradox Persists:** `qwen3` `0.038 → 0.167` ($d_z = +2.11, p = 0.0625$ floor) vs `qwen3.6` `0.094 → 0.051` ($d_z = -1.39, p = 0.0625$) (`EP §8.3`).
  - **Caveats:** Single project, `2` models, `N=5`, author-written stories, measures **identifier presence, not correctness** (`EP §8.4`, `§8.6`; `CODEX:28`).
- **Visual:** Left 55%: grouped horizontal bar chart comparing No-Doc Baseline vs RAG for `qwen3` and `qwen3.6`, plotting solid bars for `5`-run means (`0.0 vs 7.2` and `0.2 vs 6.6`) with diamond markers for `run_001` (`0 vs 5` and `0 vs 7`). Right 45%: concrete `MT-ADV-001` card showing prompt-given `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED` crossed out (subtracted) and docs-only `CAS_UID_KEY`, `CAS_CA_PATH` highlighted in teal.
- **Speaker Key Points:** *(Full word-for-word script provided in Section 4 below.)*

#### `S13` — The 33% Utilisation Bottleneck & Pre-Registered Study 2 Design (65s)
- **Assertion Headline:** *Because generators cited only 33% of retrieved tokens, Study 2 pre-registered a four-arm controlled validation* (`EP §8.5`, `§10.1–10.2`)
- **Purpose:** Bridge logically from the Mastodon probe's two open questions (why `67%` of retrieved tokens go unused, and whether cited identifiers are human-verified correct across multiple projects) to the pre-registered Study 2 architecture.
- **Exact On-Slide Content:**
  - **Generation Bottleneck:** On `MT-ADV-001`, retrieval surfaced **`24`** project tokens, but `qwen3` cited **`~8` (`33%` utilisation)** (`EP §8.5`; `NB:1112-1115`).
  - **Study 2 Pre-Registration (`NB §14`, `2026-11-02`, freeze `6 Nov`):** `3` projects (Mastodon `20` docs, Keycloak `70`, Bitwarden `17`) × `5` docs-dependent stories = **`15` stories** with pre-written fact sheets (**`167` identifiers**, `97` facts, `69` generic terms excluded) (`EP §10.1`).
  - **Four Controlled Arms (`qwen3.8:27b` & `gemma4:26b`, `nvfp4` digests pinned, `N=3`, `≈330` generations, identical prompt/exemplars):** (`EP §10.1`)
    - **Arm A:** No project docs (`num_ctx = 16,384`) — measures memorised/guessed baseline.
    - **Arm B:** [`FrozenRetriever`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/scripts/run_study2.py#L126-L155) Idea-19 passages (run **once** per `(project, model, story)` and frozen).
    - **Arm C:** **Exact same frozen passages** + cross-family Stage-A token extraction (non-verbatim tokens dropped).
    - **Arm D:** Whole corpus in `num_ctx = 98,304` (Mastodon `≈50,612` est. tok, Bitwarden `≈22,550`; Keycloak `≈132,508` skipped & disclosed) (`EP §10.1`).
- **Visual:** Clean 4-row experimental block diagram (`Arm A` → `Arm B` → `Arm C` → `Arm D`) with bracket arrows labelling the three pre-registered contrasts: **`B − A`** (*Does retrieval ground?*), **`C − B` [PRIMARY]** (*Does extraction lift citation on identical passages?*), and **`D − B`** (*RAG vs pasting the whole corpus*).
- **Speaker Key Points:** Explain how freezing retrieved passages between Arms B and C isolates the Stage-A extraction step with zero retrieval variance; explain Arm D as answering the practical question "why retrieve if context windows hold 98K tokens?"—while showing right away that Keycloak (`~132K` tokens) already exceeds `98,304` without truncation; note full-prompt subtraction (`EP §10.2`).

#### `S14` — Study 2 Automated Outcomes: Pre-Registered Contrasts (Placeholder Slide) (85s)
- **Assertion Headline:** *[Study 2 Headline: Documentation grounds identifiers across 3 projects (B−A: __), while extract-then-cite C−B is __]* (`EP §10.2`, `§10.4`)
- **Purpose:** Report the exact pre-registered outputs of [`analyze_study2.py`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/scripts/analyze_study2.py#L143-L226) across all `6` `(project × model)` cells without pooling, engineered so the thesis narrative holds whether `C − B` is positive or null.
- **Exact On-Slide Content:**
  - **Primary Metric:** Fraction of generated requirements citing `≥1` fact-sheet identifier absent from the **full rendered non-doc prompt** (`n = 5` stories/cell, Wilcoxon floor `p = 0.0625`; evaluated via mean diff, $d_z$, and `6`-cell sign consistency) (`EP §10.2`).
  - **Pre-Registered Contrast Table (`scripts/analyze_study2.py` slots, no pooling):** (`EP §10.4`)

    | Project | Model | Arm A (No Docs) | Arm B (Frozen RAG) | Arm C (Extract+Cite) | Arm D (Full Corpus) | **Primary `C−B`** ($\Delta$, $d_z$) | **Secondary `B−A`** ($\Delta$, $d_z$) | **Secondary `D−B`** ($\Delta$, tok, s/story) |
    |---|---|---|---|---|---|---|---|---|
    | Mastodon | `qwen3.8:27b` | `[__]` | `[__]` | `[__]` | `[__]` | `[C−B: __, d_z=__]` | `[B−A: __, d_z=__]` | `[D−B: __ \| __k vs __k tok \| __s vs __s]` |
    | Mastodon | `gemma4:26b` | `[__]` | `[__]` | `[__]` | `[__]` | `[C−B: __, d_z=__]` | `[B−A: __, d_z=__]` | `[D−B: __ \| __k vs __k tok \| __s vs __s]` |
    | Keycloak | `qwen3.8:27b` | `[__]` | `[__]` | `[__]` | *Skipped (`~133K`)* | `[C−B: __, d_z=__]` | `[B−A: __, d_z=__]` | *Exceeds `98,304` `num_ctx`* |
    | Keycloak | `gemma4:26b` | `[__]` | `[__]` | `[__]` | *Skipped (`~133K`)* | `[C−B: __, d_z=__]` | `[B−A: __, d_z=__]` | *Exceeds `98,304` `num_ctx`* |
    | Bitwarden | `qwen3.8:27b` | `[__]` | `[__]` | `[__]` | `[__]` | `[C−B: __, d_z=__]` | `[B−A: __, d_z=__]` | `[D−B: __ \| __k vs __k tok \| __s vs __s]` |
    | Bitwarden | `gemma4:26b` | `[__]` | `[__]` | `[__]` | `[__]` | `[C−B: __, d_z=__]` | `[B−A: __, d_z=__]` | `[D−B: __ \| __k vs __k tok \| __s vs __s]` |

  - **Footer Diagnostics:** Unsupported identifier count `[B: __ | C: __ | D: __]` · JSON retry/failure count (`json_mode = none` per `nvfp4`/MLX `501` addendum): `[__ / ~330]` · Optional counterfactual Mastodon control: `[__ or not run]` (`EP §10.1–10.4`).
- **Visual:** Clean structured 6-row data table paired with a right-hand 6-cell forest/dot-strip placeholder plotting `B−A` and `C−B` mean differences (`-0.2` to `+0.8` scale) so sign consistency across the `6` cells is readable at a glance.
- **Speaker Key Points:** Walk through `B − A` first (multi-project test of documentation grounding), then primary `C − B`—explicitly prepared for **two branches**: *(if positive)* Stage-A extraction closes the utilisation gap cleanly without prompt leakage; *(if null/negative)* the May lift was wholly artefactual and standard Idea-19 RAG (`Arm B`) suffices without an extra LLM call. Finish with `D − B` token/latency trade-off and Keycloak's `~133K`-token ceiling.

#### `S15` — Study 2 Blinded Human Review: Correctness & Unsupported Claims (Placeholder Slide) (70s)
- **Assertion Headline:** *[Human Review Headline: Across 60 blinded requirements, RAG increases supported project-specific constraints (__% vs __%, κ = __)]* (`EP §10.2`, `§10.4`)
- **Purpose:** Close the human-validation and hallucination-measurement gaps from Acts II–III by testing whether cited identifiers actually express *correct* security constraints rather than mere keyword stuffing.
- **Exact On-Slide Content:**
  - **Protocol (`NB §14`):** **`60` requirements** stratified by `project × arm` across both models; **blinded to arm and model**; judged alongside user story, fact sheet, and supplied documentation (`EP §10.2`; `NB:1424-1429`).
  - **Reviewers & Agreement:** Two reviewers (author + colleague) → Inter-rater Cohen's **`[κ = __]`** *(or explicit single-reviewer limitation badge if fallback triggered)* (`EP §10.2`; `PLAN:30`, `91`).
  - **Three-Category Breakdown by Arm (Placeholder Slots):**
    - **Arm A (No Docs):** Supported & Correct Specific `[__%]` · Generic but Correct `[__%]` · Unsupported / Wrong `[__%]`
    - **Arm B (Frozen RAG):** Supported & Correct Specific `[__%]` · Generic but Correct `[__%]` · Unsupported / Wrong `[__%]`
    - **Arm C (Extract+Cite):** Supported & Correct Specific `[__%]` · Generic but Correct `[__%]` · Unsupported / Wrong `[__%]`
    - **Arm D (Full Corpus):** Supported & Correct Specific `[__%]` · Generic but Correct `[__%]` · Unsupported / Wrong `[__%]`
  - **Secondary Judge Check:** `llama3:8b` relevance across Study 2 arms `[A: __ | B: __ | C: __ | D: __]` (`EP §10.4`).
- **Visual:** 100% stacked horizontal bar chart (4 bars for Arms A, B, C, D) segmented into **Teal** (*Supported & Correct Project-Specific*), **Slate-Blue** (*Generic but Correct*), and **Crimson** (*Unsupported or Wrong*), plus a callout badge top-right for `Cohen's κ = [__]`.
- **Speaker Key Points:** Define Cohen's κ; explain why automated substring matching alone cannot distinguish a valid security constraint from an inverted or fabricated rule; link the *Unsupported / Wrong* segment directly to ΕΕ2's hallucination question (for instance, whether Arm C's mandatory citation instruction forces over-citation when passages are tangential); state reviewer status transparently.

---

### Act V — Synthesis: Answering ΕΕ1–ΕΕ3, Honest Accounting & Contributions (3:30 / 210s)

#### `S16` — Explicit Verdict on Registered Research Questions ΕΕ1–ΕΕ3 (65s)
- **Assertion Headline:** *ΕΕ3 (specificity) carries the strongest evidence; ΕΕ1 is mostly null on F1 and ΕΕ2 is ceiling-bound* (`EP §2.2`)
- **Purpose:** Directly answer the committee's formal assessment rubric by grading each registered Greek research question with its exact evidence base and confidence level.
- **Exact On-Slide Content:**
  - **ΕΕ1 — Effectiveness / Recall vs OWASP ASVS (`PROPOSAL:p5`):**
    - *Evidence:* `4 × 5 × N=10` semantic F1 (`0.85/0.70`): **`0/20`** per-story, **`8/20`** unadjusted per-run (`4+`, `4−`) (`EP §2.2`, `§7.3`).
    - *Strength:* **Weak / Mostly Null (Established Secondary Result).** F1 measures phrasing overlap with `3–4` GT items, not security recall; *"not proof of no effect"* (`EP §2.2`; `CODEX:27`).
  - **ΕΕ2 — Precision & Hallucination Reduction (`PROPOSAL:p5`):**
    - *Evidence:* `llama3:8b` judge **`92.2%–100%`** in both arms; AI read `0` fabricated APIs in `~920` items; F1 "false positives" are extra valid controls; Study 2 unsupported rate `[__%]` & human review `[__%]` (`EP §2.2`).
    - *Strength:* **Moderate / Uncalibrated on Cross-Family; Calibrated Slice in Study 2 (`[κ = __]`).** Zero-shot already avoids gross fabrication on generic OWASP topics (`EP §2.2`).
  - **ΕΕ3 — Implementation Specificity (`PROPOSAL:p5`):**
    - *Evidence:* Adversarial probe **`0` vs `5–7`** docs-only identifiers (`0.0/0.2` vs `7.2/6.6` all-run means) + verified multi-project tokens + Study 2 (`15` stories, `[B−A = __]`, `[C−B = __]`) (`EP §2.2`, `§8.3`, `§10.2`).
    - *Strength:* **Strongest of the Three.** Holds specifically in **Regime 2** (docs-dependent configuration) (`EP §2.2`).
- **Visual:** Three structured horizontal verdict rows with explicit meter bars (`1/3`, `2/3`, `3/3` filled segments) and status pills (`ESTABLISHED NULL`, `CAVEATED + STUDY 2`, `STRONGEST — REGIME 2`).
- **Speaker Key Points:** Read each verdict plainly without defensive spin; reiterate that answering a research question with "mostly null under phrasing F1, positive under docs-dependent specificity" is a sharper scientific contribution than an unqualified benchmark win.

#### `S17` — Promised vs. Delivered: Transparent Scope & Plan Accounting (55s)
- **Assertion Headline:** *Deviations from the January 2026 proposal strengthened realism, while threat modelling was scoped out* (`EP §2.1`, `§2.3`)
- **Purpose:** Pre-empt hostile questions on the title's threat-modelling promise, missing expert panel, hallucination metric, and dataset/model changes by putting every deviation on one honest table.
- **Exact On-Slide Content:**

  | Registered (`3-1-2026` Proposal) | Delivered in Thesis | Rationale / Disposition |
  |---|---|---|
  | **Dataset:** `25` OWASP Juice Shop + `15+` synthetic stories (`PROPOSAL:p6`) | `5` real OSS projects (`40` stories) + `5` probe + `15` Study 2 (`167` fact-sheet IDs) (`EP §2.3`, `§10.1`) | Needed real multi-file security/config corpora (`17–70` docs) & contamination controls |
  | **Stack:** Llama 3 8B / Mistral 7B, LangChain (`PROPOSAL:p3-p4`) | `4` `24B–30B` local families + `qwen3.8:27b`; direct Python/httpx; Chroma + `all-mpnet-base-v2` kept (`EP §2.3`) | Stronger current local generators; eliminated framework opacity |
  | **Hallucination Rate Metric** (`PROPOSAL:p7`) | Pipeline `FP/total` = GT no-match; Study 2 measures unsupported IDs `[__%]` + human label (`EP §2.3`, `§10.2`) | Semantic no-match ≠ fabrication; corrected in Study 2 |
  | **Expert Validation (`2–3` pros, Ch 6.6)** (`PROPOSAL:p7,p9`) | Study 2 `60`-item blinded review (`2` reviewers, `[κ = __]`; fallback `1` stated) (`EP §2.3`, `§10.2`) | Scoped to controlled blinded sample within thesis timeline |
  | **Title: "...and Threat Modelling"** (`PROPOSAL:p1,p6-7`) | [`ThreatAgentMapping`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/schemas.py#L86-L100) schema only (`threat_mappings = []`) (`EP §2.1`) | **Explicitly scoped out to Future Work** after retrieval/evaluation audits consumed empirical budget |

- **Visual:** Clean 5-row governance table using three status badges: Teal `UPGRADED` (Dataset, Models), Amber `RE-OPERATIONALISED` (Hallucination, Human Review), and Slate-Bordered `SCOPED TO FUTURE WORK` (Threat Modelling).
- **Speaker Key Points:** Address the elephant in the room directly: the registered Greek title includes threat modelling because "threat category mapping" was originally planned as one sub-task, implemented as [`ThreatAgentMapping`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/schemas.py#L86-L100) in [`schemas.py`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/schemas.py#L86-L100), and deliberately left unprompted when rebuilding retrieval validity took priority (`EP §2.1`).

#### `S18` — Threats to Validity & Engineering Debt (45s)
- **Assertion Headline:** *Claims are bounded by small story counts, uncalibrated LLM judges, public corpora, and a frozen retriever* (`EP §12`)
- **Purpose:** Demonstrate mature statistical and engineering self-awareness across construct, statistical, internal/external, and code-provenance dimensions.
- **Exact On-Slide Content:**
  - **Measurement:** F1 `0.85` cliff & greedy 1:1 matching (`0` TP for partials); `llama3:8b` retrieval (`30`-pair κ unscored) and content judges uncalibrated; `920`-item read by AI assistant; substring matching can miss casing or fire incidentally (`EP §12`).
  - **Statistical Power:** `n = 8` stories (`p ≥ 0.008`) and `n = 5` in probe/Study 2 (`p ≥ 0.0625`); `20` per-run tests unadjusted (`3` pass Bonferroni); Study 2 `N=3` at `temp = 0.1` (`EP §12`).
  - **Design & Researcher Degrees of Freedom:** Public OSS corpora remain pretraining-exposed; probe & Study 2 stories/fact sheets authored from ingested corpora (no held-out project); Bitwarden un-enriched (`17` files) (`EP §12`).
  - **Frozen Retriever & Provenance Debt:** Kept `SECURITY_KEYWORD_MAP` and omitted BM25/RRF for comparability; May model tags (`qwen3.6:latest`) deleted/unrecoverable, fixed via SHA-256 manifests in Study 2 (`EP §12`).
- **Visual:** `2 × 2` card grid with `Chart`, `Warning`, `Database`, and `Tool` icons, 3 crisp lines per quadrant, zero defensive clutter.
- **Speaker Key Points:** Highlight the two sharpest self-criticisms: small per-project story counts (`n=5` to `8`) limit non-parametric p-value floors, and freezing Idea 19 for comparability preserved the keyword-expansion map that Idea 10 showed hurts retrieval—making an upgraded BM25 + expansion-free retriever immediate future work.

#### `S19` — Contributions, Practical Takeaway & Closing (45s)
- **Assertion Headline:** *Use local RAG to ground project-specific security configs—and never trust a benchmark without raw-prompt audits* (`EP §11`)
- **Purpose:** End at `20:00` sharp on concrete engineering and scientific contributions, inviting committee questions from a position of clarity and candour.
- **Exact On-Slide Content:**
  - **Four Defensible Contributions (`EP §11`):**
    1. **Pipeline & Dataset:** Local [`secreqgen`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/cli.py#L17-L30) CLI (`485` unit tests), `5` enriched OSS corpora (`40` stories + GT), `5` adversarial probes, and `15` Study 2 stories (`167` fact-sheet identifiers) (`EP §3.5`, `§11`).
    2. **Two-Regime Empirical Evidence:** Ceiling zero-shot relevance on generic OWASP stories vs documented grounding (`0` vs `5–7` probe identifiers; Study 2 `[__]`) on configuration-dependent stories (`EP §11`).
    3. **Contamination-Resistant Evaluation:** Full-prompt-subtracted fact-sheet attribution, frozen-passage arm isolation, and `60`-item blinded review (`EP §10.2`, `§11`).
    4. **Auditability Methodology:** Documented `2026-05-19` silent-failure postmortem (`1,278` whiffs) + `2026-10-25` leakage repair proving `reproducibility ≠ validity` (`EP §5.8`, `§9.4`, `§11`).
  - **Future Work:** Populate [`ThreatAgentMapping`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/schemas.py#L86-L100) (STRIDE/OWASP threat modelling); fold BM25+RRF without keyword dilution into `src/`; independent multi-engineer benchmark authoring (`EP §2.1`, `§12`).
- **Visual:** Four numbered contribution pillars over a subtle bottom banner summarising the practitioner rule: **Generic OWASP story → Zero-shot local LLM suffices | Project config story → Hybrid Doc+Code RAG + Provenance Check**.
- **Speaker Key Points:** Summarise the four contributions concisely; state what the thesis *does* claim and refuses to overclaim; thank Prof. Kotzanikolaou and the committee and open the floor at `20:00`.

---

### Backup Slides (`B01`–`B08`, for Q&A)

#### `B01` — Threat Modelling Scope, Schema & Extension Path (`0s` reserve)
- **Assertion Headline:** *`ThreatAgentMapping` exists in the Pydantic schema, but prompts never requested it (`threat_mappings = []`)* (`EP §2.1`, `§3.2`)
- **Exact On-Slide Content:** Registered task `"Υλοποίηση threat category mapping"` (`PROPOSAL:p6-p7`); exact fields of [`ThreatAgentMapping`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/schemas.py#L86-L100) (`schemas.py:86-100`) and [`generator.py`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/generator.py#L340-L348) (`0` template mentions); why `nvfp4` Ollama `0.40.11` returned `501 structured output is unavailable` (`EP §2.1`; `NB:1445-1449`); `[Optional slot if Day-9 3-story qualitative demo is executed, labelled non-statistical]`.
- **Visual:** Code-to-schema box diagram contrasting populated `SecurityRequirement` fields vs empty `threat_mappings: list[ThreatAgentMapping] = []`.

#### `B02` — Complete 20-Idea RAG Ablation Table & Corpus Asymmetry (`0s` reserve)
- **Assertion Headline:** *Lexical-dense hybrid (15/40) and removing keyword expansion (14/40) led pure retrieval; empty corpora bounded all ideas* (`EP §6.2–6.7`)
- **Exact On-Slide Content:** Full table of Ideas `1–20` (`top-1 /40`, `P@k strict`, `P@k lenient`, runtime/latency) (`EP §6.3–6.4`; `NB:204-381`); audit-time vs post-enrichment chunk table: Keycloak `548` (`70` files), Mastodon `10 → 248` (`20` files), Bitwarden `133 / 109` (`17` files), GitLab `20 → 537` (`1 → 47` files), Mattermost `11 → 1,080` (`2 → 45` files) (`EP §4.1`, `§6.7`).
- **Visual:** Compact two-panel reference table (left: 20 ablation rows grouped by Buckets A/B/C; right: 5-project enrichment delta chart).

#### `B03` — Full 20-Cell Cross-Family F1 Table (Authoritative Path-Fixed + Audit Bug Rows) (`0s` reserve)
- **Assertion Headline:** *Full 20-cell statistics show 0/20 per-story significance, 8/20 unadjusted per-run, and 3 Bonferroni survivors* (`EP §7.2–7.3`)
- **Exact On-Slide Content:** Complete 20-row authoritative table from `EP §7.2` (`Baseline F1`, `RAG F1`, `per-story d_z`, `p_story`, `per-run d_z`, `p_run`, `Verdict`), plus separate boxed footnote with the `4` superseded Bitwarden pure-doc bug rows (`0.115 → 0.018`, `0.033 → 0.021`, `0.089 → 0.056`, `0.156 → 0.068`) showing why restoring `repos/bitwarden-server` made `gemma4` F1 *more* negative (`-0.638 → -1.06`) via precision penalty (`EP §7.2`, `§7.4`).
- **Visual:** High-density typographic statistical table with tabular numerals and Bonferroni threshold line (`p = 0.0025`).

#### `B04` — Statistical Power, Wilcoxon Exact Floors & Pairing Axes (`0s` reserve)
- **Assertion Headline:** *Discrete two-sided Wilcoxon p-value floors explain why n=8 stories yielded 0/20 and n=5 requires effect sizes* (`EP §4.4`, `§12`)
- **Exact On-Slide Content:** Exact two-sided Wilcoxon signed-rank floors: $n = 5 \rightarrow p_{\min} = 2/32 = \mathbf{0.0625}$ (probe & Study 2 per-cell); $n = 8 \rightarrow p_{\min} = 2/256 = \mathbf{0.0078}$ (requires `8/8` non-zero story diffs in one direction, while `4/8` Keycloak stories had `F1 = 0.00` in both arms); $N = 10 \rightarrow p_{\min} = 2/1024 = \mathbf{0.00195}$ (`EP §4.4`, `§5.4`; `CODEX:103`; `AUDIT:119-132`). Disclosure of post-hoc promotion of per-run axis in Ch 6.4 vs pre-registered per-story pairing in Study 2 (`EP §4.4`, `§10.2`).
- **Visual:** Step-function dot plot of minimum achievable two-sided Wilcoxon $p$-values at $n = 5, 8, 10$ against the $\alpha = 0.05$ dashed horizontal line.

#### `B05` — Audit Forensics, Regression Tests & Residual Codebase Quirks (`0s` reserve)
- **Assertion Headline:** *Seven regression tests pin threshold 0.4, though unused factory signatures and a 2-query log gap remain disclosed* (`EP §3.5`, `§5.2`, `§5.6`, `§12`)
- **Exact On-Slide Content:** Unit-vector identity $\|a-b\|^2 = 2(1-\cos\theta) \Rightarrow \cos\theta = 1 - d/2$ (`0.828 \rightarrow 0.586`) (`EP §5.3`); `6` tests in [`test_retriever.py`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/tests/unit/test_retriever.py#L490-L553) (note: end-to-end embedding test marked `slow`) + `1` in [`test_config.py`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/tests/unit/test_config.py#L52-L62) (`EP §5.6`, `§17 #19`); open disclosures: `1,278` vs `1,280` (`16×10×8`) unexplained `2`-query gap (`EP §5.2`); [`SimpleRetriever.__init__`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/retrieval/retriever.py#L108) signature default still `0.7` in unused factories while `RetrievalConfig` and all CLI/experiment drivers pass `0.4` (`EP §3.5`, `§17 #23`); `rg` shell-function bug fixed via `grep -rEnI` (`EP §5.7`).
- **Visual:** Forensic checklist table separating **Verified Fixed & Tested** vs **Known Residual Housekeeping Items**.

#### `B06` — Prompt-Leakage Repairs (`832f881`) & Contract Pinning (`0s` reserve)
- **Assertion Headline:** *Commit `832f881` enforces zero vocabulary overlap and byte-identical exemplars across 485 unit tests* (`EP §3.5`, `§9.4`)
- **Exact On-Slide Content:** Three automated assertions in [`test_prompt_leakage.py`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/tests/unit/test_prompt_leakage.py#L1-L166): (1) `15`-identifier denylist absent from all prompt sources; (2) regex scan verifying zero identifier-like prompt tokens appear anywhere in docs, ground truths, or stories across all `5` corpora + `mastodon_adversarial`; (3) byte-identical few-shot exemplars between zero-shot (`166` lines) and RAG (`182` lines) templates (`EP §9.4`). Fictitious replacement examples (`AUTH_PROVIDER_ATTRIBUTE_KEY`, `SessionRevocationService`) + verbatim context filter in [`Idea21Generator`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/grounded_citation.py#L264-L281) (`EP §9.4`).
- **Visual:** Three-gate verification pipeline diagram showing prompt files + `5` corpora feeding `pytest` (`485 passed`).

#### `B07` — Study 2 Runtime Shift (`nvfp4`/MLX), Dated Deviations & Counterfactual Control (`0s` reserve)
- **Assertion Headline:** *Within-model pinned digests isolate Study 2 arms from the Ollama 0.40.11 MLX runtime shift* (`EP §10.1–10.5`)
- **Exact On-Slide Content:** Dated disclosures (`EP §10.5`): sizing narrowed from October synthesis (`18` stories / `120` human items) to `15` stories / `60` items (`PLAN:24-33`); primary automated outcome vs council's human-primary wording (`EP §17 #32`); `nvfp4` quantisations (`qwen3.8:27b` `47951e4a…`, `gemma4:26b` `48eb98ec…`) on Ollama `0.40.11` MLX runner returned `501 structured output is unavailable`, so `format=json` was disabled uniformly across all arms (`json_mode = none`, `3` retries; `NB:1445-1454`, noting `2026-11-03` header typo for `2026-11-02`); `5` reused Mastodon stories subtract prompt-named identifiers (`MT-ADV-002`/`004` have `2` eligible IDs left) (`EP §10.1`); design of optional renamed-identifier Mastodon counterfactual control (`8–10` swapped keys, `≈40` gens) (`EP §10.2`).
- **Visual:** Two-column comparison table (**May GGUF / `llama.cpp` Runtime** vs **November `nvfp4` / MLX Pinned Manifests**) explaining why comparisons are strictly within-Study-2.

#### `B08` — Human/AI Division of Labour & Reproducibility Provenance (`0s` reserve)
- **Assertion Headline:** *AI assisted with code, qualitative reads, and notebook logging; scientific decisions and audits were human-directed* (`EP §4.6`, `§7.8`, `§16 Q29`)
- **Exact On-Slide Content:** Transparent attribution (`EP §4.6`; `NB:3-8`, `165-168`, `591`): Claude (research assistant) maintained lab notebook prose, drafted scripts/stories for review, and executed the `~920`-requirement qualitative read; George triggered the `2026-05-19` manual audit (*"I don't necessarily trust the stats"* `AUDIT:6-8`), diagnosed/approved the `0.7 → 0.4` fix, enforced cross-family agent separation (`mistral-small3.2` replacing self-loop `qwen3`), mandated GitLab/Mattermost corpus enrichment, reviewed/froze Study 2 fact sheets, and performed blinded human labelling. Provenance table contrasting unrecoverable May mutable tags (`qwen3.6:latest`) vs Study 2 SHA-256 prompt, corpus, and model-digest manifests (`EP §7.8`, `§10.1`).
- **Visual:** Two-column responsibility matrix (**Human Investigator Decisions & Audits** vs **AI Assistant Execution & Labelled Reads**).

---

## 4. Full Verbatim Spoken Scripts for the Three Hardest Slides

*(Spoken pace calibrated to ~135 words/minute in natural first-person academic English: `S04` = 174 words / 75s; `S09` = 162 words / 70s; `S12` = 185 words / 80s. All under the 4,000-character speaker-note limit.)*

### 1. Slide `S04` — The 2026-05-19 Retrieval Audit (75s | 174 words)
> Before showing you a single benchmark number, I want to show you how easy it is to fool yourself with a statistically significant Large Language Model experiment.
>
> By the morning of May nineteenth, I had completed sixteen cross-family cells—four models across four projects, ten paired runs each. Several cells showed strong positive or negative Retrieval-Augmented Generation effects with Wilcoxon p-values below zero point zero one. The pipeline was deterministic and reproducible.
>
> That afternoon, because I did not trust summary statistics alone, I inspected the raw run files we had started archiving two days earlier. Across all one thousand two hundred and seventy-eight RAG queries, the retrieved context was forty-one characters long: the literal fallback string, *"No relevant security documentation found."* Not one document chunk had ever reached the model.
>
> Why were the p-values significant? Look at Keycloak Story Eight on the left. Adding those forty-one characters shifted prompt length just enough at temperature zero point one to lock Qwen-three into repeating an phrasing that cleared our zero-point-eight-five match threshold ten times out of ten, versus twice in baseline. We retracted all six pre-audit result sets that same day.

### 2. Slide `S09` — Why Semantic F1 Misleads: Threshold Cliffs & Precision Penalties (70s | 162 words)
> Looking at that twenty-cell table, you should ask two sharp questions: why is per-story significance zero out of twenty, and why does adding documentation *hurt* F1 on Bitwarden across three of four models?
>
> When we opened the generated requirements, we found a measurement artefact, not a security regression. Our F1 pipeline matches generated text to three or four hand-curated ground-truth items using Sentence-BERT cosine similarity, with a hard True Positive cutoff at zero point eight five.
>
> Look at the two real pairs at the top. Writing *"Enforce Proof Key for Code Exchange for Public Clients"* against *"Authorization Code PKCE Enforcement"* scores zero point eight zero six—partial, so zero True Positives. On Bitwarden, when RAG adds a sixteen-byte salt requirement to six hundred thousand PBKDF2 iterations, extra specificity actually pushes cosine *below* zero point eight five.
>
> Worse, on Bitwarden, retrieved code and crypto docs prompt the model to add valid controls like constant-time hash comparison and rate limiting. Against a four-item ground truth, every thorough extra requirement counts as a False Positive, mathematically penalising F1.

### 3. Slide `S12` — The Adversarial Probe: Docs-Only Identifier Grounding (80s | 185 words)
> If base models already know generic Open Worldwide Application Security Project controls from pretraining, where *does* documentation earn its keep? To test Regime Two without pretraining leakage, I built an adversarial probe on five Mastodon user stories whose security rules depend on Mastodon-specific configuration keys, endpoints, and defaults.
>
> Several stories name a headline variable in the prompt—for example, Story One mentions `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED` for Central Authentication Service Single Sign-On. A baseline model can simply echo that back. So our analysis subtracts every prompt-mentioned term and counts only distinct Mastodon identifiers that live *exclusively* in the documentation.
>
> The separation is stark. In run one, both Qwen-three and Qwen-three-point-six cite **zero** docs-only identifiers without retrieval, versus **five** and **seven** with RAG—such as `CAS_UID_KEY` and `CAS_CA_PATH`. Across all five runs, the means are zero point zero and zero point two without docs, versus seven point two and six point six with RAG.
>
> Now, I want to state four caveats plainly: this probe covers one project, two models, five author-written stories, and measures identifier *presence*, not human-verified correctness. Closing those exact four gaps is why we pre-registered Study Two.

---

## 5. Visual Identity & Design System

### Colour Palette (Hex)
- **Canvas Background:** `#F8FAFC` (Cool Alabaster — high contrast on faculty projectors, zero dark-mode glare).
- **Surface / Card Fill:** `#FFFFFF` with `1px` border `#CBD5E1` (Slate 300).
- **Primary Structural Ink:** `#0F172A` (Deep Navy-Slate — headlines, axes, primary tables).
- **Secondary / Muted Ink:** `#475569` (Slate 600 — citations, axis ticks, baseline bars, null cells).
- **Primary Semantic Accent:** `#0D9488` (Forensic Teal — **signals verified post-audit grounded evidence / RAG specificity**, never decorative).
- **Audit / Superseded / Error Accent:** `#DC2626` (Signal Crimson — `41`-char whiff payload, `0.70` broken threshold wall, `STRONG −` precision-penalty cells, unsupported claims).
- **Caveat / Pending / Placeholder Accent:** `#D97706` (Amber Ochre — uncalibrated judge badges, `SUPERSEDED PILOT` stamp on `S07`, and Study 2 `[placeholder]` slots).

### Typography (Two Google Fonts)
1. **`IBM Plex Sans`** (`600 SemiBold` for 2-line max assertion headlines at `38px`; `400 Regular` and `500 Medium` for body labels at `20–22px`; `tabular-nums` enabled globally so tables align to the pixel).
2. **`IBM Plex Mono`** (`400 Regular` and `600 SemiBold` at `17–19px` — reserved exclusively for configuration identifiers like `CAS_UID_KEY`, SHA-256/git commits like `832f881`, file paths, the `41`-char fallback literal, and Study 2 `[__]` placeholders).

### Layout Idioms & Chart Rules (1920×1080 Canvas)
- **Three-Zone Grid:** `96px` outer margins. Top `130px`: small section breadcrumb (`14px` uppercase muted) + two-line assertion headline (`38px`). Middle `790px`: 12-column visual workspace (either full-bleed SVG chart or `7:5` chart-to-evidence split). Bottom `52px`: persistent provenance footer displaying slide number, act progress bar, and exact `EP` / `path:line` source citations in `14px` `#475569`.
- **Chart Discipline:** Direct HTML labels on bars and data points (no detached legends); zero 3D effects or drop shadows; muted `#64748B` for no-documentation baselines vs `#0D9488` Forensic Teal for grounded RAG; dashed lines for statistical floors (`p = 0.05`, `p = 0.0025`, cosine `0.85` and `0.40`).
- **What the Accent Colour Signals:** Whenever `#0D9488` Teal appears on a bar, token pill, or pipeline box, it strictly means **empirically verified post-audit signal grounded in supplied project artefacts**. Superseded or uncalibrated items can never wear Teal.

---

## 6. Anticipated Committee Questions (18 Questions, Including Hostile Challenges)

1. **"Your registered Greek title promises threat modelling (`Μοντελοποίηση Απειλών`). Where is it in your thesis?"** *(Hostile)*  
   - **Answer:** In the proposal (`PROPOSAL:p6-p7`), threat modelling corresponded to a single task—threat category mapping—which I implemented as [`ThreatAgentMapping`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/schemas.py#L86-L100) in [`schemas.py`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/schemas.py#L86-L100). However, zero prompt templates request it, so `threat_mappings` is empty in every run (`EP §2.1`). When the May retrieval audit invalidated early runs, I prioritised rebuilding empirical validity on ΕΕ1–ΕΕ3 and explicitly scoped threat modelling to future work rather than padding the thesis with unvalidated outputs (`PLAN:80`).  
   - **Backup Slide:** `B01` (and `S17`).

2. **"Every RAG number before 19 May was 100% empty. Why should we trust a single number produced after?"** *(Hostile)*  
   - **Answer:** Because the bug was localized to one unreachable config constant (`0.7 → 0.4`), locked behind `7` regression tests (`EP §5.6`), and—crucially—every post-audit run archives the exact rendered prompt and retrieved payload in `raw_runs/run_001.json` (`EP §5.1`). We verify programmatically that retrieval context lengths are thousands of characters (e.g., `5,985–10,002` chars on Keycloak; `4,772` chars in Study 2's Mastodon manifest), never `41` (`EP §5.7`, `§10.3`).  
   - **Backup Slide:** `B05`.

3. **"How do you know the earlier `N=20` and `qwen3.6` runs were also empty when you had no raw archives yet?"**  
   - **Answer:** Direct inspection covers the `1,278` queries of the `16`-cell matrix (`AUDIT:14-18`). For the pre-May-17 runs, emptiness is inferred—the audit explicitly writes *"presumably"* (`AUDIT:41`)—because git history confirms [`RetrievalConfig`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/config.py#L86-L101) had `0.7` and the baseline F1 (`0.022` on Mastodon) reproduced identically after the fix (`EP §5.5`, `§5.7`). Because we could not verify them, retracting them was the only conservative choice.  
   - **Backup Slide:** `B05`.

4. **"16 cells × 10 runs × 8 stories is 1,280 queries. Why does your audit say 1,278?"**  
   - **Answer:** `1,278` is the exact count aggregated from the archived `raw_runs` files on `2026-05-19`, leaving an unexplained `2`-query gap (`EP §5.2`; `AUDIT:14-15`, `71`). Rather than silently rounding to `1,280`, we report the exact observed count and disclose the `2`-query discrepancy openly.  
   - **Backup Slide:** `B05`.

5. **"Is `0.7` completely gone from the codebase, and wasn't `0.4` cherry-picked to make RAG win?"** *(Hostile)*  
   - **Answer:** Two parts. First, `0.4` governs whether chunks enter the prompt, not F1 scoring—and once lowered to `0.4`, cross-family F1 still came back `0/20` per-story, proving `0.4` did not manufacture a win (`EP §7.3`). Second, `0.4` was chosen from observed `all-mpnet-base-v2` distributions (`0.45–0.62` on valid Keycloak queries while off-topic queries still whiffed), and ablation Idea 8 (`0.3`) performed no better (`8/40`) (`EP §5.7`, `§6.3`). On code hygiene: `RetrievalConfig`, CLI, tests, and all experiment drivers enforce `0.4`, though [`SimpleRetriever.__init__`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/retrieval/retriever.py#L108) and two unused factories still carry a latent `0.7` signature default (`EP §3.5`, `§16 Q6`).  
   - **Backup Slide:** `B05`, `B02`.

6. **"Your primary per-story test is 0 out of 20, then you promoted per-run (`8/20`) without multiple-comparison correction. Isn't that p-hacking?"** *(Hostile)*  
   - **Answer:** That would be fair criticism if we claimed F1 proved RAG superiority—which we explicitly reject (`EP §1.1`). With `n = 8` stories (`4` of which scored `0.00` in both arms on Keycloak), exact two-sided Wilcoxon requires all `8` differences to share the same sign to reach `p ≈ 0.008` (`EP §4.4`, `§5.4`). We report per-run (`N=10`) descriptively to show phrasing shifts are reproducible across repeats—noting that `4` of `8` significant cells are *negative* and only `3` (`bitwarden×qwen3`, `gitlab×gemma4`, `mattermost×qwen3`) survive Bonferroni `0.0025` (`EP §7.3`). In Study 2, we pair strictly by story again (`EP §10.2`).  
   - **Backup Slide:** `B03`, `B04`.

7. **"Why does the exact same retrieved context produce `d_z = +3.55` under `gemma4` and `d_z = -1.53` under `qwen3` on GitLab?"**  
   - **Answer:** Because semantic F1 at `0.85/0.70` is hyper-sensitive to low-dynamic-range phrasing shifts (`EP §7.4`). `gemma4`'s zero-shot baseline scored `0.000` across all `10` runs (sitting just under `0.70`), and retrieved GitLab terms (`Admin Mode`, role names) nudged a few items across threshold—a fragile cell we explicitly flag as un-spot-checked (`EP §7.4`). Conversely, `qwen3` writes dense multi-clause `MUST` statements whose extra detail pushes cosine *below* `0.85` (`EP §7.4–7.5`).  
   - **Backup Slide:** `B03`.

8. **"Your content judge (`llama3:8b`) has zero human calibration, and your 'manual deep read' was done by Claude, an AI! Where is independent validation?"** *(Hostile)*  
   - **Answer:** You are completely right: in the May experiments, `llama3:8b` (`92.2%–100%` on `run_001`) has no human $\kappa$ calibration (`30`-pair retrieval worksheet unscored), and the `~920`-item close read was conducted by Claude as AI research assistant, not a human expert (`EP §4.6`, `§7.6–7.7`). Neither establishes independent correctness (`CODEX:53`). That exact limitation is why Study 2 includes a `60`-item blinded human review scored against pre-written documentation fact sheets with Cohen's $\kappa$ (`EP §10.2`).  
   - **Backup Slide:** `B08` (and `S15`).

9. **"All 5 projects are famous open-source repos in the models' pretraining data. Isn't your baseline already memorised RAG?"** *(Hostile)*  
   - **Answer:** On generic security controls, yes—`qwen3` emits exact RFC 9106 Argon2id parameters (`19 MiB, 2, 1`) without docs, and Keycloak (`70` docs) shows `0/4` F1 cells (`EP §7.8`). While pretraining contamination is a plausible hypothesis rather than directly proven (`CODEX:53`), our evaluation defeats it in two ways: testing rare configuration identifiers where baselines score `0` (`EP §8.3`), and designing a counterfactual Mastodon control that swaps documented keys for fictitious names (`EP §10.2`).  
   - **Backup Slide:** `B07` (and `S11`).

10. **"With `n = 8` stories in the main matrix and `n = 5` per project in Study 2, isn't your entire thesis statistically underpowered?"** *(Hostile)*  
    - **Answer:** Per single `(project, model)` cell, `n = 5` bounds two-sided exact Wilcoxon at $p \ge 0.0625$ (`EP §10.2`; `CODEX:103`). Adding `N=3` or `N=5` repeats at `temp = 0.1` tests decoding stability, not case generalisation (`CODEX:103`). Therefore, Study 2 was sized transparently for a single-researcher hardware budget (`15` stories across `3` projects × `2` models = `6` cells) and relies on paired effect sizes ($d_z$), absolute citation-rate lifts, and directional replication across all `6` cells rather than isolated single-cell p-values (`EP §10.2`, `§16 Q31`).  
    - **Backup Slide:** `B04`.

11. **"You wrote the Mastodon probe stories and reviewed Study 2's fact sheets yourself after seeing the corpora. Isn't that circular researcher bias?"** *(Hostile)*  
    - **Answer:** Researcher degrees of freedom are a real limitation (`EP §8.6`, `§12`). In the May probe, I authored the `5` stories from the Mastodon docs (`NB:1097-1100`). To mitigate this in Study 2, all `15` stories and `167`-identifier fact sheets were frozen with SHA-256 hashes *before* running the `4`-arm comparison, generic security terms (`69`) and full rendered prompts were subtracted automatically, and Arms A, B, C, and D competed on identical inputs (`EP §10.1–10.2`). A future benchmark should use independent security engineers on held-out private repos (`EP §8.6`).  
    - **Backup Slide:** `B06`, `B07`.

12. **"Why did you report a `+16/+18 pp` extract-then-cite breakthrough in May and then retract it in October?"** *(Hostile)*  
    - **Answer:** Because our October pre-writing audit inspected the Idea-21 prompt files and caught two confounds: `8` probe answer identifiers (`CAS_UID_KEY`, `S3_ALIAS_HOST`, etc.) had been pasted into the prompts as formatting examples, and the zero-shot template had accidentally shrunk from `124` to `24` lines (`EP §9.3`). Rather than defending a confounded gain, we reclassified the May run as superseded, repaired the templates and provenance filter in commit `832f881` behind `test_prompt_leakage.py`, and re-tested the mechanism cleanly as Study 2 Arm C (`EP §9.4`).  
    - **Backup Slide:** `B06` (and `S07`).

13. **"What does Study 2 actually add if `C − B` comes back null?"**  
    - **Answer:** Three essential things that did not exist in May: (1) multi-project replication of `B − A` across Mastodon, Keycloak, and Bitwarden (`15` stories, `167` identifiers) with full-prompt subtraction; (2) a direct cost/quality comparison against long-context corpus stuffing (`Arm D`, `98,304` tokens); and (3) the thesis's first blinded human correctness review (`60` items). And a null `C − B` is itself a clean engineering result: it proves standard hybrid RAG (`Arm B`) suffices without paying for a second Stage-A LLM call (`EP §10.1–10.2`; `NB:1421`).  
    - **Backup Slide:** `B07` (and `S14`–`S15`).

14. **"Modern local LLMs support 98K+ context windows. Why build a complex RAG + grep pipeline instead of pasting all docs into the prompt?"**  
    - **Answer:** Study 2 Arm D tests exactly that (`num_ctx = 98,304`) (`EP §10.1`). First, even a medium `70`-file security corpus like Keycloak (`≈132,508` estimated tokens) already overflows `98,304` tokens and cannot run without truncation (`EP §10.1`). Second, on Mastodon (`≈50.6K` tokens) and Bitwarden (`≈22.6K` tokens), `D − B` directly measures whether `~5.5K`-token targeted retrieval matches full-corpus grounding at roughly an order-of-magnitude lower token and latency cost (`EP §10.2`, `§10.3`).  
    - **Backup Slide:** `B07` (and `S14`).

15. **"Your own ablation showed `SECURITY_KEYWORD_MAP` hurts retrieval (`7 → 14` without it) and BM25+RRF was strongest (`15/40`). Why did your frozen retriever keep the harmful map and omit BM25?"**  
    - **Answer:** Because Phase C (`Idea 19`) built on top of `Idea 4` (dense + Cross-Encoder reranking) in parallel before `Idea 10` and `BM25` combinations were ever synthesised, and once the `20`-cell cross-family experiment ran on `Idea 19`, we froze that exact retriever contract (`test_retriever.py`) so the probe and Study 2 remained strictly comparable (`EP §6.3`, `§8.6`, `§12`; `SYNTHESIS:43`). Removing keyword expansion and adding BM25+RRF is the most immediate retrieval upgrade for v0.2 (`EP §16 Q21`).  
    - **Backup Slide:** `B02`.

16. **"You changed models (`qwen3.8:27b` instead of `qwen3:30b`/`qwen3.6`) and turned off `format=json` in Study 2. How is November comparable to May?"**  
    - **Answer:** We never compare Study 2 numbers numerically against May numbers (`EP §10.5`, `§16 Q23`). May's `GGUF` models had been deleted under disk constraints, and Study 2's `nvfp4` builds on Ollama `0.40.11`'s MLX runner return HTTP `501` on `format=json` (`NB:1366-1368`, `1445-1454`). Instead, Study 2 pins exact model SHA-256 digests (`47951e4a…`, `48eb98ec…`), disables `format=json` identically across all four arms, logs JSON retry/failure counts, and computes every contrast strictly *within-model* (`EP §10.1`, `§10.5`).  
    - **Backup Slide:** `B07`.

17. **"How much of this thesis did you do yourself versus Claude, your AI assistant?"** *(Hostile — Single-Author / AI Attribution)*  
    - **Answer:** I disclose the exact division of labour openly (`EP §4.6`). Claude assisted with writing driver scripts, maintaining lab-notebook logs, drafting candidate Study 2 fact sheets, and executing the labelled AI qualitative read (`NB:3-8`). Every pivotal scientific and engineering correction was mine: demanding the `2026-05-19` manual audit when `p < 0.01` stats looked suspicious (`AUDIT:6-8`), verifying the `0.7 → 0.4` threshold fix, catching closed-loop bias when `qwen3` acted as its own retrieval agent (`NB:165-168`), requiring GitLab/Mattermost corpus enrichment (`NB:591`), verifying/freezing Study 2's fact sheets against documentation, and conducting the human review (`EP §4.6`, `§16 Q29`).  
    - **Backup Slide:** `B08`.

18. **"Your proposal promised delivery in Week 24 (~June 2026), 2–3 external security experts, and a hallucination-rate metric. Why the deviations and delay?"**  
    - **Answer:** Empirical work paused for five months after `2026-05-25` (`EP §16 Q26`), and when resumed in autumn, our review showed the pipeline's `hallucination_rate` (`FP/total`) measured ground-truth non-overlap rather than fabrication (`EP §2.2`) and May's Idea-21 pilot needed repair (`EP §9.3`). Rather than submitting flawed metrics, we executed a disciplined rebuild: real open-source corpora instead of synthetic Juice Shop stories, unsupported-identifier tracking, and a blinded `60`-item review (`EP §2.3`).  
    - **Backup Slide:** `B07`, `B08` (and `S17`).

---

## 7. Defence Risks & How the Talk Pre-Empts Each

1. **Risk: Committee dismisses the entire thesis as buggy after hearing about the May audit and October pilot retraction.**  
   - *Pre-emption:* Place both disclosures early (`S04`–`S07`) framed around Goodman et al. (2016), pair each with concrete engineering locks (`7` threshold tests + [`test_prompt_leakage.py`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/tests/unit/test_prompt_leakage.py#L1-L166) across `485` unit tests + per-run SHA-256 manifests), and show that raw-output auditability is *why* the remaining findings are trustworthy.
2. **Risk: Study 2 returns a null `C − B` (or single-reviewer fallback if no second colleague completes labelling by Day 5).**  
   - *Pre-emption:* `S01` and `S13` frame the thesis around **when project documentation grounds requirements (`B − A` & Probe)**, explicitly stating on `S13`–`S14` that `C − B` is an open engineering test where a null cleanly proves single-stage hybrid RAG suffices (`NB:1421`). `S15` reserves a transparent single-reviewer limitation badge (`PLAN:91`) so neither fallback breaks a single slide's logic.
3. **Risk: An examiner attacks the Greek title's "Μοντελοποίηση Απειλών" (Threat Modelling) as missing deliverable fraud.**  
   - *Pre-emption:* Flagged in `45` seconds on `S01` and given a dedicated row on `S17` (backed by [`ThreatAgentMapping`](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/coded_project/secreqgen/src/secreqgen/generation/schemas.py#L86-L100) code inspection on `B01`) *before* Q&A begins—fulfilling `"Not acceptable: silence"` (`PLAN:80`).
4. **Risk: Statisticians attack the post-hoc switch from per-story (`0/20`) to per-run (`8/20`) Wilcoxon on F1.**  
   - *Pre-emption:* `S08` prints **`0/20` per-story first**, prints the Bonferroni survivor count (`3/20`), and treats F1 as a *secondary phrasing diagnostic* rather than claiming a RAG recall victory (`EP §7.3`).
5. **Risk: Overrunning the 20:00 hard cutoff on dense empirical material.**  
   - *Pre-emption:* `19` slides average `63s` each; full ablation tables (`B02`), 20-row F1 tables (`B03`), and runtime minutiae (`B07`) sit in Backup, keeping main-deck tables compact; `S17`–`S18` act as natural `15`-second compression buffers if Acts III–IV run `30s` warm.

---

## 8. The Signature Moment

**The Two-Slide Reveal on `S04` → `S05` ("The 41-Character Ghost").**

At minute `03:00`, `S04` opens on what looks like a classic empirical MSc result card: `16` model-by-project cells, `10` paired runs, deterministic execution, `p < 0.01` Wilcoxon verdicts, and `keycloak × qwen3` Story 8 crossing `0.85` `10/10` times under RAG at `0.8730224370956421` versus `2/10` in baseline (`AUDIT:92-117`). Then the right-hand crimson terminal box builds in:

```text
retrieval_context (1,278 / 1,278 queries, avg_chars = 41):
"No relevant security documentation found."
```

In five seconds of visual contrast—followed immediately on `S05` by the `0.0–1.0` cosine number line showing every valid Keycloak query (`0.451–0.586`) dying silently behind a `0.70` wall (`AUDIT:326-388`)—three things happen at once in the committee's minds:
1. Every security and data-science academic in the room recognises a failure mode that silently afflicts published LLM papers everywhere: *graceful fallback strings turning broken retrieval into reproducible prompt-perturbation noise*.
2. George establishes unimpeachable intellectual honesty by retracting six of his own statistically significant datasets (`AUDIT:486-500`).
3. Every nuanced argument that follows—why F1's `0.85` cliff penalises specificity (`S09`), why we subtracted full prompts in `test_prompt_leakage.py` (`S07`), and why Study 2 freezes passages and checks human correctness (`S13`–`S15`)—lands not as excuse-making, but as the work of a researcher who refuses to trust a black-box number until he has inspected what the model actually read.
