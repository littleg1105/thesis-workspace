# Protocol: replication of the final test on ten products

Written on 18 November 2026, 18:14 (EET), before the first search and before the first generation. Each search script and each generation script stores the SHA-256 of this file in its record. A change after the first search goes into a dated addendum at the end. The text above an addendum does not change.

## 1. The question

The final test of 17 November 2026 gave this result on 14 stories of three products (Mastodon, Keycloak, Bitwarden): 53.0 of 100 requirements of the old tool were specific to the product and supported by its sources. For the new tool the number was 84.5 of 100. Does this difference hold on other products and on stories that come from real feature requests?

No rule decides "pass" or "fail". The result is a description with its uncertainty. Section 9 fixes the words that the report uses.

## 2. The two methods

Both methods are the methods of the final test. They were rebuilt from `final_week/final_test_2026-11-17/final_test_result.md`, from the manifests of the runs `tuning/ft_a_<product>/manifest.json`, and from the lab code.

| | Method OLD | Method NEW |
|---|---|---|
| Prompt version | `v0_old` (the prompt of May) | `s1_word_3000` (the prompt of the prompt loop, `v3_pn_render_fact_hits`, with the word search) |
| Documentation search | by meaning: embeddings (`all-mpnet-base-v2`), 30 candidates, reranker (`cross-encoder/ms-marco-MiniLM-L-6-v2`), 5 sections, cut 0.4 | by word (BM25, no reranker), whole pages, 3,000 tokens |
| Source code | a code-search agent writes 3 grep patterns; up to 5 hits go into the prompt | only a code-search hit for a name that the story holds, with its neighbour lines |
| Instruction about sources | none | the model notes for each passage if it fits the story, and it must name the passage that supports each statement about the product |

Both methods get the same story, the same acceptance criteria and the same system description (`inputs/<product>/`). Both use the documentation of the product.

**Code.** The lab code is the code repository at commit `6742916`. The 31 files of the tool freeze list of the final test (`thesis/evidence/final_test_tool_freeze_2026-11-16.sha256`) are equal in the work copy. The 32 code and prompt files that the manifest of `ft_a_keycloak` lists are equal too. Hashes: `protocol_facts.json`.

**The replication changes no lab file.** Its scripts (`scripts/repl_*.py`) import the lab code and give it other inputs. Three settings differ from the final test, and none changes the logic:

1. The allow-list of products gets the five other products.
2. The stored passages of the word search are read from this folder, one file for each product.
3. The old script `run_cross_family_winning_config.py` holds an absolute path of the thesis folder for the source trees. The driver sets it to the source trees of the work copy.

**Generators.** The same hosted models, pins and settings as the final test, through OpenRouter:

| Local name | Hosted model | Provider pin | top_p | top_k |
|---|---|---|---|---|
| `qwen3.8:27b` | `qwen/qwen3.8-27b` | `deepinfra/bf16` | 0.95 | 20 |
| `gemma4:26b` | `google/gemma-4-26b-a4b-it` | `parasail/bf16` | 0.95 | 64 |

Temperature 0.1. At most 4,096 answer tokens. Reasoning off. No seed. No fallback provider. Each story, model and method gets 3 answers. A failed answer gets the same prompt again, 3 attempts at most.

**Code-search agent of the old method.** As in the final test: the local model of the other family through Ollama 0.40.11 (generator Qwen: agent `gemma4:26b`; generator Gemma: agent `qwen3.8:27b`), temperature 0.1, 400 tokens, grep with a limit of 20 seconds for each pattern.

## 3. Products, source trees and documentation

The source trees are the ten checkouts in `coded_project/real_test_cases/repos`. Each one is at the commit that the main repository records. A check with git found no changed file, with one exception: five test helper files of Grafana are missing from the working tree (folders with a name that ends in `.app`). They are not documentation and not product code.

| Product | Group | Source commit | Commit date | Documentation snapshot |
|---|---|---|---|---|
| Mastodon | original (final test) | `4bae3da8` | 2025-12-19 | `mastodon/docs`, 20 files |
| Keycloak | original (final test) | `b567372d` | 2025-12-29 | `extracted_docs_md/keycloak`, 70 files |
| Bitwarden | original (final test) | `f82552fb` | 2025-12-30 | `bitwarden-test-data`, 17 files |
| GitLab | search-only comparison of 16 November | `e4e62f68` | 2025-12-31 | `gitlab/docs`, 47 files |
| Mattermost | search-only comparison of 16 November | `96f159c2` | 2025-12-29 | `mattermost/docs`, 45 files |
| Grafana | new | `318a0ebb` | 2025-12-31 | `repos/grafana/docs/sources`, 676 files (the manual inside the source tree, same commit) |
| Discourse | new | `5b51f071` | 2025-12-31 | not fixed, see below |
| Joomla | new | `2ccd259e` | 2025-12-20 | not fixed, see below |
| Nextcloud | new | `d40263b2` | 2025-12-30 | not fixed, see below |
| Strapi | new | `38fdaeb9` | 2025-12-23 | not fixed, see below |

Full commits, remotes, file counts, sizes and one tree hash for each documentation folder: `protocol_facts.json`.

**Finding before the run.** The workspace holds no manual for four products. `discourse/docs` and `joomla/docs` hold the README and the security policy of the project (2 files each). Nextcloud has one file. Strapi has 3 pages. The source trees of Discourse, Joomla and Nextcloud hold no manual. Both methods need documentation, so a run on these files measures nothing useful.

**Two phases.**

- Phase 1 runs now: the six products with a manual on the disk.
- Phase 2 (Discourse, Joomla, Nextcloud, Strapi) needs a documentation snapshot from outside the workspace. That is a download, and it needs the author's permission. The rule for the snapshot is fixed now: the official documentation repository of the project, at its last commit on or before the commit date of the source checkout; Markdown pages as they are; pages in another format converted to Markdown with pandoc and no other change. The repository, the commit and the tree hash go into an addendum before any search for these products. If the author does not allow the download, phase 2 uses the Markdown files inside each source tree, and the report says so.

The stories of all ten products are chosen now. For the four products of phase 2 no manual is on the disk at that time.

## 4. Stories

Five new stories for each product, 50 in all. Each comes from a real feature request in the public tracker of the project.

**The frame** (script `scripts/repl_candidates.py`, records in `stories/frame/`):

- Trackers: GitHub issues with the feature label or type of the project (Mastodon type `Suggestion`; Keycloak `kind/feature`, `kind/enhancement`; Mattermost `kind/feature`, `Help Wanted`; Grafana `type/feature-request`; Joomla `Feature`; Nextcloud `enhancement`; Strapi `issue: feature request`, `issue: enhancement`); GitLab issues with `type::feature`; the feature category of the forum for Discourse (meta.discourse.org) and Bitwarden (community.bitwarden.com, because the Bitwarden server repository takes no feature requests).
- Created from 2023-01-01 to the commit date of the source checkout.
- One of 22 fixed security terms in the title (list in the script). For each term the newest 100 results at most.
- First post of 200 characters or more.
- Random order with a fixed seed for each product (`replication-2026-11-18|<product>`).

**Screening and writing** (rules in `stories/story_writer_rules.md`, saved before a writer read a candidate). One Sonnet agent for each product reads the candidates in the seeded order and accepts the first five that pass five fixed points (a feature of the product itself, a security aspect, clear enough, no duplicate). It sees the first post only: no comment, no pull request, no documentation, no source code. It writes a title, one story sentence and three to five acceptance criteria from the request text. It adds no security control and no detail of a later fix. Each decision is recorded in `stories/screening/`.

**If a frame gives fewer than five stories:** the window start of that product moves to 2019-01-01, and after that the term can be in the first post. The first frame stays as a record.

**Overlap with earlier experiments.** A script compares each new story with each earlier story of the product: the open sets (`<product>/user_stories.json`, `study2/<product>/stories.json`, `bitwarden-test-data/user_stories.json`) and the sealed stories of the final test. For the sealed stories the script prints a score and a story id only. This session does not read the sealed files. A new story that is the same feature as an earlier story is removed, and the next accepted candidate of the seeded order takes its place.

**Review.** The main session reads each story against the rules. It can remove a story that breaks a rule (the reason is recorded). It does not rewrite a story to make it easier or harder. Stories that are hard for the tool stay.

## 5. Runs and records

For each product: the old search, then the word search, then the generations (`scripts/run_all.sh`). 5 stories x 2 models x 2 methods x 3 answers = 60 generations for each product, 600 in all (360 in phase 1).

Saved for each generation (`runs/rp_<product>/<product>/<model>/records.jsonl`): the system prompt and the user prompt as sent (with the passages that the model received), the raw answer, the parsed requirements, each attempt, each error, tokens and cost. Saved for each search: the passages for each story, the count of documentation passages and code hits, and a flag when the old search found no documentation above its cut. Such a story keeps the fixed line of the final test ("No documentation was found for this story.") and stays in the run.

A story stays in the results when a search fails, when an answer is empty, and when the labels are bad for one method.

## 6. Primary outcome: factual grounding

**Labels** (the rules of the final test: `study2/review_v2/labelling_rules.md` and the judge prompt of the final test, record `final_test/judging/record/`):

- **S**: one project-specific claim or more, and each one is supported by the documentation or the source code.
- **G**: no project-specific claim. A general requirement.
- **U**: one project-specific claim or more is wrong or not supported, or the text is not usable. Each U gets a kind: name not found, unsupported detail, wrong fact, wrong name form, wrong purpose or case, not usable.

**Sample.** For each story, method and model: 3 requirements, drawn at random with a fixed seed (20261118) from the answers of that cell, spread over the three answers (`tuning_lib.judging.build_batches`, `per_cell=3`). That gives 12 for each story, 60 for each product and 600 in all, 300 for each method. The final test drew 6 for each cell; 3 keeps the count of items near that of the final test (612) with more stories. A cell with fewer than 3 requirements gives what it has, and the report shows it.

**Judges.** Two Sonnet agents label each item, blind to the method and to each other, one story for each agent (12 items). They check each claim by search in the documentation folder and the source tree. Where the two differ, one Opus agent gives a third label with both opinions in view. Where the three do not agree, the main session decides and records the reason. The judges get no passage and no prompt of a method.

**One addition to the answer of a judge:** the field `where`. For S it holds the file and the line that support the main claim, so that a reviewer can check it. For U it holds where the judge searched.

**Known limit, as in the final test.** A requirement of the method NEW often names a passage number. A judge can guess the method from that. The judge prompt forbids the use of it, as in the final test. The text of an item is not changed for the AI judges, so that the procedure is the same as in the final test.

**Factual errors are counted apart.** The report gives S, G and U as three numbers for each method. A method cannot look better through more general text: G does not count as S, and the U share is shown beside it, with the count of each kind of U and with the yield for one answer (requirements in an answer, times the share of each label).

## 7. Blinded sheet for a human reviewer

Ten requirements for each product: one for each story and method (5 OLD, 5 NEW), drawn at random with the seed 20261118 from the judged sample. The sheet shows the story, the acceptance criteria, and paths to the system description, the documentation folder, the source tree, and one file of passages for each story. That file joins the passages of both methods, so it does not show the method. The sheet hides the method, the model and the label of the AI judges. A passage number in the text of an item is removed in this sheet only. The key is in a folder `key_do_not_open`. The columns for the human label stay empty. The automated analysis does not wait for them. Limit: the writing style of the two methods differs, so a reviewer can still guess the method of some items.

## 8. Planned analysis

Script: `scripts/repl_analysis.py`. Input: the final labels and the key of the sample.

1. **For each product:** S, G and U for each method as numerator, denominator and share; the difference NEW minus OLD of the S share and of the U share in percentage points.
2. **Unit of uncertainty: the story.** The 6 judged requirements of a story and method are not independent. For each story the script takes the S share of each method and their difference. For a product it gives the mean of the 5 story differences, their standard error, a 95% interval (t, 4 degrees of freedom) and the count of stories up, equal and down. With 5 stories this interval is wide and rough. The report says so.
3. **Overall:** each product has the same weight (mean of the product differences). The 95% interval comes from a bootstrap that draws stories again inside each product (10,000 draws, seed 20261118). A second line treats the products as the sample (mean and t interval over the product differences). An exact sign-flip test over the stories, inside the products, gives a p-value for the S difference and for the U difference. The p-values are descriptions.
4. **Groups, each shown apart:** the three original products; the other seven; inside the seven, GitLab and Mattermost (used before in the search-only comparison of 16 November) and the other five together.
5. **Secondary:** each model apart; the kinds of U; the yield for one answer; agreement of the two judges (share equal, kappa); how many labels the Opus judge and the main session decided, and the result without the decisions of the main session; counts of search failures, empty answers and repeated attempts.
6. **One figure:** for each product the difference of the S share with its interval, the groups marked, the overall line, and the difference of the final test (31.5 points) as a reference line.

While phase 2 waits, the analysis runs on the products that are complete, with the same script, and the report names the missing products.

## 9. Words of the report

For each product, from the point estimates:

- "held": the S share of NEW is higher, and the U share of NEW is not higher than that of OLD by more than 3 points (the guard of the analysis lock of the final test).
- "weakened": the S share of NEW is higher by less than half of the difference of the final test (less than 15.8 points), or the U guard fails.
- "reversed": the S share of NEW is lower.

These words describe point estimates of 30 judged requirements for each method and product. The report gives the interval beside each one and does not say "proved".

## 10. Cost and number of agents

- Generations: about 0.003 US dollars each in the final test. 600 generations: about 1.80 dollars. Limit: 0.60 dollars for each product.
- Searches: local, no cost. About 2 minutes for a product; Grafana longer (676 pages).
- Story writers: 10 Sonnet agents.
- Judges: 100 Sonnet agents for all ten products (60 in phase 1), one story and seat each. Opus: one agent for about 12 disputed items; about 10 of 100 items were disputed in the final test, so about 5 Opus agents (3 in phase 1). They run through the Claude subscription, not through OpenRouter.

## 11. Differences from the final test

1. The stories come from real feature requests. The final test wrote its stories from the documentation. So a story here can ask for something that the documentation does not cover.
2. No answer key. The script count of key names (measure 1 of the final test) cannot be made. The outcome is the labels (measure 2).
3. 3 judged requirements for each cell in place of 6.
4. The judges give one more field (`where`).
5. Five stories for each product. One sentence stories, trivial stories and the run with no documentation are not repeated.
6. Seven products are new for this comparison. The prompts were tuned on Mastodon, Keycloak and Bitwarden.

## 12. Where things are

- This folder: `coded_project/real_test_cases/replication_2026-11-18/`.
- Work copy: the runs are made in a clean copy outside iCloud Drive (the rule of 17 November). Each tracked file of the copy has the hash of the main repository at commit `21c5485`. Results are copied into this folder.
- No file of an earlier experiment is written. A write guard allows only this folder.
- The thesis files `thesis/Georgopoulos_SecReqGen.docx` and `.pdf` are not opened for writing. Their hashes before the run are in `protocol_facts.json`, and the last step compares them again.

## Addendum 1 (18 November 2026, 18:23, before the overlap check, before any search or generation)

1. **Limit of the overlap check.** The script `scripts/repl_overlap.py` gives the cosine similarity (embedder `all-mpnet-base-v2`) between each new story and each earlier story of the same product. A score of 0.75 or more with a sealed story of the final test removes the new story with no reading of the sealed text. A score of 0.75 or more with a story of an open set makes the main session read both stories; the new story is removed if both ask for the same feature. Scores below 0.75 are stored and not acted on.
2. **Sign-flip test.** With 20 stories or fewer the script uses each sign vector (exact). With more stories it uses 200,000 random sign vectors with the seed of the analysis.
3. **Mattermost.** The first 40 candidates of the Mattermost frame gave one story: 35 of 40 are code tasks, not requests for a behaviour. The frame holds 96 requests. The screening continues with the candidates 41 to 96 in the same seeded order (`stories/candidates/mattermost_part2.json`). If the whole frame gives fewer than five stories, the rule of section 4 applies (window start 2019-01-01, then the term in the first post).

## Addendum 2 (18 November 2026, 18:31, before any search or generation)

1. **The stories of eight products are fixed:** Mastodon, Keycloak, Bitwarden, GitLab, Mattermost, Grafana, Discourse and Joomla, five each. The source URL of each story and the SHA-256 of each input file are in `stories/stories_index.json`. The decisions of the writers are in `stories/screening/`. The stories of Nextcloud and Strapi follow in a later addendum; they are fixed before any documentation of these products is on the disk.
2. **One story was removed by the overlap check:** BW-RP-003 (score 0.80 with a sealed story of the final test, `stories/removed.json`). The next accepted candidate of the seeded order took its place (BW-RP-006). No other pair reached the limit (highest other score: 0.64).
3. **Mattermost:** five stories from 89 candidates read (75 were code tasks). No fallback rule was needed.
4. **Review of the main session:** each of the 40 stories was read against the rules. No story was removed and no text was changed.

## Addendum 3 (18 November 2026, 20:00; phase 1 generations are complete, no label was read)

1. **Correction of a time.** Addendum 2 was written at 18:25, not 18:31. Each earlier version of this file is kept in `protocol_versions/`, named by the first 12 characters of its SHA-256; a search or run record holds the hash of the version that existed at its start.
2. **The stories of Nextcloud and Strapi are fixed** (five each; `stories/stories_index.json`). At this time no manual of Discourse, Joomla, Nextcloud or Strapi is on the disk, and no search ran for these products.
3. **Strapi used the fallback rule of section 4.** The first frame held 7 requests and gave 3 stories. The second frame (window start 2019-01-01, term in the title, 59 new requests, own seeded order) gave the other 2 after 7 candidates (`stories/frame/strapi_ext1.json`). So two Strapi stories come from requests of 2020 and 2022.
4. **Overlap check of all 50 stories:** no pair reached the limit of 0.75 other than BW-RP-003 (addendum 2). The highest other score is 0.72 (ST-RP-004 against the earlier open story ST-US-003; both are about the login of an administrator; ST-RP-004 asks for login through an outside provider). It is below the limit and stays.
5. **Phase 1 ran from 18:25 to 19:19:** six products, 360 answers, no failed answer, one repeated attempt, 0.97 US dollars. The judging of phase 1 started at 19:35.

## Addendum 4 (18 November 2026, 20:13; after the labels of phase 1 were final)

1. **Judging of phase 1.** 60 Sonnet judges (two seats, one story each) labelled 360 items. They gave the same label for 337 items. Two Opus judges gave a third label for the 23 other items: 21 were decided two against one. For 2 items the three labels differed, and the main session decided them without a look at the key of the sample (`judging/main_session_decisions_mastodon.json`). Each of the two decisions equals the label of the third judge.
2. **Form of an answer.** Two judges wrote an empty kind for 5 rows with the label G. The merge script reads an empty kind of an S or G row as "none". No label changed.
3. **Audit, not in the first protocol.** The main session checked 18 items on which both judges agree (one S, one G and one U for each product, drawn with the seed of the analysis) by its own search, before it looked at a result and without the key. 16 were confirmed. 2 labels U are open to another reading. No label was changed (`judging/main_session_audit.json`).
4. **Figure.** Section 8 planned one panel: the difference of the S share. The figure has a second panel on the same scale with the difference of the U share. The first panel is the planned one. The reason: the result has two parts, and one panel shows only one of them. The second panel was added after the result was known.
5. **One number that the protocol did not plan** stands in the report as a description: of the requirements that state a fact about the product (S plus U), how many are supported. It was computed after the result.
6. **GitLab.** The source tree is the public mirror of GitLab. It holds no folder `ee`. A statement about a feature of the paid edition can find support only in the folder `doc` of the tree or in the documentation snapshot. This is the same for both methods.
7. **Phase 2 has not started.** No documentation of Discourse, Joomla, Nextcloud or Strapi was fetched.

## Addendum 5 (18 November 2026, 20:41; before any search or generation of phase 2)

1. **The author allowed the download** (his words at about 20:35: "Yes, download"). Only the text pages of the manual folders were fetched (12 MB with the git data), no image.
2. **Documentation snapshots of phase 2** (rule of section 3; manifests and file hashes in `docs_snapshots/`):

| Product | Repository | Commit | Commit date | Folder | Pages | Format |
|---|---|---|---|---|---|---|
| Discourse | `discourse/discourse-developer-docs` | `9dc61b304077` | 2025-12-29 | `docs` | 101 | Markdown, as it is |
| Joomla | `joomla/Manual` | `f000b2b94539` | 2025-12-20 | `versioned_docs/version-5.4` | 289 | Markdown, as it is |
| Nextcloud | `nextcloud/documentation` | `0eeb744a34db` | 2025-12-30 | `admin_manual`, `user_manual`, `developer_manual` | 440 | reStructuredText, converted with pandoc (sandbox mode) to Markdown |
| Strapi | `strapi/documentation` | `6bdf002b7c4e` | 2025-12-19 | `docusaurus/docs/cms` | 228 | Markdown, as it is |

3. **Choices inside a repository, made before any search.** Joomla: the source checkout is version 5.4.2 (development), so the manual folder of version 5.4 is used, not the folder of the next version. Strapi: the folder `cms` is the manual of the product in the source tree; the folder `cloud` is the manual of the hosted service and is left out. Nextcloud: the three manuals of the repository; the translation files are left out. Discourse: the repository holds the developer documentation of the project; the guides for administrators exist only as forum pages and are not in the snapshot.
4. **One exception to "no other change".** The privacy guard of the lab refuses a request that holds the string "/Users/". Nine lines in six pages (4 in Joomla, 5 in Nextcloud) hold an example path of another person with this string. These lines are removed before the conversion; the pages stay. Each line is listed in the manifest of the snapshot. The snapshot is the same for both methods.
5. **Everything else is as in phase 1:** the stories of addenda 2 and 3, the same scripts, models, settings, sample (3 requirements for each story, method and model, seed 20261118), judges and analysis. The judges search the snapshot folder and the source tree.

## Addendum 6 (18 November 2026, 21:27; after the labels of phase 2 were final)

1. **Phase 2 ran from 20:44 to 21:12:** Discourse, Joomla, Nextcloud and Strapi; 238 answers and 2 failed answers; 0.67 US dollars. All ten products together: 598 answers, 1.63 US dollars.
2. **Two failed answers.** For the Nextcloud story NC-RP-002 the model Gemma with the method OLD gave an answer that is not valid JSON (names of PHP classes with a backslash) in 7 of 8 attempts. One of the three planned answers exists. The retry rule is the rule of the final test (the same prompt again, 3 attempts at most), so the two answers stay as recorded failures. The sample of that cell (3 requirements) comes from its one answer. The check of the records (`scripts/repl_verify.py`, check 1) now accepts a missing answer only when it is a recorded failure.
3. **Judging of phase 2.** 40 Sonnet judges labelled 240 items and gave the same label for 219. Two Opus judges gave a third label for the other 21: 19 were decided two against one. The main session decided 2 with three different labels, without the key (`judging/main_session_decisions_discourse.json`, `..._joomla.json`). The Joomla decision (S) differs from the label of the third judge (U) and has a doubt; the analysis gives the totals with the label of the third judge too.
4. **Audit of phase 2** by the main session, before it looked at a result of phase 2: 12 items with two equal labels, 10 confirmed, 2 labels U open to another reading (`judging/main_session_audit.json`). After the key was used for the analysis, the four items of both audits that are open to another reading were looked up: each one is a requirement of the method OLD.
5. **The blinded sheet** now has 100 items (10 for each product). The 60 items of phase 1 are the same items as before. No human label existed when the sheet was extended.
6. **Timing.** The documentation of the four products of phase 2 was fetched after the result of phase 1 was known. The rule for it, the stories and each other setting were fixed before (section 3, addenda 2, 3 and 5).
