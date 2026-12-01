# Abstract rewrite (30 November 2026), final one-page version

The texts below are in `thesis/Georgopoulos_SecReqGen_Thesis_Paper.docx` and the PDF (1 Dec, after the stop-slop pass).
Both abstracts are on page 2 at the thesis body format (Arial 10 pt, single spacing, 3 pt after each paragraph). The earlier 9.5 pt and tight line spacing are gone. The page break before Περίληψη is removed. Word exported the PDF; the 100 page numbers on the contents page match the PDF.
Footnote 1 ("A brief description of a feature from the perspective of the person who needs it.") had lost "t." in the 22:20 save; it is restored.

Backups in this folder: the Word file from before any change today, and the 21:55 Word file and PDF (the other abstract version).

## Final English abstract

**Abstract**

A user story states what a feature must do and may omit how to protect it. SecReqGen, the tool of this thesis, uses a language model (Qwen 3.8 27B or Gemma 4 26B) to draft security requirements and threats from a story, with or without passages from project manuals and code (retrieval-augmented generation, RAG). The author tests if they help. Frontier AI agents rated samples as specific and supported (each claim about the application matches the sources), general (sound advice, no such claims) or adverse (wrong, unsupported or unusable).

Without documentation, the models gave sound but general advice. On 14 stories from the Mastodon, Keycloak and Bitwarden manuals, with the same citation instructions, 5 of 168 sampled requirements without passages were specific and supported (3%), against 74 of 81 with page-grouped passages (91%). Of the 81, 4 were adverse, against 1 of the 168.

In the main test, the author compared two methods. Method A adds single passages chosen by meaning, plus code. Method B groups keyword-matched manual sections by page and asks for a source per claim. Of 168 sampled requirements per method, A gave 89 specific and supported and 55 adverse; B gave 142 and 7. B met the pre-set rule: more requirements naming an expected setting or component (66.7% against 41.1%), with no higher adverse share. On 50 public feature requests in 10 projects, B gave 178 of 300 specific and supported requirements against 140, though fewer in 2 projects, and 7 adverse against 105. With passages, the models wrote more specific and supported requirements; B gave the most.

In an exploratory test of SecReqGen's threat modelling on 16 stories, Qwen accepted 61 of Gemma's 80 threats. Frontier AI agents found source support or relevant general advice in 54 of the 61 (89%); both initial agents saw a possible attack or harm in 25 (41%).


Keywords: security requirements, retrieval-augmented generation, threat modelling.

## Final Greek abstract

**Περίληψη**

Ένα user story λέει τι πρέπει να κάνει μια λειτουργία και μπορεί να μη λέει πώς προστατεύεται. Το SecReqGen της διατριβής συντάσσει με γλωσσικό μοντέλο (Qwen 3.8 27B ή Gemma 4 26B) απαιτήσεις ασφάλειας και απειλές από user story με ή χωρίς αποσπάσματα εγχειριδίων και κώδικα (retrieval-augmented generation, RAG). Ο συγγραφέας ελέγχει αν βοηθούν. Πράκτορες AI αιχμής κατέταξαν δείγματα απαιτήσεων σε συγκεκριμένες και τεκμηριωμένες (κάθε ισχυρισμός για την εφαρμογή συμφωνεί με τις πηγές), γενικές (ορθές συστάσεις χωρίς τέτοιο ισχυρισμό) ή δυσμενείς (λανθασμένες, ατεκμηρίωτες ή μη αξιοποιήσιμες).

Χωρίς αποσπάσματα, τα μοντέλα έδιναν ορθές, γενικές συστάσεις. Σε 14 user stories των Mastodon, Keycloak και Bitwarden, με ίδιες οδηγίες παραπομπής, 5 στις 168 απαιτήσεις χωρίς αποσπάσματα ήταν συγκεκριμένες και τεκμηριωμένες (3%), έναντι 74 στις 81 με αποσπάσματα ομαδοποιημένα ανά σελίδα (91%). Από τις 81, 4 ήταν δυσμενείς, έναντι 1 στις 168.

Στην κύρια δοκιμή, ο συγγραφέας σύγκρινε δύο μεθόδους. Η A προσθέτει μεμονωμένα αποσπάσματα επιλεγμένα κατά νόημα, και κώδικα. Η B ομαδοποιεί ανά σελίδα ενότητες εγχειριδίων βάσει λέξεων-κλειδιών και ζητά πηγή ανά ισχυρισμό. Από 168 απαιτήσεις ανά μέθοδο, η A έδωσε 89 συγκεκριμένες και τεκμηριωμένες και 55 δυσμενείς· η B, 142 και 7. Η B ικανοποίησε τον προκαθορισμένο κανόνα: περισσότερες απαιτήσεις με αναμενόμενη ρύθμιση ή στοιχείο (66,7% έναντι 41,1%), χωρίς μεγαλύτερο ποσοστό δυσμενών. Σε 50 δημόσια feature requests 10 έργων, η B έδωσε 178 συγκεκριμένες και τεκμηριωμένες στις 300 έναντι 140 της A, με λιγότερες σε 2 έργα, και 7 δυσμενείς έναντι 105. Με αποσπάσματα, τα μοντέλα έγραψαν περισσότερες συγκεκριμένες και τεκμηριωμένες απαιτήσεις, με πρώτη τη B.

Σε διερευνητική δοκιμή της μοντελοποίησης απειλών του SecReqGen με 16 user stories, το Gemma συνέταξε 80 απειλές και το Qwen, ως ελεγκτής, δέχτηκε 61. Οι πράκτορες AI αιχμής έκριναν ότι 54 από τις 61 (89%) τεκμηριώνονταν ή έδιναν σχετικές γενικές συστάσεις. Και οι δύο αρχικοί πράκτορες είδαν πιθανή επίθεση ή βλάβη σε 25 (41%).


Λέξεις-κλειδιά: απαιτήσεις ασφάλειας, retrieval-augmented generation (RAG), μοντελοποίηση απειλών.
