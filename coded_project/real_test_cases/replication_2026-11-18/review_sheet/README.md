# Blinded review sheet: what to do

This sheet is for a human reviewer. No human label exists yet. The automated analysis does not use this sheet.

## What you get

- `review_sheet.md`: 100 generated security requirements, 10 for each of ten products. Each item shows the story, its acceptance criteria and the requirement.
- `sources/<story>.md`: the passages that the tool read for that story (documentation and code-search hits). The file joins the passages of both versions of the tool, so it does not show which version wrote an item.
- `human_labels.csv`: one row for each item. You fill in the columns `label`, `kind`, `where` and `note`.
- The rules: `coded_project/real_test_cases/study2/review_v2/labelling_rules.md` (sections 3 to 5). They are the rules of the earlier reviews.

The sheet does not show which version of the tool wrote an item, which model wrote it, or the label of the AI judges. A passage number in the text of an item was removed, because only one version writes it. The writing style can still give a hint. Do not use it.

## The three labels

| Label | Meaning |
|---|---|
| S | The requirement states one or more facts about a named part of this product, and each one is supported by the documentation or the source code. |
| G | The requirement states no fact about a named part of this product. It is a general requirement. |
| U | One or more stated facts about the product are wrong or have no support. Or the text is not a usable security requirement. |

A sentence that asks for something (MUST, SHOULD) is not a stated fact. A value that the requirement sets is its own choice. A name that only repeats the story or the system description is not a stated fact.

## How to check a stated fact

1. Look in `sources/<story>.md` first.
2. Then search the documentation folder of the product, then its source tree. Both paths are at the start of each product in `review_sheet.md`, below `coded_project/real_test_cases/`. Example: `grep -rn 'MAX_SESSION_ACTIVATIONS' mastodon/docs`.
3. A name that exists only in test code counts as not found.

For S, write in `where` the file and the line that support the main fact. For U, write the kind (name not found, unsupported detail, wrong fact, wrong name form, wrong purpose or case, not usable) and where you looked.

## Rules for the blinding

- Do not open the folder `key_do_not_open` before each label is given.
- Do not open `runs/`, `judging/`, `analysis/` or `report/` of this experiment before each label is given. They show the labels of the AI judges or the version of an item.
- Give each label from the evidence. Do not change a label after the key is open.

## Time

About 3 minutes for an item with no named part, and up to 10 minutes for an item with many names. Plan 7 to 10 hours for the 100 items. You can do one product (10 items) at a time.

## After the labels

Run `python3 scripts/repl_review_score.py` from the experiment folder. It stops while a label is missing. With each label given, it opens the key and prints, for each version of the tool, the counts of S, G and U by your labels, and how many of your labels equal the label of the AI judges.
