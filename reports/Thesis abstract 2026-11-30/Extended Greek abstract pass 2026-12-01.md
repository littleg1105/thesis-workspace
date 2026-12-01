# Extended Greek abstract (Εκτεταμένη περίληψη): sentence-by-sentence pass, 1 December 2026

The Word file and the PDF in `thesis/` now hold this text. Only pages 3 and 4 changed. Pages 5 to 68 are the same, word for word, as before, so every number in the table of contents is still right. The PDF has 68 pages.

## What changed

- **Order.** No documentation first, then the two methods A and B, then the other tests, then a short closing paragraph. This is the order you set for the abstract.
- **Terms of the approved abstract.** "πράκτορες AI αιχμής" for the raters. "συγκεκριμένες και τεκμηριωμένες", "γενικές", "δυσμενείς" for the ratings, defined once in the second paragraph. "Μέθοδος A" and "μέθοδος B" (Latin letters, as in the abstract).
- **Who did what.** "Συγκρίναμε" (we) is gone.
  - The author: the comparison, the rule and the names check.
  - A script: the counts.
  - The AI coding assistant: the stricter p < 0.05 check.
  - The recheck of 100 requirements: "4 πράκτορες AI", without "αιχμής", because the records do not name those models.
- **Threat modelling.** The heading and the threat paragraph now say "μοντελοποίηση απειλών του SecReqGen".
- **The names check of the author** now gives its result (35 of 43 against 3 of 17, §6.5). Before, it was a sentence with no result, the same fault you found in the English abstract.
- **The rule paragraph** (66,7% against 41,1%, p = 0,0785) moved next to the A/B results, as in the abstract. It now says that p is above the limit, in the body's words (§7.6).
- **Length.** 48 characters shorter than before. The section still fills pages 3 and 4 and ends at the same height on page 4.

## Second opinions

- **Fact check (Sonnet agent).** It checked 75 sentences against the English body and found no wrong number and no wrong base. It raised 6 points:
  - Accepted (3): the second sample is from the same 14 stories; p is above the limit; "ανεξάρτητη απογραφή απειλών" (the body's words) replaces a phrase that pointed to nothing.
  - Rejected (3): the opening sentence frames the text and is not a result; "πράκτορες AI αιχμής" is your decision for the abstract; 38% and 18% are true after the recheck too (114 and 54 of 300).
- **Greek review (Opus agent).** It proposed 29 fixes. All 29 went in. Two of them went in changed:
  - "σε 4 αιτήματα" stays, because the body confirms it (15 prompts across 4 stories).
  - The threat-inventory sentence merges both reviewers' wording.
  - Three optional points also went in: the model versions, "όπως η μέθοδος B παρακάτω", and the per-answer estimates moved to the paragraph of the first ratings.

## Not changed

- The footnotes (2 to 8 in the PDF). They were reviewed and stay word for word.
- The glossary used older Greek terms: "Αρνητική αξιολόγηση" and "Γλωσσικό μοντέλο αξιολόγησης". Fixed on 1 December at 17:12. See "Glossary alignment 2026-12-01.md".

## Backups

- `Thesis_Paper_before_extended_abstract_2026-12-01.docx` and `.pdf` in this folder: the state just before this pass.

## Final text

Μια νέα λειτουργία πρέπει να τηρεί τους κανόνες ασφάλειας της εφαρμογής. Το SecReqGen, το εργαλείο αυτής της διατριβής, προτείνει απαιτήσεις ασφάλειας και απειλές που η ομάδα μπορεί να εξετάσει πριν γράψει τον κώδικα. Η ομάδα το χρησιμοποιεί από τη γραμμή εντολών ή μέσω browser. Δίνει στο εργαλείο ένα user story (σύντομη περιγραφή της λειτουργίας από τη σκοπιά του χρήστη), τα κριτήρια αποδοχής του και προαιρετικά μια περιγραφή του συστήματος.

Με ενεργή αναζήτηση, το γλωσσικό μοντέλο του εργαλείου λαμβάνει και σχετικά αποσπάσματα από τα εγχειρίδια και τον κώδικα του έργου. Η τεχνική αυτή λέγεται retrieval-augmented generation (RAG). Η ομάδα μπορεί να συμβουλευτεί τις ίδιες πηγές για να ελέγξει τι ισχύει στην εφαρμογή. Ο συγγραφέας ελέγχει αν τα αποσπάσματα βοηθούν. Πράκτορες AI αιχμής κατέταξαν δείγματα απαιτήσεων σε συγκεκριμένες και τεκμηριωμένες (κάθε ισχυρισμός για την εφαρμογή συμφωνεί με τις πηγές), γενικές (ορθές συστάσεις χωρίς τέτοιο ισχυρισμό) ή δυσμενείς (λανθασμένες, ατεκμηρίωτες ή μη αξιοποιήσιμες). Σε 14 user stories από εγχειρίδια, συγκεκριμένες και τεκμηριωμένες ήταν το 3% των απαιτήσεων χωρίς αποσπάσματα και το 91% με αποσπάσματα ομαδοποιημένα ανά σελίδα. Στην κύρια δοκιμή, με άλλο δείγμα απαιτήσεων από τα ίδια user stories, συγκεκριμένες και τεκμηριωμένες ήταν το 84,5% με ομαδοποιημένα αποσπάσματα και το 53,0% με μεμονωμένα αποσπάσματα και κώδικα, με διαφορά 31,5 ποσοστιαίων μονάδων (§6.6).

### Δοκιμές σε 14 user stories από εγχειρίδια

Τα Qwen 3.8 27B και Gemma 4 26B έγραψαν απαιτήσεις για 14 user stories από τα εγχειρίδια των Mastodon, Keycloak και Bitwarden, με και χωρίς αποσπάσματα. Και στις δύο εκδοχές έλαβαν τα ίδια κριτήρια αποδοχής, περιγραφές συστήματος και οδηγίες παραπομπών. Η μία εκδοχή έδινε αποσπάσματα ομαδοποιημένα ανά σελίδα, όπως η μέθοδος B παρακάτω. Η άλλη έδινε στη θέση τους τη σταθερή φράση «No documentation was found for this story.» Οι απαιτήσεις χωρίς αποσπάσματα προβλέπονταν στο σχέδιο, αλλά ο έλεγχος της ακρίβειάς τους προστέθηκε μετά την κύρια δοκιμή. Οι πράκτορες εξέτασαν 6 απαιτήσεις χωρίς αποσπάσματα ανά user story και μοντέλο, συνολικά 168, και 81 με αποσπάσματα εκτός του δείγματος της κύριας δοκιμής. Συγκεκριμένες και τεκμηριωμένες ήταν 5 από τις 168 χωρίς αποσπάσματα (3%) και 74 από τις 81 με αποσπάσματα (91%). Από τις 168 χωρίς αποσπάσματα, οι 162 ήταν γενικές και 1 δυσμενής· από τις 81 με αποσπάσματα, 4 ήταν δυσμενείς.

Σε ένα user story του Bitwarden, ο χρήστης ζητούσε ασφαλή αποθήκευση των διαπιστευτηρίων μετά τη σύνδεση. Χωρίς αποσπάσματα, το Gemma πρότεινε ασφαλή αποθήκευση αλλά δεν κατονόμασε συγκεκριμένο στοιχείο της εφαρμογής. Με τα αποσπάσματα, το Gemma ανέφερε το AccountTokens. Το εγχειρίδιο επιβεβαίωνε ότι εκεί αποθηκεύονται το access token και το refresh token (§6.6).

Στην κύρια δοκιμή, ο συγγραφέας σύγκρινε δύο μεθόδους ανάκτησης στα ίδια user stories. Η αναζήτηση έγινε τοπικά και τα μοντέλα έτρεξαν σε υποδομή εξωτερικών παρόχων. Η μέθοδος A έδινε μεμονωμένα αποσπάσματα επιλεγμένα κατά νόημα και έψαχνε ευρύτερα στον κώδικα. Η μέθοδος B έδινε ενότητες εγχειριδίων που βρέθηκαν με λέξεις-κλειδιά, ομαδοποιημένες ανά σελίδα με τη σειρά του εγχειριδίου, και ζητούσε πηγή για κάθε ισχυρισμό. Έψαχνε κώδικα μόνο για ονόματα που ανέφερε ήδη το user story· στα 14 user stories δεν βρήκε κατάλληλο κώδικα. Από 168 απαιτήσεις ανά μέθοδο, η B έδωσε 142 συγκεκριμένες και τεκμηριωμένες και η A 89. Δυσμενείς ήταν 7 με τη B και 55 με την A, και η B είχε λιγότερες σε 12 από τα 14 user stories. Καμία από τις 84 απαιτήσεις του Gemma με τη B δεν ήταν δυσμενής. Ο εκτιμώμενος αριθμός συγκεκριμένων και τεκμηριωμένων ανά απάντηση ήταν 3,7 με τη B και 2,5 με την A.

Πριν από την κύρια δοκιμή, ο συγγραφέας ενέκρινε κανόνα επιλογής με 2 όρους: περισσότερες απαιτήσεις με αναμενόμενη ρύθμιση ή στοιχείο και όχι μεγαλύτερο ποσοστό δυσμενών. Η B ικανοποίησε και τους δύο όρους. Με τη B, αναμενόμενη ρύθμιση ή στοιχείο εμφανιζόταν κατά μέσο όρο στο 66,7% των απαιτήσεων ανά απάντηση, έναντι 41,1% με την A. Πριν από την παραγωγή των απαιτήσεων, ο βοηθός προγραμματισμού AI που ανέπτυξε το SecReqGen πρόσθεσε στο σχέδιο αυστηρότερο έλεγχο με όριο p < 0,05 για την αύξηση αυτή. Ο έλεγχος Wilcoxon ανά user story έδωσε p = 0,0785, πάνω από το όριο (§6.6).

### Σύγκριση σε 50 δημόσια feature requests

Ο συγγραφέας σύγκρινε τις A και B και σε 50 δημόσια feature requests για την ασφάλεια από 10 έργα ανοιχτού κώδικα, 5 ανά έργο. Τα εγχειρίδια μπορεί να καλύπτουν μόνο εν μέρει την αλλαγή που ζητά ένα τέτοιο αίτημα. Άλλο γλωσσικό μοντέλο μετέτρεψε κάθε αίτημα σε user story με κριτήρια αποδοχής. Τα Qwen και Gemma έλαβαν τις ίδιες εισόδους και με τις δύο μεθόδους. Η B πρόσθεσε αποσπάσματα κώδικα σε 4 αιτήματα (§6.8).

Στην αρχική βαθμολόγηση, η B έδωσε 178 συγκεκριμένες και τεκμηριωμένες στις 300 (59,3%) και η A 140 (46,7%). Η B έδωσε λιγότερες σε 2 έργα, τα Keycloak και Grafana. Δυσμενείς ήταν 7 με τη B και 105 με την A. Η B είχε λιγότερες δυσμενείς και στα 10 έργα. Οι απαντήσεις της B είχαν κατά μέσο όρο λιγότερες απαιτήσεις. Έτσι, ο εκτιμώμενος αριθμός συγκεκριμένων και τεκμηριωμένων ανά απάντηση ήταν 1,77 με τη B και 2,18 με την A. Ο εκτιμώμενος αριθμός δυσμενών ανά απάντηση ήταν 0,09 με τη B και 1,67 με την A (§6.8).

Σε μεταγενέστερο επανέλεγχο, 4 πράκτορες AI βαθμολόγησαν ξανά 100 από τις 600 απαιτήσεις. Γνώριζαν τα συνολικά αποτελέσματα, όχι όμως τη μέθοδο και την αρχική βαθμολογία κάθε απαίτησης. Μετά τον επανέλεγχο, συγκεκριμένες και τεκμηριωμένες ή γενικές ήταν 291 από τις 300 απαιτήσεις της B (97%) και 189 ή 190 από τις 300 της A (περίπου 63%), με 1 περίπτωση ανοιχτή. Γενικές ήταν το 38% των απαιτήσεων της B και το 18% της A (§6.8).

### Χρήση ονομάτων, κάλυψη απαιτήσεων και μοντελοποίηση απειλών

Στο παράδειγμα του Bitwarden, το AccountTokens προσδιόριζε πού αποθηκεύονται τα tokens. Ένα μοντέλο όμως μπορεί να αναφέρει υπαρκτό όνομα και να περιγράψει λανθασμένα τον ρόλο του. Σε χωριστή δοκιμή με 15 user stories, κάθε user story είχε κατάλογο ονομάτων από τις πηγές. Ένα script μέτρησε σε κάθε απάντηση το ποσοστό των απαιτήσεων που ανέφεραν όνομα από τον κατάλογο. Με τις ίδιες οδηγίες σύνταξης, η προσθήκη αποσπασμάτων από τα εγχειρίδια και τον κώδικα αύξησε το μέσο ποσοστό κατά 45,2 ποσοστιαίες μονάδες για το Qwen και κατά 51,0 για το Gemma (§6.4). Σε 60 απαιτήσεις για τα ίδια user stories, ο συγγραφέας έλεγξε αν τα ονόματα υπάρχουν στις πηγές. Σε 35 από τις 43 απαιτήσεις με αποσπάσματα ή εγχειρίδια (81,4%) και σε 3 από τις 17 χωρίς (17,6%), υπήρχε τουλάχιστον 1 όνομα και όλα τα ονόματα βρέθηκαν στις πηγές (§6.5).

Μια απαίτηση μπορεί να είναι ορθή ακόμη κι αν λείπουν άλλες απαιτήσεις ασφάλειας που χρειάζεται η λειτουργία. Για να μετρηθεί η κάλυψη, ένα script σύγκρινε τις απαιτήσεις 4 μοντέλων για 40 user stories από 5 έργα με 127 απαιτήσεις αναφοράς που συνέταξε γλωσσικό μοντέλο. Το recall ήταν το ποσοστό των απαιτήσεων αναφοράς που καλύφθηκαν πλήρως. Και οι δύο εκδοχές του prompt έδιναν το user story, περιγραφή του συστήματος και παραδείγματα. Η μία πρόσθετε αποσπάσματα εγχειριδίων και κώδικα, οδηγίες και 3 ακόμη παραδείγματα. Με τις προσθήκες αυτές, το μέσο recall ήταν υψηλότερο σε 12 από τους 20 συνδυασμούς έργου και μοντέλου, χαμηλότερο σε 7 και ίδιο σε 1. Σε 19 συνδυασμούς, το recall διέφερε σε τόσο λίγα user stories που ο έλεγχος δεν μπορούσε να δώσει p ≤ 0,05 (§6.2).

Σε διερευνητική δοκιμή της μοντελοποίησης απειλών του SecReqGen, με 16 user stories από 5 έργα, το Gemma συνέταξε 80 απειλές για 14 από τα 16 και το Qwen, ως ελεγκτής, δέχτηκε 61. Κατά τους πράκτορες AI αιχμής, οι 54 από τις 61 (89%) τεκμηριώνονταν από τις πηγές ή έδιναν σχετική γενική σύσταση ασφάλειας. Και οι δύο αρχικοί πράκτορες είδαν πιθανή επίθεση ή βλάβη σε 25 από τις 61 (41%), δηλαδή σε 25 από τις 41 που τεκμηριώνονταν από τις πηγές (61%, §6.7). Για να μετρηθούν οι απειλές που παρέλειψαν τα μοντέλα, χρειάζεται ανεξάρτητη απογραφή απειλών.

Χωρίς αποσπάσματα, τα μοντέλα έδιναν κυρίως ορθές γενικές συστάσεις. Με αποσπάσματα, έγραψαν περισσότερες συγκεκριμένες και τεκμηριωμένες απαιτήσεις. Στις δύο κύριες συγκρίσεις, η B είχε μεγαλύτερο ποσοστό τέτοιων απαιτήσεων και μικρότερο ποσοστό δυσμενών από την A.

## Verdict for each sentence of the old text

Paragraph numbers are the old body paragraph numbers (51 is the heading "Εκτεταμένη περίληψη").

| Old ¶ | Sentence (start) | Verdict | Reason |
|---|---|---|---|
| 52 | Μια νέα λειτουργία πρέπει να τηρεί… | ok | |
| 52 | Το SecReqGen προτείνει απαιτήσεις ασφάλειας… | fix | The tool also drafts threats (the title promises threat modelling). |
| 52 | Στην προγραμματισμένη σύγκριση… 53,0%… 84,5%… 31,5… | fix | Moved after the terms are defined. Now in your order: no documentation, then documentation, then the two methods. "αυξήθηκε" described a comparison of two methods as a change over time. |
| 53 | Η ομάδα χρησιμοποιεί το SecReqGen… | ok | Moved into the first paragraph. |
| 53 | Δίνει στο εργαλείο ένα user story… | ok | Moved into the first paragraph. |
| 53 | Όταν έχει ενεργοποιηθεί η αναζήτηση… | fix | Opened with "Όταν" (When). "πηγές" made concrete: manuals and code. |
| 53 | Η τεχνική αυτή λέγεται RAG. | ok | |
| 53 | Η ομάδα μπορεί να συμβουλευτεί τις ίδιες πηγές… | ok | |
| (new) | Ο συγγραφέας ελέγχει… / Πράκτορες AI αιχμής κατέταξαν… | added | The old text never defined the three ratings. Copied from the approved Greek abstract. |
| 55 | Συγκρίναμε δύο μεθόδους ανάκτησης… | fix | "We": the thesis says "the author". Moved to the methods paragraph. |
| 55 | Και οι δύο μέθοδοι έδωσαν τα ίδια… | fix | Merged into the first sentence of the methods paragraph. |
| 55 | Η μία ομαδοποιούσε… / Η άλλη έδινε μεμονωμένα… | fix | Named A and B as in the abstract. B's keyword search and "source per claim" added, as in the abstract. |
| 55 | Με ομαδοποιημένα αποσπάσματα, 142… | fix | Abstract terms (συγκεκριμένες και τεκμηριωμένες, B, A). |
| 55 | Οι λανθασμένες… μειώθηκαν από 55 σε 7… | fix | "μειώθηκαν" described a comparison as a change over time. The five-word label became "δυσμενείς". |
| 55 | Με τα ομαδοποιημένα αποσπάσματα, και οι 84 του Gemma… | fix | Same fact, stated with the abstract terms. |
| 55 | Ο εκτιμώμενος μέσος αριθμός… 3,7… 2,5… | fix | Abstract terms. |
| 56 | Οι προτάσεις χωρίς αποσπάσματα είχαν προβλεφθεί… | fix | "προτάσεις" can mean sentences or proposals. Merged with the next sentence. |
| 56 | Η αξιολόγηση της ακρίβειάς τους προστέθηκε… | fix | Merged (see above). |
| 56 | Και στις δύο εκδοχές, τα μοντέλα έλαβαν… | ok | Shortened: the stories are named in the sentence before. |
| 56 | Η μία εκδοχή έδινε… / Η άλλη έδινε… «No documentation…» | ok | |
| 56 | Οι αξιολογητές εξέτασαν 6 απαιτήσεις… | fix | Rater term of the abstract. |
| 56 | Για έλεγχο συνέπειας… 84… / Σε δύο user stories του Bitwarden… 81. | fix | Cut to "81 με αποσπάσματα που δεν είχαν βαθμολογηθεί πριν" to make room. The detail stays in §6.6. |
| 56 | Τεκμηριωμένες λεπτομέρειες… 74 από τις 81… 5 από τις 168… | fix | Abstract terms. |
| 56 | Από τις 168… οι 162 έδιναν ορθές γενικές συστάσεις. | fix | Adds the adverse counts 1 of 168 and 4 of 81, which the abstract gives (§7.7). |
| 57 | Bitwarden example, sentences 1, 3, 4 | ok | The paragraph now comes after the no-documentation paragraph, which it illustrates. |
| 57 | Με το ίδιο user story και τις ίδιες οδηγίες, αλλά χωρίς αποσπάσματα… | fix | Compared with a run that came only in the next sentence, and had a double "χωρίς". Now: "Χωρίς αποσπάσματα, το Gemma πρότεινε ασφαλή αποθήκευση αλλά δεν κατονόμασε…" |
| 59 | Η επόμενη δοκιμή συνέκρινε 2 μεθόδους… | fix | A test cannot compare (false agency). Adds "10 projects". |
| 59 | Τα εγχειρίδια μπορεί να καλύπτουν μόνο εν μέρει… | ok | Small wording change only. |
| 59 | Και οι 2 μέθοδοι έδωσαν στα μοντέλα… | fix | The old text never said that a language model turned each request into a user story (§6.8). |
| 59 | Η αναζήτηση έγινε τοπικά… | moved | True for both A/B tests (body §5.2), so it moved to the A/B paragraph. |
| 59 | Η μία μέθοδος επέλεγε… / Η άλλη… / Έψαχνε κώδικα… | fix | Removed here: they repeated the A/B definition. B's code rule moved into that definition, because it holds in both tests. |
| 59 | Σε 4 αιτήματα πρόσθεσε αποσπάσματα κώδικα… | fix | Now "Η B πρόσθεσε αποσπάσματα κώδικα σε 4 αιτήματα". Checked: 15 prompts across 4 stories (§6.8). |
| 60 | Οι αξιολογητές έκριναν μια απαίτηση αξιοποιήσιμη… | fix | Removed. The three ratings, defined once in paragraph 53, now carry this meaning. |
| 60 | Στην αρχική βαθμολόγηση… 178… 140… | fix | Abstract terms. Adds "fewer in 2 projects (Keycloak, Grafana)", which the abstract and §7.1 give. |
| 60 | Οι λανθασμένες… μειώθηκαν από 105 σε 7… | fix | Time word for a comparison. Abstract term. |
| 60 | Το ποσοστό τους ήταν χαμηλότερο και στα 10 έργα. | ok | Reworded with B as the subject. |
| 61 | Σε μεταγενέστερο επανέλεγχο εξετάστηκαν 100… | fix | Names who did it: 4 AI agents (§6.8). Not "αιχμής", because the records do not name the models. |
| 61 | Οι αξιολογητές γνώριζαν… / …παρέμειναν κρυφές. | fix | Merged into one sentence. |
| 61 | Μετά τον επανέλεγχο, κρίθηκαν αξιοποιήσιμες 291… 189 ή 190… | fix | Abstract terms. Explains why "189 or 190" (1 case left open). |
| 61 | Οι ορθές γενικές συστάσεις αντιστοιχούσαν στο 38% έναντι 18%. | fix | The base was unclear (38% of what, for which method). |
| 61 | Με τα ομαδοποιημένα αποσπάσματα κάθε απάντηση… / …ήταν μικρότερος. | fix | Links the two facts and gives the numbers 1,77 and 2,18 (§7.1). |
| 61 | Ο εκτιμώμενος αριθμός λανθασμένων… μειώθηκε από 1,67 σε 0,09. | fix | Time word for a comparison. Abstract term. |
| 62 | Heading "…αξιολόγηση απειλών" | fix | Now "…μοντελοποίηση απειλών": your request that the text say this is the threat modelling part. |
| 63 | Στο παράδειγμα του Bitwarden… / Ένα μοντέλο όμως… | ok | |
| 63 | Σε χωριστή δοκιμή… κάθε ιστορία… | fix | "ιστορία" where the rest of the text says "user story". |
| 63 | Για κάθε απάντηση μετρήθηκε… | fix | Passive with a known actor: a script counted. |
| 63 | Με τις ίδιες οδηγίες σύνταξης… 45,2… 51,0… | ok | |
| 64 | (whole paragraph) | moved | Moved next to the A/B results, as in the approved abstract. In its old place, "τον κατάλογο" pointed to the list of a different test. |
| 64 | Ο κανόνας επιλογής… απαιτούσε… | fix | "The rule required": now the author approved a rule with 2 conditions. "όνομα από τον κατάλογο" became the abstract's "αναμενόμενη ρύθμιση ή στοιχείο". |
| 64 | Στα 14 user stories… ικανοποιήθηκαν και οι 2 όροι. | fix | Did not say which method met them (B). |
| 64 | Με ομαδοποιημένα αποσπάσματα… 66,7%… 41,1%… | fix | A and B. |
| 64 | Σε χωριστό έλεγχο… προκαθορισμένο επίπεδο 0,05… p = 0,0785 | fix | "Pre-set level" hid who set it. The body (§7.6) says the development session, the AI coding assistant, added this stricter check before generation. The text now says so, gives p = 0,0785 and says it is above the limit, as the body does. |
| 65 | Μια απαίτηση μπορεί να είναι ορθή… | ok | |
| 65 | Για να μετρηθεί η κάλυψη, οι προτάσεις… συγκρίθηκαν… | fix | "οι προτάσεις" was unclear. Names the actor (a script). Adds "4 models", which explains the 20 combinations. |
| 65 | Το recall έδειχνε… βαθμολογημένων… | fix | Repeated footnote 8 almost word for word. Now a plain definition; the footnote keeps the detail. |
| 65 | Και οι 2 εκδοχές έδιναν… / Η μία πρόσθετε… | ok | "εκδοχές του prompt" makes clear what the versions are. |
| 65 | Το μέσο recall ήταν υψηλότερο σε 12… | fix | Did not say which version was higher. |
| 65 | Σε 19 συνδυασμούς… p ≤ 0,05 | ok | |
| 66 | Στη δοκιμή για τις απειλές… | fix | Says that this is the exploratory test of SecReqGen's threat modelling, and that Qwen is the checker. |
| 66 | Κατά τους αξιολογητές, οι 54 από τις 61… | fix | Rater term. "τεκμηριώνονταν" as in the approved abstract. |
| 66 | Από τις 41 εγκεκριμένες… οι 25 (61%)… | fix | The abstract gives 25 of 61 (41%). The text now gives both bases, as §7.8 does. |
| 66 | Για να διαπιστωθεί ποιες απειλές λείπουν… ίδιας εγκατάστασης. | fix | "της ίδιας εγκατάστασης" pointed to nothing. Now the body's words: an independent threat inventory to count the threats the models missed. |
| 66 | Γλωσσικά μοντέλα βαθμολόγησαν τις προτάσεις… | fix | Removed. Paragraph 53 now says who rated. |
| 66 | Ο συγγραφέας έλεγξε χωριστά τα ονόματα… σε 60 απαιτήσεις. | fix | The same problem you found in the English abstract: a check with no result. Moved to the names paragraph and given its result (35 of 43 against 3 of 17, §6.5). |
| 66 | Στις δύο κύριες συγκρίσεις… αρνητικών αξιολογήσεων. | fix | Moved into a closing paragraph of its own (it was inside the threat paragraph). Abstract terms. |
