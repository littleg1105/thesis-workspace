# Rules for the label P, N or G (the names in a requirement)

*Draft 1 of 14 November 2026. This is part 1 of the review, if the author chooses the split. Sections 1 to 6 are the same text for the human rater and the AI raters. Section 7 is for the human rater only.*

## 1. What you do

Each requirement has a table of the code-like names in its text. You read the requirement and its table. You give the requirement one letter: P, N or G.

You do not judge if the requirement is correct. You judge only its names.

## 2. The table

A script made the table from the text of that one requirement.

| Column | Meaning |
|---|---|
| Name | A word in the requirement that looks like a setting, an option, a command, a file, an endpoint or a class. |
| Kind | **name of the product:** this product defines the name, or the requirement writes it as if the product has it. **standard name:** a programming language, a library, a framework, a vendor or a standard defines it. **not a name:** a placeholder, an example value or an ordinary word. |
| Where the search found it | **fact sheet** or **documentation:** the documents of the product contain the name. **repository only:** the source code of the product contains it, the documents do not. **system description:** the short description of the system contains it. **not found:** none of these places contains it. |
| Was it in the prompt? | **yes:** the story text or the system description contains the name. Each generator received these two texts, so the name was given to it. |

## 3. The three letters

| Letter | Meaning |
|---|---|
| **P** | The requirement uses one or more names of the product that were not in the prompt, and each of them exists. |
| **N** | The requirement uses a name of the product that was not in the prompt, and the search did not find that name. |
| **G** | The requirement uses no name of the product that was not in the prompt. |

## 4. How to decide: five steps

1. Take only the rows with the kind "name of the product" and with "no" in the last column. Ignore each other row.
2. For each of these rows, read the sentence of the requirement that contains the name. Remove the row from your list in two cases:
   - The requirement asks the developers to create this name. Example: "add a new flag `--audit`". The requirement knows that the flag does not exist yet.
   - The name is a value that the requirement itself chooses: a key format, a label, a path, a test value. Example: "store the counter under a key such as `login_attempts`".

   Keep the row when the requirement says that the product has this name now, also when it writes "for example". Example: "use the environment variable `APP_DB_PASSWORD`, which the server reads at start". The requirement says that the server reads this variable.
3. If no row is left: **G**.
4. If one or more of the rows that are left say "not found": **N**.
5. In each other case: **P**.

## 5. Rules for hard cases

1. One "not found" row that is left gives N, also when the other names exist.
2. "repository only" counts as found. The name exists in the source code of the product.
3. If you think that the kind of a row is wrong, use the kind of the table and write your doubt in the note.
4. If you see a name of the product in the text that the table does not list, write it in the note. Do not change the letter because of it.
5. In doubt at step 2: keep the row.

## 6. Four examples (invented, not from the study)

| Requirement text | Rows of its table | Letter | Why |
|---|---|---|---|
| "Sessions must end after a period with no activity." | none | G | No name. |
| "Sign cookies with HMAC-SHA256. Store sessions in Redis." | `HMAC-SHA256`: standard name. `Redis`: name of the product, system description, in the prompt: yes. | G | Step 1 ignores both rows. |
| "Set `session-idle-timeout` to 15 minutes." | `session-idle-timeout`: name of the product, fact sheet, in the prompt: no. | P | One row is left, and the name exists. |
| "Set `session-idle-timeout` to 15 minutes and enable `session-strict-mode`." | `session-idle-timeout`: as above. `session-strict-mode`: name of the product, not found, in the prompt: no. | N | The requirement writes `session-strict-mode` as a setting that the product has. The search did not find it. |

## 7. For the human rater only

- **Note.** For each N: write the name that was not found. For P and G the note is optional.
- **Answer file.** `labels_names_george.csv` has one row for each item: `item,label,note`. The label is one capital letter: P, N or G.
- **Practice.** Try the six items in `names_practice.md` first. Write your letters in `practice_labels.txt`. Then compare with `names_practice_answers.md`.
