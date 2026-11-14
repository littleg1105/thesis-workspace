# Deviation note for the human validation of Study 2 (draft)

*Approved by the author on 14 November 2026 ("All approved"). The text below the line is in the lab notebook as a dated addendum below section 14, and the top of HANDOFF points to it.*

---

**Addendum 2026-11-14 (after the Study 2 results were read on 2 November; before any review label existed).** The human validation of section 14 changes in the points below. No label had been written when these changes were made.

**Why.** An audit on 14 November found that the review sheet of 2 November showed, for each item, the documentation that the generator had received: "none", the passages, a token list, or the whole corpus. That reveals the study arm. A blind label was not possible with that sheet.

**What changed.**

1. **New sheet.** Builder: `scripts/build_study2_review_sheet_v2.py`. The sampling function is the one of the first builder, without change: 60 requirements, stratified by project and arm, both models. The seed is new (20261114), so the sample and the key are new. The first sheet and its key stay in `study2/review/` as a record.
2. **Same evidence for each item of a story.** Section 14 said that each item is shown with "the documentation the model was given". Now each item of one story shows the same evidence: the story, the fact sheet with its corrections, documentation excerpts for the fact-sheet identifiers, a table that says where a text search found each other code-like name of the requirements (documentation folder, system description, repository only, not found), the system description that each generator received, and the source files of the story in the documentation folder. The search does not read the passages that the retrieval step stored, because only some arms received them.
3. **Hidden fields.** The sheet shows the title, description, rationale, acceptance criteria and implementation notes of a requirement. It does not show the fields id, category, priority and `source_references`. The form of `source_references` depends on the arm. The automated outcome of section 14 still counts that field, as registered.
4. **Order.** The items are grouped by story. The order of the stories and of the items comes from the shuffled sample.
5. **Raters.** Section 14 named two reviewers. The review has one human rater (the author) and two AI raters (Gemini 4 Argon and GPT), each AI rater with two runs. A second human reviewer is not delivered.
6. **Written rules.** `review_v2/labelling_rules.md` (draft 3). A requirement is U when it is not a usable security requirement, or when a project-specific claim is wrong or unsupported; S when a project-specific claim is supported; G in each other case. Each rater labels only from the evidence of the story. General knowledge of standards is permitted.
7. **Corrections to the fact sheets.** An AI wrote the fact sheets on 2 November. The author could not check their technical content himself. At his request GPT-6 Astra and Gemini 4 Argon checked the 10 Keycloak and Bitwarden stories. Then two Claude verifiers and a Claude arbiter checked all 15 stories against the documentation (`study2/story_check/crosscheck_2026-11-14.json`). Result: 86 corrections accepted, 22 not accepted. The sheet shows the corrections of the codes E1 to E4 below each fact sheet. For the sheet, 11 names that the project itself defines are not shown as standard names, although the corrected scoring key removes them. The stories and fact sheets did not change. Section 15 (b) promised a new run for each changed story. No story runs again: the corrected key gives a second score (a sensitivity row), and the registered key stays primary.
8. **Analysis.** `thesis/analysis_lock.md`, section 7: the primary result uses the human labels; the agreement is Cohen's kappa for each pair of raters; one descriptive Fisher test for the U rate and one for the S rate.

**How the new sheet was checked.** Three models attacked three builds of the sheet, one after the other, each without the key. The first one found one serious fault: rows of the name table came from the stored passages, and so a row could show that an item had passages. The second one found no cue for a single item, but it found that the evidence left out the system description, and that several rules were not clear. Each time the builder and the rules were corrected and the sheet was built again. A script with the key then ran eight checks (the item text equals the record; the order does not follow the arm or the model; one evidence file for each story; no hidden field, model name or arm word in the sheet; the number of items for each story does not help to guess the arm). All eight pass. The script prints pass or fail only.

**Limits that are known before the first label.**

- The text of a requirement can itself show that documentation was supplied, for example when it quotes a documentation file. The sheet cannot remove that. The review is blind to the arm label, not to the content.
- Keycloak has no whole-corpus arm, so a Keycloak item cannot come from that arm.
- The AI raters come from the same two model families that proposed corrections to the fact sheets. Gemini and the generator Gemma come from one company.
- The author is a junior engineer and not an expert for the three products. His labels rest on the evidence in the sheet.

**Proof of the order of events.** The hashes of the sheet, the rules and the evidence files are in `review_v2/manifest.json`. The hash of the key is in the key folder. The commit of these files, and of the analysis lock, comes before the commit that locks the first label file.
