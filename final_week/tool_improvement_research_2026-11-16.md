# How to improve the tool: research result of 16 November 2026

*Status: draft 2 (12:55). The main AI session wrote draft 1 from the answers of nine research agents. Two reviewers attacked it: a methodologist (Opus) and an engineer (Sonnet). The main session decided on each of their 38 points, and this draft holds the result. Nothing in it is approved by the author. No model ran for this research. Each number is exploratory: it comes from stored records, from AI readers and from small samples. The full answers and the two reviews are in `final_week/research_2026-11-16/`.*

## 1. The question

The tool writes security requirements for a user story. With documentation it names many more real things of the product. But the review shows that a requirement with documents still gets the letter U (a wrong statement, or a statement with no support) in 30 to 51 of 100 cases. Why, and which changes can lower this number?

## 2. What the data show

**2.1 The tool gives the AI too little of the correct documentation.** (confidence: high for the counts, medium for the causes)

- One story gets 2 to 5 documentation sections (usually 4 or 5), 557 to 1,743 tokens. A third to a half of this text comes from pages that the answer key of the story does not name.
- Of the names that a good answer needs, the passages hold 87 of 100 for Mastodon, 46 of 100 for Keycloak and 31 of 100 for Bitwarden.
- The names are not absent. The documentation folder holds 98 to 100 of 100 of them for Keycloak and Bitwarden. So the search selects wrong sections.
- Why it selects them is not measured yet. Nobody logged the search scores. A proxy count says: of 90 missed names, a word search finds 62, and 20 are in the class "other". The search text starts with words from a fixed list of security words, and it leaves out the story sentence. The effect of the word list is mixed in a test (better for Bitwarden without it, worse for Keycloak).
- An upper limit, from a simulation with no model on the same 15 stories: a word search (BM25) together with whole small pages gives 94 to 99 of 100 names for Keycloak and Bitwarden inside 6,000 tokens, and 88 and 80 of 100 inside 3,000 tokens. The real gain will be smaller, because the stories were written from these pages.

**2.2 One-line code hits are a probable source of wrong statements.** (medium)

- A second model writes three search patterns, and the first matching code lines go into the prompt. These lines take 46 of 100 passage places, and 43 of 100 of them come from test files. They add 2 or 3 needed names in total.
- 31 of 100 requirements of the method with passages use a name that the AI saw only in such a line.
- Of 14 reviewed requirements with such a name, 11 got a U from one or both AI raters. Of 18 reviewed requirements with documentation names only, 8 got a U. The difference can be chance (p = 0.075).
- One fact points the other way: the method with the token list used more code-line names than the method with passages (41 against 31 of 100), and it got fewer U letters.
- The review key is open since 11:04. A split of these counts by method takes 10 minutes and no model. It needs the author's word, because the session does not open the key folder without it (decision 8).

**2.3 A name with no text about it goes together with a U.** (medium; partly true by the labelling rules)

- "Name only" means: the passages show the name, but no sentence about it. Examples: a one-line code hit, a heading with no text, a list entry.
- Review requirements with such a name got a U in 62 of 100 cases (Gemini) and 81 of 100 (GPT), on 21 items. Requirements whose names all have text: 7 and 29 of 100, on 14 items. A second agent with a different rule found 59 and 78 against 7 and 33.
- The labelling rules call a statement "unsupported" when the evidence has no sentence for it. So this measure follows the rule of the raters. It does not show that the statement is false: 5 of 11 such statements that an agent checked in the code are true.

**2.4 The Keycloak documentation is template source.** (high)

- 38 of 70 files hold template commands. The AI copies them as real commands (for example `kc.bootstrapadmin`). The tables with the default values are not in these files. They are in the code repository.

**2.5 The prompt pushes the AI to invent.** (high for the facts, medium for the effect)

- It orders 4 to 6 requirements on four fixed topics. Each of the 330 generations of Study 2b gave 4 to 6.
- It orders "supplement with OWASP ASVS best practices for any gaps" and "Use SPECIFIC values".
- Its two examples are invented, they are longer than the passages, and they state product facts with no source. The AI copies text from them in 15 of 100 requirements.
- The prompt of the method with passages also tells the AI to cite a token from a list that this method does not have.
- In a list of requirements, the first one uses a needed name in 86 of 100 lists, and the last one in 42 of 100.
- Each requirement cites an item number of the OWASP standard from the memory of the AI. 98 of 100 cited numbers exist. For the 12 most cited numbers, a keyword screen finds the correct topic in 23 of 100 requirements.

**2.6 Most U letters are a statement about a real name.** (medium)

- An analysis sorted the 30 review requirements with a U from one or both raters (10 of them from GPT only; the method of each item was not known). 18 give a real name a detail or a use that the evidence does not support. 7 use a name that the evidence of the story does not contain; 3 or more of these names exist in the product. 3 use a wrong form of a name. 2 state a wrong fact.
- A plain check "does this name exist?" marks about 5 of the 30.

**2.7 The source field cannot be checked now.** (high)

- No source entry of the tool holds a quote (0 of 2,428). 89 of 100 name a real file. So a file name does not separate a supported statement from an unsupported one.
- Published studies support two things: a script must check a quote, because small open models copy text exactly in 64 to 87 of 100 cases; and a true quote does not prove the statement. They do not show that a quote lowers the number of wrong statements.

**2.8 What we do not know.**

- No change was tested yet. Each cause above is a reading of stored data.
- One agent estimates that better text for the AI can remove about two thirds of the wrong statements at most. Its confidence is low.
- Hosted models can differ from the local ones: Qwen "thinks" by default on OpenRouter, the local builds use 4-bit numbers and most hosted ones do not, OpenRouter picks a provider at random unless the request fixes one, and the hosted context is much larger than the local one (16,384 tokens).

## 3. The order of work

The author wants one thing at a time. So each step below is built alone, tested alone, and judged before the next step starts.

| Step | What | Why here | Build |
|---|---|---|---|
| 0 | **The test runner, with the old tool unchanged.** A safety guard for the registered files, the OpenRouter client, the reader of the stored passages, a robust parser, the runner, and the script measures. Then the old prompts of Study 2b run two times on the hosted models. | Each later step needs a "before" number and a noise value. This step also shows if the hosted models give the numbers of the Mac. | 15 to 18 hours of agent work; with agents in parallel about 5 to 6 hours |
| 1 | **No one-line code hits.** The code-hit blocks are removed from the stored passages. The same documentation passages stay. | It is a text operation of less than one hour. It changes no search, so its effect is clean. | below 1 hour |
| 2 | **Prompt with less pressure.** Delete "4-6", the topic list, "supplement with OWASP ASVS", "Use SPECIFIC values", the facts with no source in the examples, and the standard item numbers. Add one rule: say how the product is now only if a passage says it. | Its facts have high confidence, and it targets the main U kind. | 1 to 3 hours |
| 3 | **Search parts, tested with no AI model.** First a log of the search scores. Then, one at a time: the plain search text, the word search merged with the present search, whole small pages. Also the safe cleaning of the Keycloak templates. | A search test needs no generation, so it has no noise and costs nothing. Only the best variant gets a generation run. | 6 to 9 hours |
| 4 | **Source that a script can check.** Each passage is cut into numbered units ([P3.1], [P3.2]). The AI cites unit numbers. The script inserts the exact text and checks that each product name of the requirement is in a cited unit. | This is the author's idea of item R41. Numbers in place of copied text avoid copy errors and broken output. | 5 to 7 hours |

**Not before the freeze of the tool; future work in the thesis:**

- A name check after the writing, with one repair call. It reaches a small part of the U letters, and it needs a list of standard names.
- A code lookup by exact name with context lines, and a catalogue of options, routes and classes.
- A second pass that checks each statement. Its sources show better citations, not fewer wrong statements. If an agent is free, it can be tested on the 60 labelled review items with no new run, with a pass rule that is fixed first.
- Marks "no description", path and title in each chunk, removal of equal chunks: they need a new search index, so they follow step 3.
- New examples for the prompt: after step 2, as their own step.

**Not recommended:** three answers and a vote; one search for each acceptance criterion as the main search; a new embedding model; the whole documentation as the method of the tool (it does not fit the local context for Keycloak; one hosted reference run is possible).

## 4. The answer about a graph of the codebase

- Graphify is a real tool (PyPI name `graphifyy`). It reads Ruby, Java and C# on the local machine with no AI model, and it writes a file that a script can read. Nobody ran it for this research.
- For the requirements tool a code graph gives little. Most needed names are configuration keys inside text strings, and a symbol index holds only 21 to 24 of the 167 needed names. The names that the passages miss are in the documentation folder (36 of 37 for Keycloak, 48 of 50 for Bitwarden). So the document search is the fault.
- A real graph helps in one place: components and call paths for the draft threat model. Recommendation: one Graphify trial on Mastodon (3 to 4 hours), after the requirements tool is frozen. For the lists of routes, controllers and environment variables, plain patterns are sufficient.

## 5. How each step is judged

**5.1 The rules are fixed before the first run.** One dated line gives, for each step: one target number, its direction, the guards and the keep rule.

**5.2 The keep rule.** For each of the 15 stories, take the difference between the new and the old configuration (the mean of both models). Keep the step if all three are true:

1. The mean of the 15 differences is larger than two times its own standard error.
2. Both models show the same direction.
3. 10 or more of the 15 stories move in the correct direction.

Each configuration runs two or three times on the hosted models, so that the noise of the hosted runs is known. The cost is below one dollar for each step.

**5.3 The numbers, all by script.** Each number is counted against the same fixed reference for the old and the new configuration (the old passages, the documentation folder and the repository), never against the passages of the new configuration. Otherwise a number changes only because the passages changed.

1. Names found nowhere: of 100 requirements, how many use a name that is in no local file.
2. Name use: of 100 requirements, how many use a needed name that only the documents gave (the registered measure).
3. The count of requirements with a needed name for each story. A share can rise only because the AI writes fewer requirements. The count shows that.
4. The number of requirements for each story, and the share with no product name.
5. Sentences that say how the product is now and that hold a product name. A prompt can change such a sentence into an order (MUST), and the rules do not count an order as a statement. This count shows that effect.
6. For the search steps: needed names in the passages for each 1,000 tokens, and the share of passage text from the pages of the story.
7. Outputs that the parser cannot read, and prompts that are too long for the local model (limit: 12,288 tokens for the prompt).

**5.4 AI judges.** A script number is a proxy. Only blind judges can count wrong statements. With 30 items for each configuration, a difference of 15 points cannot be seen. So the judges label about 100 items for each configuration, the old and the new mixed, with the source field hidden. Sonnet judges first, then Opus, and Fable makes the final call. A few planted wrong requirements test if the judges find them.

**5.5 The final test.** The draft plan counts "name use" as its main number. Steps 1 and 2 remove names and requirements on purpose, so the improved tool can lose that test while it is better. The main number of the final test must be decided before the tuning starts (decision 2).

**5.6 What the thesis can say.** A tuning result is an idea, not a proof. The words are "the step changed the number X on the tuning stories", never "the step reduced wrong statements". Only the final test on new stories supports a claim, and its stories are also written by an AI from the documentation.

## 6. Protection of the registered work

- New code goes into new files (`scripts/tuning_lib/`, new prompt folders). No registered file changes.
- A guard permits writing only below `real_test_cases/tuning/` and `real_test_cases/final_test/`. It refuses each path below `study2`, `study2b` and `secreqgen/data`. It compares the hash list of the registered vector store before and after each run.
- The new search index does not use the vector store software of the old tool. It is one file of numbers and one file of text chunks. Its first test: with the raw documents, it must return the same five passages as the registered run, for each of the 15 stories.
- A run stops if a story gets no documentation passage.
- The old search text changes between two starts of Python (the order of its keywords is random). Before the final test, this order is fixed and the real search text is stored.

## 7. Decisions for the author (each yes or no)

1. Build step 0 (the test runner, the old tool unchanged)?
2. The main number of the final test: the share of requirements that blind AI judges call "specific and supported" (about 100 items for each tool), with "not more wrong statements" as the guard? No: it stays "name use", and then steps 1 and 2 can make the new tool lose the test.
3. Up to 20 dollars of the 50 on OpenRouter for the test runs?
4. After step 0: step 1, then step 2, then step 3, then step 4, each with its own yes?
5. A graph of the codebase only for the threat model, after the requirements tool is frozen?
6. One run of the old and the new configuration on the local models before the freeze (about one hour of the Mac)?
7. The date of the freeze: the draft plan says Wednesday 18 November at 20:00. Steps 0 to 4 need 28 to 38 hours of agent work. Does the date stay?
8. Can the session read the review key to split the counts of 2.2, 2.3 and 2.6 by method? It changes no letter and no result, and it is recorded with date and time.

## 8. Where the details are

- The nine research answers with each source: `final_week/research_2026-11-16/research_answers.md`.
- The two reviews of draft 1 (38 points): `final_week/research_2026-11-16/review_of_draft1.json`.
- The kinds of error in the 30 review requirements with a U: `final_week/research_2026-11-16/u_failure_analysis.md`.
- The name count over the 1,741 requirements of Study 2b: `final_week/research_2026-11-16/s2b_names_census_result.json`.
