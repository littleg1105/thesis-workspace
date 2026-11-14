# Chair decisions on the final review (2 Nov 2026)

Binding for the final fix pass, together with `../chair_rulings.md` (R1–R22) and the verified fix lists `final-fix-list-A.md` … `final-fix-list-E.md` (apply every item whose final decision is ACCEPT, with its final fix; skip REJECT). This file settles the 15 CHAIR items and overrides any conflicting fix-list wording.

| Item | Decision |
|---|---|
| A09 related work | No cited works on slides or in the spoken script (none selected yet; never invent references). Add a Committee Q&A entry "How does this relate to prior work?" whose answer gives the framing (an evaluation study of when project documentation helps LLM-generated security requirements, not a new technique) and points to the registered related-work chapter, with a visible prep note for George to name two or three closest works. Checklist item. |
| A11 project and model choice; ground-truth author | Add a Committee Q&A entry "Why these five projects and these four models?" from the examiner's draft (open-source projects whose Markdown documentation states configuration; public source for the code search; corpora of 17–70 files; the registered Llama 3 8B / Mistral 7B replaced by four current instruction-tuned generators from three families, so the code agent and judge can come from another family; Study 2 uses two current models, qwen3.8:27b and gemma4:26b). George confirms the selection criteria and the ground-truth author: both on the checklist; Q19's follow-up stays "named once confirmed". |
| A12 S05 layout | Rebuild S05 to its own Visual spec in script_final.md (two columns: left the SHARED card, the DIFFERS card and the baseline line; right the roles block and five bar rows with a shared left edge, width = files × 9 px, counts printed; bottom row the DEVIATION pill and text, then the authorship anchor of A02). Carry every text string over verbatim, with A01 and A02 applied; the aside does not change. Render-check and view the PNG. |
| A14 apostrophes | Aside/Script identity is judged after quote normalisation (' = ’, " = “ ”). Keep typographic quotes on slides and in asides. Note this convention in script_final.md's checker log. |
| B05, E11 the 1,278 | Adopt the verified recount (`recount-1278.md`). S07 small print: "16 × 10 × 8 = 1,280 story-runs; 1,278 logged a retrieval, every one the fallback; in the other two, gemma4’s reply failed JSON parsing before the record was saved." B3 "Still open" line becomes a resolved line with the same facts (mastodon × gemma4, MT-US-001, runs 4 and 6). Any aside that calls the gap unexplained says instead that the two missing records are parsing failures. |
| B11 reproducible → repeatable | Use "repeatable" deck-wide for what held: S09 headline "Repeatable is not the same as valid", card "REPEATABLE — HELD"; the citation line becomes: "Goodman, Fanelli & Ioannidis (2016) distinguish kinds of reproducibility; none checks that the treatment reached the model, a manipulation check, which is what failed here" (do not paraphrase the paper further). Same change on S20's contribution line ("repeatable ≠ valid"), B3 if used, the asides and the Q&A. Add a row to the rehearsal document's "Fix in the thesis text" table. |
| C07, E34 probe identifiers | The accurate claim, deck-wide (S11 disclosure line and aside, S18 if present, B8 slide and aside, Q5, R1): "none of the probe’s 19 counted strings is in the shared templates, and strings a story itself names are excluded from that story’s count." Short on-slide form: "none is in the templates; strings a story names are excluded from its count". R1 is amended accordingly. |
| C28 predictions | Put the predictions line on B9 ("Predictions, written 2 Nov · B − A > 0 in every project · C − B open: a null is a finding · D − B similar citation at ≥ 10× prompt tokens"); on S15 add "predictions: B9" only if the render check passes. |
| D08 S16 table | Drop the two D − B column groups from S16; the D − B line prints the range across the four cells plus the cost comparison and "(per-cell D − B in B9)". On B9 add a compact four-row D − B table only if it fits the render check; otherwise keep "(per-cell values in the analysis output)" instead of the B9 pointer. |
| D21, D20 ledger small print | "registered for week 24 (≈ June 2026); delivery: November 2026 (timeline in B10)". The five-month pause stays on B10 and in the Q&A, not on S19. |
| D34 S20 limits | Adopt the validity-typed Limits (construct · internal · external · conclusion) with the internal line "the May documented-arm template also carried instructions and examples (S11)" plus the retriever line of D28. On-slide only; aside unchanged. Render-check the dark slide; shorten lines rather than shrink text. |
| E05 B1 | Keep B1 as one dense backup; apply E01–E04 only. |
| E07 B2 | Drop the superseded bug-cell mini table and use the case-evidence text of E07, shortened if needed to pass the render check. |

## Checklist "Before the defence" (add to script_final.md and the rehearsal document)

1. Defence date on the cover.
2. Study 2: fill S16 (headline, table, D − B line), S17 (shares, κ), S18 (ΕΕ2/ΕΕ3 pending lines), B9 (outputs, D − B table); switch S16's aside to the completed script; chips PENDING → COMPLETED (ESTABLISHED only by George's decision).
3. Keycloak and Bitwarden Study 2 stories: freeze after George's review; update S15, B9, B10.
4. Second reviewer for the human review: name, or state the single-reviewer fallback (S17).
5. Ground-truth author for the 40 May stories (Q19 follow-up; optional author line on S05).
6. Project and model selection criteria (new Q&A entry).
7. Two or three closest prior works (new related-work Q&A entry; thesis Chapter 3).
8. Generative-AI use declaration filed under the department's rule (B10, Q&A).
9. Deadline or extension status (Q&A only).
10. Renamed-identifier control: run or not (S20 "Next", B9).
11. Thesis delivery in November 2026 (S19 small print, B10).
12. B7 demo slot: restore only if a demonstration is run.
13. Ask the department whether the registered title can be amended (B7).
