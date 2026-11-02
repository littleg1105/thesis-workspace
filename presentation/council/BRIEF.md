# Design brief — SecReqGen thesis presentation and script

You are one of three frontier models (Claude Fable 5.1, GPT-6-Astra, Gemini 4 Argon) each designing, independently, the technical presentation for this MSc thesis. Your design will be compared with the other two and the strongest ideas merged. Be ambitious about clarity and rigour, and concrete enough that someone could build the deck from your answer alone.

## The occasion

- **Thesis:** George Georgopoulos, MSc Cybersecurity & Data Science (ΠΜΣ Κυβερνοασφάλεια και Επιστήμη Δεδομένων), University of Piraeus, Department of Informatics. Supervisor: Prof. Panayiotis Kotzanikolaou.
- **Talk:** the thesis defence in front of a three-member faculty committee (security and data-science academics, including the supervisor). **20 minutes of talk, hard limit**, then 10–15 minutes of questions. Slides and talk in **English** (decided 2026-11-02); the registered title is Greek, so the title slide carries both.
- **Audience knowledge:** strong in security and statistics; not necessarily in RAG engineering details. Every acronym is defined on first use.
- **Speaker:** George presents. The script is what he says, in the first person, in natural spoken English (short sentences, signposting, no reading of bullet lists).

## Inputs (read these files; paths relative to the workspace root you are in)

1. **`presentation/evidence_pack.md` — the single source of truth.** Every number, date, model name and claim on a slide or in the script must come from it, with its citation. You may open the cited source files to check or deepen a point, but never introduce a number the pack (or a cited trusted source) does not support.
2. Optional depth, if you need it: `coded_project/secreqgen/docs/HANDOFF.md` (lines 1–332 only), `coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md` (sections 1–14), `coded_project/secreqgen/docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md`, `council-of-agents/synthesis-2026-10-25.md`, `MASTER_PLAN_2026-11-02.md`.
3. Do not read `docs/log.md`, `thesis_status_report.md`, `meta_n20_thesis.md`, `sub_test_qwen36_results.md`, `notebookLM_knowledge_base/`, `.claude_memory/` or `podcast/`: superseded narratives.

## Non-negotiable content rules

- **Only post-audit RAG numbers.** Pre-audit results (before 2026-05-19) measured a pipeline whose retrieval always returned the fallback string; they appear only as part of the audit story, never as findings.
- **The May "idea 21" lift is superseded** (prompt leakage + baseline drift). It may appear at most once, labelled as a superseded pilot, as part of the methodology-integrity story. Never as a result.
- **F1 is a secondary, phrasing-sensitive signal**; per-run paired Wilcoxon is the primary test where F1 is reported. Lead quality claims with the content-quality judge, the manual read and the adversarial probe — with their caveats (the judge has no human calibration yet).
- **Study 2 (the pre-registered validation study) is running now; its results do not exist yet.** Design its result slide(s) around the pre-registered outputs listed in the evidence pack (primary contrast C vs B, secondary A vs B and B vs D, the human check with κ), with clearly marked placeholders such as `[C−B: __ pp]`. Never invent a value. The talk must still stand if Study 2 comes back null.
- **Honesty is a feature here.** The registered title promises threat modelling that the tool never performed; the plan promised a hallucination-rate metric and expert validation. The talk must address these plainly (scope decisions and future work), not hide them.
- Answer the registered research questions ΕΕ1–ΕΕ3 explicitly and say how strongly each is answered.

## The deck format you are designing for

- 16:9, 1920×1080 canvas, one idea per slide, assertion-style headlines (the headline states the finding).
- Visuals available: tables, SVG charts and diagrams (bars, dot plots, timelines, pipeline diagrams; drawn as SVG with HTML labels), icon set (Lock, Database, Search, Code, Warning, Check, Chart, Users, Key, Tool, …), big-number statements, cards, simple build animations.
- Each slide carries the spoken script for that slide in its speaker notes (plain text, ≤ 4,000 characters).
- No stock photos needed; no university logo file is available (leave a placeholder for one on the title slide).

## What to deliver (markdown, aim for 4,000–7,000 words)

1. **The one-sentence core message**, and the **three takeaways** the committee should remember a week later.
2. **The narrative arc**: acts with their purpose and minute budget (summing to 20:00).
3. **The slide-by-slide plan: 16–22 main slides plus 6–10 backup slides.** For each slide: id, assertion headline, purpose, the exact on-slide content (minimal words; real numbers with citations), the visual (chart type and the exact data series, or the diagram's boxes and arrows), the speaker's key points, and the seconds it gets.
4. **The full spoken script for the three slides you consider hardest** (e.g. the audit, the evaluation-layer argument, the probe), word for word, so we can judge your voice.
5. **Visual identity**: palette (hex), two typefaces (Google Fonts), layout idioms, how charts look, what the accent colour signals.
6. **Anticipated committee questions (15–20)**, each with a short evidence-based answer and the backup slide that supports it. Include hostile ones (title vs scope, LLM-as-judge validity, contamination, N = 8 stories, why trust anything after the audit, what Study 2 adds, single-author bias).
7. **Risks**: where this defence could go wrong and how the talk pre-empts each.
8. **The signature moment**: the one slide or sequence the committee will remember, and why.

State any assumption you make. Cite the evidence pack (section or `path:line`) for every number you use.
