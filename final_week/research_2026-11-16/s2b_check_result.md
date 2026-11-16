# The error check of Study 2b: result of 16 November 2026

*Exploratory. No label of a registered study changed. The numbers are for a sample, and the judges are AI models.*

## What was judged

- Study 2b (15 November) made 1,741 requirements in five ways. A script drew 450 at random (seed 20261116), 30 for each of the 15 stories: documents only 12, documents with no word about citing 6, documents and orders 6, no documents 3, orders only 3.
- The 60 requirements of the review were mixed into the sample with no mark. So 510 items were judged.
- Each item got a letter by the rules of the review (`review_v2/labelling_rules.md`): S (specific and supported), G (generic and correct), U (a wrong or unsupported statement about the product).
- Three levels: two Sonnet judges, one Opus judge that saw both opinions, and one Fable judge for each story with the final call. No judge saw which way or which model wrote an item. The judges could search the documentation folder and the repository themselves.

## Can the judges be trusted?

| Pair, on the 60 review items | Same letter | Kappa |
|---|---|---|
| Final call and Gemini | 52 of 60 | 0.79 |
| Final call and GPT | 46 of 60 | 0.64 |
| Gemini and GPT (the review raters) | 47 of 60 | 0.66 |

- Where Gemini and GPT agree (47 items), the final call gives the same letter on 43.
- Between the levels, on all 510 items: Sonnet 1 and Sonnet 2 agree on 432; Opus and the final call agree on 496.
- 407 items had three equal letters before the final call. The final judge changed 2 of them. 63 of the 407 were a control sample that the final judge checked in full: 0 changed.

## The final letters, of 100 requirements

| Way | Items | S | G | U |
|---|---|---|---|---|
| No documents, no orders | 45 | 2 | 58 | 40 |
| Orders only | 45 | 4 | 80 | 16 |
| Documents only | 180 | 51 | 12 | 37 |
| Documents, no word about citing | 90 | 39 | 34 | 27 |
| Documents and orders | 90 | 52 | 10 | 38 |
| All three ways with documents | 360 | 48 | 17 | 35 |

By product, with documents (120 items each): Bitwarden S 52, G 23, U 24. Keycloak S 39, G 5, U 56. Mastodon S 53, G 22, U 24.

By model, documents only (90 items each): Gemma S 58, G 6, U 37. Qwen S 44, G 18, U 38.

## The kinds of error

| Kind of error | With documents (125 U of 360) | No documents (25 U of 90) |
|---|---|---|
| A real name in a wrong form | 39 | 5 |
| A real name used for a different feature or case | 34 | 1 |
| A real name with a detail that the evidence does not support | 19 | 1 |
| A name that exists in no local file | 16 | 14 |
| A fact that the evidence contradicts | 11 | 3 |
| Not a usable requirement | 6 | 1 |

- 36 of the 39 "wrong form" errors are Keycloak. About 17 use raw template text of the documentation as a real command (for example `kc.bootstrapadmin`). About 12 use a constant or a property name of the source code as the option that an operator sets (for example `quarkus.http.proxy.proxy-address-forwarding`).
- Keycloak has 67 of the 125 errors with documents. Bitwarden and Mastodon have 29 each.

## What it shows, and its limits

1. The picture of the review holds on a larger sample: with documents about half of the requirements are specific and supported (48 against 3 of 100), and the share with a wrong or unsupported statement does not fall (35 against 28 of 100).
2. The orders "use and cite" change nothing: "documents only" and "documents and orders" give the same letters.
3. Keycloak is the product with the problem, and its main error is the form of a name.
4. With no documents, the main error is a name that does not exist.

Limits: 450 of 1,741 requirements. The judges are Claude models (Sonnet, Opus, Fable), not the review raters. U follows the labelling rules: "unsupported" means that the evidence, the documentation folder and the repository do not show the statement. No test was run: these are counts.

Files: `s2b_check_final_labels.json` (each item with its way, the four letters, the kind of error and the reason of the final judge). The sample, the key and the scripts are in the scratch folder of the session (`scratchpad/research/s2b_check/`).

## Addition (13:32): where the names of a requirement come from, and the errors

A Sonnet agent sorted the 360 judged requirements with documents by the source of their code-like names. Each record of the experiment holds the full prompt, so a script can see what the AI received: 4 documentation passages and 4 one-line code-search hits for each generation.

| The requirement uses ... | Items | With the final letter U |
|---|---|---|
| names from documentation passages only | 100 | 21 (21 of 100) |
| one or more names that the AI saw only in a one-line code hit | 90 | 48 (53 of 100) |
| one or more names that were not in its text at all (from memory) | 191 | 88 (46 of 100) |
| no product name of its own | 44 | 5 (11 of 100; 33 are generic) |

(A requirement can be in row 2 and in row 3. 65 are in both, and 37 of these have a U.)

- With a code-hit name against without: 53 against 29 of 100 (Fisher p below 0.001). By product: Keycloak 25 of 27, Bitwarden 14 of 29, Mastodon 9 of 34. For Mastodon there is no difference (26 against 23 of 100).
- In 36 of the 125 errors, the wrong statement itself holds a code-hit name. An agent read 12 errors with such a name: in 9 the wrong statement is about that name.
- A name from memory goes together with a U as strongly as a code-hit name. So the data fit this sentence at least as well: "each name that is not in a documentation passage raises the risk of an error".

Limits: a requirement with more names has more chances of an error. Requirements of one generation are not independent, so the p-values are too small. Keycloak carries most of the code-hit effect. The name rules miss some names and add some. Script and output: `scratchpad/research/s2b_check/hit_names/`.
