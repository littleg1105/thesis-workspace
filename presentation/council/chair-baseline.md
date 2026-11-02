# Chair's baseline outline (written before reading any proposal)

Purpose: a reference to judge the three model proposals against. Not a fourth proposal.

**Core message (draft).** Project documentation makes LLM-generated security requirements project-specific — and showing that honestly took a forensic audit of our own pipeline, a better yardstick than F1, and a test the models' training data cannot answer.

**Arc (20:00).**
1. Problem and questions (3:00) — security requirements are the part of agile user stories that goes missing; LLMs can draft them, but do they know *this* system? The registered questions ΕΕ1 recall, ΕΕ2 precision/hallucination, ΕΕ3 specificity.
2. SecReqGen (3:00) — ingestion → retrieval (dense + cross-encoder rerank + LLM code-grep agent) → few-shot generation into an ASVS-tagged schema → multi-run paired evaluation. Five open-source projects, 40 stories, hand-curated ground truth.
3. The audit (4:00) — every RAG retrieval before 19 May returned the same 41 characters; 1,278 queries; reproducible p-values on an invalid measurement; threshold 0.7 vs cosines 0.45–0.65; fix, validation, and what it invalidated. Lesson: reproducibility is not validity.
4. What the rebuilt pipeline shows (6:00) — ablation winners and the harmful keyword map → cross-family F1 is conditional and mostly null (and flips between models) → quality layers say the output is good everywhere → so F1 measures phrasing → contamination explains why → the adversarial probe: 0 vs 5–7 docs-only identifiers.
5. Integrity and validation (2:00) — the idea-21 pilot caught and retired; Study 2 pre-registered (A–D arms, C−B primary), results slots.
6. Answers and limits (2:00) — ΕΕ1 conditional/null; ΕΕ2 partially, human check pending; ΕΕ3 yes on docs-dependent stories; contributions; limitations incl. the title's threat modelling; future work.

**Signature moment candidates.** The 41-character fallback string on screen; the 0-vs-7 identifier comparison.

**Must-survive questions.** Why trust anything after the audit? Is the LLM judge valid? Isn't the probe hand-made by you? Why only 8 stories? Where is the threat modelling? What does Study 2 add?
