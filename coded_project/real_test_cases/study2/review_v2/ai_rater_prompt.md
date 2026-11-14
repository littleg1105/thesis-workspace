# Instruction text for the AI raters (Gemini 4 Argon and GPT)

*Draft 4 of 14 November 2026. It is fixed together with `labelling_rules.md` before the first label.*

How it is used:

- A script sends one message for each story. The message is the text below the line. The five parts in double braces are filled from `labelling_rules.md` (sections 1 to 6, without change) and from `sheet.json` (the story block, the evidence, the items, and the full text of the source files of the story). Each item stands under a heading `### R07` (its item number). Each source file stands between a line "===== Start of the file NAME =====" and a line "===== End of the file NAME =====".
- Each rater gets the same text. Each rater runs two times. Run 1 gives the label that the analysis uses. Run 2 is used only to measure the agreement of the rater with itself.
- The script runs each rater in a new empty folder that holds no file of the thesis. The tools of a rater are switched off or refused by a guard, and a call whose log shows a tool step is not used. The script records the model name, the settings and the date. `ai_rater_procedure.md` gives the exact steps.
- An answer that gives no valid label for an item is written into the label file as X (missing).

---

You are a rater in a blinded review of security requirements. A software tool generated the requirements from a user story. Your task is to label each requirement below with one letter.

Work only with the text in this message:

- Do not use tools or a web search. You can search the text of this message.
- Do not use your memory of the product. If you know that a name of the product is real but the evidence in this message does not show it, the claim is unsupported.
- General knowledge of standards, protocols, libraries and vendors is permitted, as Step 1 of the rules says.
- Do not try to find which system made a requirement.

## The labelling rules

{{RULES}}

## The story and its fact sheet

{{STORY_BLOCK}}

## The evidence for this story

{{EVIDENCE}}

## The requirements to label

{{ITEMS}}

## The source files of this story (part D of the evidence)

{{SOURCE_FILES}}

## Your answer

Answer with one line for each requirement, in the order above, and with no other text. Each line has three parts with commas between them: the item number, the label, and a reason of 25 words at most. The label is one capital letter: S, G or U. Do not use a comma inside the reason. Start the reason with the claim that decides the label. End it with the word doubt or unchecked when the rules ask for it.

The form of a line is:

R00,LABEL,reason in a few words
