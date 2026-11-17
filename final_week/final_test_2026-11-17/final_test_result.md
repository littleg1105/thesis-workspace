# The final test: result

17 November 2026, 01:32; corrected at 01:55. The rules were committed before the first search (lock commits `4c198b8` and `c5cfb46`). The result line is lock commit `eaeec9b`. The correction is lock commit `3712e2e`.

## 1. The answer

**By the rule that the author approved, the new tool passed.** The rule on the page of 00:05 was: we say "better" only if measure 1 is higher and the wrong share is not higher. Both are true:

| Condition | Old tool | New tool | True? |
|---|---|---|---|
| Measure 1 is higher (requirements that use a key name) | 41 of 100 | 67 of 100 | yes |
| The wrong share is not higher | 33 of 100 | 4 of 100 | yes |

**One stricter check did not pass.** After the author's yes and before the run, the AI session wrote one more condition into the lock file: the difference of measure 1 must also be safe against chance (fewer than 5 of 100 cases; "p below 0.05"). The result is 8 of 100 (p = 0.079). The session did not show this condition to the author before the run. The first version of this page said "the main test did not pass" and "the limit that we fixed". That wording was wrong: the author did not fix that limit.

**How far each difference is from chance** (the last three rows were computed after the result, so they are descriptions):

| Difference, 14 standard stories | Stories up / down / equal | Chance gives this in |
|---|---|---|
| Uses a key name: new tool against old tool | 10 / 4 / 0 | 8 of 100 cases |
| Wrong share: new tool against old tool | lower in 12, higher in 1, equal in 1 | 1 of 1,000 cases |
| Supported minus wrong: new tool against old tool | 14 / 0 / 0 | 1 of 8,000 cases |
| Uses a key name: with documentation against no documentation | 13 / 0 / 1 | 2 of 10,000 cases |

## 2. What was compared

| | Old tool (OLD) | New tool (NEW) |
|---|---|---|
| Prompt | the prompt of May (`v0_old`) | the prompt of the prompt loop (`v3_pn_render_fact_hits`) |
| Search | embeddings + reranker, 5 sections, cut 0.4, and the code-search agent | word search (BM25), whole pages, 3,000 tokens |
| Models | Qwen 3.8 27B and Gemma 4 26B, hosted | the same |

- Stories: 30 new stories, written by agents that saw only the documentation. This session did not read them.
- GPT and Gemini checked each answer key. They removed 7 stories with a bad key. 23 stories stayed.
- The main test uses the 14 standard stories (Mastodon 4, Keycloak 5, Bitwarden 5).
- Each story got 3 answers from each model and each tool: 444 answers. A third run with no documentation gave 84 answers. No answer failed. Cost: 1.40 dollars.

## 3. Result 1: documented names (the main measure)

What was counted: a script looks at each requirement. It counts 1 if the requirement uses a name from the answer key of the story (a setting, a command, a class that the documentation section names). No judge is involved.

| 14 standard stories | Old tool | New tool |
|---|---|---|
| Requirements that use a key name | 41 of 100 | 67 of 100 |
| Key names used in one answer | 1.9 | 3.4 |
| Key names that the search put into the prompt (of 94) | 34 | 73 |

- Difference: +25.7 points. Higher in 10 stories, lower in 4.
- Test (exact Wilcoxon signed-rank, two-sided): p = 0.079. The limit was 0.05.
- With no documentation in the prompt the value is 9 of 100. So nearly all of these names come from the documentation, not from the memory of the model. One story is an exception (KC-FT-002: 63 of 100 with no documentation).
- The 4 stories where the new tool was lower: in one (KC-FT-005) the word search did not find the section of the key (0 of 7 names). In two (MT-FT-006, BW-FT-006) both searches found the names, but the new tool wrote about other documented parts. One (KC-FT-002) is equal in practice (82.5 against 80.6).

By product: Mastodon +31 points, Keycloak +4, Bitwarden +44.

## 4. Result 2: labels of the judges

What was counted: 612 requirements were drawn (6 for each standard story, tool and model; 3 for the other kinds). Two Sonnet judges checked each claim of a requirement against the documentation folder and the source code. An Opus judge gave a third label where the two differed (58 of 612). The judges did not get the answer keys.

Labels: **S** = names a real part of the product and each claim is supported. **G** = generic, no claim about the product. **U** = one claim or more is wrong or has no support.

| 14 standard stories (168 requirements for each tool) | Old tool | New tool |
|---|---|---|
| S, specific and supported | 53 of 100 | 85 of 100 |
| G, generic | 14 of 100 | 11 of 100 |
| U, wrong or unsupported | 33 of 100 | 4 of 100 |

- For one answer this means: the old tool gives 4.9 requirements, of which 1.6 are wrong. The new tool gives 4.4 requirements, of which 0.2 are wrong.
- The new tool has the better score in 14 of 14 stories.
- The most frequent error of the old tool (32 of its 55 wrong requirements): it takes a real class or method from the code-search hits and uses it for a different feature. Example of the pattern: a class that checks signatures of messages between servers is named as the check of a company login.
- The result is the same in each product (U of 100: Mastodon 42 against 4, Keycloak 35 against 5, Bitwarden 23 against 3) and for each model (Qwen 36 against 8, Gemma 30 against 0).

## 5. The other kinds of story (described, no test)

| Kind | Stories | Key name used, old / new (of 100) | Wrong (U), old / new (of 100) |
|---|---|---|---|
| Barebones (one sentence, no criteria) | 14 | 15 / 21 | 38 / 4 |
| Trivial (small task) | 6 | 22 / 45 | 39 / 6 |
| New feature (not in the documentation) | 3 | 28 / 30 | 28 / 0 |

- Barebones: with a one-sentence story neither tool uses many key names. The old search found no documentation at all for 7 of the 14 one-sentence stories.
- The numbers of the trivial and new-feature stories are small (6 and 3 stories). Read them as a first look only.

## 6. What the thesis can say

The wording is the author's decision. The advice of the session:

- Can say: "On 14 new stories the new tool met both conditions that were set before the run: it used a key name in more requirements (67 against 41 of 100), and it wrote fewer wrong or unsupported requirements (4 against 33 of 100, by AI judges)."
- Say beside it: "The first difference alone is not safe against chance with 14 stories (p = 0.079). The second holds in 12 of 14 stories."
- Do not say "proved". The judges are AI models, and the products are those of the tuning (section 7).

## 7. Limits

1. 14 stories. One Mastodon story fewer than planned (the key check removed two).
2. The products are those of the tuning. Only the stories are new.
3. The judges are AI models. A requirement of the new tool often says "passage 4", so a judge can guess which tool wrote it. The judges are not fully blind.
4. This session built the tool and also made the last decision in 10 disputed labels. Without these 10 decisions the numbers are 34 against 5 of 100 (not 33 against 4). 8 labels changed: 5 of the old tool and 3 of the new tool, each from "wrong" to another label.
5. A name that stands only in the test code of a product counted as "not found" for both tools.
6. You gave no label. A sample of 30 requirements with your labels can check the AI judges.
7. One deviation: at 00:58 a test of the measure script showed me partial numbers of result 1, before I reviewed the labels. I saw no label result before that review was complete.

## 8. Where the files are

- Rules and result: `thesis/analysis_lock.md`, the last four lines.
- Stories and keys (sealed, you can read them now): `coded_project/real_test_cases/final_test/sealed/`.
- Key check of GPT and Gemini: `final_test/sealed/key_check/summary.json`. Story set: `final_test/run_stories.json`.
- Numbers: `final_test/measure1.json`, `final_test/measure2.json`. Judge records: `final_test/judging/`.
- Answers of the models: `coded_project/real_test_cases/tuning/ft_a_<product>/` and `ft_b_<product>/`.
- Scripts: `coded_project/secreqgen/scripts/final_test_*.py` and `scripts/tuning_lib/final_test.py`.
