# Rules for the label P, N or G (the names in a requirement)

Note for the final test (17 November 2026): the stories of the final test have no fact sheet for you. Where these rules name the fact sheet, read: the documentation, the system description or the source code of the product. The rest of the rules is unchanged.

*Version 4 of 15 November 2026. This page is for part 1 of the review. The decision rules in sections 1 to 6 are the same as in version 3 of 14 November 2026. Only the wording is simpler. Sections 1 to 6 are the same text for the human rater and the AI raters. Section 7 is for the human rater only.*

## 1. What you do

Each requirement has a table of the code-like names in its text. A code-like name is a word that looks like a setting, an option, a command, a file, an endpoint or a class.

You read the requirement and its table. Then you give the requirement one letter: P, N or G.

You judge only the names. You do not judge if the requirement is correct.

## 2. The table

A script found the names in the text of the requirement. Each row of the table is one name.

**Name.** The word as the requirement writes it.

**Kind.** The kind comes from the fact sheet of the story and from AI classifiers. There are three kinds.

- **name of the product:** the product defines the name, or the requirement writes the name as if the product has it.
- **standard name:** a programming language, a library, a framework, a vendor or a standard defines the name.
- **not a name:** the word is a placeholder, an example value or an ordinary word.

**Did the search find it?** The answer comes from a text search.

- **found:** the fact sheet lists the name, or the documentation, the system description or the source code of the product contains it.
- **not found:** none of these contains the name.

**In the story or the system description?**

- **yes:** the story or the system description contains the same word, with the same capital and small letters. The story includes its title, its text and its acceptance criteria. Each tool that wrote a requirement received these texts. So the name was given to the tool.
- **no:** these texts do not contain the same word with the same capital and small letters.

## 3. The three letters

Step 1 of section 4 selects rows. Step 2 can remove some or all of them. A row that step 1 does not select is never left. The letter depends on the rows that are left after step 2.

- **P:** one or more rows are left, and each of them says "found".
- **N:** one or more rows are left, and one or more of them say "not found".
- **G:** no row is left.

## 4. How to decide: five steps

1. **Select the rows.** Select a row only if its kind is "name of the product" and its last column says "no". Ignore all other rows. Use only the rows of the table. If you see a code-like name in the text that has no row, do not add it. Write it in the note.
2. **Test each selected row that says "not found".** A selected row that says "found" always stays. For a selected row that says "not found", read the sentence of the requirement that contains the name.
   - **Remove the row in each of these four cases:**
     - The requirement asks the developers to create the name. Example: "add a new flag `--trace-export`". The requirement knows that the flag does not exist yet.
     - The requirement itself chooses the name as a value: a key format, a label, a test value, or a folder where it tells the developers to put files. Example: "store the counter under a key such as `login_attempts`".
     - The name is a field, a property or a method of the new thing that the story asks the developers to build. Or the name is a field of an example request that an attacker sends. Example: the story asks for a new kind of report, and the requirement says "check the `ReviewerRef` field of the report".
     - A user, an administrator or the requirement can choose the name freely. Such a name can also be inside a placeholder such as `${...}`.
   - **If none of the four cases fits, use this test:** must the product itself already have this exact name? The row stays only when the answer is yes: the product reads the name, accepts it as an option, or contains it as code. If the answer is no, remove the row. Example of a row that stays: "use the environment variable `APP_DB_PASSWORD`, which the server reads at start". The server must already have this exact name.
   - The words "for example" (or "e.g.") before a name do not change the four cases or this test. Decide in the same way as without these words.
3. If no row is left after step 2: **G**.
4. If one or more of the rows that are left say "not found": **N**.
5. In all other cases: **P**.

## 5. Rules for hard cases

1. One row that is left after step 2 and that says "not found" gives N. This is also true when the search found the other names.
2. If you think that the kind of a row is wrong, use the kind of the table. Write your doubt in the note.
3. If you are not sure at step 2, the row stays.
4. "Not found" has one exact meaning. The name is not in the fact sheet, the documentation folder, the system description or the source code on this computer. It does not prove that the name is invented.
5. The name of a file of the documentation or of the source code is a name of the product. This is also true when the requirement only cites the file as its source.

## 6. Four examples (invented, not from the study)

**Example 1.** Requirement: "Sessions must end after a period with no activity."

The table has no row. So no row is left. Step 3 gives **G**.

**Example 2.** Requirement: "Sign cookies with HMAC-SHA256. Store sessions in Redis."

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `HMAC-SHA256` | standard name | found | no |
| `Redis` | standard name | found | yes |

Step 1 selects no row, because neither row is a name of the product. No row is left. Step 3 gives **G**.

**Example 3.** Requirement: "Set `session-idle-timeout` to 15 minutes."

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `session-idle-timeout` | name of the product | found | no |

Step 1 selects the row. The row says "found", so it stays. One row is left, and it says "found". Step 5 gives **P**.

**Example 4.** Requirement: "Set `session-idle-timeout` to 15 minutes and enable `session-strict-mode`."

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `session-idle-timeout` | name of the product | found | no |
| `session-strict-mode` | name of the product | not found | no |

Step 1 selects both rows. The row `session-strict-mode` says "not found", so step 2 tests it. None of the four cases fits. The requirement writes `session-strict-mode` as a setting that the product has. So the product itself must already have this exact name, and the row stays. Step 4 gives **N**.

## 7. For the human rater only

To remember the letters: P is for "present", N is for "not found", G is for "generic". These words are only a help. The five steps decide the letter.

1. **Practice first.** Open `names_practice.md`. It has six items. Write your letters in `practice_labels.txt`, with one line of reason for each letter.
2. **Compare.** Open `names_practice_answers.md`. If a letter is different, read the reason there. If fewer than 4 of your 6 letters are the same as the answers, stop and tell the AI.
3. **The 60 items.** They are in `names_sheet.md`. Open it in the Markdown preview.
4. **Your answers.** Write them in `labels_names_george.csv`. Do not change its first line, `item,label,note`. Each other line is one item, in the same form. The label is one capital letter: P, N or G. Example of the form: `R00,P,` (R00 is not an item of the study).
5. **The note.** For each N, write the name that was not found. Example of the form: `R00,N,session-strict-mode`. For P and G, the note is optional. Do not use a comma in a note.
6. **Do not open** `review_sheet.md`, `sheet.json` or the folder `evidence`. They belong to part 2 of the review and show more than you need.
