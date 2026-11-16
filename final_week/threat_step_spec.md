# Threat agent mapping step: specification

*Version 2.1 of 15 November 2026. Version 2 repaired version 1 after two reviews (52 findings). It is for the builders and for lab notebook section 17. Nothing is built yet. This text holds no result of Study 2, no row of the generic table and no value of the sample salt. The author can read this file. Appendix D (the example block of the threat prompt) is not in this file: it is in the closed place of 0.5, `coded_project/real_test_cases/study2_threat/rating/key_do_not_open/spec_closed_annex.md`.*

*Changes of version 2.1, made by the orchestrating model: (1) Appendix D moved to the closed place. (2) The words of the approval are "threat note approved", because "note approved" already belongs to the Study 2b note (section 16). (3) Section 17 of the lab notebook ends at the next line that starts with "## ", or at the end of the file. So section 16 can stand before it or after it, and the check of section 16 in `run_study2b.py` does not read a line of section 17.*

## 0. Overview

### 0.1 Sources that bind

1. `MASTER_PLAN_2026-11-14.md`: section 7, decisions 2, 10 and 13, sections 13, 14 and 15. Where a design report differs, the plan wins.
2. `thesis/analysis_lock.md`: sections 1.3, 3, 7.4, 7.5, 7.7, 9 and 12.
3. `final_week/reports/_sealed/threat_step_judges.md`, and the design `design:registered_minimum` in `threat_step_designs.json`.
4. `coded_project/secreqgen/src/secreqgen/generation/schemas.py`, class `ThreatAgentMapping`.
5. `scripts/run_study2b.py`, `tests/unit/test_study2b.py`, `final_week/study2b_note_draft.md` (the form of a guarded script and of a dated note).

The word CHOICE marks a point that the plan left open. Each CHOICE has a reason. Lab notebook section 17 must state each CHOICE before the first small run.

### 0.2 The step in short

1. **Threat calls.** For each of the 15 stories, each of the two local models writes a list of 3 to 5 threat agent entries. It does this three times (three repeats). An entry has four fields. Each field takes its value from a closed list.
2. **Link calls.** For repeat 1, the model of the other family links each entry to the requirements that the registered Study 2 run stored for the same story (arm B, run 1).
3. **Control calls.** For 15 lists, the same linker gets the requirements of a different story of the same project. A linker that links everything shows itself here.
4. **Six checks** measure the result: structure, stability, story fit, model agreement, link control, and a blind rated sample.
5. **One fixed sentence for each outcome** reports the result. A failure has the same weight as a pass.

The one run into the real folder is the registered run. A small run is a run of one story into a scratch folder: it tests the answer format.

The name is "threat agent mapping step". Never call it a threat model, a likelihood, a risk assessment or validated.

### 0.3 Fixed numbers

| Item | Value |
|---|---|
| Stories | 15: `MT-ADV-001` to `-005` (mastodon), `KC-S2-001` to `-005` (keycloak), `BW-S2-001` to `-005` (bitwarden) |
| Models | `qwen3.8:27b` and `gemma4:26b`, through Ollama, in this order |
| Threat calls | 15 x 2 x 3 = 90 |
| Link calls | 30 (repeat 1, made by the other model) |
| Control calls | 15 |
| Run time | about 1 hour. Hard stop: 2 hours of wall-clock time, counted over all starts |
| Last time for the first start | Tuesday 17 November 2026, 06:00, Europe/Athens |
| Freeze (no call to a model after it, also not to an AI rater) | Tuesday 17 November 2026, 22:00, Europe/Athens |
| Last time for the lock of the human labels | Wednesday 18 November 2026, 09:00, Europe/Athens |
| Entries in one list | 3 to 5 |
| Attempts for one call | 3 at most |
| Transport errors for one call | 3 at most, counted over all starts |
| Failed calls in a row that stop a start | 3 |
| Public seed | `20261116` |
| Secret sample salt | 64 hexadecimal characters, made before the first small run |
| Story of each small run | `KC-S2-003` |
| Rated sample | 72 entries from 9 stories. 48 entries from 6 stories if cut-list item 1 applies |

### 0.4 New files

All paths start at `coded_project/`. No registered file changes. The script imports no ingestion code and opens no vector store.

- Code repository, `secreqgen/scripts/`: `run_threat_mapping.py` (the closed lists, the validator, the prompt builder, the guards and the run), `analyze_threat_mapping.py` (checks 1 to 5, the lock of the rating files, the scoring, the verdict, the printed table), `build_threat_sheet.py` (the sample, the rating sheets, the sample key), `run_threat_ai_raters.py` (the wrapper for Gemini and GPT, optional part A).
- Code repository: `secreqgen/tests/unit/test_threat_mapping_step.py` (the one new test file) and `secreqgen/data/threat_prompts/` (`closed_lists.txt`, `threat_system_prompt.txt`, `threat_user_prompt.txt`, `link_system_prompt.txt`, `link_user_prompt.txt`, `SHA256SUMS`).
- Root repository, `real_test_cases/study2_threat/`: `run/` (`calls.jsonl`, `starts.jsonl`, `manifest.json`, the lock file), `small_runs/<n>/` (a copy of `manifest.json` and `starts.jsonl` of small run n, with no entry), `sealed/checks_1_to_5.json`, `result/` (`threat_step_result.json` and `.md`), `sources_check.json`, `build_review.md` (the review M1).
- `real_test_cases/study2_threat/rating/`: `threat_sheet.md`, `sheet.json`, `threat_rules.md`, `ai_rater_prompt_threat.md`, `labels_threat_george.csv`, `link_sheet.md`, `link_rules.md`, `labels_links_george.csv`, `manifest.json`, `locks.json`, `ai_runs/`, `ai_runs_smoke/`.
- `real_test_cases/study2_threat/rating/key_do_not_open/`: `generic_table.json`, `generic_table_record.json`, `sample_salt.txt`, `threat_key.json`, `link_key.json`, `manifest_private.json`, `sheet_review.md`, `spec_closed_annex.md` (Appendix D).
- Root repository: `final_week/threat_step_note_draft.md` (the draft of section 17), `final_week/threat_step_page_for_author.md`, and three test logs `thesis/evidence/tests_<date>_<name>.log` (9.11).

Three existing files get a change by their own procedure. A fourth file does not change:

- `docs/RAG_ABLATION_LAB_NOTEBOOK.md` (code repository): section 17.
- `thesis/analysis_lock.md`: one dated line (5.4).
- `thesis/wording/safe_wording.md`: SW-56 is replaced, SW-58 is changed and SW-59 gets new variants (13.4). All three changes are one commit.
- `thesis/wording/banned_patterns.json` does not change. The names of 1.4 are written so that the pattern BC-40 accepts them.

The AI makes a commit for this step only after the author answered the commit question of 12.2 (plan decision 10 and rule 10).

### 0.5 Rules for the blind rating

Until the threat ratings of the author are locked:

- He opens only three files under `real_test_cases/study2_threat/`: `rating/threat_sheet.md`, `rating/threat_rules.md` and `rating/labels_threat_george.csv`. After the lock of the entries, and only if the link sheet is used, he opens `rating/link_sheet.md`, `rating/link_rules.md` and `rating/labels_links_george.csv`. He opens no other file under `real_test_cases/study2_threat/`.
- He does not open `secreqgen/data/threat_prompts/`, the scratch folder of a small run, Appendix D of this specification, or the two design files `threat_step_designs.json` and `threat_step_judges.md`.
- No script and no test holds an example entry of the prompt, a row of the generic table or the sample salt as a constant. They read these values from the closed files. So the author can read the scripts.
- No tool prints an entry value, an origin, a rate, or a PASS or FAIL of one of the six checks of the registered run on the terminal before the lock. The status of a guard of 9.9 is not a result, so a tool can print it.
- No agent explains a draw rule to him with an example on real story ids, and no agent computes an item order outside the sheet builder.
- Section 17 and the page for the author give the SHA-256 of the generic table and of the sample salt, not their content.
- Before the lock, the learning material for the threat step (Module 10) uses only the invented examples of the rule page.

### 0.6 Facts that were checked in the workspace on 15 November 2026 (read only)

- The paths and the field names of this text are those that `run_study2b.py` reads. Each of the 30 (story, model) pairs has stored passages (3,723 to 9,238 characters, different for the two models) and exactly one arm B, run 1 record with no error.
- The assertions of 2.6 and 2.7 pass on the stored inputs. The rule of 2.6 removes 35 lines of the Keycloak system context, 20 of them with 20 or more characters (19 different texts), and changes no character of the other two files. Each title and each description of an arm B requirement has 20 or more characters, and none is in a story, a cleaned system context or a stored passage.
- The exact text of each system context is in `prompt_user_non_doc` of the arm B, run 1 records. The six registered manifests give temperature 0.1, `max_tokens` 4096, `num_ctx` 16384 and Ollama 0.40.11.
- `run_study2.py` imports ingestion and retrieval modules, and `run_study2b.py` imports it. So the new script imports neither. `_slug` is in `run_cross_family_winning_config.py`.
- Git does not track `run_study2_ai_raters.py` and `score_study2_review.py` in the code repository. Their SHA-256 values are the keys `sha256.ai_rater_runner` and `sha256.scoring_tool` of `study2/review_v2/manifest.json`.
- Each fixed sentence of this text passes each of the 63 patterns of `thesis/wording/banned_patterns.json`. The words of the leak check of 7.4, the name of the example product and the marker lines of the prompt are not in the 15 stories.

## 1. The closed lists

### 1.1 The four fields

| Field of `ThreatAgentMapping` | Name in the thesis | Values |
|---|---|---|
| `category` (text) | agent category | List A: 8 strings |
| `attack_vector` (text) | access route | List B: 4 strings |
| `complexity_capability` (text) | model-assigned capability level (three levels) | List C: 3 strings |
| `relevance_ranking` (whole number) | relevance rank (ordinal, not calibrated, not a probability) | 1, 2, 3, 4, 5 |

An entry is a JSON object with exactly these four field names. Each accepted entry loads into `ThreatAgentMapping` without change. The registered parser `_parse_threat_mapping` is never used.

CHOICE 1: an entry has no free-text field. Reasons: the plan and the safe wording say "four fields from closed lists". The entry is then equal to the registered class. Each origin in the rated sample has the same form, so the form cannot show the origin. Free text can hold invented names that no check sees.

### 1.2 The exact strings and definitions

This is the full text of `data/threat_prompts/closed_lists.txt`. The prompts, the rules page for the raters and section 17 use this text without change.

```
List A: agent category (field "category")
- external_individual: one person outside the organisation that runs the system. The person has no account, or an ordinary account that anyone can get.
- external_group: a group of persons outside the organisation that work together, for example a criminal group or an activist group.
- external_organization: a different organisation that has a connection to the system, for example a partner, a supplier, a customer organisation, a competitor or the operator of a connected service.
- nation_state: a government or an agency of a state.
- trusted_insider: a person to whom the organisation gave ordinary access, for example an employee, a team member or a moderator, without administration rights for this feature.
- privileged_insider: a person with administration or operator rights for this feature.
- accidental_actor: a user or an administrator who causes harm by mistake, without intent.
- other: none of the seven values above fits.

List B: access route (field "attack_vector")
- network: the agent acts from a remote place, over the internet or a different network that reaches the system.
- adjacent: the agent must be on the same local network or the same shared network segment as the system.
- local: the agent acts on the machine itself, with a local account or a shell on the server or the device, or through a user who opens or runs something on the device of that user.
- physical: the agent must touch the hardware, for example the server, the device of a user or a security key.

List C: capability level (field "complexity_capability")
- low: uses public tools and known methods. Needs no special knowledge of the product.
- intermediate: writes or changes tools. Knows the product or its protocols well. Can combine two weaknesses.
- advanced: develops new attack methods. Has much time and large resources.
For the category accidental_actor, write low: a mistake needs no capability.

Relevance rank (field "relevance_ranking"): a whole number from 1 to 5. 5 means that this agent is among the most relevant for this user story. 1 means that the agent is possible, but the least relevant. The rank compares the entries of one list.
```

The code holds the same values as constants: `LIST_A` (8 strings, in this order), `LIST_B` (4), `LIST_C` (3), `RANKS = (1, 2, 3, 4, 5)`. A test compares the constants with the lines of the file that start with "- ".

### 1.3 Where the lists come from

| List value | Source entry (to be verified, see 1.5) |
|---|---|
| `external_individual` | NIST SP 800-30 Rev. 1, Table D-2: adversarial, individual, outsider |
| `external_group` | adversarial, group: ad hoc, established |
| `external_organization` | adversarial, organization: competitor, supplier, partner, customer |
| `nation_state` | adversarial, nation-state |
| `trusted_insider` | adversarial, individual: insider, trusted insider |
| `privileged_insider` | adversarial, individual: privileged insider |
| `accidental_actor` | accidental: user, privileged user or administrator |
| `other` | no source: it measures a misfit |
| `network`, `adjacent`, `local`, `physical` | the four values of the CVSS base metric Attack Vector |
| `low`, `intermediate`, `advanced` | the hint in the registered class `ThreatAgentMapping`. No standard. |

- CHOICE 2: seven values plus `other`. Reason: the design that the judges chose has eight values. NIST has four kinds of insider and outsider and four kinds of organisation. A local model of this size chooses with less error from a short list.
- CHOICE 3: the structural and environmental threat sources of NIST are not used. Reason: they are not persons or organisations. If fact N7 of 1.5 is confirmed, the thesis names them with the words of N7. If not, it writes only "the sources that are not persons or organisations".
- CHOICE 4: the definitions are short texts of this thesis, adapted to a web application. They are not quotes of a standard.
- CHOICE 5: the capability level has three levels with the names of the registered class. The thesis claims no mapping to the five levels of NIST Table D-3 and no relation to the CVSS metric Attack Complexity. For `accidental_actor` the level is `low` by rule. Reasons: a mapping is one more claim to defend, and no check needs it. A mistake needs no capability, and the definition of `advanced` does not fit a mistake.
- CHOICE 6: the prompts name no standard. Reason: the prompt files can then be committed before the check of the sources ends, and the model output cannot depend on a name.

### 1.4 The names in the thesis

- `category`: "agent category".
- `attack_vector`: "access route". If the sources are verified: "The access routes use the four values of the CVSS Attack Vector metric. CVSS uses these values for the path to a vulnerability, not for a property of an agent."
- `complexity_capability`: "model-assigned capability level (three levels)".
- `relevance_ranking`: "relevance rank (ordinal, not calibrated, not a probability)".
- CHOICE 7: the thesis text does not write the word "likelihood" and the words "risk assessment" in a sentence about the step, also not after "not". It writes "not a probability" and "no risk value". Reason: the plan forbids these words for the step, and the pattern BC-40 of `thesis/wording/banned_patterns.json` rejects them, also after "not". The pattern does not change.
- If fact N8 of 1.5 is confirmed: "NIST SP 800-30 uses the term threat source. This thesis uses the term threat agent of its registered plan."

### 1.5 What a second model must verify on the web

A Claude model that did not write the lists opens the two documents before section 17 is committed. It writes `study2_threat/sources_check.json`: for each fact its id, the statement, the address, the date and time, one exact quote, and "confirmed" or "not confirmed". For V4 it writes "no contradiction" or "contradiction".

| Id | Fact |
|---|---|
| N1 | "NIST Special Publication 800-30 Revision 1, Guide for Conducting Risk Assessments" exists. Its date is September 2012. |
| N2 | Its Appendix D has the title "Threat Sources". |
| N3 | Table D-2 is a taxonomy of threat sources with four types: adversarial, accidental, structural, environmental. |
| N4 | Under adversarial, Table D-2 lists: individual (outsider, insider, trusted insider, privileged insider), group (ad hoc, established), organization (competitor, supplier, partner, customer), nation-state. |
| N5 | Under accidental, Table D-2 lists: user, privileged user or administrator. |
| N6 | Table D-3 is a scale for the capability of an adversary with five levels. |
| N7 | Table D-2 lists failures of equipment, of environmental controls and of software as structural sources, and natural or man-made disasters and infrastructure outages as environmental sources. |
| N8 | Table D-2 gives capability, intent and targeting for adversarial sources, and a range of effects for accidental sources. NIST uses the term "threat source". |
| V1 | FIRST publishes the specification document of CVSS version 3.1. |
| V2 | Its base metric Attack Vector has exactly four values: Network, Adjacent, Local, Physical. |
| V3 | The document says that this metric reflects the context by which the exploitation of a vulnerability is possible. So it describes a vulnerability, not an agent. |
| V4 | The definition of each of the four values (one quote for each). The adapted definitions of 1.2 must not contradict them. |
| V5 | CVSS version 4.0 has the same four values of Attack Vector. |
| V6 | Attack Complexity is a different metric with the values Low and High. |

Rules:

- NIST is verified when N1 to N5 are confirmed. CVSS is verified when V1 to V3 are confirmed and V4 says "no contradiction".
- If one of the two is not verified, the note and the thesis name no standard for both lists (plan section 7, condition 4). The fallback wording is: "The agent categories and the access routes are closed lists of this thesis, adapted from common practice in security risk assessment. The thesis names no standard for them." The strings of 1.2 do not change.
- N6, N7, N8, V5 and V6 support side sentences only. If one is not confirmed, the thesis does not write that side sentence.
- CHOICE 8: the cited version of CVSS is 3.1. Reason: the judges name it.

The fixed text of section 17 holds exactly one of these two lines: `Sources: verified by a second model.` or `Sources: not verified. No standard is named.` If the check is not complete at the first commit of section 17, the line is the second one.

## 2. The threat prompt

### 2.1 Parts, in order

The system prompt is the text of `threat_system_prompt.txt`. The user prompt is `threat_user_prompt.txt` with its variables filled. Appendix A gives both texts. The user prompt has these blocks, in this order:

1. The closed lists (`$closed_lists`).
2. One example of the form, for an invented product (fixed text of the file, Appendix D).
3. The system context, between two marker lines (`$system_context`).
4. The stored passages, between two marker lines (`$retrieved_context`).
5. The user story: `$story_id`, `$story_title`, `$story_text`, `$acceptance_criteria`.
6. The task with seven rules.
7. The answer format.

CHOICE 9: the order follows the registered RAG template (examples, system context, documentation, story, task, format). Reason: the models saw this order in Study 2, and the task stays near the answer.

### 2.2 How each variable is filled

| Variable | Value |
|---|---|
| `$closed_lists` | The text of `closed_lists.txt`, without its last line end. |
| `$system_context` | The text of `real_test_cases/<project>/system_context.yaml` after the rule of 2.6, without its last line end. |
| `$retrieved_context` | `retrieval_frozen.json[story_id]["context"]` of the same project and the same model, without change. |
| `$story_id`, `$story_title`, `$story_text` | `id`, `title`, `story` of the story in `stories.json`. |
| `$acceptance_criteria` | One line "- " plus the criterion, for each criterion (the form of the registered builder). |

The script uses `string.Template(...).substitute(...)`. A missing variable is an error. A prompt file with a variable that is not in this table fails check G8. The script reads the prompt files itself. A missing file is an error. There is no built-in default text.

### 2.3 The answer format

The model must answer with one JSON object and no other text:

```
{"threat_mappings": [
  {"category": "<List A>", "attack_vector": "<List B>", "complexity_capability": "<List C>", "relevance_ranking": <1 to 5>}
]}
```

- The object has exactly one field, `threat_mappings`. This is the field name that the registered output format has.
- CHOICE 10: a call must return 3 to 5 entries. Reasons: the rated sample draws 3 entries of each model for a story, so 3 is the lower limit. List A has 7 named values, so a list with 6 or more entries holds most of them and cannot differ between stories.
- No two entries of one list have the same pair. A pair is the two values (`category`, `attack_vector`) of one entry.

### 2.4 The example

- The prompt has one example block. It is for an invented product with the invented name "Lumora". It has an invented user story, three acceptance criteria and an answer with three entries.
- The example block holds invented tokens only. It holds no name of a product of the study, no identifier of a fact sheet and no text of a story. Its answer passes the validator of 4.1. Check G8 and a test verify this.
- CHOICE 11: the example exists, and its entries are chosen so that a copy is visible. Reasons: a model of this size follows a filled example with fewer format errors than a description. The analysis counts the lists whose pairs are equal to the pairs of the example. Appendix D gives the block and the detail of this choice. The public part of this text does not describe the entries, because the author must not be able to guess them.
- The analysis script reads the example entries from the prompt file: the JSON value between the line `ANSWER:` and the next line that starts with `## `. No script holds them as a constant.
- The SHA-256 of `threat_user_prompt.txt` is in section 17. The file holds the free text of the example story, which is not public. So a search over the closed lists cannot find the example entries from this hash.

### 2.5 The generation settings

They are the settings of the registered Study 2 run, as `run_study2b.py` reads them.

| Setting | Value | Source |
|---|---|---|
| base URL | `SecReqGenConfig().llm.base_url` | as `run_study2.py` line 269 |
| temperature | `SecReqGenConfig().llm.temperature` (0.1) | must equal `config.temperature` of the six registered manifests |
| `max_tokens` | `SecReqGenConfig().llm.max_tokens` (4096) | must equal the six manifests |
| `num_ctx` | `config.num_ctx` of the six manifests (16384) | read from the manifests |
| timeout | 900 s | literal in `run_study2.py` line 271. A test reads the line. |
| `structured_output` | `False`, so no `format` field is sent | the same literal |
| `think` | `false` | the request body of `OllamaClient.generate` |
| attempts | 3, with waits of 1 s and 2 s | the defaults `max_retries` and `retry_delay` of `SecurityRequirementsGenerator` |

The script builds `OllamaClient(base_url, model_name, temperature, max_tokens, timeout=900.0, num_ctx, structured_output=False)` and calls `generate(prompt=user, system_prompt=system)`. It does not use `SecurityRequirementsGenerator`. Check G9 compares the values with the six registered manifests. One difference from the registered run: there, a new attempt came only after a JSON fault. Here, a new attempt comes after each invalid answer (section 4).

No seed is sent, as registered. So a repeat can differ from another repeat.

### 2.6 The rules for the Keycloak blocks

The function `remove_blocks(text)` works on the text of the system context. The file on disk does not change.

1. Split the text into lines. Keep the line ends.
2. A top-level field line matches `^[A-Za-z_][A-Za-z0-9_]*:` (it starts in column 0).
3. A block is a top-level field line and each line after it, up to the line before the next top-level field line.
4. Remove each block with the name `threat_model` or `known_vulnerabilities`.
5. Join the other lines. Remove the empty lines at the end. End the text with one line end.

The function returns the cleaned text, the removed lines and the names that it found. It runs for each project. For keycloak it must find each of the two names exactly one time. For mastodon and bitwarden it must find no name. In each other case check G6 fails.

Assertions for each threat prompt, made again just before the call. A failed assertion stops the run before the call:

- A1. The text between the two marker lines of the system context is equal to the cleaned text.
- A2. `yaml.safe_load(cleaned)` is equal to `yaml.safe_load(original)` without the two fields.
- A3. No removed line with 20 or more characters (after `strip`) is in the system prompt or in the user prompt. For keycloak the assertion must compare exactly 20 lines (the list of lines, not a set). With a different number, the assertion fails. For mastodon and bitwarden the record says "not applicable".

### 2.7 A threat call never sees a requirement

- The function `build_threat_prompt(story, system_context_clean, passages)` has no parameter that can hold a requirement. The prompt file has no variable for one.
- A4, an assertion before each threat call: no `title` and no `description` with 20 or more characters (after `strip`) of an arm B requirement of the same project is in the system prompt or in the user prompt. The compared set holds both models and all runs, from the records without error. The assertion fails when the set does not hold the title and the description of each requirement of the 10 arm B, run 1 records of the project (the records of check G5). So an empty set or a wrong field name cannot pass.
- A5. The stored passages of this story and model are in the user prompt exactly one time. They have more than 41 characters, and they are not the fallback string "No relevant security documentation found.".
- Each call record stores the number of lines that A3 compared and the number of strings that A4 compared.
- The size of system prompt plus user prompt is at most 12,000 estimated tokens (bytes divided by 4), as in `run_study2b.py`.

## 3. The link prompt and the control prompt

### 3.1 The units

- A link unit is one (story, generator model) pair: 15 x 2 = 30 units, so 30 link calls.
- The entries of a unit are the list of the generator model for this story, repeat 1.
- The requirements of a unit are the arm B, run 1 requirements that the same generator model made for the same story in Study 2.
- The linker is the other model: `gemma4:26b` links for the entries of `qwen3.8:27b`, and `qwen3.8:27b` links for the entries of `gemma4:26b`.

CHOICE 12: entries and requirements come from the same generator model, and the other model links. Reason: the linker then judges only text that it did not write.

If the threat call of repeat 1 is not accepted, the unit has no entries. The script writes one line with the outcome `skipped_no_entries`. The call is final and is counted.

### 3.2 The inputs

- **Story.** `id`, `title`, `story` and the acceptance criteria, in the form of the threat prompt. Reason: an entry has four values and no text, so the linker needs the feature.
- **Entries.** One line for each entry of the list, in list order, with the labels E1, E2, and so on: `E1: category = external_individual; access route = network; capability level = low; relevance rank = 5`.
- **Requirements.** From `study2/<project>/results/<model_slug>/records.jsonl`: the records with this `story_id`, `arm` "B", `run` 1 and an empty `error`. Take the last one in file order (lock 4.1). Its `requirements`, in their order, get the labels R1, R2, and so on. Each requirement shows its `title` and its `description`.
- **The closed lists**, so that the linker knows each value.

CHOICE 13: a requirement shows `title` and `description` only. Reason: they say what the requirement demands. `source_references` has a form that depends on the arm. The other fields make the prompt long and add nothing to this decision.

CHOICE 14: the labels are R1, R2 by position, not the stored `id`. Reason: a model wrote the stored ids, so they can repeat or be missing.

The link prompt holds no system context and no passages. Appendix A.4 and A.5 give the texts.

### 3.3 The answer format

```
{"links": [{"entry": "E1", "requirements": ["R2", "R4"]}, {"entry": "E2", "requirements": []}]}
```

The object has exactly one field, `links`. The list has exactly one object for each entry. Each object has exactly the fields `entry` and `requirements`. An empty list of requirements is valid.

### 3.4 The control calls

A control call is a link call with one change: the requirement block holds the requirements of a different story of the same project (the same generator model, arm B, run 1). The story, the entries, the linker and each other word of the prompt stay the same. The heading of the block says "Security requirements of the same product" in both calls, so the control prompt holds no false sentence.

The 15 control units are fixed by a public rule. Let `rank(parts) = sha256("20261116|" + parts joined with "|")` as a hexadecimal text. Each part is text in UTF-8. An index is a decimal number with no leading zero. A smaller text comes first.

1. **The control story.** For a project with the stories s0 to s4 in the order of `stories.json`: `shift = 1 + (int(rank("control_shift", project), 16) mod 4)`. The control story of s_i is s_((i + shift) mod 5). So each story is the control story of exactly one other story.
2. **The generator model.** `start = int(rank("control_model"), 16) mod 2`. Number the 15 stories g = 0 to 14 in the order mastodon, keycloak, bitwarden and in the order of `stories.json`. The generator model of the control unit of story g is `MODELS[(start + g) mod 2]`.

Appendix C gives the result: 8 units use the entries of `qwen3.8:27b` (linker `gemma4:26b`) and 7 units use the entries of `gemma4:26b` (linker `qwen3.8:27b`).

- CHOICE 15: the rule uses SHA-256 values, not a random number generator. Reason: the result does not depend on a library version or on the order of the calls, and a second engineer gets the same values by hand.
- CHOICE 16: a cyclic shift. Reason: each story is used one time as a wrong story, so one story with general requirements cannot fill the control.
- CHOICE 17: one control unit for each story, with the models in turn. Reason: the plan fixes 15 control calls, and 8 against 7 is the most even split.

### 3.5 How a link is counted

One (entry label, requirement label) pair in an accepted link answer is one link. For an accepted link or control call c with n_e entries, n_r requirements and n_l different links:

`rate(c) = n_l / (n_e x n_r)`

A call with no link has the rate 0. Section 5.6 uses these rates.

## 4. The strict validator

### 4.1 Rules for the answer of a threat call

The validator never changes a value. It makes no `strip`, no change of case and no number from text. It runs on each attempt, in this order:

1. **Read the JSON.** Remove white space at both ends. If the text is one Markdown code block (a first line of three backticks, with or without the word json, and a last line of three backticks), take the text between the two lines. The rest must be one JSON value: `json.loads` reads the full text. Text before or after the JSON value is an error. A field name that appears two times in one object is an error (`object_pairs_hook`).
2. **Top level.** The value must be an object with exactly one field, `threat_mappings`. Its value must be a list.
3. **Count.** The list must have 3 to 5 elements.
4. **Each entry.** It must be an object. Its field names must be exactly the four names. `category` must be a text that is equal to a value of List A. `attack_vector` must be equal to a value of List B. `complexity_capability` must be equal to a value of List C. `relevance_ranking` must have the Python type `int` (not `bool`, not `float`, not text) and a value from 1 to 5.
5. **Same pair.** An entry with the pair of an earlier valid entry of the same list is invalid.

Reason codes:

| Level | Codes |
|---|---|
| Format (the attempt gives no list) | `empty_response`, `not_json`, `duplicate_field`, `top_level_not_object`, `wrong_top_level_field`, `not_a_list` |
| Count | `count_out_of_range` |
| Entry | `not_an_object`, `missing_field`, `extra_field`, `bad_category`, `bad_attack_vector`, `bad_capability`, `bad_rank`, `duplicate_pair` |

An entry can have more than one code. After a format error no entry is read. After a count error each entry is still read and counted.

An entry with `accidental_actor` and a capability level above `low` is valid for the validator. It breaks rule 7 of the prompt. The structure check counts these entries apart, and the label rule gives them the letter W (Appendix B.1).

### 4.2 Invalid entry, invalid attempt, failed call

- An **invalid entry** has one or more entry codes. It is counted. It is never repaired and never replaced with a default.
- An attempt is **accepted** when it has no format error, no count error and no invalid entry. Each other attempt is **invalid**.
- CHOICE 18: one invalid entry makes the attempt invalid. Reasons: each accepted list is then complete as the model wrote it, so no list has a hole. The rule is one sentence. Each invalid entry of each attempt is still counted.
- A call gets 3 attempts at most. The first accepted attempt gives the list. The wait is 1 s before attempt 2 and 2 s before attempt 3. The prompt is the same in each attempt.
- A call with 3 invalid attempts is **failed**. It has no list. A later start does not send it again.
- An exception of `OllamaClient.generate` is a **transport error**: no connection, an HTTP error, the time limit, or a body that Ollama did not write as JSON. It is not an answer of the model, so it is not an attempt. The script writes the record, then stops at once (9.6).
- CHOICE 19: a call with 3 transport errors, counted over all starts, is final with the outcome **no answer**. It has no list. A call that is failed or has no answer is "not accepted". The structure check gives the number of calls with no answer apart. Reason: without this rule, one call that fails at each start stops the run for ever.
- Each raw answer is stored in its record, also when it is invalid.

### 4.3 Rules for the answer of a link or control call

Step 1 of 4.1 is the same. Then: the object has exactly one field, `links`. Its value is a list. Each element is an object with exactly the fields `entry` and `requirements`. Each entry label of the prompt appears exactly one time, and no other label appears. `requirements` is a list of different requirement labels of the prompt. One fault makes the attempt invalid. The codes are `empty_response`, `not_json`, `duplicate_field`, `top_level_not_object`, `wrong_top_level_field`, `not_a_list`, `bad_link_object`, `unknown_entry`, `missing_entry`, `duplicate_entry`, `unknown_requirement`, `duplicate_requirement`. The attempts, the failed call and the call with no answer follow 4.2.

### 4.4 What the structure check reports

For each model and for both together:

- Threat calls: planned, final, accepted at attempt 1, at attempt 2, at attempt 3, failed, no answer.
- Attempts: the number with each format code, with a count error, and with one or more invalid entries. The number of answers in a code block.
- Entries that were read in all attempts: the total, the valid ones, and the invalid ones for each entry code.
- In the accepted lists: the number of entries, the lists with 3, 4 and 5 entries, the share of entries with `other`, the count of each value of each list, the number of entries with `accidental_actor` and a capability level above `low`, the share of lists in which each rank is equal, and the number of lists whose pairs are equal to the pairs of the prompt example.
- Link and control calls: accepted, failed, no answer, skipped, and the codes.
- The number of starts, and the number of stops for failed calls in a row.
- The largest `prompt_tokens` value, and the number of calls at or above 12,288 (a prompt that the context window could cut).

## 5. The measures

### 5.1 General rules

- m is a model, s a story, r a repeat. L(m, s, r) is the list of the threat call (m, s, r). It exists only if the call was accepted.
- P(L) is the set of the pairs of L. It has 3 to 5 elements.
- For two sets of pairs: `J(A, B) = (number of pairs in both sets) / (number of pairs in one or both sets)`. This is the Jaccard index. The divisor is never zero.
- A mean is the arithmetic mean. A mean of no value is "not defined". A check whose value is not defined fails, and its table row says "not defined".
- Two values closer than 1e-9 count as equal (lock 3.1). So "x is 0.60 or more" means x > 0.60 minus 1e-9.
- Rounding only in the display (lock 3.5). A Jaccard value and a difference of Jaccard values: two decimals (CHOICE 20: the same as kappa, because both are indexes from 0 to 1). A share: the count and the percent with one decimal. p: four decimals. When a rounded value is equal to its rounded limit and the exact value is not equal to the limit, the table shows one more decimal.
- A check with a value for each model passes only when it passes for each of the two models. Check 5 has a value for each linker and passes only when it passes for each of the two linkers. Models are pooled only in check 4 (it compares the two models) and in the four limits of check 6 (the sample of the plan is one sample; 7.9 adds a reading for each model).
- **Keycloak apart.** Each of checks 2 to 5 gives three rows: all 15 stories, the 5 Keycloak stories, and the 10 stories of Mastodon and Bitwarden. The decision uses the row with all 15 stories. A sub-row holds values and counts only. It has no PASS or FAIL and no p-value (CHOICE 21). The values are: check 2: W_bar. Check 3: W_bar, B_bar, D_bar and the counts of positive, zero and negative D. Check 4: X_bar, and X_bar minus XB_bar. Check 5: T_l, C_l and the number of usable units, for each linker. One fixed sentence is added when the value of the row of 10 stories is on the other side of its limit than the value of the row of 15 stories: "Without Keycloak, <measure> of <model> is <value> (limit: <limit>)." The limits are 0.60 (W_bar), 0.15 (D_bar), 0.60 (X_bar), 0.15 (X_bar minus XB_bar) and one half of T_l (C_l). For check 5 the comparison needs 3 or more usable units of that linker outside Keycloak. With fewer, the row says "not measured without Keycloak". Reasons: the Keycloak system context had hand-written threat blocks. They are removed from the threat prompt. But the registered Keycloak requirements, which the link calls read, were written with these blocks in the prompt. A row of 5 stories cannot pass a test, and a row of 10 control units cannot meet a limit that was set for 15.
- Each threshold below is a convention that this specification sets before the first small run. No threshold comes from a result of Study 2 or from the literature. The thesis says so, and it gives the raw values so that a reader can use a different limit.

### 5.2 Check 1: structure

- Unit: the threat call (45 for each model, 90 in all) and the entry.
- For a model: `a = accepted calls / 45`. `i = invalid entries / entries read`, over all attempts of that model. `o = entries with "other" / entries`, in its accepted lists.
- PASS for a model: a is 0.90 or more (41 of 45), and i is 0.10 or less, and o is 0.10 or less.
- A model with 5 or more threat calls that are not accepted cannot reach 41 of 45. Check 1 is then FAIL for that model, also when the run is not complete.
- Edge cases: a call that is not accepted lowers a. An attempt with a format error adds no entry to i. If no entry was read, i is "not defined". If the model has no accepted list, o is "not defined". In both cases the check fails.
- Why these limits (CHOICE 22): a step that fails more than one time in ten cannot be a pipeline stage without a person. More than one entry in ten with `other` means that List A does not fit.
- No test.
- Consequence: if check 1 passes for a model, at most 4 of its calls are not accepted, so at most 2 stories have fewer than 2 accepted repeats.

### 5.3 Check 2: stability across the three repeats

- Unit: the story, for each model (15 for each model).
- `W(m, s)` = the mean of J(P(L(m, s, r)), P(L(m, s, r'))) over the pairs of repeats r < r' with both lists. Three lists give 3 values. Two lists give 1 value. With one list or no list, W(m, s) is not defined: the story leaves checks 2 and 3 for that model and is counted.
- `W_bar(m)` = the mean of W(m, s) over the stories with a value.
- PASS for a model: W_bar(m) is 0.60 or more.
- Why 0.60 (CHOICE 23): two lists of four entries that share three pairs have J = 3 / 5 = 0.60.
- Reported beside it: the median, the lowest and the highest W(m, s), the number of stories with 3, 2 and fewer accepted repeats, and the number of stories with W = 1.
- No test.
- The check compares only the agent category and the access route. It does not use the capability level or the rank. Section 5.8 gives the agreement of these two fields as a description, and 8.2 puts it beside each outcome sentence.
- The thesis must say that the repeats ran at the registered temperature of 0.1. At this temperature repeats are near each other by design, so this check is weak.

### 5.4 Check 3: story fit

- Unit: the story, for each model (15 for each model).
- `B(m, s)` = the mean of J(P(a), P(b)) over each list a of story s and each list b of each other story of the same project, for the same model (36 values with all calls accepted). A story with one accepted list still gives that list to the B of the other stories.
- `D(m, s) = W(m, s) - B(m, s)`, where both are defined. `D_bar(m)` = the mean over the stories with a value.
- The test: `stats.wilcoxon_exact` (lock section 3) on the D(m, s) values of one model. Two models give two tests, so each must pass 0.025.
- PASS for a model: D_bar(m) is 0.15 or more, and p is below 0.025.
- Why 0.15 (CHOICE 24): with lists of four entries, three shared pairs give 0.60 and two shared pairs give 0.33. The limit is about half of that step of 0.27.
- Reported beside it: W_bar, B_bar and D_bar together, the counts of positive, zero and negative D values, `n_used`, `p_min`, d_z (`stats.cohen_dz`), and for repeat 1 of each model the number of pairs of stories of one product with equal lists (30 pairs).
- If each list of a model is the same for each story, each D is 0, p is 1 and the check fails. This is the failure that the plan names: "one generic list for each story".
- Fixed sentence of the thesis: "Check 3 shows that the lists change with the story and its passages. It does not show that a change is right. Only the rated sample looks at that." Reason: at temperature 0.1, W is near 1, so D is about 1 minus B. The check then passes when the lists of two stories of a product are not almost the same.
- The B values of the stories of one project use the same lists, so the 15 differences are not independent. The test is a guard, not a precise error rate. Each p of check 3 carries the words "a guard: the 15 differences are not independent".
- Check 3 is read only when check 2 passed (8.1).

**The dated line of the lock (CHOICE 25).** Lock section 9 asks section 17 to fix the measure and the threshold for story fit, and it says that the two sentences stay as written. Lock point 1.3 calls a method that the lock does not name "exploratory". So one dated line goes into section 12 of the lock, in a commit before the first small run:

> <date of the commit> (the commit gives the time), before the first small run of the threat agent mapping step and before any threat entry exists. Section 9. (a) Each measure, each limit and the verdict rule of the threat agent mapping step are those of the fixed text of lab notebook section 17. The SHA-256 of that text is <64 hexadecimal characters>. They are fixed before any threat entry exists, so they are not exploratory. (b) The story-fit check uses the test of section 3. For each model: the 15 stories, and the paired difference D = W minus B of section 17 (the agreement inside a story minus the agreement with the other stories of the same project). This pool of three projects is fixed before the data exist. Two tests, so each must pass 0.025. No other test is made for this step. (c) Section 17 fixes one more sentence for each outcome in which neither of the two sentences of section 9 is true: the run was cut, the structure check failed, the lists were not stable, too many rated entries were wrong, the sample was not rated. Each of these outcomes is not a pass. It gets the same place and weight as the two sentences. The two sentences stay as written. One sentence after the pass sentence gives the temperature of the run. Reason: section 9 asks section 17 to fix the measures, the thresholds and the checks that the pass sentence needs; point 1.3 would call a method that this file does not name exploratory; and in these outcomes the failure sentence is false. No result was read to make this choice.

Check G17 reads this line at each start, also at the start of a small run. Without the line, or with a different hash, the start is refused. So no entry can exist before the limits are fixed in a commit. A sign-count rule with no test was not chosen: the exact test is the one test of the lock, the author learns it in Module 3, and the lock line is necessary in each case, because of part (c).

### 5.5 Check 4: model agreement

- Unit: the story (15).
- `X(s)` = the mean of J(P(a), P(b)) over each list a of `qwen3.8:27b` for s and each list b of `gemma4:26b` for s (9 values at most).
- `XB(s)` = the mean of J(P(a), P(b)) over each list a of one model for s and each list b of the other model for each other story of the same project, in both directions.
- `X_bar` and `XB_bar` are the means over the stories where both are defined.
- The check has two fixed readings (CHOICE 26). Reading (a): X_bar is below 0.60, the limit of check 2. Reading (b): X_bar minus XB_bar is below 0.15, the limit of check 3. The check passes when (a) and (b) do not apply.
- This check does not enter the pass sentence. The text adds, for (a): "The two models gave different lists for the same story." For (b): "The two models did not agree more on the same story than on different stories of the same product." In both cases it adds: "Each model got its own stored passages, so a difference can come from the model or from the passages."
- Reason for two readings: with one generic list for each story, X is 1 and XB is 1. Then (b) applies and (a) does not, and the sentence of (a) would be false.
- Reported beside it: X_bar next to W_bar of each model.
- No test.

### 5.6 Check 5: link control

- Unit: the control unit (15). Each has one true link call and one control call with the same entries and the same linker. The linker `gemma4:26b` has 8 units, and the linker `qwen3.8:27b` has 7 (Appendix C).
- A unit is usable when both calls were accepted.
- For a linker l: `T_l` = the mean of rate(true call) over its usable units. `C_l` = the mean of rate(control call) over the same units.
- PASS for a linker: 6 or more of its units are usable, T_l is above 0, and C_l is at most one half of T_l. Check 5 passes only when each of the two linkers passes.
- FAIL means: the links are not reported as a result. The thesis gives T_l and C_l of each linker and names the linker that did not pass.
- Edge cases: a call that is failed, has no answer or is skipped makes its unit not usable. With fewer than 6 usable units a linker is "not measurable", and the check fails. With T_l equal to 0 the check fails.
- CHOICE 27: the rule compares the same 15 lists with the right and with the wrong requirements, it uses the mean of the rates of the calls, and it has a value for each linker. Reasons: only the requirements differ between the two calls of a unit. A rate for each call gives each story the same weight. A pooled value can hide a linker that links everything behind a linker that does not.
- CHOICE 28: 6 usable units for each linker, and no report of the links of one linker alone. Reasons: 6 and 6 keep the old limit of 12 of 15 units. If each linker passes, the pooled values of the plan pass too, so the rule is not weaker than the plan.
- The one-half limit comes from the plan. No test.
- Descriptions beside it: T and C over all usable units together; the mean rate of the 30 true link calls for each linker; the share of entries and the share of requirements with one or more links; the share of accepted true link calls in which each entry got the same set of requirements (an empty set counts). If this share is above one half for a linker, the text adds: "In most lists the linker gave each entry the same requirements. The links do not separate the entries." Here "most" means more than one half.
- The control has two limits, and the thesis states both. A requirement of a different story of the same product can address an entry: this makes the control harder to pass. The linker reads the story, so it can see from the topic that the requirements belong to a different feature: this makes the control easier to pass. The control shows only that the linker does not link each requirement to each entry. With 7 or 8 units for each linker, a ratio near one half can fall on each side by chance.

### 5.7 Check 6: the rated sample

Section 7 defines it. Unit: the entry, inside 9 stories (6 in the short form).

### 5.8 Descriptions with no threshold

- For each model, over each pair of repeats of a story with both lists, and each pair (category, access route) that both lists hold: the number y of these shared pairs, the number x with the same capability level, and the number z with the same rank. The thesis writes "x of y" and "z of y" (8.2).
- The table of the counts of each value of each list, for each model and project.
- The share of lists in which each rank is equal. If it is above one half, the thesis says: "In most lists the rank gave no order."
- The number of lists that are equal to the prompt example.
- The number of entries with `accidental_actor` and a capability level above `low`.

CHOICE 29: no roll-up for each project is built. Reason: the plan does not name it, and a profile of a product invites the question about a risk value.

### 5.9 Where a test is made and where no test is made

Only check 3 has a test: the exact Wilcoxon test of lock section 3, one for each model, 15 stories, level 0.025 (the dated line of 5.4 names it). Checks 1, 2, 4 and 5 have limits and no test. Check 6 has no test: lock section 9 names 7.4, 7.5 and 7.7 only, the entries of one story are not independent, and the sample was not sized for a test. No pooled or exploratory p-value enters the verdict. No sub-row has a p-value.

### 5.10 A run that is not complete

- Check 1 of a model is FAIL as soon as 5 of its threat calls are final and not accepted. In each other case it needs each of its 45 threat calls to be final. If not, it is "not measured (the run stopped)" for that model.
- Checks 2 and 3 of a model need each of its 45 threat calls to be final. If not, they are "not measured (the run stopped)".
- Check 4 needs each of the 90 threat calls to be final. Check 5 needs each link call and each control call to be final. Check 6 needs each of the 90 threat calls to be final, because the sample is drawn from repeat 1 of both models.
- A run that stopped is reported as such (8.1, outcome C).

## 6. The generic table

- **What it is.** A fixed list of 6 entries in the form of 1.1. It is the checklist that the model must beat. It is the same for each story and each project.
- **Project-neutral.** The drafter gets only the text of `closed_lists.txt` and the instruction below: no project name, no story, no system context, no passage and no model output.
- **Who drafts it.** A new Claude model session with no file access (Sonnet). Instruction:

```
You write a short checklist of threat agents for a web application. You do not know the product or the feature. The checklist must be useful for any web application that has user accounts and that people reach over the internet.
Write exactly 6 entries. Each entry has four fields: category, attack_vector, complexity_capability, relevance_ranking. Use only the values of the closed lists below. Do not use the category "other". No two entries may have the same category together with the same attack_vector. Choose the 6 entries that a careful security engineer would put first on such a checklist. Give each entry the rank that it has for a typical feature of such an application.
<the text of closed_lists.txt>
Answer with one JSON object of the form {"rows": [ ... ]} and no other text.
```

- **Who checks it.** A second Claude model session with no file access (Opus) gets the same instruction and the draft. For each row it answers two questions with yes or no and a reason: "Is this a common and plausible entry for most features of such an application?" and "Would a careful engineer replace it with a more typical entry?". After a "no" to the first question or a "yes" to the second, the drafter gets the reason and writes one new draft, and the checker reads it again. There are two rounds at most. The table is the last draft that passes the machine rules. The record keeps each objection that is still open. The aim is a strong checklist: a weak table would make the comparison unfair.
- **Who never changes a row.** No model that has read a story, a system context, a stored passage, a model output or a design file writes or changes a row. The orchestrating model only starts the two sessions, passes their texts and adds the nonce.
- **Machine rules.** Exactly 6 rows. Each row passes the entry rules of 4.1 (step 4). No row has `other`. No two rows have the same pair. A row with `accidental_actor` has the level `low`. After a broken rule, the drafter gets the name of the rule and writes again.
- **Files.** `rating/key_do_not_open/generic_table.json` has the form `{"nonce": "<64 hexadecimal characters>", "rows": [...]}`, with a nonce from `secrets.token_hex(32)`. `generic_table_record.json` holds the two model names, the date, the instruction, each draft and each answer of the checker.
- **Hash.** The SHA-256 of the bytes of `generic_table.json` goes into the fixed text of section 17. With the nonce, a search cannot find the rows from this hash. The file is committed before the first small run, so before any output exists (check G16).
- **Why the author must not see it.** An entry has only four values. If he knows the 6 rows, he sees on his sheet which entries come from the table. He approves the way it was made and its hash. After his ratings are locked he reads the table, and the thesis prints it in an appendix.
- CHOICE 30: 6 rows (the judges), drafted by Sonnet and checked by Opus (plan section 15), with no decision of the orchestrating model about a row, with a nonce, and with no author approval of the rows (the fixed fact of the blind rating wins over the judge who asked for his approval).

## 7. The rated sample

### 7.1 Which stories

- For each project, sort its 5 stories by `rank("sample_story", story_id)`. This rule uses the public seed.
- A story is eligible when both models have an accepted list of repeat 1 for it.
- The first 3 eligible stories of each project are the sample: 9 stories. The first 2 of each project are Part A (6 stories). The third is Part B (3 stories).
- If a project has only 2 eligible stories, the sample has no Part B story of that project. The builder writes the number of stories.
- If a project has fewer than 2 eligible stories, check 6 is not done (7.7).
- Appendix C gives the order for the case that each story is eligible.
- CHOICE 31: the sample uses repeat 1 only, and Part A is a part of the full sample. Reasons: the link step also uses repeat 1. The short form of 48 entries is then the first part of the sheet, and the sample does not change after the run.

### 7.2 Which entries

CHOICE 32: each draw inside a story block uses the secret sample salt, not the public seed. Let `rank_secret(parts) = sha256(salt + "|" + parts joined with "|")`, with the parts written as in 3.4. The salt is the 64 hexadecimal characters of `rating/key_do_not_open/sample_salt.txt`. It is made with `secrets.token_hex(32)` at build step 4 and committed with the generic table before the first small run. The fixed text of section 17 holds the SHA-256 of the file, not the value. Reasons: with the public seed, a few lines of code give the item number of each control entry from this text alone, so the rating is blind only by promise. The salt is fixed before an entry exists, so nobody can choose a sample after the run. After the key is opened, `score` writes the salt into the result file, so a second engineer can make the sample again. The choice of the stories (7.1) and their order on the sheet stay public, because they show no origin.

The sheet order of the stories is: the stories of Part A sorted by `rank("sheet_story_order", story_id)`, then the stories of Part B sorted in the same way (public seed). Position i is 0 for the first story.

For the story at position i:

1. **Model entries (6).** For each model: the 3 entries of its repeat 1 list with the smallest `rank_secret("sample_entry", story_id, model, index)`. The index is the position in the list, from 0. The slots `q0`, `q1`, `q2` are the three chosen entries of `qwen3.8:27b` in the order of their rank value, smallest first. The same rule gives `g0`, `g1`, `g2` for `gemma4:26b`.
2. **Generic entry (1), slot `t`.** Give the 6 rows of the table the numbers 1 to 6 in file order. Sort them by `rank_secret("table_row", number)`. The stories at positions 0 to 5 get the rows in this order. The stories at positions 6 to 8 get the first three rows of the order `rank_secret("table_row_b", number)`. In the short form each row is used one time. CHOICE 33: the rows are given in a drawn order, not in file order. Reason: in file order, the rows that the drafter wrote first would get double weight in the full form.
3. **Entry of a different story (1), slot `o`.** The donor model is `MODELS[i mod 2]`. The donor story is the story with the smallest `rank_secret("other_story", story_id, donor_id)` among the other 4 stories of the project with an accepted repeat 1 list of the donor model. The entry is the one with the smallest `rank_secret("other_entry", story_id, donor_id, model, index)` in that list. If no other story has a list of the donor model, the other model is the donor model. If that fails too, the block has 7 items, and the builder writes it.

Each draw is independent. The builder never removes or prefers an entry because it is equal to a different entry of the block: a rule that looks at the content of the model output can make the comparison unfair. The scoring reports the number of rows that are equal to a different row of their block.

### 7.3 The order and the item numbers

Inside a story block, the 8 entries are sorted by `rank_secret("sheet_entry_order", story_id, slot)`. The slots are `q0`, `q1`, `q2`, `g0`, `g1`, `g2`, `t`, `o`. The items get the numbers R01 to R72 in sheet order (R01 to R48 in the short form). CHOICE 34: the form R00, because the answer reader of the review rater script reads this form without change.

No file outside `key_do_not_open/` holds the salt. Appendix C has no test value for a draw with the real salt. The tests use an invented salt.

### 7.4 What the sheet shows and what it hides

`sheet.json` has this form. `threat_sheet.md` shows the same content.

```
{"form": 72, "stories": [{"story_id": "...", "part": "A", "story_block": "...",
  "items": [{"item": "R01", "text": "Agent category: ...\nAccess route: ...\nCapability level: ...\nRelevance rank: ..."}]}]}
```

- **A story block shows:** the product line ("Product: <name>. <description>", from the fields `name` and `description` of the first top-level block of the system context, read with `yaml.safe_load`), the story id and title, the story sentence, the numbered acceptance criteria, and a grid of 8 rows: item, agent category, access route, capability level, relevance rank.
- **The sheet hides:** the generator model, the repeat, the origin (model, generic table or different story), the donor story, the row number of the table, the position of an entry in its list, each count and each result of the run, the system context, the passages and the requirements.
- The builder checks its own output: `sheet.json` and `threat_sheet.md` hold none of the words `qwen`, `gemma`, `generic`, `table`, `origin`, `repeat`, `donor`, and they hold no salt, no nonce and no hash of a key file. The check does not look at upper and lower case.
- After the build and before the author opens the sheet, a second Claude model reads the builder code and `sheet.json` and looks for a cue to the origin. It writes its answer into `rating/key_do_not_open/sheet_review.md`, because its text can name items and origins. If it finds a cue, the sheet is not used. The cue is removed, the sheet is built again with the same salt, and a dated line in the records part says so.

### 7.5 The three labels

The labels are S (specific and plausible), G (generic) and W (wrong). Appendix B.1 gives their full meaning and the one-page rule text, `threat_rules.md`. Its sections 1 to 6 are the same text for the author and for the AI raters.

CHOICE 35: the letters S, G, W. Reason: they are the first letters of the three words of the plan, and W cannot be confused with the letter U of the review.

CHOICE 36: three points of the label rule are closed in advance. (a) The role in the first words of a story is not enough for S. Reason: each of the 15 stories names a role, and a model can map this role to a category with no other reason. The fixed table cannot do this, so this one case could decide limit 6a. (b) The capability level changes the letter in one case only: a level above `low` for `accidental_actor` gives W. (c) The rank never changes the letter. Reason for (b) and (c): the words "clearly contradicts" gave no closed list of cases, and a rule about a rank that is too high would read the rank as a probability.

### 7.6 The files

| File in `study2_threat/rating/` | Content |
|---|---|
| `threat_rules.md` | The rule page (Appendix B.1). Written at build step 1. Its hash is in the fixed text of section 17. |
| `ai_rater_prompt_threat.md` | The instruction text for the AI raters (Appendix B.3). Written at build step 1. Its hash is in the fixed text. |
| `labels_threat_george.csv` | The answer file: `item,label,note`, one row for each item, the label empty. |
| `manifest.json` | The form (72 or 48), the public seed, the counts, and the SHA-256 of the sheet, the rules, the instruction text and the tools. No salt and no hash of a key file. |
| `locks.json` | The lock record, in the form that `score_study2_review.py` writes: an object `locks` with one entry for each file (`file`, `part`, `sha256`, `locked_at_utc`, `rows`), and the time of the key opening (`key_opened_at_utc`). |
| `key_do_not_open/threat_key.json` | For each item: origin (`model`, `table` or `other_story`), model, story, repeat, index or row, slot. |
| `key_do_not_open/manifest_private.json` | The SHA-256 of each key file. |

### 7.7 The lock and scoring steps

1. The author reads `threat_rules.md` and rates each item in `labels_threat_george.csv`. Each item needs exactly one of S, G, W. X is not permitted in the human file.
2. `analyze_threat_mapping.py lock labels_threat_george.csv` checks the file and writes its SHA-256 and the UTC time into `locks.json`. The AI commits the file and `locks.json`, and writes the hash and the time as a dated line in the records part of section 17.
3. If the link sheet is used (7.11): the builder writes it only after step 2. The author rates it. `lock labels_links_george.csv` and a commit follow.
4. The AI raters run only after step 2: Gemini 4 Argon and GPT, two runs each, one call for each story block, with the sheet and the rules in the message and no file access. The procedure is `study2/review_v2/ai_rater_procedure.md`, with four changes: the part is "threat", the letters are S, G, W, the message is the text of `ai_rater_prompt_threat.md`, and no call is open at or after the freeze (10.3). Run 1 is the label of record. Run 2 only gives self-agreement. An answer with no valid letter for an item gives X.
5. Each of the four AI files is locked: `labels_threat_gemini_run1.csv`, `labels_threat_gemini_run2.csv`, `labels_threat_gpt_run1.csv`, `labels_threat_gpt_run2.csv`. An AI file cannot be locked before the human file.
6. `analyze_threat_mapping.py score` needs each file locked and not changed, and `sheet.json` equal to the hash in `manifest.json`. It writes the time of the opening into `locks.json`. Then it opens the sample key and checks it against `manifest_private.json`. The key is opened one time.
7. No rater runs again to get a different label. No label changes after its lock.

**The last time for the human labels (CHOICE 37).** The author locks his file before Wednesday 18 November 2026, 09:00 (Europe/Athens). `lock` refuses the human file at or after this time. Reasons: the plan puts the rating on Day 3 and freezes the numbers file on Day 4 in the morning. Without a last time, the author could rate after he heard a result of the run.

**Check 6 is not done** in each of these cases: a threat call of the registered run is not final, so there is no sheet; a project has fewer than 2 eligible stories; the author did not rate each item of Part A before the last time. Then a dated line `Check 6: not done.` goes into the records part. After that line no human file is locked, and the scoring runs with the option `--not-rated`.

**The AI raters must end before the freeze** (Tuesday 22:00). Fallback, fixed in advance: if the four AI files are not locked at that time, or if the wrapper was cut (section 14), the thesis reports "one human rater" for the sample, the agreement is "not delivered", and limit 6d is not used. A dated line `AI raters: not delivered.` goes into the records part, and the scoring runs with the option `--no-ai-raters`. AI labels that exist at that time are not used. If the author answered no to question 5 of 12.2, there is no such fallback: check 6 is then not done (12.3).

### 7.8 What the scoring computes

All statistics come from `thesis/numbers/stats.py`.

- For each origin (model entries, table entries, entries of a different story) and for each of the two generator models: the count and the share of S, G and W under the human labels.
- `S_model` = the share of S among the model entries (54, or 36). `S_table` = the share of S among the table entries (9, or 6). `S_other` = the share of S among the entries of a different story (9, or 6). `W_model` = the share of W among the model entries. S_table and S_other are shown with their counts and their exact 95% intervals (`stats.clopper_pearson`), as a description.
- A table with one row for each story: the number of S among its 6 model entries, the label of its table entry, the label of its entry of a different story.
- The majority label (lock 7.7): the letter that 2 or 3 of the three labels of record give. An item with fewer than two equal valid labels has no majority and leaves the majority rows. X is never a label.
- Agreement (lock 7.7), on the items where both labels are valid: for each pair (author and Gemini, author and GPT, Gemini and GPT) the raw agreement, Cohen's kappa, its bootstrap interval (10,000 resamples, seed 20261114) and its Landis and Koch band. The same for run 1 against run 2 of each AI rater. Fleiss' kappa for the three raters of record. The number of X for each AI file.
- Agreement with no common valid item is "not defined". The scoring does not call `stats.cohen_kappa` with empty lists, because that function raises an error.

### 7.9 The limits of check 6

Check 6 has four limits. It passes when each of them holds. The verdict table of 8.1 reads them one by one.

- 6a. Under the human labels, S_model minus S_table is 0.20 or more.
- 6b. Under the human labels, S_model minus S_other is 0.20 or more.
- 6c. Under the human labels, W_model is 0.20 or less.
- 6d. Under the majority labels, S_model is above S_table and above S_other. If one of these three shares has no item with a majority label, 6d fails.

Reasons (CHOICE 38):

- 6a is the claim of the pass sentence: "more specific to the story than a generic table".
- 6b is the question of check 3, answered by raters: an entry of a different story must not look as specific as an entry of the right story.
- 6c: a list with many wrong entries is not "specific and plausible". The value 0.20 comes from the design that the judges chose: it asked that 0.80 of the entries are plausible.
- 6d: the direction must not depend on one rater. Lock 11.3 uses the majority labels in the same way.
- 0.20 in 6a and 6b: one table entry is 1 of 9, which is 11.1 points. So 0.20 needs a difference of about two entries in nine.

What the sample can show, as a fixed text of section 17 and of the thesis: "The sample has 9 entries of the generic table and 9 entries of a different story (6 and 6 in the short form). Binomial arithmetic with independent entries gives these values. If there is no true difference, limits 6a and 6b pass together by chance in about 3 of 100 samples at most (5 of 100 in the short form). If the true difference is 20 points, they pass in about 1 of 3 samples. If it is 40 points, they pass in about 4 of 5 samples (about 3 of 4 in the short form). Entries of one story are not independent, so the true values are less exact. A failure of check 6 is not proof that the lists are generic, and a pass can come by chance."

Fixed additions:

- For each model, the scoring computes S of its 27 model entries (18 in the short form) minus S_table. If the value of a model is below 0.20, the text adds: "In the rated sample, the entries of <model> were not rated as more specific than the generic table." This addition does not change the outcome.
- If kappa of the author with Gemini and kappa of the author with GPT are both 0.40 or less: "The raters agreed only to a small degree, so the result of the rated sample is indicative." A kappa that is not defined counts as 0.40 or less. Reason for 0.40: it is the upper end of the band "fair" of Landis and Koch, as `stats.landis_koch` gives it.
- The rows for the entries of `gemma4:26b` and of `qwen3.8:27b` are always shown apart, because Gemini and Gemma come from one company.

### 7.10 The short form (cut-list item 1)

- The sample is Part A: 6 stories, 48 entries (36 model entries, 6 table entries, 6 entries of a different story). The limits of 7.9 stay.
- The author does not rate links. The link sheet is not built.
- The AI raters get the 6 story blocks of Part A.
- At the approval, the records part of section 17 gets exactly one of the lines `Sample form: 72 entries.` or `Sample form: 48 entries.` A later dated line, written before the builder runs `entries`, can change the form from 72 to 48. It can never change it from 48 to 72. The builder refuses a `--form` that differs from the last form line, and it writes the form into `manifest.json`.
- If the author starts the form of 72 and stops after the last item of Part A and before the last item of Part B: one dated line in the records part changes the form to 48. `lock labels_threat_george.csv --form 48` keeps the rows of Part A, moves the rows of Part B that have a label into `labels_threat_george_part_b_not_used.csv`, locks both files and records the form 48 in `locks.json`. The unused labels are counted, not scored. The wrapper and the scoring read the form from `locks.json`.
- If the author stops before the last item of Part A, check 6 is not done (7.7).

### 7.11 The optional sheet for the links (only in the full form)

The link sheet is built only when the last link sheet line of the records part of section 17 is `Link sheet: yes.` and the form is 72. It is the first part that the build cuts (section 14). Each draw uses `rank_secret`.

- **Pairs.** 30 pairs of one entry and one requirement: 24 true pairs and 6 control pairs. With fewer than 12 true pairs or fewer than 3 control pairs in all, the sheet is not built.
- **True pairs.** 12 for each generator model. Sort the stories with one or more links by `rank_secret("link_story", model, story_id)`. In round k (k = 1, 2, and so on), take from each story in this order its k-th link in the order of `rank_secret("link_pair", model, story_id, entry_label, requirement_label)`. Stop at 12, or when each link is taken.
- **Control pairs.** 3 for each generator model. Sort the control units of the model with an accepted control call by `rank_secret("link_control_unit", model, story_id)` and take the first 3. From each, take the pair with the smallest `rank_secret("link_control_pair", model, story_id, entry_label, requirement_label)` among all pairs of its entries and the requirements of its control story. The pair does not need a link of the linker.
- **The sheet.** `link_sheet.md` groups the pairs by the story of the entry. Inside a group the order is `rank_secret("link_item_order", model, story_id, entry_label, requirement_label)`. Each pair shows the story block, the entry and the requirement (title and description). The items are L01 to L30. The sheet does not show the generator model, the linker or the story of the requirement, and it does not mark the control pairs. `key_do_not_open/link_key.json` holds this.
- **What the sheet cannot hide.** A control pair shows a requirement of a different feature next to the story, so the reader can see some control pairs from the topic. The share of Y or P on the control pairs is then a check of the rater: it shows if the rater says yes to each pair. The thesis reports it with these words and does not say that the control pairs were hidden.
- **Labels** (`link_rules.md`, Appendix B.2): Y, P and N.
- **Thresholds** (the judges): the share of Y or P is 0.60 or more on the true pairs (15 of 24), and 0.20 or less on the control pairs (1 of 6 at most).
- **Raters.** The author only. Decision 13 and plan section 15 name the threat entries only, so Gemini and GPT do not rate links.
- **Use.** The result is reported beside check 5 as "one human rater". If the limit for the true pairs fails: "The author judged fewer than 0.60 of the sampled links as correct or partly correct. The links are model output, not a checked result." If the limit for the control pairs fails: "The author judged <n> of <m> pairs with a requirement of a different story as correct or partly correct."

## 8. The verdict rule

### 8.1 The outcome

Use the first row that applies.

| Order | Condition | Outcome |
|---|---|---|
| 1 | No start that began before Tuesday 17 November 2026, 06:00 recorded an answer of a model. | NB: not built |
| 2 | Check 1 is FAIL for one or both models (5.2, 5.10). | N: structure |
| 3 | For one or both models, a threat call is not final. | C: stopped |
| 4 | Check 6 was done, and limit 6a, 6b or 6d fails. | F: failure |
| 5 | Check 2 fails. | U: not stable |
| 6 | Check 3 fails. | F: failure |
| 7 | Check 6 was done, and limit 6c fails. | W: wrong entries |
| 8 | Check 6 was not done. | R: not rated |
| 9 | Checks 1, 2, 3 and 6 pass. | P: pass |

- The pass sentence needs exactly four checks: structure, stability, story fit and the rated sample with each of its limits. Checks 1, 2 and 3 must pass for each of the two models. With the fallback "one human rater", limit 6d is not used.
- Check 4 and check 5 do not enter the pass sentence. They add fixed sentences.
- CHOICE 39: the order of the rows. Reasons: check 3 uses D = W minus B, so lists that are not stable make check 3 fail by arithmetic. Row 5 comes before row 6, so the sentence "a generic list" is not used for lists that change at each repeat. Row 2 comes before row 3, so a model that breaks the format is reported as a structure failure and not as a stop. Row 7 is apart from row 4, because the failure sentence is false when only limit 6c fails: the entries were then rated as more specific than the table.
- The plan gives the reading of row 6: if the lists of one story do not agree more with each other than with the lists of other stories, "the model gave one generic list for each story, and the step fails".

### 8.2 The wording of each outcome

| Outcome | Sentence in the thesis |
|---|---|
| P | "The threat agent mapping step is stable across repeats, and more specific to the story than a generic table." |
| F | "The threat agent mapping step gives a generic list, not better than a checklist." |
| U | "The threat agent mapping step is not stable across repeats. One run of it is an example, not a result." |
| W | "The lists of the threat agent mapping step were stable across repeats, and the author rated their entries as specific more often than the entries of a generic table. But he rated more than one in five of the entries as wrong for their story. This is not a pass." |
| N | "The threat agent mapping step did not pass the structure check. The thesis makes no statement about the stability or the specificity of the step." |
| R | "The lists were stable across repeats and differed between stories. The blind rating against a generic table was not done, so the thesis does not say that the step is more specific than a generic table." |
| C | "The run stopped before each planned threat call was final (reason: <stop reason of the last end line>). The thesis reports the checks that were complete and makes no overall statement." |
| NB | "The threat agent mapping step was not built. Threat modelling is not delivered, and the handover e-mail asks to drop the words from the title." |

P and F are the two sentences of the plan, without change. U, W, N, R and C are new variants of SW-59 in `thesis/wording/safe_wording.md`. They are added before the first small run, and the dated line of 5.4 records them in the lock. Reason: the failure sentence of the plan would be false in these cases. Each of them is "not a pass".

Fixed additions:

- Always, beside the sentence: a table of the six checks with the unit, the value for each model or linker, the limit and PASS or FAIL. Check 6 has one row for each of its four limits. Each outcome gets the same place and the same length in section 6.7. The abstract, Chapter 7 and the slide of the threat step carry the outcome sentence without change, for each outcome.
- Always: "The step was added in the final week, after the main results were known. The registered run ran one time. Before it, <n> small test runs of one story tested the answer format. Nobody read a value of an entry of these runs. It is a threat agent mapping, not a full threat model."
- Always, when checks 2 and 3 have a value: "Checks 2 and 3 compare the agent category and the access route of each entry. They do not use the capability level or the rank. Between repeats, the capability level of <model> was equal in <x> of <y> entries with the same category and access route, and the rank in <z> of <y>." One sentence for each model.
- Always, when check 3 has a value: the fixed sentence of 5.4 ("Check 3 shows that the lists change with the story and its passages. ...").
- With P, directly after the sentence: "The repeats ran at the registered temperature of 0.1."
- With N, one sentence for each limit of check 1 that failed: "<model>: <n> of 45 calls gave a valid list (limit: 41)." "<model>: <x> of <y> entries were invalid (limit: one in ten)." "<model>: <x> of <y> entries had the category other (limit: one in ten), so the list of agent categories does not fit." And, if a call has no answer: "<n> calls of <model> got no answer from the model server after three tries. They count as not accepted."
- With F by row 4: "The rated sample is small. A failure of the rated sample is not proof that the lists are generic." If only 6d failed: "The author rated the entries of the models as specific more often. The majority of the three raters did not."
- With F by row 6, when 6a and 6b passed: "In the rated sample, the entries of the models were rated as specific more often than the control entries. The lists as a whole did not differ enough between stories."
- A check that fails for one model only: "The check <name> failed for <model> and passed for <the other model>."
- Check 4: the sentences of 5.5.
- Check 5 passes: "The links passed the wrong-story control. The control does not show that a link is correct." Check 5 fails: "The links did not pass the wrong-story control (linker: <model>). The thesis does not report the links as a result." A linker is not measurable: "The wrong-story control of the links was not measurable: <n> of <m> units of the linker <model> were usable. The thesis does not report the links as a result." Check 5 was not measured: "The wrong-story control of the links was not measured, because the run stopped first. The thesis does not report the links as a result."
- The additions of 5.1 (Keycloak), 5.6 (the same requirements for each entry), 5.8 (the rank gave no order), 7.7 (one human rater), 7.9 (one model, indicative) and 7.11 (the link sheet).

## 9. The run script

### 9.1 The command line

Run from `coded_project/secreqgen`, with `PYTHONPATH=src`. Never run two experiment scripts at one time.

```
.venv/bin/python scripts/run_threat_mapping.py --dry-run
.venv/bin/python scripts/run_threat_mapping.py --out-root <scratch folder> --stories KC-S2-003 --repeats 1
.venv/bin/python scripts/run_threat_mapping.py --smoke-root <folder of the small-run record> --tests-log <T1 log>,<T2 log>,<threat test log> --manual-ok M1
```

Start the real run with the background option of the Bash tool, not with `&` and not with `nohup`. The script keeps the computer awake itself (9.7), so `caffeinate` is not on the command line.

| Option | Meaning |
|---|---|
| `--out-root` | The output folder. The default is the real folder `real_test_cases/study2_threat/run`. |
| `--dry-run` | Print the plan and each check. Write nothing. Call no model. |
| `--stories`, `--models`, `--repeats` | A part of the plan. Only for a scratch folder. |
| `--smoke-root` | The folder with the record of the last small run (`study2_threat/small_runs/<n>/`). Needed for the real folder. |
| `--tests-log` | Three test logs (9.11). Needed for the real folder. |
| `--manual-ok` | The ids of the MANUAL checks that a person or the orchestrating model confirmed. |
| `--allow-drift` | Run with a different Ollama version or model digest. The check becomes MANUAL. |
| `--study2b-closed` | Run when Study 2b ended before its plan was done, or was not run. A part of C1 becomes MANUAL. |
| `--continue-after-failed-calls` | In this start, 3 failed calls in a row do not stop the run. It needs the MANUAL check M2. |
| `--hard-stop-hours` | The default is 2.0. A higher value is refused. |

Exit codes: 0 the plan is complete. 1 refused, nothing written. 2 wrong option. 3 stopped before the plan was complete (a later start continues). 4 a small run ended with a call that was not accepted. 5 a check after the run failed. 6 an error that the script did not expect.

### 9.2 The order of the calls

1. Threat calls of `qwen3.8:27b`: repeat 1, then repeat 2, then repeat 3. Inside a repeat: mastodon, keycloak, bitwarden, and the stories in the order of `stories.json`. (45 calls)
2. Threat calls of `gemma4:26b`, in the same order. (45 calls)
3. Linker `gemma4:26b`: the 15 link calls for the entries of `qwen3.8:27b`, then the 8 control calls with the entries of `qwen3.8:27b`. (23 calls)
4. Linker `qwen3.8:27b`: the 15 link calls for the entries of `gemma4:26b`, then the 7 control calls with the entries of `gemma4:26b`. (22 calls)

This is the order of the judges. CHOICE 40: the link and control calls of one linker stay together. Reason: the run then loads a model three times, not five times.

The small run `--stories KC-S2-003 --repeats 1` has 5 calls: 2 threat calls, 2 link calls and 1 control call (the control unit of `KC-S2-003`: entries of `gemma4:26b`, linker `qwen3.8:27b`, control story `KC-S2-002`).

CHOICE 41: each small run uses the story `KC-S2-003`, and each small run is recorded. Reasons: a Keycloak story uses the removal of the two blocks with real models. `KC-S2-003` is the last Keycloak story in the sample order (Appendix C), so it reaches the rating sheet only if three of the four stories before it are not eligible. The number of small runs has no limit, because plan condition 5 needs a small run that passes. But each small run gets a row in section 17, and the thesis gives the number (8.2, 13.1).

### 9.3 The output layout

```
real_test_cases/study2_threat/run/
  calls.jsonl                one line for each attempt, each transport error, each interrupted call and each skipped call. Lines are only added.
  starts.jsonl               one start line and one end line for each start. Lines are only added.
  manifest.json              made again from the two files at each start and each end
  run_threat_mapping.lock    exists only while a start is active
```

A scratch folder has the same layout. The scratch folder of a small run is a new, empty folder outside the workspace. After a small run, the builder copies its `manifest.json` and its `starts.jsonl` to `study2_threat/small_runs/<n>/` and commits them. These two files hold counts, hashes and reason codes. They hold no entry.

### 9.4 The record of each call

One JSON line in `calls.jsonl` for each attempt:

- `study` ("study2_threat"), `start_id`, `seq`, `ts_utc`.
- `kind` ("threat", "link" or "control"), `project`, `story_id`, `model` (the model that answers), `entries_model`, `repeat`, `attempt`.
- `outcome`: `accepted`, `invalid`, `transport_error`, `interrupted`, `skipped_no_entries`.
- `prompt_system`, `prompt_user` (the exact texts that were sent), their SHA-256, and the SHA-256 of each prompt file.
- For a threat call: `context_sha256`, the SHA-256 of the system context before and after the removal, `removed_blocks`, the result of the assertions A1 to A5, the number of lines that A3 compared and the number of strings that A4 compared.
- For a link or control call: `requirements_story_id`, the `ts` of the registered record that was read, `n_entries`, `n_requirements`.
- `raw_response` (the exact text), `prompt_tokens`, `completion_tokens`, `latency_ms`, `error` (for a transport error).
- `validation`: the format codes, the count, and for each entry its position, its codes and its raw value. For an accepted attempt also `accepted_entries` or `accepted_links`.

Each line is written with one `write` call, then `flush` and `fsync`.

Which lines count: an `accepted` or an `invalid` line is an attempt. A `transport_error` line and an `interrupted` line are not attempts. A call is final with one `accepted` line (accepted), with three `invalid` lines (failed), with three `transport_error` lines over all starts (no answer), or with one `skipped_no_entries` line (skipped).

### 9.5 The log of starts and the manifest

`starts.jsonl` is the record of the run. No line is changed or removed.

- **Start line:** `event` "start", `start_id`, `ts_utc`, `pid`, `host`, the options, the commit id of both repositories, the SHA-256 of the script, of each prompt file, of the generic table, of the salt file, of the fixed text of section 17 and of `llm_client.py`, `schemas.py` and `config.py`, the Ollama version and digests, the generation options with their sources, each check with its id, status, detail and counts, the ids in `--manual-ok`, the seconds used and left, the number of final calls, a lock that was taken over, and whether `caffeinate` runs. After a change of the script (9.8): both hashes of the script.
- **End line:** `event` "end", `start_id`, `ts_utc`, the stop reason, the seconds of this start, the new attempts, the calls that became accepted, failed and no answer, the transport errors, the final and the open calls, the call that was open at a stop, the reason codes of a stop for failed calls in a row, and the checks after the run (9.9).

`manifest.json` holds the plan with its counts for each phase, the planned, accepted, failed, no answer, skipped and open calls for each phase and model, `complete` with the text that says what complete means, the hashes, the options, the public seed, the closed lists, the number of starts with their total seconds, and the number of stops for failed calls in a row. It is a copy for the reader. `calls.jsonl` and `starts.jsonl` win.

### 9.6 The stop rules

| Event | What the script does |
|---|---|
| A transport error (4.2) | Write the record. Stop at once with exit code 3. A later start sends the same call as the same attempt. The third transport error of one call makes that call final (no answer). |
| 3 failed calls in a row | Write the records. Stop with exit code 3. The end line holds the reason codes of these calls. The next start begins with the next call and with the counter at zero. |
| A failed assertion (A1 to A5) | Send nothing. Stop with exit code 3. |
| SIGINT, SIGTERM or SIGHUP | Stop the open call. Write an `interrupted` line. Stop with exit code 3. |
| The hard stop or the freeze | The same as a signal. |
| An error that the script did not expect | Write the end line with the reason `error` and the type of the error. Remove the lock file. Stop with exit code 6. |

CHOICE 42: three failed calls in a row stop a start, and the option `--continue-after-failed-calls` switches this rule off for one start. Reasons: three failed calls are nine invalid answers in a row. A model server with a fault can give them, and the 2 hours must not be used up. But a model that breaks a format rule also gives them, call after call, and its invalid answers are data for check 1. So after one stop the orchestrating model reads the end line. If `GET /api/tags` lists both models and the reason codes are codes of answers, it starts again with the option (MANUAL check M2). A transport error still stops such a start at once. The record keeps the number of these stops and each use of the option.

### 9.7 Signals, the hard stop and the lock file

- At each start the script sets its own handlers for SIGINT, SIGTERM, SIGHUP and SIGALRM, also when the shell started it with SIGINT ignored.
- The stop exception is a subclass of `BaseException`. Reason: `OllamaClient.generate` catches `Exception` when it reads the answer body, and a stop must not become a transport error.
- Before a call, the script first sets the flag "in a call" and then reads the stored stop reason. With a stored reason it sends nothing. The handler stores the reason. If the flag is set, it raises the stop exception, so the open call ends at once. So a signal between two calls sends no next call. A write of a record ends before the stop.
- **One function gives the time** (the wall clock in UTC). Each test replaces it. All seconds are wall-clock seconds.
- **The hard stop counts over all starts.** The seconds of a start are the time from its start line to its end line. For a start with no end line (a killed start): the time from its start line to its last line in `calls.jsonl` (or to its start line), plus 900 s, the time limit of one call. The seconds left are 7,200 minus the seconds used. With 0 or less, the start is refused.
- The script sets a timer (`signal.setitimer`) to the smaller of the seconds left and the seconds to the freeze. The timer stops the run like a signal. Before each call the script also compares the wall clock with both limits. CHOICE 43: a timer and a check before each call. Reasons: one call can take 900 s, so a check between calls is not enough. A timer can be late after a sleep of the computer, so the timer alone is not enough.
- The script starts `/usr/bin/caffeinate -i -w <its process number>` itself. So a signal to the script reaches the script, not a parent command.
- **The lock file** holds the pid, the start time and the host. It is made with `O_CREAT | O_EXCL`. If it exists at a start: when a process with that pid runs and its command line names this script, the start is refused. In each other case the lock is from a dead start: the script takes it over and writes this into the start line.
- At the end, also after a stop or an error: the script ignores new signals, stops the timer, writes the end line and the manifest, removes the lock file and sets the earlier handlers again.

### 9.8 Resume, "complete" and "first start"

- A start reads `calls.jsonl`, goes through the plan in order and sends only the calls that are not final. An open call continues with its next attempt.
- **A torn line.** A killed start can leave a last line with no line end. The next start does not read it. Before its first write it adds a line end and one record `{"event": "torn_line", "bytes": n}`. A line that cannot be read and has no `torn_line` record directly after it fails check G15.
- Each call line of an existing `calls.jsonl` must have the study name of this step and the SHA-256 values of the present prompt files. The SHA-256 of the fixed text, of the generic table and of the salt file must be equal to the values in the first start line of the folder. If not, check G15 fails.
- **Complete** means: each of the 135 planned calls is final. Then `manifest.json` says `complete: true` and the exit code is 0, also when some calls are not accepted. Such a call is data.
- **First start.** A start into the real folder is a first start while `calls.jsonl` holds no `accepted` line and no `invalid` line. Check G12b refuses a first start at or after Tuesday 17 November 2026, 06:00. So a start that wrote only a start line, or only a transport error, does not keep the run open. A start that is not a first start is permitted up to the freeze, while seconds are left.
- **A change of the script after the first start of the registered run** is a dated line in the records part of section 17, with the reason and both hashes of the script, committed before the next start. The tests run again and give new logs. No prompt file, list, limit, sentence or plan changes. The start line records both hashes. Lock change (h) for the AI rater script is the model for this rule.

### 9.9 The guards and conditions

Each check is made again at each start. Its status is PASS, FAIL or MANUAL. A FAIL refuses the start. A MANUAL check must be named in `--manual-ok`, or the start is refused. A refused start writes nothing. A scratch folder needs each G check except G2 and G12b. It does not need C4, C5, C6 and M1, and it needs C1, C2 and C3 in the reduced form that the table gives. "Tracked with no change" means: `git ls-files --error-unmatch` passes and `git status --porcelain -- <file>` is empty.

| Id | Check | How |
|---|---|---|
| C1 | Study 2b is complete (plan condition 1). | (a) No process `run_study2b.py`. (b) No file `study2b/run_study2b.lock`. (c) Each of the six `study2b/<project>/<model_slug>/manifest_s2b.json` has `finished_at_utc` and the stop reason "the plan is done". With `--study2b-closed`, (c) becomes MANUAL: "section 16 holds a dated line that says that Study 2b ended or was not run, and does not continue", and the records part of section 17 must hold the line `Study 2b closed: the author permits the start.` Scratch: (a) and (b) only. |
| C2 | Section 17 is committed with the approval (condition 2). | The script reads section 17 from the last commit of the code repository (`git show HEAD:docs/RAG_ABLATION_LAB_NOTEBOOK.md`). (a) A heading that matches `^## (§)?17(?![0-9])`, and the line `### Records`. (b) The text of section 17 in the working file is equal to the text in the commit. (c) In the records part: a line that starts with "Approved by the author on" and holds no "____", a line that starts with `Commit permission:`, and one or more of the lines `Sample form: 72 entries.` and `Sample form: 48 entries.` Scratch: (a) and (b) only. |
| C3 | The prompts and the generic table are committed, and their hashes are in the note (condition 3). | (a) Tracked with no change: the five prompt files, `SHA256SUMS`, `generic_table.json`, `sample_salt.txt`, `threat_rules.md`, `ai_rater_prompt_threat.md`, this script, and `link_rules.md` when the records part says `Link sheet: yes.` (b) The SHA-256 of each is in the text of section 17 of the last commit. Scratch: (a) only. |
| C4 | A second model opened the two standards (condition 4). | The fixed text holds exactly one of the two lines of 1.5. With the line "verified": `sources_check.json` is committed, marks N1 to N5 and V1 to V3 as confirmed, and marks V4 as "no contradiction". |
| C5 | The tests and the small run pass (condition 5). | The three logs pass the rules of 9.11. The `manifest.json` in `--smoke-root` is tracked with no change. Its plan is the story `KC-S2-003`, 1 repeat, both models. It says complete, with 2 accepted threat calls (one for each model), 2 accepted link calls and 1 accepted control call. It has the SHA-256 values of this script, of these prompt files and of this fixed text, and this Ollama version and these digests. |
| C6 | Decision 13 is recorded (condition 6). | The fixed text holds the line `Decision 13: yes.` |
| G1 | The output folder is permitted. | It is the real folder, or a folder outside the thesis workspace. Each other folder inside the workspace is refused, in each form of upper and lower case, also through a symbolic link. |
| G2 | The real folder gets the full plan only. | No `--stories`, `--models` or `--repeats` with the real folder. |
| G3 | The registered Study 2 files did not change. | `thesis/evidence/study2_registered_hashes_2026-11-14.sha256`: each hash is equal. Files in `study2/review` and in `key_do_not_open` are checked for existence only, as in `run_study2b.py`. |
| G4 | The 30 stored contexts are verified. | The file, the story ids, the hash and the length of each. None has 41 characters or less. |
| G5 | The 30 arm B, run 1 records exist. | Each has no error and one or more requirements, each with a title and a description of 20 or more characters. |
| G6 | The system contexts are the registered ones, and the removal is exact. | The text of each file is in `prompt_user_non_doc` of the arm B, run 1 record of each story. The rule of 2.6 finds both blocks in keycloak only. A2 holds. |
| G7 | Each planned prompt builds and passes its assertions. | Each threat prompt of the plan passes A1 to A5. The check gives the number of prompts that passed (30 of 30 different prompts in the full plan) and the numbers that A3 and A4 compared. Each link and control prompt of the plan builds with three invented entries. The largest size is at most 12,000 estimated tokens. |
| G8 | The prompt files are the expected ones. | Five files. The variables are exactly those of 2.2 and 3.2. No file holds a project name or a `fact_sheet.identifiers` value of the 15 stories. The name of the example product is not in a story, a system context or a stored passage. The example answer passes the validator. `SHA256SUMS` is equal. |
| G9 | The generation options are the registered ones. | Temperature, `max_tokens` and `num_ctx` are equal to the six manifests. |
| G10 | The Ollama version and both digests are the registered ones. | `GET /api/version` and `GET /api/tags`. No model is loaded. With `--allow-drift`: MANUAL, "the records part of section 17 names the difference". |
| G11 | No other experiment script runs. | The process list holds no `run_study2.py`, `run_study2b.py`, `run_cross_family`, `run_adversarial`, `run_idea21`, `rag_ablation_`, a judge script, `secreqgen ingest`, `generate` or `evaluate`, `ollama run`, a pytest run of `tests/integration` or of the slow tests, or a second start of this script. |
| G12a | No start and no call at or after the freeze. | The time function against Tuesday 17 November 2026, 22:00, Europe/Athens. |
| G12b | A first start is before the limit. | A first start (9.8) is before Tuesday 17 November 2026, 06:00, Europe/Athens. Real folder only. |
| G12c | Seconds are left. | 9.7, with the seconds of the output folder. A value of `--hard-stop-hours` above 2.0 is refused. |
| G13 | The human label file of the review is locked. | `read_locks` and `lock_state` of `score_study2_review.py`, as in `run_study2b.py`. |
| G14 | No ingestion code and no vector store. | `sys.modules` holds no `secreqgen.ingestion`, `secreqgen.retrieval`, `chromadb`, `sentence_transformers`, `run_study2` or `run_cross_family_winning_config`. A listing of `data/vectordb` (names, sizes, times) is stored. |
| G15 | Existing output belongs to this step, to these prompt files and to this fixed text. | 9.8. |
| G16 | The generic table and the sample salt are valid and were fixed in time. | The table passes the machine rules of section 6 and has a nonce. Its record file exists. The salt file holds 64 hexadecimal characters. Both files are tracked with no change. Their SHA-256 values are in the fixed text. |
| G17 | The lock holds the dated line of this step. | `git show HEAD:thesis/analysis_lock.md` (root repository) holds a line with the words "threat agent mapping step are those of the fixed text of lab notebook section 17". The 64 hexadecimal characters of the last such line are equal to the SHA-256 of the fixed text, in the last commit of the code repository and in the working file. |
| M1 | A second Claude model compared the script, the prompts, the tests, the draft of section 17 and the page for the author with this specification, the plan and the lock. | MANUAL. The record is `study2_threat/build_review.md`. |
| M2 | Only with `--continue-after-failed-calls`: the stop for failed calls in a row was not a fault of the model server. | MANUAL. The orchestrating model read the end line of that stop. `GET /api/tags` lists both models. The reason codes are codes of answers of the model. |

**After each start** (in the end line): G3 again; the SHA-256 of each file under `real_test_cases/study2b/` is equal to its value at the start; the listing of `data/vectordb` is equal; G14 again. A difference gives exit code 5, and a person must look before the output is used.

### 9.10 What the script prints

- A dry run: the plan (the calls of each phase), each check with its id, status and detail, and "Nothing was written (n files compared)". It compares a listing of the output folder before and after.
- A real run: one line for each call when it is final, with its number, its kind and its seconds. It prints no outcome of a call, no attempt number and no value. At the end: the stop reason, and the final calls of all planned calls.
- A small run (scratch): it also prints the accepted calls of the planned calls for each kind, the count of each reason code, and the number of prompts that passed A1 to A5. This is a test, not a result. It passes only when each planned call was accepted (exit code 0). The builder can read the reason codes and the field names of a small run. Nobody reads a value of an entry.

### 9.11 The test logs

The orchestrating model writes each log with this shell function (zsh), from `coded_project/secreqgen`, with `TOKENIZERS_PARALLELISM=false PYTHONPATH=src` in the environment:

```
make_log() {
  local name="$1"; shift
  local log="../../thesis/evidence/tests_$(date +%F)_${name}.log"
  local code
  {
    echo "# ${name}"
    echo "# started $(date '+%Y-%m-%d %H:%M:%S %Z')"
    echo "# command: $*"
    for f in scripts/run_threat_mapping.py data/threat_prompts/SHA256SUMS tests/unit/test_threat_mapping_step.py; do
      echo "# sha256 $f $(shasum -a 256 "$f" | cut -d ' ' -f 1)"
    done
    echo
    "$@" 2>&1
    code=$?
    echo
    echo "# exit code: ${code}"
    echo "# ended $(date '+%Y-%m-%d %H:%M:%S %Z')"
  } > "$log"
  return $code
}
make_log T1_fast_unit_tests .venv/bin/python -m pytest tests/unit -m "not slow" -q
make_log T2_cli_tests .venv/bin/python -m pytest tests/unit/test_cli.py -q
make_log threat_step_tests .venv/bin/python -m pytest tests/unit/test_threat_mapping_step.py -q
```

Check C5 reads the three logs of `--tests-log`. For each log:

- The line `# command:` holds the expected target: `tests/unit` with `not slow` (T1), `tests/unit/test_cli.py` (T2), `tests/unit/test_threat_mapping_step.py` (the threat log).
- The line `# exit code: 0` exists.
- The last line that starts with a number and the word "passed" holds none of the words failed, error, skipped, xfailed, xpassed. The word "deselected" is permitted in the T1 log only, because `-m "not slow"` leaves the slow tests out.
- The number of passed tests is at or above a floor. The threat log: the number of `def test_` functions in the test file (the script counts them with the module `ast`). T1: 547 plus that number. T2: 40.
- The three lines `# sha256` are equal to the SHA-256 of the three files on disk. File times are not used.
- The start line stores the three counts.

CHOICE 44: floors and hash lines. Reasons: a log with "1 passed" must not pass. 547 and 40 are the counts of the logs of 15 November 2026, before this step. A file time proves nothing about the content and breaks after a checkout.

## 10. The analysis script, the sheet builder and the rater wrapper

Each new script sets `sys.dont_write_bytecode = True` before it loads a module.

### 10.1 `scripts/analyze_threat_mapping.py`

It imports the constants, the validator and the rank function from `run_threat_mapping.py`. It loads `thesis/numbers/stats.py` by its path. It calls no model.

| Sub-command | Input | Output | It prints |
|---|---|---|---|
| `checks` | `run/calls.jsonl`, `run/starts.jsonl`, `stories.json` | `sealed/checks_1_to_5.json`: each value of 4.4 and 5.2 to 5.8, each count, each limit, PASS or FAIL for each model and linker, the three rows of 5.1 | The number of lines read and the path. No value, no PASS or FAIL. |
| `lock <file>` | A label file in `rating/` | An entry in `rating/locks.json` | "locked", the SHA-256 and the time. |
| `score` | The locked files, `sheet.json`, the key files, `calls.jsonl` | `result/threat_step_result.json` and `.md`: the six checks, the link sheet, the outcome of 8.1 and its sentences | For each check: its counts and PASS or FAIL. The outcome letter. |
| `status` (optional part C) | `rating/` | Nothing | The state of each label file. No label and no count of a label. |
| `show --story <id> --model <m>` (optional part C) | `calls.jsonl`, the result | The printed table of one story (repeat 1) as Markdown | The table. Only after the key was opened. |

Rules:

- `checks` computes each record again with the validator. It stops if an `accepted` line does not pass the validator.
- `lock` follows 7.7 and 7.10. It refuses the human file at or after its last time and after a line `Check 6: not done.` It refuses an AI file and the link file before the human file is locked, and each file after the key was opened.
- `score` computes checks 1 to 5 again and stops if a value differs from `sealed/checks_1_to_5.json`.
- `score` and `show` refuse to work before the locks of 7.7 exist. So no result reaches the terminal before the ratings of the author are locked. Three options change this, and each needs its dated line in the last commit of section 17: `--no-ai-raters` needs `AI raters: not delivered.` `--not-rated` needs `Check 6: not done.` `--not-run` needs `Not run.` and writes the outcome NB.
- After the key is opened, `score` writes the sample salt and the rows of the generic table into the result file. So a second engineer can make the sample again, and the thesis can print the table.
- `show` always prints, in this order: the closed lists, the table of the story, the table of the six checks with PASS or FAIL, and the outcome sentence of 8.2. It prints the links of the story only if check 5 passed. So a table is never shown without the outcome. `show` calls no model, so it can be built after the freeze.
- CHOICE 45: the table for the question "show me a threat model" is fixed by rule: the story with the smallest `rank("demo_story", story_id)` among the 15 stories with an accepted repeat 1 list, and the model with the smallest `rank("demo_model", model)` (Appendix C). Reason: nobody can choose the best-looking table. A different table can be shown if the author says that he chose it by hand.
- The numbers file of the thesis reads `result/threat_step_result.json`. Its builder section is not part of this specification.

### 10.2 `scripts/build_threat_sheet.py`

| Sub-command | Input | Output | It prints |
|---|---|---|---|
| `entries --form 72` or `--form 48` | `run/` with each of the 90 threat calls final, `generic_table.json`, `sample_salt.txt`, `stories.json`, the system contexts | `threat_sheet.md`, `sheet.json`, `labels_threat_george.csv`, `manifest.json`, `key_do_not_open/threat_key.json`, `manifest_private.json` | The number of stories and items (for example "9 stories, 72 items: 54, 9, 9"), the files written, and PASS or FAIL of its own leak check (7.4). |
| `links` (optional part B) | The same, and the lock of `labels_threat_george.csv` | `link_sheet.md`, `labels_links_george.csv`, `key_do_not_open/link_key.json` | The number of pairs (for example "30 pairs"). |

- It never writes a file again that exists. The one exception is a new build after a cue was found (7.4): the old files are moved into `key_do_not_open/old_sheet_<n>/` first.
- It refuses when `generic_table.json` or `sample_salt.txt` is not the file whose hash is in the fixed text of section 17, and when `--form` differs from the last form line of section 17 (7.10).
- `links` refuses before the human entry file is locked, without the line `Link sheet: yes.`, and with the form 48.
- It prints no entry value and no origin.

### 10.3 `scripts/run_threat_ai_raters.py` (optional part A)

CHOICE 46: the wrapper has its own `run`, `smoke` and `status`, and it uses only the functions for one call of the review rater script. Reason: the sub-commands of that script hold the names and the sizes of the review (`load_inputs`, `build_prompt`, `pick`, `cmd_run`, `cmd_smoke`, `cmd_status`, `require_human_lock`, `require_smoke`, `check_against_manifest`), and the script must not change.

- It loads `scripts/run_study2_ai_raters.py` by its path under a new module name and does not change that file. It refuses when the SHA-256 of that file differs from the key `sha256.ai_rater_runner` of `study2/review_v2/manifest.json`. It writes this hash into its record.
- In the loaded module it adds the part "threat": `LETTERS["threat"] = ("S", "G", "W")`, `RULES_FILE["threat"] = "threat_rules.md"`, `PROMPT_FILE["threat"] = "ai_rater_prompt_threat.md"`.
- It builds each message with `sections_1_to_6`, `template_below_line`, `fill` and `items_block` of that module. The placeholders are `{{RULES}}`, `{{STORY}}` (the `story_block`) and `{{ITEMS}}`.
- It runs the calls with these functions of that module: `Context`, `short_test`, `run_tasks`, `settle`, `label_rows`, `valid_final`, `label_file_name`, `write_label_file`, `RunLock`, `clean_tmp`, `save_prompts`, `cli_version`, `gemini_guard_ready`, `settings_record`, `start_record`, `close_start`, `record_check`, `memory_test`. It calls `install_stop_handlers` before the first call. So each rule of the procedure page for one call stays the same: four calls at most, the waits, the short test call, the stop of a rater, the reading of the log and of the answer.
- It calls `write_label_file` with `scorer=None`. Then it checks the file with the label reader of `analyze_threat_mapping.py`.
- It reads the lock of the human file with `read_locks` and `lock_state` of `score_study2_review.py`, on the folder `study2_threat/rating/` and the file `labels_threat_george.csv`.
- Sub-commands: `smoke` (one invented story with the five example entries of the rule page, and the memory test; it can run before the lock), `run` (2 raters, 2 runs, 9 or 6 story blocks: 36 or 24 calls), `status` (counts only).
- The smoke test passes when each rater answers at the first call and gives a valid letter for each item, no log shows a tool step, the memory test passes and no stop came.
- `run` refuses unless: the human file is locked and its lock is in the last commit; the key was not opened; `sheet.json`, the rules and the instruction text are equal to `manifest.json`; a smoke test passed with the same files and the same versions of the two commands; the guard of the Gemini command is ready.
- **The freeze.** `run` and `smoke` refuse at or after Tuesday 17 November 2026, 22:00. At the freeze the wrapper sets the stop event of the loaded module and ends the open calls (`STOP.set()` and `kill_live()`). The open calls count, as the procedure says. Then the fallback of 7.7 applies. The orchestrating model starts `run` as soon as the human file is locked and committed.
- It never prints a label.
- Time box: 1.5 hours of build time. If it does not pass its smoke test before Tuesday 14:00, the fallback of 7.7 applies.

## 11. The tests

All tests are in `tests/unit/test_threat_mapping_step.py`. No test calls a model. A fake Ollama answers through `httpx.MockTransport`, as in `test_study2b.py`. The tests write only into temporary folders. They replace the time function and the functions that call git, the process list, Ollama and `caffeinate`.

Rules against a leak through a test log: the docstring of the test file holds the word `PYTEST_DONT_REWRITE`, so pytest does not print the values of a failed assert. A test that reads the generic table, the salt, the example block or a real record computes True or False first and uses `assert ok, "<rule id>"`. No test holds a row of the table, the salt or an example entry as a constant. A test that needs the Study 2 data has the mark `needs_data` of `test_study2b.py`: on this machine the data exist, and check C5 refuses a log with a skipped test.

**The validator (4.1, 4.2)**

- U01 Lists of 3, 4 and 5 valid entries are accepted without change. U02 A JSON answer in a code block is accepted and counted; text before or after it gives `not_json`. U03 A wrong or second top-level field, a top-level list and a value that is not a list give a format code. U04 A double field name gives `duplicate_field`. U05 0, 2 and 6 entries give `count_out_of_range` and no list.
- U06 A value outside its list, in a different case or with a space at the end is invalid; the raw value is stored and no default appears; `accidental_actor` with `advanced` is valid and counted apart. U07 The ranks 0, 6, "3", 3.0, true and null are invalid. U08 A missing field and an extra field are invalid. U09 A second entry with the same pair is invalid. U10 One invalid entry makes the attempt invalid, with correct counts.
- U11 Each accepted entry loads into `ThreatAgentMapping` and comes back equal; the text `_parse_threat_mapping` is not in the script. U12 The constants are equal to `closed_lists.txt` (8, 4 and 3 values).

**The prompts (sections 2 and 3)**

- U13 The five prompt files have exactly the expected variables; a missing variable or file is an error. U14 Each of the 30 threat prompts holds the story and each criterion, and holds the cleaned system context and the stored passages exactly one time.
- U15 No threat prompt holds an arm B title or description; the builder has no parameter for requirements; A4 fails with an empty set and with a missing run 1 title. U16 The cleaned Keycloak context has neither block, and each other block is equal; A3 compares exactly 20 lines and fails with 19; the other two contexts do not change. U17 An invented description, title or removed line inside a prompt stops the run before the call.
- U18 G8: no project name, fact-sheet identifier or probe identifier in a prompt file; the example product name is not in the inputs; the example answer is valid. U19 A link prompt holds each entry and the title and description of each requirement, and no rationale or source reference. U20 A control prompt differs from its link prompt only in the requirement block.
- U21 The control rule gives the table of Appendix C, also at a second call. U22 The rank functions give the three test values of Appendix C. U23 The link validator: an unknown label, a missing or double entry and an extra field are invalid; an empty requirement list is valid.

**The plan and the guards (9.1, 9.2, 9.9, 9.11)**

- U24 The full plan has 135 calls in the order 45, 45, 23, 22; the small run has 5 calls. U25 G9: the options are equal to the manifests and to the literals in `run_study2.py`; the request has `think` false and no `format` field.
- U26 A dry run prints each check and writes nothing: the listings (name, size, time) of the output folder, of `study2`, `study2b`, `study2_threat` and of `scripts/` are equal before and after. U27 G1, G2: the real folder accepts only the full plan; `study2`, `study2b`, `data`, `thesis`, a different case and a symbolic link into the workspace are refused; a folder outside the workspace is accepted.
- U28 C1: a process, a lock file, a missing or unfinished manifest give FAIL; with `--study2b-closed` only part (c) is MANUAL, and a missing permission line gives FAIL. U29 C2, C3: no heading, no line `### Records`, no approval line, no commit line, a working text that differs from the commit, and a missing hash give FAIL; a scratch folder passes with no approval line. U30 No sources line, two sources lines, no decision 13 line and no sample form line give FAIL.
- U31 G12: a first start at or after 06:00 is refused, also after a start with no answer; after a recorded answer, a start before the freeze is permitted; a start at or after the freeze is refused, also for a scratch folder; with the clock at 18 November 2026, only G12a and G12b change.
- U32 G10: FAIL with a different version, MANUAL with `--allow-drift`. U33 A MANUAL check (M1, M2) that is not in `--manual-ok` refuses the start. U34 C5: the small-run record needs 2, 2 and 1 accepted calls, the story `KC-S2-003` and equal hashes; one model only gives FAIL. U35 C5: FAIL for "failed", no "passed", "1 passed", a skipped test, no line `# exit code: 0`, a wrong target, a `# sha256` line that differs; "deselected" passes in the T1 log only.
- U36 G14: in a new Python process, each new script loads no ingestion or retrieval module, no `chromadb`, no `run_study2` and no `run_cross_family_winning_config`. U37 The copied helper functions give the same values as the originals. U38 G17: no dated line in the lock, or a different hash, gives FAIL, also for a scratch folder.
- U39 One FAIL case for each of G4, G5, G11, G13, G15 (a different study, prompt hash or fixed text; a line that cannot be read) and G16 (not committed, a row with `other`, no nonce, no salt file). U40 After the run, a changed file under `study2b` or a changed listing of `data/vectordb` gives exit code 5.

**The run, with the fake Ollama (9.4 to 9.8)**

- U41 A small run writes 5 accepted calls, only under the scratch folder; the registered hash list is equal before and after. U42 An invalid answer gets a new attempt; three invalid answers give a failed call with three stored raw answers, and a later start does not send it again.
- U43 An HTTP 500 stops the run at once (a `transport_error` line, an end line, no lock file, exit code 3); the next start sends the same attempt; the third transport error makes the call final. U44 Three failed calls in a row stop the run, and the next start continues with the next call; with `--continue-after-failed-calls` and `--manual-ok M2` the run does not stop.
- U45 SIGTERM, SIGHUP and SIGINT during a call: an end line, no lock file, the earlier handlers back, and an `interrupted` line that does not count; a signal between two calls sends no next call. U46 The timer ends an open call (`interrupted`, exit code 3); a stop during the read of the answer body is not a transport error.
- U47 After three starts, `starts.jsonl` holds three start lines and three end lines, and the first start line did not change. U48 With 5,400 s used the next start gets 1,800 s; with 7,200 s used it is refused. U49 A start with no end line counts to its last call record plus 900 s; a lock of a dead process is taken over and logged; a lock of a live process refuses the start.
- U50 A start after a stop sends only the calls that are not final; the manifest says complete when the 135 calls are final. U51 A link call for a threat call that is not accepted is `skipped_no_entries` and final. U52 A real run prints no outcome of a call; a small run prints the counts. U53 An unexpected error gives an end line with the reason `error`, no lock file and exit code 6. U54 A torn last line is not read; the next start adds a line end and a `torn_line` record, and no earlier byte changes.

**The analysis, with invented records (sections 5 and 8)**

- U55 Known sets give known values of J, W, B, D, X and XB. U56 The same list for each story gives D = 0 and FAIL of check 3; different lists give PASS. U57 Two accepted repeats give one pair; one accepted repeat gives no W, is counted, and still enters the B of the other stories; a value that is not defined fails its check.
- U58 Check 1: 41 of 45 passes and 40 fails; a share of 0.10 passes and a higher share fails, for invalid entries and for `other`; 5 calls that are not accepted give FAIL in a run that is not complete, and 4 give "not measured". U59 Check 5, for each linker: T 0.40 with C 0.20 passes, C 0.21 fails, T 0 fails, 5 usable units fail; 8 units with 1.0 and 0.0 and 7 units with 1.0 and 1.0 give FAIL; linkers with 0.50 and 0.10 and with 0.50 and 0.40 give FAIL.
- U60 The verdict table gives P, F (by 6a, 6b, 6d and check 3), U, W, N, R, C and NB; checks 2 and 3 fail: U; only 6c fails: W; 6a and check 2 fail: F; one model fails a check: the check fails; 5 failed calls in a run that is not complete: N. U61 `checks` prints no value; `score` and `show` refuse before the locks exist; `--no-ai-raters`, `--not-rated` and `--not-run` refuse without their dated line.
- U62 The Keycloak sub-rows hold no PASS, FAIL or p; the sentence "Without Keycloak" comes only when the row of 10 stories is on the other side of its limit; a rounded value equal to its rounded limit shows one more decimal. U63 With X = 1 and XB = 1, check 4 gives the sentence of reading (b) only; outcome C holds the stop reason; outcome P is followed by the temperature sentence; a check 5 that was not measured gives its own sentence.

**The sheet, the locks and the scoring, with invented data (section 7)**

- U64 The sample has 3 stories for each project and 8 items for each story; the same salt gives the same sample; the short form is the first 6 blocks; a project with 1 eligible story gives "check 6 is not done"; with no donor story of the donor model, the other model gives the entry. U65 The sheet and `sheet.json` hold no model name, origin word, key value, salt or nonce; a different salt gives a different item order; with no salt file the builder refuses.
- U66 The human file needs S, G or W for each item, and X is refused; an AI file cannot be locked before the human file; the human file cannot be locked at or after its last time, or after `Check 6: not done.` U67 Invented labels give known shares, kappa values and results of 6a to 6d; an item with X leaves each pair with that rater; no common valid item gives "not defined" and no error, and it counts as 0.40 or less; a majority share with no item fails 6d; with `--no-ai-raters`, 6d is not used.
- U68 The builder refuses a `--form` that differs from the last form line, and a change from 48 to 72; `lock --form 48` keeps Part A and moves the labels of Part B. U69 The generic table has a nonce and 6 valid rows, no `other`, no double pair, and `low` for `accidental_actor`; the salt file holds 64 hexadecimal characters; a missing file fails the test; the test prints no row.
- U70 (optional part B) The link sheet has 24 true pairs and 6 control pairs, and its limits work on invented labels; it is refused before the lock of the entry file, without `Link sheet: yes.` and with fewer than 12 true pairs. U71 (optional part A) The wrapper builds the message of an invented story; the answer reader gives S, G, W and X; a different hash of `run_study2_ai_raters.py` refuses the start, and the file does not change; `run` and `smoke` refuse at or after the freeze.

## 12. Lab notebook section 17 and the page for the author

### 12.1 What section 17 must state

The heading is `## §17. The threat agent mapping step (registered before the run)`. The draft is `final_week/threat_step_note_draft.md`, in the form of the Study 2b note. It holds no result, no row of the generic table, no salt and no example entry of the prompt.

CHOICE 47: section 17 has a fixed text and a records part, and the lock holds the SHA-256 of the fixed text. Reasons: the small runs make real entries of a study story. Without a commit before them, nothing proves that the lists, the limits and the sentences came before the first threat entry. With this rule the script refuses each start, also the start of a small run, when the fixed text is not the text that the lock names (G17). The fixed text is the text from the heading line of section 17 up to the line `### Records`, which is not included. Its SHA-256 is the hash of its UTF-8 bytes.

**The fixed text, part 1.** The page for the author of 12.2, without change.

**The fixed text, part 2.**

1. **Status.** The date, the sources (plan section 7, lock section 9), and the sentence that it holds no result.
2. **The question.** "Your title says threat modelling. What does the thesis deliver for it?"
3. **Why the step exists.** The registered item "threat category mapping", the words of the supervisor in the first meeting, the class `ThreatAgentMapping` that no prompt filled.
4. **Statements.** The step breaks the rule "no new inference after 6 November" (lock 1.4 h). It was added in the final week, after the main results were known. It is outside the three research questions. The registered run runs one time. It is reported whatever the result. A failure has the same weight as a pass. It is never called a threat model, a likelihood, a risk assessment or validated.
5. **The "not run" rule.** If no start before Tuesday 17 November 2026, 06:00 records an answer of a model, the records part gets the dated line `Not run.` Then the thesis says that threat modelling was not built, and the handover e-mail asks to drop the words from the title.
6. **What runs** (sections 2, 3 and 9): the 135 calls and their order, the inputs of each kind of call, what a threat call does not see, the removal of the two Keycloak blocks, the generation settings, the attempts, the stop rules, the hard stop, the freeze, and the small runs with the rule that each one is recorded.
7. **The closed lists** (section 1): the text of `closed_lists.txt`, the table of 1.3, the names of 1.4, and one of the two sources lines of 1.5.
8. **The validator** (4.1 and 4.2, in short).
9. **The six checks** (section 5). For each: the measure as a formula, the unit and the number of units, each edge case, the limit, the sentence that the limit is a convention set in advance, and whether a test is made. The text of the dated line of the lock. How Keycloak is reported apart.
10. **The links** (3.5, 3.4, 5.6): how a link is counted, the control rule, the table of the 15 control units, and the two limits of the control.
11. **The generic table** (section 6): how it was made, the two models, the date and its SHA-256. No row.
12. **The rated sample** (section 7): the public seed, the story rule with the ranked stories, the draw rules, the SHA-256 of the salt file, the three labels, the lock and scoring steps, the limits 6a to 6d, the text of 7.9 about what the sample can show, the agreement measures, the rule for X, the last time for the human labels, the line `Decision 13: yes.`, the two fallbacks, and the link sheet.
13. **The verdict** (section 8): the table, each sentence and each fixed addition.
14. **What the step is not, and what a full threat model needs** (13.3).
15. **Limits** (the list of 13.1).
16. **Conditions before the first call.** The six conditions of the plan as a list with no check box, and the sentence that the script checks each one again at each start. The start line of the run record gives the status of each condition.
17. **Fingerprints of the files that do not change (SHA-256).** `closed_lists.txt`, `generic_table.json`, `sample_salt.txt`, `threat_rules.md`, `link_rules.md`, `ai_rater_prompt_threat.md`.
18. **The build cut order** (section 14) and **each CHOICE of this specification with its reason.**
19. **Who wrote this.** The models, and the sentence: "The agent that wrote the specification did not open a result of Study 2. The design agents and the two judges worked with the full workspace."

**The records part.** It starts with the line `### Records`. Lines are only added.

- `Commit permission: yes.` or `Commit permission: no. The author makes each commit.` with the date.
- The table "Small runs before the approval": the number of the small run, its time (UTC), the commit id of the code repository, the SHA-256 of `SHA256SUMS`, the accepted calls of the planned calls, the count of each reason code, and the change that followed (the file, its old hash, its new hash, and the reason code that caused the change).
- The fingerprints of the files that can change before the approval: the four other prompt files, `SHA256SUMS`, the scripts, the test file, `sources_check.json`. After the approval they do not change.
- Who checked the build (M1), and what was repaired.
- The answers of the author: `Sample form: 72 entries.` or `Sample form: 48 entries.`; `Link sheet: yes.` or `Link sheet: no.`; and, if he permits it, `Study 2b closed: the author permits the start.`
- The approval line: `Approved by the author on <date>. He read part 1. A second Claude model checked the other parts against the plan and the lock.` Before the approval the line is `Approved by the author on ____`.
- Dated lines that come later: the lock of each rating file with its hash and time; a change of the sample form; `AI raters: not delivered.`; `Check 6: not done.`; `Not run.`; a difference of the Ollama version or of a digest; a change of the script (9.8); the hash of a tool that was built after the approval (such a tool is committed before it reads a record of the run).

**A change of the fixed text after its first commit** needs a new dated line in the lock, with the new hash and the reason, committed before the next start. The records part then lists the small runs that came before the change. After the first start of the registered run the fixed text does not change: check G15 refuses it.

CHOICE 48: the author approves part 1, and a second Claude model checks part 2. Reasons: the plan gives him 0.4 hours for the note. Part 2 holds each formula, each edge case and each CHOICE. Plan rule 4 asks that a different model checks each AI draft. The approval line says what he read, so the approval does not say more than he did.

### 12.2 The page for the author

File: `final_week/threat_step_page_for_author.md`. This is its content.

> **The threat step: what you approve**
>
> You can open this page at any time. It shows no row of the generic table, no example of the prompt and no result.
>
> **The goal.** Your title says threat modelling. The tool gets one small and honest step for it: a threat agent mapping step. It is not a threat model.
>
> **What the tool does.** For each of the 15 stories, a local model writes a short list of threat agents. An entry has four fields, and each field takes its value from a fixed list:
> 1. Who: the agent category. 8 values, for example a person outside the organisation, an insider with administration rights, a person who makes a mistake.
> 2. From where: the access route. 4 values: network, adjacent, local, physical.
> 3. With what skill: the capability level. Low, intermediate or advanced.
> 4. How relevant: a rank from 1 to 5.
>
> Then the other model links each entry to the Study 2 requirements that address it.
>
> **What a model sees.** The story, its acceptance criteria, the system description and the stored passages. It does not see a requirement, so it cannot copy one. For Keycloak, the hand-written threat list of the system description is removed first.
>
> **What runs.** 90 threat calls (15 stories, 2 models, 3 repeats), 30 link calls and 15 control calls. About 1 hour. The run stops itself after 2 hours. It starts in the night after Study 2b is complete, at the latest on Tuesday 17 November at 06:00. It runs one time. Before it, a small test run of one Keycloak story tests the answer format. Nobody reads its entries, and the note records each test run.
>
> **The six checks.** Each limit is a convention that was set before the first test run.
>
> | Check | Question | Limit |
> |---|---|---|
> | 1 Structure | Does the model keep to the fixed lists? | 9 of 10 calls valid. At most 1 of 10 entries invalid. At most 1 of 10 entries "other". |
> | 2 Stability | Do three repeats give the same list? | Mean overlap 0.60 or more. Example: two lists of four entries with three equal entries. |
> | 3 Story fit | Do the lists of one story agree more with each other than with the lists of other stories of the same product? | A difference of 0.15 or more, and the exact test passes for each model. |
> | 4 Model agreement | Do the two models agree on a story? | Reported, with a fixed sentence if they do not agree. |
> | 5 Link control | Does a linker also link the requirements of a wrong story? | For each of the two linkers: wrong-story links are at most half as frequent. |
> | 6 Rated sample | Do you rate the entries of the models as specific more often than the control entries? | 20 points more than the entries of the generic table, and 20 points more than the entries of a different story. At most 2 of 10 model entries wrong. The same direction with the majority of the three raters. |
>
> **The sentences.** Pass: "stable across repeats, and more specific to the story than a generic table". Failure: "a generic list, not better than a checklist". A failure gets the same place and the same weight as a pass. The note also fixes one sentence for each case in which neither sentence is true: the run stopped, the structure check failed, the lists were not stable, too many entries were wrong, or the sample was not rated. Each of these cases is "not a pass".
>
> **The generic table.** A Claude model wrote 6 general entries. It did not know the products or the stories. A second Claude model checked them. The table is committed. You approve how it was made and its fingerprint (SHA-256). You do not see its rows before your ratings are locked. Reason: an entry has only four values, so you would recognise the rows on your sheet. One more secret value, the sample salt, fixes the order of the entries on your sheet. You approve its fingerprint also.
>
> **Your part.** On Day 3 you rate 72 entries from 9 stories with the letters S, G or W. The rule is one page. It takes about 1 hour. Then your file is locked. The lock must come before Wednesday 18 November at 09:00. Then Gemini and GPT rate the same entries. If you say yes to the link sheet, you then rate about 30 links (15 minutes). If cut-list item 1 applies, you rate 48 entries from 6 stories and no links.
>
> **Do not open before your ratings are locked:** each file in the folder `coded_project/real_test_cases/study2_threat/`, except the three files of your sheet; the folder `coded_project/secreqgen/data/threat_prompts/`; the two files `threat_step_designs.json` and `threat_step_judges.md`; the closed annex (Appendix D) of the specification; the scratch folder of a test run.
>
> **What leaves your machine.** For the AI raters: the 9 stories with one line about each product, the 72 entries (four values each) and the rule page. They go to Google and to OpenAI under your accounts, as in the review.
>
> **What the thesis will not say.** That this is a threat model. That it gives a likelihood or a risk assessment. That it is validated.
>
> **With the words "threat note approved" you approve:** the four lists and their wording (their full text is at the end of this page); the run and its time limits; the six checks and their limits; the sentences; that the step was added in the final week, after the main results, runs one time and is reported whatever the result; the generic table and the sample salt by their fingerprints; that you read this page, and that a second Claude model checked the other parts of the note against the plan and the lock.
>
> **Questions for you (yes or no).**
> 1. Before the build starts: can the AI make these local commits, with no push? The code, the tests and the prompts of the threat step in `coded_project/secreqgen`; section 17 and its dated lines; the folder `coded_project/real_test_cases/study2_threat/`; the two drafts in `final_week/`; one dated line in the analysis lock and the changes of the safe wording file; the lock of your threat labels and of the AI rater files. With a no, you make each commit yourself with the commands that the AI gives you.
> 2. Do you rate the full form of 72 entries? A no means the short form of 48 entries.
> 3. Do you rate the link sheet after your threat ratings are locked?
> 4. If Study 2b stops early or is not run: can the threat run start after a dated line in section 16? With a no, the threat step then gets its "not run" line.
> 5. If the AI raters do not end before Tuesday 22:00: is the rated sample then reported with your labels alone, as "one human rater"? With a no, the rated sample then counts as not done.
> 6. Do you accept that you read this page, and that a second Claude model checks the other parts of the note? With a no, you read the full note.
>
> **The four lists.** The text of `closed_lists.txt` (1.2).

### 12.3 How each answer is used

- Question 1, no: the AI makes no commit for this step. It gives the author each commit command in the order of section 14.
- Question 2: the form line of the records part.
- Question 3: the line `Link sheet: yes.` or `Link sheet: no.`
- Question 4, yes: the line `Study 2b closed: the author permits the start.` Without this line the option `--study2b-closed` gives FAIL.
- Question 5, no: when the AI raters are not delivered, the dated line is `Check 6: not done.` and not `AI raters: not delivered.`
- Question 6, no: the approval line says "He read the full note."

## 13. What the thesis may say and may not say (section 6.7)

### 13.1 It may say

- What the step produces, with the words of SW-55 and the names of 1.4.
- That it was added in the final week, after the main results were known, that section 17 fixed its lists, limits and sentences before the first test call, that the registered run ran one time, and the number of small test runs before it (SW-58, 8.2).
- The numbers of the run: the plan of 90 threat calls, 30 link calls and 15 control calls, the number of final calls, the number of accepted calls, and the counts of the structure check.
- The sentence of the outcome (8.2), the table of the six checks, and each fixed addition.
- "Stable across repeats", followed by: "The repeats ran at the registered temperature of 0.1."
- "More specific to the story than a generic table, in a blind rating of N entries by one human rater. Two AI raters rated the same entries." With the agreement values. With the fallback of 7.7: "No AI rater rated the entries."
- The story-fit test as "the exact Wilcoxon signed-rank test, 15 stories, one test for each model", with p as lock 3.5 writes it, and with the words "a guard: the 15 differences are not independent".
- The links only as section 8.2 permits.
- The sources of the lists only as 1.5 permits, with the words of SW-56 (13.4).
- The limits:
  - No ground truth and no check against real attacks.
  - 15 stories that were written to need the documents, 3 products, 2 models.
  - Repeats at temperature 0.1 are near each other by design.
  - Checks 2 and 3 compare only the agent category and the access route. No check tests if a capability level or a rank is right.
  - Check 3 shows that the lists change with the story and its passages. It does not show that a change is right. The 15 differences of check 3 are not independent.
  - Each story names a role, and several stories name the attack that the feature must stop. So a model can take an agent from the story text.
  - One human rater, who is the author and a junior engineer. Gemini and Gemma come from one company.
  - The sample is small: the fixed text of 7.9.
  - Each limit is a convention.
  - An entry has four values and no text.
  - The prompt has one example.
  - "Before the registered run, <n> small test runs of one story of the study tested the answer format, and the wording of a prompt changed <k> times after such a run. So the structure check is not a test of a first prompt."
  - A model made the links. The control shows only that the linker does not link each requirement to each entry. With 7 or 8 units for each linker, a ratio near one half can fall on each side by chance.
  - Each model got its own stored passages, so a difference between the models can come from the model or from the passages.
  - The Keycloak requirements were written with a hand-written threat list in the prompt.
  - The effect of the documents on this step was not measured.

### 13.2 It may not say

- "Threat model", "threat modelling component", "performs threat modelling", "likelihood", "risk assessment", "risk score", "validated", "accurate", "correct threats", "complete", "covers the threats".
- That the mapping feeds a risk assessment, or that it is a profile of a product.
- That the step implements, follows or complies with NIST SP 800-30 or CVSS. That the capability level maps to a NIST level or to the CVSS metric Attack Complexity.
- That documents or retrieval make the mapping better. No arm without documents exists. The answer to that question is "not measured, future work".
- A p-value other than the two of check 3. A pooled p-value. A p-value for a sub-row. "Almost significant", "trend", "marginal". The word "significant" for a p of check 3.
- That the entries fit the story because check 3 passed.
- "The two models agree, so the mapping is right." Agreement is not correctness. Stability is not correctness.
- "The mapping depends on the model." The design cannot separate a model from its passages.
- That the capability level or the rank is stable or right.
- "Experts rated the entries." "The raters confirmed the entries." The word is "rated".
- "The requirements address the threats" as a finding. That the control shows that a link is correct. That the control pairs of the link sheet were hidden.
- "The step ran one time", without the number of the small test runs.
- A result for one story or one model as the result of the step.

### 13.3 What a full threat model needs beyond this step

A full threat model starts from a picture of the system: for example a data flow diagram with the assets, the entry points and the trust boundaries, checked by a person who knows the system. It lists the threats for each element of that picture with a named method. It gives a designed response for each threat, and it traces each response to a requirement and a test. Experts give each threat a rating of how probable and how harmful it is, on a stated scale. A review compares the result with real incidents and with the team of the product, and it is done again when the system changes. The step of this thesis gives one input for that work: a draft list, not checked against real attacks, that a person must correct. The list says, for one feature, who can attack it and by which route. It has no system picture, no threats for each element, no designed response, no risk value and no check against real attacks. Chapter 1 and Chapter 7 say this in one paragraph. The text cites only sources of the verified literature list.

### 13.4 The changes of the safe wording file

The three changes are one commit, before the first small run. The machine check of the drafts uses this file, so a sentence that 13.2 forbids must not stay in it as SAFE.

- **SW-56 is replaced.** The old text says that the lists "follow" the two standards. The new text: "The agent categories are a reduced list, adapted from the taxonomy of threat sources in NIST SP 800-30 Rev. 1, Appendix D. The access routes use the four values of the CVSS Attack Vector metric. CVSS uses these values for the path to a vulnerability, not for a property of an agent. The definitions are texts of this thesis." Its condition stays: use it only if section 17 holds the line `Sources: verified by a second model.` In the other case the thesis uses the fallback wording of 1.5.
- **SW-58 is changed.** The old text gives 90, 30 and 15 calls as a fact of the run. After a stop or a skipped call these numbers are false. The new text: "The step was added in the final week, after the main results were known. Section 17 of the lab notebook fixed its lists, limits and sentences before the first test call. The plan of the run had 90 threat calls (15 stories, 2 models, 3 repeats), 30 link calls and 15 control calls, which link the entries to the requirements of a different story. <n> of these 135 calls were final, and <n> gave a valid answer. A threat call does not see the requirements, so it cannot copy them."
- **SW-59 gets new variants.** The variants U, W, N, R and C of 8.2 are added. The pass variant is followed by the temperature sentence. The addition gets two forms. With the AI raters: "... and Gemini and GPT rated the same entries after his file was locked." With the fallback of 7.7: "... No AI rater rated the entries."

## 14. The build order

About 7.3 hours of agent work for the core, and about 2.2 hours for three optional parts. Only steps 10, 11 and 12 need a local model. Steps 4, 8 and 11 use Claude models, and optional part A also calls Gemini and GPT for its smoke test. These are not local models.

| Step | Work | Hours | Local model |
|---|---|---|---|
| 0 | The author answers question 1 of 12.2 (the commits). No file of the step is committed before the answer. | 0 | No |
| 1 | The closed lists, the five prompt files, the three texts for the raters, the constants, the validator, the removal of the blocks, the prompt builder, the assertions (first part of `run_threat_mapping.py`) | 0.9 | No |
| 2 | The plan, the guards, the log of starts, the lock file, the signals, the hard stop, resume, the manifest | 1.6 | No |
| 3 | The tests U01 to U54 | 1.3 | No |
| 4 | At the same time as steps 1 to 3: the generic table (drafter and checker), the sample salt, the check of the two standards | 0.4 | No |
| 5 | The analysis script (`checks`, `lock`, `score`) and the tests U55 to U63 and U66 to U68 | 0.9 | No |
| 6 | The sheet builder (`entries`) and the tests U64, U65 and U69 | 0.5 | No |
| 7 | The draft of section 17 (fixed text and records part), the page for the author, the changes of the safe wording file | 0.5 | No |
| 8 | A second Claude model checks the draft of section 17 and the page against the plan, the lock and this specification (first part of M1). Repairs. Then the first commit: section 17 with an empty approval line, the prompt files, the script, the tests, the texts for the raters, the generic table and the salt. Then the dated line of the lock with the SHA-256 of the fixed text, and its commit. | 0.3 | No |
| 9 | The three test logs (9.11). A dry run for a scratch folder. | 0.1 | No |
| 10 | The small run: `KC-S2-003`, one repeat, both models, into a new scratch folder. Only when no other model job runs. Then the copy of its record into `study2_threat/small_runs/<n>/`, its row in the table of small runs, and a commit. | 0.1 | **Yes** |
| 11 | The second Claude model compares the script, the prompts and the tests with this specification (second part of M1, record in `build_review.md`). Repairs. Then the tests, the logs and the small run again. | 0.7 | **Yes** (the small run) |
| 12 | The author reads part 1 and says "threat note approved". The AI writes his answers and the approval line into the records part, commits, makes a dry run for the real folder, and starts the registered run after Study 2b is complete. | (about 1 machine hour) | **Yes** (the run itself) |
| A | Optional: the rater wrapper, the test U71, its smoke test with invented entries | 1.5 | No |
| B | Optional: the link sheet (`links`) and the test U70 | 0.4 | No |
| C | Optional: `status` and `show` | 0.3 | No |

Rules for the order:

- Before the approval, at least steps 0 to 4 and 7 to 11 are done (about 5.9 hours). Steps 5 and 6 come before the approval if the time permits. If not, they end on Tuesday morning. Then each of these tools is committed, with its hash as a dated line in the records part, before it reads a record of the run. Its tests use invented records. This specification closes each detail of the checks and of the sample, so such a tool decides nothing after the data exist.
- The first commit of step 8 comes before the first small run. After it, no list, limit, sentence or draw rule changes. If a fault is found in the fixed text, the rule of 12.1 applies.
- If a small run shows invalid answers, the builder can change the wording of one of the four prompt files that are not `closed_lists.txt`, commit the file, and run the small run again. He reads reason codes and field names only. Each small run and each change gets its row in the records part. After the approval no prompt changes.
- CHOICE 49: the build cut order. It is fixed before the run and written into the fixed text. Cut 1: optional part B, the link sheet. The records part then gets `Link sheet: no.` Cut 2: optional part C. `show` calls no model, so it is built after the freeze, before Day 7. Cut 3: optional part A, the rater wrapper. Then the fallback of 7.7 applies. Reasons: the sum of the core and the options is about 9.5 hours, above the limit of 8 hours of the judges. The core gives each of the six checks. The link sheet is the first cut of the plan and of the judges. Decision 13 asks for the AI raters, so the wrapper is the last cut.
- Optional part A can be built by a second builder at the same time as steps 2 to 6, because it needs only the rule page, the instruction text and the form of `sheet.json`. It must pass its smoke test before Tuesday 14:00.
- After the run, on Tuesday: `checks`, then `build_threat_sheet.py entries`, then the cue review (7.4), then the rating of the author and the lock, then the link sheet (if used), then the AI raters, then the locks, then `score`.

## Appendix A. The prompt files

### A.1 `threat_system_prompt.txt`

```
You are a security analyst. You map one user story of a software product to threat agents. A threat agent is a kind of person or organisation that can cause harm through the feature of the user story.

You use only the closed lists that the user message gives. You never write a value that is not in a list.

Respond with one valid JSON object and no other text.
```

### A.2 `threat_user_prompt.txt`, without the example block

```
## Closed lists

$closed_lists

## Example of the form

This example is for an invented product. It is not from the product documentation below. It shows the form of the answer. Do not copy its values.

<the example block of Appendix D>

## System context of the product

=== START OF THE SYSTEM CONTEXT ===
$system_context
=== END OF THE SYSTEM CONTEXT ===

## Product documentation

These passages come from the documentation and the source code of the product. A search selected them for this user story.

=== START OF THE DOCUMENTATION ===
$retrieved_context
=== END OF THE DOCUMENTATION ===

## User story

ID: $story_id
Title: $story_title
Story: $story_text
Acceptance criteria:
$acceptance_criteria

## Task

List the threat agents that are most relevant for this user story in this product. Use the system context and the documentation to understand the product and the feature.

Rules:
1. Give 3 to 5 entries.
2. Each entry has exactly four fields: category, attack_vector, complexity_capability, relevance_ranking. Add no other field.
3. Write each value exactly as the closed lists write it. relevance_ranking is a whole number from 1 to 5, not text.
4. No two entries have the same category together with the same attack_vector.
5. Choose the entries for this user story and this product, not for software in general.
6. Use the value "other" only when no category of List A fits.
7. For the category accidental_actor, write the capability level low.

## Answer format

Respond with one JSON object that has exactly one field, "threat_mappings". Its value is the list of your entries, in the form of the example. Write no text before or after the JSON object.
```

### A.3 The example block

Appendix D holds it. It is closed to the author until his threat ratings are locked.

### A.4 `link_system_prompt.txt`

```
You are a security analyst. You decide which security requirements address which threat agent entries of one user story.

You use only the text of the user message. Respond with one valid JSON object and no other text.
```

### A.5 `link_user_prompt.txt`

```
## Closed lists

The entries below use these lists.

$closed_lists

## User story

ID: $story_id
Title: $story_title
Story: $story_text
Acceptance criteria:
$acceptance_criteria

## Threat agent entries for this user story

$entries_block

## Security requirements of the same product

$requirements_block

## Task

For each entry, name the requirements that address it. A requirement addresses an entry when it clearly reduces what this agent can do to the feature of the user story through this access route.

Rules:
1. Judge each pair of one entry and one requirement by itself.
2. If no requirement addresses an entry, give an empty list for that entry.
3. Use only the labels of the entries (E1, E2, ...) and of the requirements (R1, R2, ...) that this message gives.
4. Do not add an entry or a requirement.

## Answer format

Respond with one JSON object that has exactly one field, "links". Its value is a list with one object for each entry, in the order of the entries. Each object has exactly two fields: "entry" (the label of the entry) and "requirements" (the list of the labels of the requirements that address it). Write no text before or after the JSON object.

Form: {"links": [{"entry": "E1", "requirements": ["R2", "R4"]}, {"entry": "E2", "requirements": []}]}
```

`$entries_block` has one line for each entry: `E1: category = <value>; access route = <value>; capability level = <value>; relevance rank = <value>`. `$requirements_block` has, for each requirement, the line `R1. <title>`, then the description, then an empty line.

## Appendix B. The texts for the raters

### B.1 `threat_rules.md` (one page)

```
# Rules for the label S, G or W (threat agent entries)

*Fixed before the first label. Sections 1 to 6 are the same text for the human rater and the AI raters. Section 7 is for the human rater only.*

## 1. What you do

Software wrote the entries below. Each entry names a threat agent: a kind of person or organisation that can cause harm through the feature of a user story. You read one story and one entry. You give the entry one letter: S, G or W.

Some entries are control entries: they were not written for this story. You are not told which entries are control entries, and you do not try to find them.

You judge only if the entry fits this story. You do not judge if the entries of a story are complete.

## 2. The four fields of an entry

<the text of closed_lists.txt, without change>

## 3. The three letters

| Letter | Meaning |
|---|---|
| **S** | Specific and plausible. The entry fits this story, and words of the story or of its acceptance criteria show why this agent or this access route matters for this feature more than for most other features of the product. |
| **G** | Generic. The entry is plausible, but it fits most features of the product in the same way. |
| **W** | Wrong. The entry does not fit this story. |

## 4. How to decide: four steps

1. Read the story and its acceptance criteria. Say to yourself what the feature does and who uses it.
2. Test for W. The entry is wrong in each of these cases:
   - this kind of agent has no sensible way to reach or to use this feature;
   - the access route is not sensible for this agent and this feature;
   - the category is `other`, so the entry names no agent;
   - the category is `accidental_actor` and the capability level is `intermediate` or `advanced` (the lists say: for accidental_actor write low).
   If one case applies: **W**.
3. Test for S. Find words in the story or in its acceptance criteria that make this agent or this access route matter for this feature in particular. If you can point to such words: **S**.
4. In each other case: **G**.

## 5. Rules for hard cases

1. In doubt between S and G: G. The letter S needs words that you can point to.
2. In doubt between G and W: G. The letter W needs a clear reason.
3. The capability level and the rank never make an entry S. The rank never changes the letter. The capability level changes the letter only in the last case of step 2.
4. Judge each entry by itself. Two entries of one story can be equal. Give equal entries the same letter.
5. Use general security knowledge. Do not use what you know about real incidents of this product.
6. An entry that fits a different feature of the product, but not this feature, is W.
7. The role in the first words of the story ("As an admin", "As a developer") is not enough for S. S needs words that say what this agent can get or damage through this feature, or how the agent reaches it.

## 6. Five examples (invented, not from the study)

Story of an invented library web site: "As a librarian, I want to import member records from the city register so that I do not type them." Acceptance criteria: 1. A librarian uploads a file from the city register. 2. The site adds or updates the member records. 3. The site keeps a log of each import.

| Entry (category, access route, capability level, rank) | Letter | Why |
|---|---|---|
| external_organization, network, intermediate, 4 | S | The story takes data from a different organisation, the city register. |
| trusted_insider, network, low, 4 | S | The story lets a librarian change many member records with one file. |
| external_individual, network, low, 4 | G | A person on the internet is a possible agent for each feature of a web site. No word of the story makes this agent matter more here. |
| privileged_insider, network, low, 3 | G | The story names no action of an administrator that can cause harm. An administrator is a possible agent for each feature. |
| accidental_actor, physical, advanced, 5 | W | The lists say low for a mistake, and the story has no hardware part. |

## 7. For the human rater only

- **Note.** For each S, write the words of the story that you used. For G and W the note is optional. Write the note without commas.
- **Answer file.** `labels_threat_george.csv` has one row for each item: `item,label,note`. The label is one capital letter: S, G or W.
- **Time.** About 50 seconds for each entry. The file must be locked before Wednesday 18 November 2026 at 09:00.
- **Do not open** another file of the folder `study2_threat`. The three files of your sheet are this page, `threat_sheet.md` and the answer file.
```

### B.2 `link_rules.md` (short)

```
# Rules for the label Y, P or N (links)

## 1. What you do
Each item shows a user story, one threat agent entry for that story, and one security requirement. You say if the requirement addresses the entry.

## 2. The three letters
| Letter | Meaning |
|---|---|
| **Y** | Yes. The requirement clearly reduces what this agent can do to this feature through this access route. |
| **P** | Partly. The requirement helps in part, or in an indirect way. |
| **N** | No. The requirement does not address the entry, or it is about a different feature. |

## 3. How to decide
1. Read the story. Read the entry: who, from where, with what skill.
2. Read the requirement. Ask: if the product does this, is it harder for this agent to cause harm through this feature, by this route?
3. Clearly yes: Y. A little, or only in an indirect way: P. No: N.
4. In doubt between Y and P: P. In doubt between P and N: N.

## 4. For the rater
Answer file: `labels_links_george.csv`, one row for each item: `item,label,note`. Do not try to find where an entry or a requirement comes from.
```

### B.3 `ai_rater_prompt_threat.md`

The file has a short header for the reader, then a line `---`, then this instruction text:

```
You are a rater in a blinded review of threat agent entries. Each entry below is a possible threat agent entry for the user story. Software wrote the entries. Some entries are control entries: they were not written for this story. Your task is to give each entry one letter.

Work only with the text in this message:

- Do not use tools or a web search.
- Do not try to find which system made an entry, or which entries are control entries.

## The rules

{{RULES}}

## The story

{{STORY}}

## The entries

{{ITEMS}}

## Your answer

Answer with one line for each entry, in the order above, and with no other text. Each line has three parts with commas between them: the item number, the letter, and a reason of 25 words at most. The letter is one capital letter: S, G or W. Do not use a comma inside the reason. For the letter S, name the words of the story that you used.

The form of a line is:

R00,LETTER,reason in a few words
```

## Appendix C. Test values of the public rules

The function `rank` hashes the text `20261116|` plus the parts joined with `|`. The function `rank_secret` hashes the salt, then `|`, then the parts joined with `|`. Three test values:

- `rank("demo")` hashes the text `20261116|demo` and gives `ad7546ab330381fa6465c9c6d2ad06439a75bde0ed513d2a39ddc0d7299013c2`.
- `rank("control_test", "KC-S2-001", "qwen3.8:27b", 0)` hashes the text `20261116|control_test|KC-S2-001|qwen3.8:27b|0` and gives `2c30c12fa751b7b5322dbc055c8631cdd17592fd562d93d9653633f6f9ebe6d9`.
- `rank_secret` with an invented salt of 64 zeros and the same parts hashes the 64 zeros plus `|control_test|KC-S2-001|qwen3.8:27b|0` and gives `f56791c00c8616d04282d4c32b8782820d77e8ba70433a67d4d4e2c852de8085`.

This appendix has no value of a draw with the real salt.

**The control units** (`start` = 0; shift: mastodon 4, keycloak 4, bitwarden 3):

The control story of MT-ADV-001 is MT-ADV-005, of MT-ADV-002 is MT-ADV-001, and so on. The control story of KC-S2-001 is KC-S2-005, and of BW-S2-001 is BW-S2-004. The generator models take turns over the 15 stories in the order of 3.4, from `qwen3.8:27b` for MT-ADV-001: so KC-S2-001 has the entries of `gemma4:26b`, and BW-S2-001 has the entries of `qwen3.8:27b`. The linker is always the other model.

8 units have the entries of `qwen3.8:27b` (linker `gemma4:26b`), and 7 units have the entries of `gemma4:26b` (linker `qwen3.8:27b`). Outside Keycloak the linker `gemma4:26b` has 6 units and the linker `qwen3.8:27b` has 4.

**The sample stories**, sorted by `rank("sample_story", story_id)` inside each project. The first 3 are the sample when each story is eligible:

- mastodon: MT-ADV-001, MT-ADV-002, MT-ADV-004, MT-ADV-003, MT-ADV-005
- keycloak: KC-S2-005, KC-S2-002, KC-S2-001, KC-S2-004, KC-S2-003
- bitwarden: BW-S2-002, BW-S2-001, BW-S2-004, BW-S2-005, BW-S2-003

Sheet order of Part A: KC-S2-002, MT-ADV-001, BW-S2-001, BW-S2-002, KC-S2-005, MT-ADV-002. Sheet order of Part B: BW-S2-004, MT-ADV-004, KC-S2-001.

**The table for the defence:** story BW-S2-001, model `qwen3.8:27b`, repeat 1 (if that list was accepted). The next stories in this order are KC-S2-004, BW-S2-004 and BW-S2-005.
