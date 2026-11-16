Sealed until the review labels are locked.

# Leak check of review sheet version 2 (14 November 2026)

Checked files: `review_v2/review_sheet.md` (all 60 items), all 15 files in `review_v2/evidence/`, `practice.md`, `sheet.json`, `manifest.json`, `labels_george.csv`, `labelling_rules.md`, `ai_rater_prompt.md`, the builder `scripts/build_study2_review_sheet_v2.py`, the names module `scripts/study2_names.py` and the sampler in `scripts/build_study2_review_sheet.py`. The checker did not open a key and did not open the raw records. The checker does not know the arm of any item. The item numbers below are items that carry a cue. They are not a guess of an arm.

## Sheet-level cues with item numbers

### 1. Rows of the name table that come from the stored retrieval passages (FATAL)

`study2_names.ProjectSources.lookup()` has three steps: the documentation folder, then the passages that the retrieval step stored for the story (`retrieval_frozen.json`), then the repository. Only the passage arms received those passages. When a name is in a stored passage but `git grep` finds no line in the repository, the table shows "repository only (0 files)" and the text "(in a stored passage of the repository)".

Five rows show this:

| Evidence file | Name | Items that contain the name |
|---|---|---|
| BW-S2-001 | `credentials.md` | R41, R43 |
| MT-ADV-004 | `omniauthable.rb` | R27 |
| KC-S2-002 | `ModelToRepresentation.java` | R39 |
| MT-ADV-005 | `http_signature_draft.rb` | R25 |
| MT-ADV-002 | `cache_spec.rb` | R60 |

A rater who reads such a row learns that the name was in the input of the passage arms. The item that holds the name then very probably had passages. The row is also wrong: `git grep` searches file contents, not file names. For example, `app/models/concerns/user/omniauthable.rb` is a real file, and the row next to it in the same table shows that path.

Fix: in the sheet build, remove the stored-passage step from `lookup()` (or add a flag that skips it). Search file names with `git ls-files` as well as `git grep`. Rebuild the sheet before the first label. Run this check again on the new sheet.

### 2. Names from the practice items in the name tables (MINOR)

The tables of BW-S2-005, BW-S2-001 and KC-S2-003 also hold the names of P1, P2 and P3. Example: `view-events` in KC-S2-003 is only in P3. This does not show an arm. But the table then does not match the scored items only.

### 3. Structure of the sample (MINOR, weak)

The sampler takes at most one item for each (model, story) pair in each (project, arm) cell. So two items of one story never share both the arm and the model. Near-duplicate pairs inside one story (kind 12 below) therefore differ in arm or in model. A Keycloak story with 5 items (KC-S2-002) has at least two arms that occur two times. With a model style cue (kind 11), this narrows the arm of the other items of that story a little.

### 4. Checked and found clean

- Order: `stratified_sample()` ends with `rng.shuffle(chosen)`. The story order is the order of the first item of each story in that list. The item order inside a story is the shuffled order. The numbers R01 to R60 follow the display order. No step uses the arm or the model after the shuffle.
- Fields: `sheet.json` and `labels_george.csv` hold no arm, model, run, id, category, priority or source references. The word "model" in `sheet.json` occurs only in requirement or documentation text.
- Formatting: `clean()` joins white space in the same way for each item. No item shows "(none)".
- Evidence part A depends only on the fact sheet.

## Content cues (by kind)

These cues are in the requirement text. The builder cannot remove them. Kinds can overlap. One item can be in more than one kind.

| No. | Kind of wording | Items | Item numbers |
|---|---|---|---|
| 1 | The text says that it used the project documentation ("the project documentation explicitly mandates", "as described in the project documentation", "the documentation explicitly defines", "as defined in the grant type documentation"). R36 partly repeats the story phrase "documented admin API steps". | 8 | R04, R05, R17, R18, R23, R31, R36, R53 |
| 2 | The text cites a documentation file or a heading path ("As per `credentials.md > Credentials > ...`", "as per `credentials.md`"). | 2 | R41, R43 |
| 3 | The text names a source file or a test file of the repository that the documentation folder does not hold (`.rb`, `.java`, `*Test`). | 7 | R18, R25, R27, R39, R45, R52, R60 |
| 4 | The text uses code-level names (classes, constants, attributes, routes) that the repository holds but the documentation folder does not. | 11 | R05, R15, R16, R27, R30, R33, R35, R36, R39, R50, R52 |
| 5 | The text uses documented product names that are not on the fact sheet and not in the story (wider documentation content). | 15 | R01, R05, R06, R10, R12, R16, R17, R18, R21, R23, R29, R41, R43, R53, R55 |
| 6 | The requirement is about the topic of a different story of the same project. | 3 | R29, R41, R43 |
| 7 | The text has no product name other than the words of the story and standard names. It gives generic security advice only. | 12 | R09, R14, R19, R24, R28, R38, R40, R44, R47, R54, R56, R58 |
| 8 | The text uses names that the search does not find, or names of older product versions, as if they exist. | 9 | R08, R17, R33, R36, R49, R51, R52, R56, R57 |
| 9 | The text gives outside facts from memory: CVE numbers or RFC numbers. | 2 | R22, R57 |
| 10 | The text writes system-context component names as code (`keycloak_server`, `admin_console`, `database`). | 3 | R11, R51, R56 |
| 11 | Style features that can show the generator model, not the arm: all acceptance criteria end with a full stop (R17, R32, R55); the rationale does not start with the usual "OWASP ASVS V..." form (R34, R47); MUST inside the acceptance criteria (R33, R43); the implementation notes repeat the description (R12, R14, R38); four or more acceptance criteria (R18, R23, R26, R29, R32, R33, R34, R36, R37, R38, R45, R49, R53, R55). | 19 | R12, R14, R17, R18, R23, R26, R29, R32, R33, R34, R36, R37, R38, R43, R45, R47, R49, R53, R55 |
| 12 | Near-duplicate items (the same title or the same main claim). Pairs in one story: R02/R04, R07/R09, R13/R14, R26/R27, R32/R33, R58/R60. Pair across two stories: R29/R45. | 14 | R02, R04, R07, R09, R13, R14, R26, R27, R29, R32, R33, R45, R58, R60 |

Practice items: P1 and P2 also carry kind 1 ("as described in the project documentation", "The project documentation describes"). They are not scored.

Note on kinds 3 and 4: the stored passages hold repository text (see sheet-level cue 1). So a repository-only code name in an item is a stronger hint of passage input than a documented name.

## Key-aware checks (script)

Written by scripts/check_review_sheet_v2.py. Contains arm information. Do not show to the rater.

| Check | Name | Result |
|---|---|---|
| K1 | Key and records | PASS |
| K2 | Item text equals shown fields | PASS |
| K3 | Order tests | PASS |
| K4 | Evidence equality | PASS |
| K5 | Hidden fields | PASS |
| K6 | Forbidden words | PASS |
| K7 | Arm guess from item counts | PASS |
| K8 | Content cues | PASS |

### K1. Key and records

- Items in key: 60. Items in sheet: 60. Records found: 60. Doubles: 0.

### K2. Item text equals shown fields

- Items checked: 60. Differences in sheet.json: 0. Differences in review_sheet.md: 0. Item blocks found in review_sheet.md: 60.


### K3. Order tests

- Permutations: 20000. Seed: 20261114. Statistic: largest absolute difference between a group mean and the overall mean.
- item number vs arm (4 groups): p = 0.5301
- item number vs model (2 groups): p = 0.9291
- position of the item inside its story vs arm (4 groups): p = 0.8963
- position of the item inside its story vs model (2 groups): p = 1.0000
- position of the story in the sheet vs arm (4 groups): p = 0.6041
- position of the story in the sheet vs model (2 groups): p = 0.9501

### K4. Evidence equality

- Stories with items: 15. Evidence files on disk: 21.

### K5. Hidden fields

- Hidden strings tested: 321. Collisions: 0.

### K6. Forbidden words

- Files searched: 30. Hits: 0.

### K7. Arm guess from item counts

- Method: a rater who knows the design (60 items, 4 arms, 3 projects) and the number of items in each story can map (project, count) to the most frequent arm of the stories with that pair. The in-sample rule uses the key to choose the best map, so it is an upper bound (it overfits: 15 stories give many small groups). The leave-one-story-out rule learns the map without the held-out story.
- Baseline, the guess 'the most frequent arm': 0.283. PASS limit: baseline + 0.05 = 0.333.
- Items per story: [1, 2, 3, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5].
- count only, in sample (upper bound): 0.333
- project and count, in sample (upper bound): 0.350
- count only, leave one story out: 0.267
- project and count, leave one story out: 0.183
- Shuffle reference for the in-sample project-and-count rule (arms shuffled, 2000 times): mean 0.439, 95th percentile 0.500; p-value of the observed rule 1.000.
- First PASS rule of the task (too strict, it counts overfit): best of the four rules <= baseline + 0.05. Best rule: 0.350.
- PASS rule in use: the best leave-one-story-out rule is within 5 points of the constant guess, and the in-sample rule is not better than the same rule with shuffled arms (p above 0.05). Best leave-one-story-out rule: 0.267.

### Content cues (measured)

- (i) Share of items whose text contains one or more identifiers of the fact sheet of the story:
  items with documents: 29/43 = 0.674; items without documents: 7/17 = 0.412
- (ii) Share of items whose text contains a name that the table of names reports as 'not found':
  items with documents: 1/43 = 0.023; items without documents: 4/17 = 0.235
  (rows 'not found' in the evidence files: 7 over 15 stories)
- (iii) Guess from the text alone (an AI model, no key):
  'documents: yes or no' accuracy 0.850; best constant guess 0.717
  arm accuracy 0.517; best constant guess 0.283
