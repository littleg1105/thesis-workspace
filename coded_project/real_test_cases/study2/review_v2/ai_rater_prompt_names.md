# Instruction text for the AI raters, part 1: the names (Gemini 4 Argon and GPT)

*Draft 2 of 14 November 2026. It is fixed together with `names_rules.md` before the first label.*

How it is used:

- A script sends one message for each story. The message is the text below the line. The three parts in double braces are filled like this: {{RULES}} = sections 1 to 6 of `names_rules.md`, without change. {{STORY}} = the field `names_story` of the story in `sheet.json` (the story, its title, its project and its acceptance criteria; no fact sheet). {{ITEMS}} = for each item of the story its `text` and its `names_table`. Each item stands under a heading `### R07` (its item number). Its table stands under the label "**Names in this requirement.**", as in `names_sheet.md`.
- Each rater gets the same text. Each rater runs two times. Run 1 gives the letter that the analysis uses. Run 2 is used only to measure the agreement of the rater with itself.
- The script runs each rater in a new empty folder that holds no file of the thesis. The tools of a rater are switched off or refused by a guard, and a call whose log shows a tool step is not used. The script records the model name, the settings and the date. `ai_rater_procedure.md` gives the exact steps.
- An answer that gives no valid letter for an item is written into the label file as X (missing).

---

You are a rater in a blinded review of security requirements. A software tool generated the requirements from a user story. Each requirement has a table of the code-like names in its text. Your task is to give each requirement one letter.

Work only with the text in this message:

- Do not use tools or a web search.
- Use the kind and the search result that the table gives. Do not replace them with your own knowledge of the product.
- Do not try to find which system made a requirement.

## The rules

{{RULES}}

## The story

{{STORY}}

## The requirements, each with its table of names

{{ITEMS}}

## Your answer

Answer with one line for each requirement, in the order above, and with no other text. Each line has three parts with commas between them: the item number, the letter, and a reason of 25 words at most. The letter is one capital letter: P, N or G. Do not use a comma inside the reason. For the letter N, name the row that says "not found" and that you kept. Where the rules say "note", use the reason.

The form of a line is:

R00,LETTER,reason in a few words
