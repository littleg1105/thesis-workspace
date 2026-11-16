# University requirements: document, submission, defence

Date of reading: 2026-11-14. All paths are under `/Users/georgeg/Documents/Uni Docs/Thesis/` ("T/").
Method: `textutil -convert txt -stdout` for .doc and .docx. Calendar read by unzip and parsing `xl/sharedStrings.xml` (openpyxl is not installed). PDFs read with a small Swift PDFKit script (pdftotext is not installed). Text dumps are in the scratchpad `txt/` folder (not in the workspace).
I did not open `study2/review/review_key.json`. I changed nothing in the workspace.

## 1. Bottom line

The files give a clear FORMAT contract for the thesis document (one MSc template, 3 cm margins, 10 pt text, Arial Black headings, header and footer rules, abstract half Greek and half English, a short list of mandatory sections). They give a clear SUBMISSION route (upload to the library system DIONI, then graduation is processed). They give NO defence rules, NO defence date, NO submission deadline for this cycle, NO language rule, NO citation style, NO length limit and NO originality declaration text. Those gaps must be closed from the department's public pages or the secretariat, not the supervisor.

## 2. The files and what each one is

| File | What it is | Useful for rules? |
|---|---|---|
| `T/0 - Templates and Examples to Follow/ΠΡΟΤΥΠΟ-ΜΕΤΑΠΤΥΧΙΑΚΗΣ-ΚΥΒΕΡΝΟΑΣΦΑΛΕΙΑ-ΚΑΙ-ΕΠΙΣΤΗΜΗ-ΔΕΔΟΜΕΝΩΝ.doc` | MSc thesis template ("ΠΡΟΤΥΠΟ") for the programme "Cybersecurity and Data Science" | YES. The main format contract |
| `T/0 - Templates and Examples to Follow/Πρότυπο (template) για τη συγγραφή της πτυχιακής εργασίας.docx` | Annex III, model of the UNDERGRADUATE thesis (πτυχιακή), Dept. of Informatics | Partly. Good model for front matter order. Different margins. Not the MSc rule |
| `T/0 - Templates and Examples to Follow/ThesisPlanMSc.doc` and `ThesisPlanMSc(1).doc` | Plan form. The two files are byte-identical (cmp) | Plan structure only. No thesis rules |
| `T/0 - Templates and Examples to Follow/ThesisProposal.doc` | Proposal form (undergraduate wording) | Page-length hints for the proposal only |
| `T/0 - Paperwork/TEMPLATE ΠΜΣ_ΥΠΟΒΟΛΗ ΔΙΑΤΡΙΒΗΣ ΣΤΗ ΔΙΩΝΗ.docx` | Secretariat notice about library submission | YES. Submission route |
| `T/0 - Paperwork/G.Georgopoulos ΕΝΤΥΠΟ ΔΗΛΩΣΗΣ ΜΕΤΑΠΤΥΧΙΑΚΗΣ ΔΙΑΤΡΙΒΗΣ ....docx` (and .doc, and PDF copies in the Stage folder) | The student's application to do a thesis, dated 21/11/2025 | Registration facts only |
| `T/0 - Paperwork/MSc-CSDS-calendar-2024-25_7ος Κύκλος.xlsx` | Calendar of the 7th cycle (academic year 2024-25) | Coursework weeks only. No thesis dates |
| `T/0 - Paperwork/Protaseis-8ematwn-Diplwmatikhs-Ergasias.pdf` (3 pages) and the Stage-folder copy (differs from it by bytes, 1 vs 4 hits seen) | Topic list. Text layer is garbled by a font encoding (I could read only fragments: "Security Requirements", "LLM", "RAG", "threat modeling", "SSDLC", "traceability", "Human validation") | No rules |
| `T/0 - Stage - Presenting Ideas and Initial Proposal/Θέματα μεταπτυχιακών 2025-26 - Κοτζανικολάου.pdf` (4 pages) | Supervisor's list of topics for 2025-26 | No rules. Contact e-mail line only |
| `T/0 - Stage - .../1stMeeting.log` and `1_thesis.log` | Identical transcripts (cmp says same) of the first meeting, 2025-11-20 | No rules (grep for deadline, defence, library, format, pages found nothing) |
| `T/0 - Stage - .../1stMeetingwithKotza.mov` (165 MB) | Recording | Not read |
| `T/1 - Plan/Thesis_Plan_GGeorgopoulos_MPKED24005_3-1-2026.pdf` and `ThesisProposal.docx` | The filed plan | See `podcast-so-far/sources/registered-plan-2026-01-03.md` |

## 3. Formal requirements proven from the files

### 3.1 Format of the MSc thesis (source: `ΠΡΟΤΥΠΟ-...ΔΕΔΟΜΕΝΩΝ.doc`, text lines 98 to 112 after textutil)

Page numbers below are text-dump lines (`textutil` output, file as it came). Check with:
`textutil -convert txt -stdout "T/0 - Templates and Examples to Follow/ΠΡΟΤΥΠΟ-ΜΕΤΑΠΤΥΧΙΑΚΗΣ-ΚΥΒΕΡΝΟΑΣΦΑΛΕΙΑ-ΚΑΙ-ΕΠΙΣΤΗΜΗ-ΔΕΔΟΜΕΝΩΝ.doc" | sed -n 98,112p`

| # | Greek original (line) | English |
|---|---|---|
| 1 | "Το κείμενο να είναι γραμμένο σε font size 10pt με μονό διάστιχο (single spacing) και απόσταση παραγράφων 3pt (after)." (98) | Body text 10 pt, single line spacing, 3 pt space after each paragraph. |
| 2 | "Η πρώτη παράγραφος κάθε ενότητας να μην έχει εσοχή πρώτης γραμμής ενώ οι επόμενες να έχουν εσοχή πρώτης γραμμής." (99) | First paragraph of each section has no first-line indent. Later paragraphs do. |
| 3 | "Τα περιθώρια σελίδας να είναι 3cm και στις τέσσερεις πλευρές (πάνω, κάτω, αριστερά, δεξιά)." (100) | Margins 3 cm on all four sides. |
| 4 | "Τα Headings να είναι όλα με font Arial Black και όχι Bold. Το Heading 1 να είναι 12pt, το Heading 2 να είναι 11pt, το Heading 3 να είναι 10pt. Να μην χρησιμοποιείτε Heading 4 και πέρα." (101) | All headings in Arial Black, not Bold. H1 12 pt, H2 11 pt, H3 10 pt. No Heading 4 or deeper. |
| 5 | "Να μην αφήνετε κενές γραμμές πριν ή μετά από τα headings και κάθε επίπεδο heading να απέχει 18pt before και 6pt after." (102) | No blank lines around headings. Every heading level: 18 pt before, 6 pt after. |
| 6 | "Οι λεζάντες (captions) στα σχήματα και τους πίνακες να είναι αριστερά στοιχισμένες και να είναι Arial bold 9pt." (103) | Captions of figures and tables: left aligned, Arial bold 9 pt. |
| 7 | "Σε κάθε σελίδα να υπάρχει footer (Arial 8pt) με τον τίτλο της διατριβής στα αριστερά. Στο footer επίσης να υπάρχει αρίθμηση σελίδας στα δεξιά και πάλι με font Arial 8pt." (104) | Every page: footer Arial 8 pt, thesis title at left, page number at right. |
| 8 | "Σε κάθε σελίδα να υπάρχει header (Arial 8pt) με το όνομα του φοιτητή στα δεξιά και το λεκτικό «Μεταπτυχιακή Διατριβή» στα αριστερά." (105) | Every page: header Arial 8 pt, student name at right, the words "Μεταπτυχιακή Διατριβή" at left. |
| 9 | "Τα header και footer να απέχουν από τα άκρα του χαρτιού 2.5cm (στο Page Setup)." (106) | Header and footer distance from the paper edge: 2.5 cm (Page Setup). |
| 10 | "Η διατριβή να περιέχει απαραίτητα:" (107) | The thesis must contain: |
| 10a | "Περίληψη (Abstract) σε χωριστή σελίδα (μισή σελίδα Ελληνικά και μισή στα Αγγλικά)." (108) | Abstract on its own page: half a page Greek, half a page English. |
| 10b | "Εισαγωγή – Σύντομη Περιγραφή Προβλήματος/Αντικειμένου (μέχρι 3 σελίδες)." (109) | Introduction with a short problem description: at most 3 pages. |
| 10c | "...." (110), "Συμπεράσματα – Περίληψη" (111), "Βιβλιογραφία" (112) | Middle chapters free. Then Conclusions and Summary. Then Bibliography. |

Evidence note: rule 3 (3 cm) conflicts with the undergraduate template (see 3.3). The MSc template is the one that applies to this student (programme name on its title page, "Μεταπτυχιακή Διατριβή").

Contradiction inside the MSc template to watch: rule 9 says header and footer sit 2.5 cm from the paper edge while the margin is 3 cm. That leaves only 0.5 cm for header and footer text. It works with 8 pt text, but Word may push the body down if the header is taller than 0.5 cm. Check in Word, not in a converter.

### 3.2 Title page and front matter of the MSc template (same file, lines 3 to 96)

- Title block (3 to 5): "Πανεπιστήμιο Πειραιώς – Τμήμα Πληροφορικής / Πρόγραμμα Μεταπτυχιακών Σπουδών / «Κυβερνοασφάλεια και Επιστήμη Δεδομένων»". English: University of Piraeus, Department of Informatics, MSc programme "Cybersecurity and Data Science".
- Cover fields (15 to 46): "Μεταπτυχιακή Διατριβή", "Τίτλος Διατριβής", "Ονοματεπώνυμο Φοιτητή", "Πατρώνυμο", "Αριθμός Μητρώου", "Επιβλέπων: Όνομα Επώνυμο, Βαθμίδα", "Ημερομηνία Παράδοσης: Μήνας Έτος". English: thesis, title, student full name, father's name, registration number, supervisor with rank, delivery date as month and year.
- Committee page (87 to 96): "Τριμελής Εξεταστική Επιτροπή" with three "(υπογραφή)" lines and "Όνομα Επώνυμο Βαθμίδα" three times. English: three-member examination committee, three signature lines, each with name and rank. So the examination committee has three members. The names are not given in any file.
- The MSc template has ONE title line. The undergraduate model (3.3) has a Greek title and an English title (lines 15 to 18). The MSc file does not forbid an English title. Putting both Greek and English titles on the cover is safe.
- Student facts available: registration number `ΜΠΚΕΔ24005` (declaration docx line 26); father's name ΣΑΒΒΑΣ (line 18); supervisor "Καθηγητή Παναγιώτη Κοτζανικολάου" (line 41).
- Registered Greek title (declaration docx line 41): «Αυτοματοποιημένη Παραγωγή Απαιτήσεων Ασφαλείας και Μοντελοποίηση Απειλών με χρήση RAG και LLMs στον SSDLC».

### 3.3 Undergraduate model (Annex III), useful only for front-matter order (`Πρότυπο (template) ... πτυχιακής εργασίας.docx`)

Order shown in its contents list (lines 72 to 115): Ευχαριστίες (acknowledgements), Περίληψη (Abstract), Αφιερώσεις (dedications), Πίνακας Περιεχομένων, Κατάλογος Εικόνων, Κατάλογος Πινάκων, Κατάλογος Διαγραμμάτων, Εισαγωγή, numbered chapters, Συμπεράσματα, Πίνακας ορολογίας (glossary), Πίνακας συντμήσεων-αρτικόλεξων-ακρονυμίων (abbreviations), Βιβλιογραφία, Παραρτήματα (Α, Β). Front matter uses roman page numbers (i to viii), the body uses arabic. It has "Λέξεις Κλειδιά" (keywords) and "Key Words" under the abstracts (lines 48 and 61). Figure captions have "Πηγή: https://..." under them (line 174). Its line 4 says it follows "τις οδηγίες σύνταξης του παραρτήματος ΙΙ" (Annex II, writing instructions). Annex II is NOT in the folder. INFO: Annex II may hold the citation style and more rules; the author should get it.
Margins in its XML (`word/document.xml`, `w:pgMar`): top 1440, right 1134 to 1440, left 1797 to 2268 twips (about 2.5 to 4 cm). So they differ from the MSc 3 cm. Fonts in it: Arial, Arial Black, Times New Roman, Calibri. The MSc rule wins.
Use it as a skeleton only. It matches the registered outline's tail ("Συμπεράσματα", "Βιβλιογραφία", "Παραρτήματα").

### 3.4 Submission (DIONI) (`T/0 - Paperwork/TEMPLATE ΠΜΣ_ΥΠΟΒΟΛΗ ΔΙΑΤΡΙΒΗΣ ΣΤΗ ΔΙΩΝΗ.docx`, 14 text lines)

- "...προκειμένου να προχωρήσει η ανακήρυξή σας σε πτυχιούχο του ΠΜΣ του Τμήματος Πληροφορικής του Πανεπιστημίου Πειραιώς, θα πρέπει να προβείτε στην υποβολή της μεταπτυχιακής σας διατριβής στο πληροφοριακό σύστημα της βιβλιοθήκης «ΔΙΩΝΗ»." English: to be declared a graduate you must submit the thesis to the library system DIONI.
- "Αναλυτικές πληροφορίες... στην ιστοσελίδα του Τμήματος Πληροφορικής στο πεδίο ΣΠΟΥΔΕΣ > Μεταπτυχιακές Σπουδές > Υποβολή Μεταπτυχιακής Διατριβής στη ΔΙΩΝΗ". English: the detailed steps are on the department site under Studies > Postgraduate Studies > Submission of Thesis to DIONI. The hyperlink in `word/_rels/document.xml.rels` is `https://www.cs.unipi.gr/index.php?option=com_k2&view=item&layout=item&id=1202&Itemid=859&lang=el`.
- "Παρακαλούμε πολύ να διαβάσετε προσεκτικά τις οδηγίες... και να κάνετε χρήση του TEMPLATE ΔΙΑΤΡΙΒΗΣ ΓΙΑ ΤΗ ΔΙΩΝΗ που υπάρχει στην ιστοσελίδα." English: read the instructions and use the "THESIS TEMPLATE FOR DIONI" that is on the web page. IMPORTANT: this is a SECOND template, separate from the ΠΡΟΤΥΠΟ file. It is not in the workspace. It may change the title page or add fields. The author must download it and compare it with the ΠΡΟΤΥΠΟ rules before final formatting.
- "Κατόπιν ολοκλήρωσης της διαδικασίας υποβολής... και εφόσον δεν υπάρχουν εκκρεμότητες με μαθήματα ή με την καταβολή των διδάκτρων σας, θα προχωρήσει η ανακήρυξή σας... και θα λάβετε σχετική βεβαίωση και αναλυτική βαθμολογία μαθημάτων στο e-mail σας." English: after submission, and if there is nothing outstanding in courses or tuition payments, you are declared a graduate and receive a certificate and a transcript by e-mail.
- Two hard gates follow: (1) DIONI upload, (2) no open courses and no unpaid tuition. The files do not say whether a defence or an approval by the committee must come BEFORE the upload.

### 3.5 Registration and plan dates (could matter after November 2026)

- Application to do a thesis: dated "Πειραιάς, 21/11/2025" (declaration docx line 53). It has a signature field for the supervisor ("Ο Επιβλέπων (υπογραφή)", line 35) and for the applicant (line 57-60). I cannot see from text whether either signature exists. INFO.
- Plan filed 3-1-2026 (registered-plan md line 19). Planned deliverables: Π5.1 complete thesis, Π5.2 user guide, Π5.3 GitHub repository, all "Εβδομάδα 24" (lines 179 to 192). Week 24 counted from the start is about late June 2026 (author's note in md line 10). This date has PASSED. The files do not show any penalty or extension rule.
- Plan form wording (ThesisPlanMSc.doc line 86): the first plan deliverable is due "1 μήνα μετά την έναρξη της εργασίας" (one month after the start). Description limit 300 words (line 20).
- Proposal form says "τουλάχιστον πέντε (5) βασικές πηγές" (at least five sources) for the PROPOSAL (ThesisProposal.doc line 130). This is a proposal rule, not a thesis rule.

### 3.6 Calendar spreadsheet (`MSc-CSDS-calendar-2024-25_7ος Κύκλος.xlsx`)

- Title cell A1: "ΠΜΣ ΚΥΒΕΡΝΟΑΣΦΑΛΕΙΑ ΚΑΙ ΕΠΙΣΤΗΜΗ ΔΕΔΟΜΕΝΩΝ, 7ος Κύκλος (ακ. έτος 2024-2025)".
- Rows 4 to 11 (Excel date serials converted by me): registration week 7 to 11 Oct 2024; winter semester lectures from 14 Oct 2024; semester make-ups and assignment weeks; spring semester; last "2 εβδομάδες παράδοσης εργασιών" (assignment weeks) end 25 Jul 2025 (serial 45863). Total 41 weeks (C12).
- It has holiday lists only (F13 to F24).
- It has NO thesis submission window, NO defence period, NO graduation ceremony date. INFO: it is the calendar of the 7th cycle, 2024-25. The registration number prefix `24` and the file name suggest this is the student's cycle (INFERRED). Coursework ended July 2025, so the thesis phase has no dated frame in the files.

## 4. What the files do NOT say (BLOCKED or INFO)

1. Defence: whether an oral defence exists, its date, its length, who sits on the committee, who invites them, how long before the defence the text must go to the committee. The only hint is the "Τριμελής Εξεταστική Επιτροπή" signature page (MSc template lines 87 to 96). The deck work in `presentation/script_final.md` uses a placeholder `[defence date]` (lines 50, and chair_rulings.md line 30).
2. Submission deadline for this cycle and the graduation (ανακήρυξη) dates.
3. Whether a thesis written in English is accepted. The template says the abstract is "μισή σελίδα Ελληνικά και μισή στα Αγγλικά" (half Greek, half English), which suggests a Greek thesis is the default. The MASTER_PLAN (line 79) decided "English, with a Greek title page and abstract" on 2 Nov. No file in the university folders confirms that English is allowed. This is the largest formal risk. Settle it with the secretariat (not the supervisor) before drafting is finalised.
4. Plagiarism or originality declaration: no text in the files. Many Greek MSc programmes add a signed "Υπεύθυνη Δήλωση". Check the DIONI page and the department regulations.
5. Citation style: none stated. The undergraduate model only shows "Βιβλιογραφία".
6. Length: only the Introduction has a limit (3 pages). No minimum or maximum for the whole thesis.
7. Grading, grade scale, the weight of the thesis (ECTS), and the maximum time to finish.
8. Paper or print copies: not mentioned.
9. DIONI details: file format (PDF/A?), embargo, licence, metadata, abstract in two languages. All on the web page named in 3.4.
10. Whether the supervisor must sign the cover or the DIONI form.
11. Annex II (writing instructions) and the "DIONI thesis template" are not in the workspace.
12. The two topic-list PDFs have unreadable text layers. If they hold rules, the author must open them by eye. I saw no sign they do (they list topics).

## 5. Where the thesis content must meet the template

The registered outline is 7 chapters (registered-plan md lines 195 to 231: 1 Εισαγωγή, 2 Θεωρητικό Υπόβαθρο, 3 Related Work, 4 Αρχιτεκτονική, 5 Υλοποίηση, 6 Αξιολόγηση και Αποτελέσματα, 7 Συμπεράσματα και Μελλοντική Εργασία). The template needs: abstract page, introduction of at most 3 pages, a "Συμπεράσματα – Περίληψη" section, "Βιβλιογραφία". The registered outline already fits. Constraints that bite:
- Introduction at most 3 pages: Chapter 1 as outlined has four subsections (motivation, problem, research questions, structure). It must fit in 3 pages at 10 pt with 3 cm margins. Plan about 1,400 to 1,600 words with one small figure at most.
- No Heading 4: the outline uses at most three levels. Keep to H1, H2, H3.
- Body is 10 pt Arial-family? NOTE: the font of the BODY text is not given (only size). Headings, captions, header and footer are Arial. Use Arial 10 pt or Times New Roman 10 pt for the body (INFO: the doc does not say). The undergraduate model uses Times New Roman and Calibri in its XML. Ask the secretariat or copy the font from the .doc itself (check `Normal` style in Word).
- Title and the threat-modelling promise: the template has no rule about it. This is a content decision (see MASTER_PLAN section 4).

## 6. Tasks (formatting and paperwork) with hours

See the structured answer. Summary: about 14 author hours and about 8 machine hours across the week.

Suggested build route (tools verified on this machine): `pandoc` is at `/opt/homebrew/bin/pandoc`; Microsoft Word and Pages are in `/Applications`; Arial fonts are installed (`fc-list` shows 21 Arial entries); `soffice` and `xelatex` are NOT installed. So write in Markdown, convert with pandoc to .docx using a reference.docx whose styles were set by hand to the rules in 3.1, then do the last fixes in Word (page numbers, header and footer distance 2.5 cm, abstract page, table of contents fields, PDF export).

## 7. Risks

1. English thesis not accepted, or a Greek translation required (3 above). Cost: days. Mitigation: ask the secretariat now, by e-mail, as a procedure question, not a content question.
2. A second template (DIONI) overrides the ΠΡΟΤΥΠΟ layout. Mitigation: download it on day 1 and compare.
3. The plan deadline (week 24, about late June 2026) has passed. A late submission may need an extension or an enrolment step. Unknown from the files. Mitigation: ask the secretariat.
4. Graduation gate: unpaid tuition or open courses block the graduation even after upload (3.4). Mitigation: check the student account in the first two days.
5. Header and footer at 2.5 cm with 3 cm margin (rule 9) can break layout in converters. Mitigation: final layout in Word, not pandoc or LibreOffice.
6. Unknown defence: slides and demo may be built for a format that does not exist or has a different length. Mitigation: the deck already exists; keep it modular (20 main plus 10 backup slides) and learn the format from the secretariat.
7. Single copy of the root repository (no remote). Not a university rule, but the submission file and the Word master must be backed up outside the machine. Mitigation: copy the final docx and PDF to cloud storage the same day.
8. Committee members unnamed: the cover needs three names and ranks. Only the supervisor is known from the files. Mitigation: the secretariat or the department website for the committee procedure; do not ask the supervisor.

## 8. Key facts to verify first (commands)

- Format rules: `textutil -convert txt -stdout "T/0 - Templates and Examples to Follow/ΠΡΟΤΥΠΟ-ΜΕΤΑΠΤΥΧΙΑΚΗΣ-ΚΥΒΕΡΝΟΑΣΦΑΛΕΙΑ-ΚΑΙ-ΕΠΙΣΤΗΜΗ-ΔΕΔΟΜΕΝΩΝ.doc" | sed -n 98,112p`
- Submission notice: `textutil -convert txt -stdout "T/0 - Paperwork/TEMPLATE ΠΜΣ_ΥΠΟΒΟΛΗ ΔΙΑΤΡΙΒΗΣ ΣΤΗ ΔΙΩΝΗ.docx"`
- DIONI link: `unzip -p "T/0 - Paperwork/TEMPLATE ΠΜΣ_ΥΠΟΒΟΛΗ ΔΙΑΤΡΙΒΗΣ ΣΤΗ ΔΙΩΝΗ.docx" word/_rels/document.xml.rels | grep -o 'https[^"]*'`
- Calendar has no thesis dates: `unzip -p "T/0 - Paperwork/MSc-CSDS-calendar-2024-25_7ος Κύκλος.xlsx" xl/sharedStrings.xml | grep -c -i -E "διατριβ|παρουσίαση διατριβής|εξέταση"` (expect 0).
- Duplicates: `cmp "T/0 - Templates and Examples to Follow/ThesisPlanMSc.doc" "T/0 - Templates and Examples to Follow/ThesisPlanMSc(1).doc"` (same).
