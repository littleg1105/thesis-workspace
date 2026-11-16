# Thesis document: chapter sources and assembly (checked 2026-11-14)

All paths are under "/Users/georgeg/Documents/Uni Docs/Thesis" unless stated. NB = coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md. EP = presentation/evidence_pack.md (870 lines, 165 KB). HO = coded_project/secreqgen/docs/HANDOFF.md. Nothing in the workspace was changed. I wrote only this file and some scratch test files in the scratchpad. I did not open review_key.json.

## 0. Main facts that shape the plan

1. No chapter text exists. No thesis/ folder exists (state brief; confirmed by the state_facts pass, C1 and C2).
2. The correct template is the MSc one: "0 - Templates and Examples to Follow/ΠΡΟΤΥΠΟ-ΜΕΤΑΠΤΥΧΙΑΚΗΣ-ΚΥΒΕΡΝΟΑΣΦΑΛΕΙΑ-ΚΑΙ-ΕΠΙΣΤΗΜΗ-ΔΕΔΟΜΕΝΩΝ.doc" (a binary .doc). I read it with textutil. Its rules, in Greek, are:
   - Body 10 pt, single spacing, 3 pt after each paragraph.
   - First paragraph of a section has no indent. Later paragraphs have a first-line indent.
   - Margins 3 cm on all four sides.
   - Headings in Arial Black (not bold): H1 12 pt, H2 11 pt, H3 10 pt. No H4 or deeper. 18 pt before, 6 pt after. No blank lines around headings.
   - Captions for figures and tables: left aligned, Arial bold 9 pt.
   - Footer (Arial 8 pt): thesis title on the left, page number on the right.
   - Header (Arial 8 pt): "Μεταπτυχιακή Διατριβή" on the left, student name on the right.
   - Header and footer sit 2.5 cm from the paper edge.
   - Required parts: abstract on one separate page (half Greek, half English); Introduction with a short problem description "up to 3 pages"; Conclusions/Summary; Bibliography.
   - Front page: university, programme "Κυβερνοασφάλεια και Επιστήμη Δεδομένων", title, student name, patronymic, student number, supervisor with rank, submission date. A page with the three-member examination committee and signature lines follows.
3. The other file, "Πρότυπο (template) για τη συγγραφή της πτυχιακής εργασίας.docx", is the BACHELOR template (Appendix III). Its styles do not match the MSc rules (I read styles.xml: Heading 1 is Times New Roman 24 pt, Normal is Calibri 11 pt). Do not use it as the style base. It is useful only for optional front matter that the MSc file does not list: acknowledgements, list of figures, list of tables, list of diagrams, terminology table, abbreviations table, appendices.
4. The textutil conversion of the MSc .doc to .docx loses styles (no styles.xml; page size came out as Letter, 1800 twips side margins). That conversion cannot serve as the base. Word must do the .doc to .docx conversion. Body font in the converted text is mostly Times New Roman (105 runs), with Arial (33) and Arial Black (31) for headings and labels. INFERRED: body is Times New Roman 10 pt. Check in Word.
5. Conflict to resolve: MASTER_PLAN section 3 targets 5 pages for Ch 1. The MSc template says the Introduction is "up to 3 pages". Use 3 to 4 pages, or check the university rules (Appendix II of the university guide is not in the workspace).
6. Page density: 10 pt single spacing with 3 cm margins gives about 650 to 750 words per text page. The master-plan total of about 62 pages is about 30 to 35k words if no tables or figures. Plan for about 22 to 26k words of prose plus about 14 tables and 9 figures. That is realistic for AI drafting. The bottleneck is the author's review time.
7. Numbering: the registered plan (registered-plan-2026-01-03.md:11, :195-231) has Results as Ch 6 and Conclusions as Ch 7. HO:114 and some notes say "Chapter 7 (results)". Use the registered numbering. EP:2.3 says the same.

## 1. Tools on this machine (commands run)

- `which pandoc` gives /opt/homebrew/bin/pandoc. `pandoc --version | head -1` gives pandoc 3.11.
- `which xelatex lualatex` found nothing. There is no LaTeX. No typst, weasyprint, wkhtmltopdf, soffice or libreoffice either. PDF must come from Word (Save as PDF).
- `ls /Applications | grep -iE "word|pages|libreoffice"` gives "Microsoft Word.app" and "Pages.app". `which textutil` gives /usr/bin/textutil.
- pandoc-crossref is not installed. The only CSL file on disk is chicago-author-date.csl (inside the emacs install). Any other style needs a download (IEEE, APA).
- Python venv at coded_project/secreqgen/.venv has matplotlib 3.10.9 and python-docx (import test passed). System python3 has neither.
- Fonts: Arial.ttf and "Arial Black.ttf" are installed.
- Spike I ran in the scratchpad (scratchpad/t/): a test .md with a Greek line, a citation, a pipe table with caption and a figure, converted with `pandoc a.md --citeproc --bibliography r.bib --reference-doc ref.docx --toc -o a.docx`. It worked. The output has a real Word TOC field (`TOC \o "1-3" \h \z \u`), styles Title, FirstParagraph, BodyText, Compact, TableCaption, ImageCaption, CaptionedFigure, Bibliography and bookmarks. Pandoc does NOT create SEQ number fields for captions, so Word's "Insert Table of Figures" will not find them by caption label. I did not open the file in Word (I cannot see Word rendering). Treat Word behaviour as INFERRED.

## 2. Findings per chapter

Readiness: HIGH = can be drafted today. MEDIUM = needs some new input. LOW = needs research first.

### Front matter
- Greek title page, English title page, committee page: MEDIUM. Needs author input: patronymic, student number (the PDF file name carries MPKED24005, from "1 - Plan/Thesis_Plan_GGeorgopoulos_MPKED24005_3-1-2026.pdf"; INFERRED to be the student number), supervisor rank (Professor, per registered plan line 3), names of the other two committee members (not found anywhere), submission date. The title decision (threat modelling) is open (MASTER_PLAN:80). Registered Greek title: registered-plan-2026-01-03.md:16-17. English: :6.
- Abstract GR and EN: MEDIUM. It depends on the final Study 2 numbers and the 6.6 result. Template: one page, half each. About 200 to 250 words each, keywords for each. AI drafts English and Greek. The author, a native Greek speaker, must edit the Greek.
- Acknowledgements, declarations: no declaration is required by the MSc template text I read. Whether the university needs an originality statement or an AI-use statement is unknown. Ask nobody before the end (no supervisor contact). Add a short AI-assistance statement as a safe default and let the author decide.
- Contents, lists of figures and tables: Word fields, built at assembly. Pages: 4 to 5 front pages.

### Ch 1 Introduction (HIGH, 3 to 4 pages)
Sources: thesis_proposal_gr.md:38-116 (motivation, four challenges, solution, RQs); registered-plan-2026-01-03.md:21-118; EP:1 (lines 14-31, claim and pitch), EP:2.2 to 2.3 (lines 42-81, RQs and deviations table), EP:11 (contributions, lines 512-525); HO:109-126 (claim paragraph). Missing: final Study 2 headline numbers (notebook §15, NB 1458-1560 is enough); title decision. Depends on: all of Ch 6 and Ch 7 (write last). Note: the proposal's motivation numbers (2 to 4 week sprints, 50 to 100 stories, 30 to 60 minutes per story) are assertions, not measurements (EP:2.3 note). Cite or soften them.

### Ch 2 Background (MEDIUM, 8 to 10 pages)
Sources: proposal_explanations.md (Greek explanations per section; headings at lines 22-170), thesis_proposal_gr.md:57-92, EP:15 glossary (lines 666-735), NB §3 idea catalog (lines 54-93: retrieval ideas, HyDE, RRF, rerank, agents), proposals/reproducibility-considerations.md:28-200 (Goodman et al. 2016 three forms of reproducibility), reference.md. Sections: security requirements engineering; LLMs; RAG (dense, rerank, hybrid, long context); OWASP ASVS (state version: proposal cites v5.0, schema uses v4.0 V1 to V14, per EP:676, schemas.py:10-26 as reported by EP; I did not open schemas.py); evaluation statistics (Wilcoxon, d_z, Cohen 1988, Lakens 2013). Missing: verified references. HyDE (Gao 2022) and RRF (Cormack 2009) are named at NB:79 and NB:64 with no reference entry anywhere. Self-RAG and CRAG are named at RAG_IMPROVEMENT_RESEARCH_2026-05-24.md:147-148 with no reference. Depends on: refs.bib.

### Ch 3 Related work (LOW, 5 to 6 pages)
Sources: only council snippets (council-of-agents/claude-conclusion.md:55-81; codex-conclusion-2026-10-25.md:61-78). They list about ten 2026 arXiv IDs from search snippets and say "verify every ID before citing". No systematic search exists (EP:76). The registered plan promised a literature review in week 4 (registered-plan:10), which is not on disk. No threat-modelling source is cited anywhere. Closest items named: RESCUE (RAG for secure code generation), Neo4j "Rags to reqs" ASVS chatbot (blog, grey literature), attribution surveys, parametric versus context knowledge papers, long context versus RAG. Needs research first: a database search (Scopus, IEEE Xplore, ACM DL, arXiv) with written search strings and a count of hits, then verification of each ID by DOI or landing page. If the AI has web access, it can run the search; the author spot-checks 100 percent of cited items for existence. Subsections follow the registered outline: 3.1 LLMs in software security, 3.2 RAG for technical documentation, 3.3 automated requirements generation. Add 3.4 threat modelling with LLMs if the title stays.

### Ch 4 Architecture (HIGH, 6 to 8 pages)
Sources: src/secreqgen (10,359 lines; biggest: cli.py 1836, chunker.py 742, multi_run.py 598, pipeline.py 595, generator.py 503, grounded_citation.py 301); notebookLM_knowledge_base/02_ARCHITECTURE.md (pre-audit, structure only, headings lines 7-226); EP:3 (lines 82-134: one-line pipeline, stages, model roles, locks); workspace CLAUDE.md "Architecture" (ingestion, retrieval, generation, evaluation; Idea19Retriever lives in scripts/run_cross_family_winning_config.py, not src/); HO:285-321 (key files, configuration locks). Sections follow the registered outline 4.1 to 4.5, plus 4.6 the winning configuration (idea-19 retriever, idea-15 few-shot prompts, extract-then-cite). Missing: nothing blocks it. The AI must read the code, not the old docs, and state that the winning configuration is in scripts/. Needs 2 diagrams. Deviations to state: LangChain, Llama 3 8B and Mistral 7B were registered but not used (EP:2.3).

### Ch 5 Implementation (HIGH, 6 to 8 pages)
Sources: src/secreqgen/cli.py, config.py (140 lines, env prefix SECREQGEN_), generation/schemas.py (151 lines; threat_mappings field is never filled, EP:103, generator.py:340-348 as reported), generation/prompts.py, data/winning_prompts and data/winning_prompts_idea21, evaluation/multi_run.py, tests/unit (19 test files). Conflict to settle: the test count. Workspace CLAUDE.md says 437 passed, 5 failed and 1 collection error (test_cli.py, Click 8.3.1 drops mix_stderr) as of 2026-10-25. EP:11 says "485 unit tests". I did not run pytest. Run `PYTHONPATH=src .venv/bin/python -m pytest tests/unit -m "not slow" -q --ignore=tests/unit/test_cli.py` once and quote that number. Also fix the 5 stale tests (update the tests, never the config) if time allows, or state the result honestly. The prompt-leakage guard test (tests/unit/test_prompt_leakage.py) is a good implementation story. Include 5.5 reproducibility from reproducibility-considerations.md.

### Ch 6 Evaluation and results (20 pages)
- 6.1 Dataset (HIGH, 2 pp): EP:4.1 to 4.2 (lines 135-155), NB §2 (41-53), study2/README.md (whole file, 1809 bytes), NB §11 design (997-1015). Needs: freeze or state the DRAFT status of Keycloak and Bitwarden stories (stories.json line 5 says DRAFT). NB §15 deviation (b) says that if the review changes a story, its cells are re-run. Author reviews 10 stories and fact sheets (about 2 h, MASTER_PLAN:44). If a story changes, a re-run needs Ollama and breaks the "no new inference" rule. Cheapest honest option: review, change nothing, then set FROZEN with a date and a note that the freeze came after the runs.
- 6.2 Methodology and the audit (HIGH, 3 pp): RAG_RETRIEVAL_AUDIT_2026-05-19.md (TL;DR line 12; evidence 51-135; root cause 256; repair 290-340; methodology note 422), EP:5 (lines 189-258), EP:4.3 to 4.6 (156-188), NB §4 (95-117) and §13 (1304-1379), §14 (1380-1457), reproducibility-considerations.md. Do not use audit sections "Re-run plan" and "Communication to supervisor" as events (EP:13).
- 6.3 Ablation (HIGH, 3 pp): NB §3 to §8 (54-697), EP:6 (259-317). Use only the rows EP:13 allows. Several ablation numbers are on the do-not-cite list (EP:558-593): idea-19 "+1.5x", "code search rescues sparse corpora" as a RAG claim, N=2 deltas.
- 6.4 Cross-family F1, content judge, manual read (HIGH, 3 pp): NB §9 (698-864) and §10 (865-994), EP:7 (318-397, the corrected per-cell table), CROSS_FAMILY_DEEP_READ_2026-05-22.md, CROSS_FAMILY_CONTENT_QUALITY_2026-05-23.md, CLAUDE_PERSONAL_REVIEW_2026-05-23.md. Traps: the notebook sentence "only 1 of 20 cells" is wrong, the table shows 0 of 20 on the per-story test and 8 of 20 on the per-run test (EP:7.3); the bitwarden rows must be the path-fixed ones; the "manual deep read" was done by an AI and the judge (llama3:8b) is uncalibrated, so label both so. Report F1 as phrasing-sensitive.
- Adversarial probe (HIGH, 1 p; goes in 6.4 or 6.5): NB §11 (995-1107), EP:8 (398-432). State "run_001: 0 vs 5 to 7; all-run means 0.0/0.2 vs 7.2/6.6" and say which is shown.
- 6.5 Study 2 (MEDIUM, 4 pp): NB §14 (1380-1457), §15 (1458-end), study2/analysis_2026-11-02.json (a list of 3 project objects with keys project, n_records, n_errors, models), study2/analysis_pooled_exploratory_2026-11-02.json, HO:9-22, EP:10 (462-511). Text can be drafted today from §15 tables. Missing: figures (none exist), F1 on the 5 Mastodon stories (not computed), content judge over Study 2 (not run), renamed-identifier control (not run; names-only check, C7). State each as not done and list as limitation. Separate the pre-registered per-project contrasts from the pooled exploratory ones, as §15 does. The smallest possible p at n=5 is 0.062, so no per-cell result can be "significant"; say that plainly.
- 6.6 Human validation (LOW, 2 pp; BLOCKED on the review): study2/review/review_sheet.md (603 lines, 60 items), labels_george.csv and labels_colleague.csv (header item,label,note; 60 empty rows each). No script computes per-arm label rates or Cohen's kappa from the labels and the key. score_judge_calibration.py is for the retrieval judge only. A small script is needed (about 1 h). It is the only step allowed to open the key, and only after both label files are complete. Fallback: one reviewer, stated as a limitation (MASTER_PLAN:91).
- Section 6.6 in the registered outline is called "Expert Validation" (2 to 3 security professionals). A review by the author and one colleague is a deviation. Say so.

### Ch 7 Conclusions and future work (MEDIUM, 4 to 5 pages)
Sources: council-of-agents/synthesis-2026-10-25.md (sections 4 and 5, lines 55-87), EP:11 contributions (512-525) and EP:12 limitations (526-557), EP:2.3, HO:322-347 (open methodology issues). Depends on: 6.6, the title decision. Must include: threat modelling not implemented (threat_mappings empty) and either a demo or a scope-out paragraph (MASTER_PLAN:80); the "not claimed" list (EP:525); RQ-by-RQ answers: EE1 (recall) is weakly supported because F1 measures phrasing; EE2 (false positives, hallucination) has only a proxy (unsupported identifiers 0 to 0.27 per story in retrieval arms, NB §15) and the registered hallucination rate was not delivered; EE3 (specificity) is the strong result (B minus A positive in all 6 cells, d_z 1.0 to 1.8).

### Bibliography (LOW to MEDIUM, 35 to 45 entries)
Existing full entries: Lewis 2020, Reimers and Gurevych 2019, Yao 2024, OWASP ASVS, OWASP Juice Shop, Chroma, LangChain (thesis_proposal_gr.md:280-292); Goodman 2016 with DOI 10.1126/scitranslmed.aaf5027, Cohen 1988, Lakens 2013 (reproducibility-considerations.md:223-234). Missing: Gao 2022, Cormack 2009, Self-RAG, CRAG, Wilcoxon, BM25, the cross-encoder reranker, the all-mpnet-base-v2 model card, model cards for qwen3.8, gemma4, llama3, Ollama, any threat-modelling source, any LLM-as-judge source, all Ch 3 items. Entries I would add from general knowledge (INFERRED, verify before use): Robertson and Zaragoza 2009 (BM25), Karpukhin 2020 (DPR), Liu et al. "Lost in the Middle" (long context), Zheng et al. 2023 (LLM-as-judge), Wilcoxon 1945. Use the ASVS version actually implemented (v4.0) and also cite v5.0 if the text mentions it. Keep one refs.bib in thesis/. Never copy an arXiv ID from the council files without opening it.

### Appendices (HIGH, not counted in pages)
A prompts (data/winning_prompts, data/winning_prompts_idea21); B Study 2 stories and fact sheets (study2/*/stories.json; 15 stories, 167 identifiers, 97 facts per EP:11); C full Study 2 tables (analysis JSON); D reproduction commands and configuration locks (HO:310-321, workspace CLAUDE.md "Locked experiment parameters"); E superseded-results register (EP:13, lines 558-593); F review protocol (the header of review_sheet.md). Do not include the key.

## 3. Drafting order and time (AI drafting hours are machine hours; author hours are focused review)

| Order | Piece | AI drafting | Author review | Blocked by |
|---|---|---|---|---|
| 0 | Toolchain spike (section 4 below) | 1 h | 1.5 h | none |
| 1 | refs.bib and Ch 3 literature pass | 4 h | 2 h | web access for the AI |
| 2 | Ch 4 Architecture | 1.5 h | 1.5 h | none |
| 3 | Ch 5 Implementation | 1.5 h | 1.5 h | pytest run |
| 4 | 6.1 to 6.4 | 3 h | 3.5 h | none |
| 5 | Figures and tables (section 5) | 6 h | 1.5 h | none |
| 6 | 6.5 Study 2 | 1.5 h | 2 h | figures, story freeze |
| 7 | 6.6 | 1 h | 3 h of labelling plus colleague | labels |
| 8 | Ch 2 Background | 1.5 h | 1.5 h | refs.bib |
| 9 | Ch 1, Ch 7, abstracts, title pages | 2 h | 3 h | 6.5, 6.6, title decision |
| 10 | Assembly, fields, PDF | 1 h | 3 h | all |
| 11 | Consistency pass | 2 h | 2 h | all |

Totals: about 26 machine hours and about 26 author hours on the document. That fits one week of full-time work only if labelling and the story review start on day 1.

## 4. Recommended toolchain (Markdown, pandoc, Word)

Layout in a new folder thesis/ (create it; I did not):
```
thesis/
  chapters/00_front.md 01_intro.md 02_background.md 03_related.md 04_arch.md 05_impl.md 06_eval.md 07_concl.md 99_appendix.md
  figures/ (PNG, 300 dpi)   refs.bib   templates/reference.docx   numbers.md   build.sh
```
One-off, in Word (about 45 min; cannot be scripted):
1. Open the MSc .doc, File > Save As > .docx.
2. Start the reference file from pandoc's default so that style names are right: `pandoc -o thesis/templates/reference.docx --print-default-data-file reference.docx`. Open it in Word and set the styles to the MSc rules:
   - Normal, Body Text and First Paragraph: 10 pt, single, 3 pt after. Body Text gets a first-line indent. First Paragraph gets none (pandoc uses First Paragraph after a heading, which matches the rule).
   - Heading 1/2/3: Arial Black 12/11/10 pt, not bold, 18 before, 6 after. Do not use Heading 4 or deeper in the text.
   - Image Caption and Table Caption: Arial bold 9 pt, left.
   - Page: A4, 3 cm margins, header and footer distance 2.5 cm.
   - Header: left "Μεταπτυχιακή Διατριβή", right the student name. Footer: left the title, right a PAGE field, Arial 8 pt.
   - Also set Compact (tables and lists), Table, Block Text, Source Code, Bibliography.
3. Copy the title page and committee page from the converted .docx into a separate file front.docx (they are not generated by pandoc).

Build command (run from thesis/; quote the path):
```
cd "/Users/georgeg/Documents/Uni Docs/Thesis/thesis"
pandoc chapters/0[1-7]_*.md chapters/99_appendix.md \
  --from markdown+pipe_tables+implicit_figures+link_attributes \
  --citeproc --bibliography refs.bib --csl templates/style.csl \
  --reference-doc templates/reference.docx \
  --number-sections --resource-path=.:figures \
  --metadata lang=en -o build/body.docx
```
Then in Word: open front.docx, Insert > Object > Text from File > build/body.docx (styles with the same names map to the template styles), insert TOC, save as thesis.docx, export PDF.

Notes and exact checks:
- `--toc` makes a real TOC field. Lists of figures and tables: insert in Word a field `TOC \h \z \t "Image Caption,1"` and `TOC \h \z \t "Table Caption,1"`. INFERRED to work because pandoc does not write SEQ fields. Test in the spike. If it fails, type the two lists by hand from the figure inventory.
- Citations: biblatex-style keys `[@lewis2020]`. Local CSL is only chicago-author-date. Download one numeric or author-year CSL (for example IEEE or APA) into templates/style.csl; the template does not name a style, so pick one and use it everywhere. Whether the university wants a style is unknown.
- Cross references: no pandoc-crossref. Write "Table 6.3" by hand, or install pandoc-crossref only if its release matches pandoc 3.11 (risk: mismatch fails at run time). Hand numbering is the safe default; run a grep for each table or figure number at the end.
- Wide tables (the 20-cell cross-family table, the Study 2 tables) overflow A4 at 10 pt. Plan: keep at most 7 columns, set the table font to 8 pt in the Table style, and move the wide full tables to appendix C in a landscape section made by hand in Word.
- Greek text in the Markdown works (tested). Set the document language per paragraph in Word for spell check.
- Figures: pandoc stores the PNG at its pixel size unless `{width=...}` is given. Use `{width=14cm}` (text width is 15 cm on A4).
- Keep numbers in one file thesis/numbers.md copied from EP:14 (lines 594-665) and the §15 tables. Tell the AI to take numbers only from it.
- Lint script before every assembly: grep the chapters for banned strings (do-not-cite list EP:13): "1 of 20", "4.4", "+16", "+18 pp", "Path A", "N=20" as a result, "41 chars" outside the audit section, "Chapter 7 (results)". Also grep for "[__]" and "TODO".

What must be checked by hand in Word: heading font (Arial Black, not bold), the three heading sizes, first-paragraph indent behaviour, margins and header or footer distances, header and footer text and page numbering (front matter in roman numerals as in the bachelor template, body in arabic), the Greek and English abstract on one page (half and half), caption style, table widths and fonts, table or figure splitting across pages, TOC and list fields updated (F9), the bibliography style and hanging indent, widows and orphans, hyperlinks (colour), PDF export (fonts embedded, Greek glyphs), and the committee page.

Risks of the toolchain: pandoc 3.11 is new; behaviour of Word with "Text from File" and numbered headings can reset numbering (check); numbering of appendices (pandoc numbers them as chapter 8 and following unless marked `{-}`); no way to preview Word rendering from the command line; the .doc to .docx conversion in Word can change the title page layout. Mitigation: run the spike first with one real chapter.

## 5. Figures and tables

| Item | Data source | Script | Hours |
|---|---|---|---|
| F1 Pipeline diagram (ingest, retrieve, generate, evaluate) | EP:3.1 (line 84), src/ module map | draw.io or matplotlib | 1.5 |
| F2 Winning configuration: doc rerank plus code-grep agent plus few-shot | EP:3.2 to 3.3 | draw.io or matplotlib | 1 |
| F3 Audit: retrieval_context length before and after the fix | raw_runs of a pre-audit cell and a post-audit cell (command in workspace CLAUDE.md "Data layout") | new scripts/make_thesis_figures.py | 1 |
| F4 Ablation ranking (top-1 relevant per idea) | NB §6 Phase A table (lines 204-217), only rows allowed by EP:13 | same | 1 |
| F5 Cross-family per-run d_z, 20 cells | multi_run_report.json in the *_winning_* dirs; EP:7.2 | same | 1.5 |
| F6 Probe: docs-only identifiers, baseline vs RAG | NB §11 (1044-1052), EP:8.3 | same | 0.5 |
| F7 Study 2 primary outcome by arm, project, model | study2/analysis_2026-11-02.json | same | 1.5 |
| F8 Study 2 paired contrasts B-A, C-B, D-B with d_z | same | same | 1.5 |
| F9 Cost per arm (prompt tokens, seconds) | study2 manifests and analysis | same | 1 |
| F10 Human review label shares per arm | labels and key | review script | 1 |
| T1 Registered vs delivered | EP:2.3 | by hand | 0.5 |
| T2 Projects and corpora | EP:4.1 | by hand | 0.3 |
| T3 Models, roles, locked parameters | EP:3.3, 3.4 | by hand | 0.3 |
| T4 Ablation idea catalogue | NB §3 | by hand | 0.5 |
| T5 Cross-family cell table (appendix) | EP:7.2 | by hand | 0.5 |
| T6 Study 2 primary table, T7 contrasts | NB §15 | by hand | 0.5 |
| T8 Limitations, T9 superseded register | EP:12, EP:13 | by hand | 0.5 |

Existing figures docs/figures/fig1 to fig7 (5 May) come from pre-audit pilots (scripts/generate_figures.py:1-5). Do not use them. The script generate_figures.py is only a style model.

## 6. Risks

1. Review bottleneck: the author must read about 55 dense pages and check numbers. If review lags, the document is complete but unchecked.
2. Human review blocked: 0 of 60 labels exist. Without a second reviewer, 6.6 is single-reviewer. Start on day 1.
3. Word fidelity: the MSc template is a binary .doc and the pandoc pipeline is untested in Word. Do the spike first.
4. Unverified literature: the council's 2026 IDs are snippets. A fake citation would be worse than a short Ch 3. Verify each, drop what fails.
5. Number drift and stale claims: three sources disagree in places (notebook "1 of 20", HANDOFF "Chapter 7", test counts 437 versus 485). Use EP:13 and a numbers file plus the lint.
6. Open decisions: the title (threat modelling), the Keycloak and Bitwarden freeze, the AI-use statement, committee names. Each can stall the front matter.
7. Single copy: the root repository has no remote (C3); thesis/ will be new files in it. Back up at least daily (copy to external disk or push to a private remote).
8. Scope creep: re-running experiments (control, judge, F1 on Mastodon) competes with writing. State them as not done unless a stop rule allows.
