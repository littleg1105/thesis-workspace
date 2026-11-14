# Rules for the label P, N or G (the names in a requirement)

*Draft 2 of 14 November 2026. Part 1 of the review. The author chose the review in two parts on 14 November 2026. A model attacked draft 1, and this draft corrects what it found. Sections 1 to 6 are the same text for the human rater and the AI raters. Section 7 is for the human rater only.*

## 1. What you do

Each requirement has a table of the code-like names in its text. You read the requirement and its table. You give the requirement one letter: P, N or G.

You do not judge if the requirement is correct. You judge only its names.

## 2. The table

A script found the names in the text of this requirement. The kind comes from the fact sheet of the story and from AI classifiers. The place comes from a text search.

| Column | Meaning |
|---|---|
| Name | A word in the requirement that looks like a setting, an option, a command, a file, an endpoint or a class. |
| Kind | **name of the product:** this product defines the name, or the requirement writes it as if the product has it. **standard name:** a programming language, a library, a framework, a vendor or a standard defines it. **not a name:** a placeholder, an example value or an ordinary word. |
| Did the search find it? | **found:** the documentation or the source code of the product contains the name. **not found:** neither contains it. |
| In the story or the system description? | **yes:** the story (its title, text or acceptance criteria) or the system description contains the same word, with the same case. Each generator received these texts, so the name was given to it. |

## 3. The three letters

| Letter | Meaning |
|---|---|
| **P** | After the five steps, one or more rows are left, and the search found each of them. |
| **N** | After the five steps, one or more of the rows that are left say "not found". |
| **G** | After the five steps, no row is left. |

## 4. How to decide: five steps

1. Take only the rows with the kind "name of the product" and with "no" in the last column. Ignore each other row.
2. A row that the search found always stays. For each row that says "not found", read the sentence of the requirement that contains the name. Remove the row from your list in three cases:
   - The requirement asks the developers to create this name. Example: "add a new flag `--audit`". The requirement knows that the flag does not exist yet.
   - The name is a value that the requirement itself chooses: a key format, a label, a folder for its own files, a test value. Example: "store the counter under a key such as `login_attempts`".
   - The name is a field, a property or a method of the new thing that the story asks the developers to build, or a field of an example request that an attacker sends. Example: the story asks for a new resource type, and the requirement writes "check the `OwnerId` property of the resource".

   Keep the row when the requirement says that the product has this name now. The words "for example" do not change this. Example: "use the environment variable `APP_DB_PASSWORD`, which the server reads at start". The requirement says that the server reads this variable.
3. If no row is left: **G**.
4. If one or more of the rows that are left say "not found": **N**.
5. In each other case: **P**.

## 5. Rules for hard cases

1. One "not found" row that is left gives N, also when the other names exist.
2. If you think that the kind of a row is wrong, use the kind of the table and write your doubt in the note.
3. In doubt at step 2: keep the row.
4. "Not found" means that the documentation folder and the source code on this computer do not contain the name. It does not prove that the name is invented.

## 6. Four examples (invented, not from the study)

| Requirement text | Rows of its table | Letter | Why |
|---|---|---|---|
| "Sessions must end after a period with no activity." | none | G | No name. |
| "Sign cookies with HMAC-SHA256. Store sessions in Redis." | `HMAC-SHA256`: standard name. `Redis`: standard name, found, in the story or the system description: yes. | G | Step 1 ignores both rows. |
| "Set `session-idle-timeout` to 15 minutes." | `session-idle-timeout`: name of the product, found, in the story or the system description: no. | P | One row is left, and the search found it. |
| "Set `session-idle-timeout` to 15 minutes and enable `session-strict-mode`." | `session-idle-timeout`: as above. `session-strict-mode`: name of the product, not found, in the story or the system description: no. | N | The requirement writes `session-strict-mode` as a setting that the product has. The search did not find it. |

## 7. For the human rater only

- **Note.** For each N: write the name that was not found. For P and G the note is optional. Write the note without commas.
- **Answer file.** `labels_names_george.csv` has one row for each item: `item,label,note`. The label is one capital letter: P, N or G.
- **Practice.** Try the six items in `names_practice.md` first. Write your letters in `practice_labels.txt`. Then compare with `names_practice_answers.md`.
- **Do not open** `review_sheet.md`, `sheet.json` or the folder `evidence`. They belong to part 2 and show more than you need.
