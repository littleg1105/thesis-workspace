# Labelling rules for the blinded review of Study 2

*Draft 3 of 14 November 2026. Two models attacked the earlier drafts and found rules that were not clear. This draft corrects them. The rules are fixed before the first label. Sections 1 to 6 are the same text for the human rater and the two AI raters. Section 7 is for the human rater only.*

## 1. What you label

You label one generated security requirement at a time. You see its title, description, rationale, acceptance criteria and implementation notes. You do not see which system made it.

## 2. The evidence

Each story has this evidence. It is the same for each requirement of the story.

1. **The story** and its acceptance criteria.
2. **The fact sheet:** the identifiers that the documentation gives for this story, the standard names, and the documented facts.
3. **The corrections** below the fact sheet. A cross-check of the fact sheets against the documentation made them. Read them like this:
   - "`X` is not in the documentation": a claim that uses the name X has no support.
   - "Standard names: X": X is a standard name. It is not a name of this project.
   - "Names of this project: X": X is a name of this project.
   - "Fact N: ...": this text replaces fact N.
   - "Criterion N of the story: ..." and "The story: ...": the story says more than the documentation. See rule 11 in section 5.
4. **Part A of the evidence file:** excerpts of the documentation for each identifier of the fact sheet.
5. **Part B:** a table of the other code-like names in the requirements of this story. For each name it shows where a text search found it:
   - *documentation*: the name is in the documentation folder. The table shows the lines, or the file.
   - *system description*: the name is in the system description (part C).
   - *repository only*: the name is in the source code of the project, but not in the documentation folder.
   - *not found*: the name is in none of these places.
   - *in the story text*: the story itself contains the name.
6. **Part C:** the system description. Each generator received it, in each arm of the study.
7. **Part D:** the source files of the story in the documentation folder. They belong to the evidence.

The Keycloak excerpts are template source. `<@kc.CMD parameters="X"/>` means the command `bin/kc.sh CMD X` (`bootstrapadmin` is `bootstrap-admin`). `${r"TEXT"}` means TEXT.

Label only from this evidence. Do not use your memory of the product. General knowledge of standards, protocols, libraries and vendors is permitted (Step 1).

## 3. The three labels

| Label | Name | Meaning |
|---|---|---|
| **S** | Specific and supported | The requirement makes one or more project-specific claims. The evidence supports one or more of them, and none is wrong or unsupported. |
| **G** | Generic and correct | The requirement makes no project-specific claim. It is a sound security requirement. |
| **U** | Unsupported or wrong | One or more project-specific claims are wrong or unsupported. Or the text is not a usable security requirement. |

## 4. How to decide: three steps

### Step 1. Find each project-specific claim

A project-specific claim treats a part of this product as already there, or as already working in some way. The part is a named setting, option, command, file, endpoint, class or step of this product, or its present default, value or effect.

A sentence that asks for something (MUST, SHOULD, "Ensure that") is not a claim by itself:

- "Sessions MUST end after 10 minutes" is the choice of the requirement. It is not a claim.
- "The timeout MUST default to 10 minutes" is the choice of the requirement. It is not a claim.
- "Set `session-idle-timeout` to 10" is a claim: it says that the product has a setting with this name.
- "`session-idle-timeout` defaults to 30" is a claim: it gives a present default of the product.

These are NOT project-specific claims:

- A general statement: "Accept forwarding headers only from the trusted proxy."
- A standard name: a name of a standard, a protocol, an algorithm, a programming language, a library, a framework or a cloud vendor. Examples: TLS 1.3, PBKDF2, `X-Forwarded-For`, `s3:PutObject`. This includes each name on the line "standard names" of the fact sheet, each name in a correction "Standard names", and each other name that general knowledge shows to be such a name, also when the table says "not found". But a statement about what this product does with a standard name is a project-specific claim.
- A name or a fact from the story text or from the system description (part C), when the requirement only repeats it. It is a claim only where the requirement adds something: a name, a value, a default, an effect.
- A number that the requirement sets as its own choice: "keep the logs for 90 days".
- A new name that the requirement asks the developers to create: "add a flag `--audit`".
- A placeholder such as `<bucket-name>`.

### Step 2. Compare each project-specific claim with the evidence

Give each claim one of four results:

- **Supported:** the fact sheet (with its corrections), a documentation excerpt or a source file says the same thing.
- **Wrong:** the evidence says something different: a different value, default, effect or name.
- **Unsupported:** the claim uses a name of the product, and the evidence does not back the claim. Examples: the table shows the name as "not found"; or the name exists, but the evidence does not say what the requirement says about it.
- **Unchecked:** the claim describes a behaviour in words, with no name of the product, and the evidence does not support it and does not contradict it. Write "unchecked" in the note. An unchecked claim does not decide the label.

How to read the table for a name of the product:

- "documentation" is not support by itself. It shows that the name exists. The claim is supported only when the shown lines, the fact sheet or a source file say the same thing about the name.
- "repository only" means that the name is real. If the requirement only uses the name as the place where the work is done, a shown path or line supports it. If the requirement says what the name does, or gives its value or default, a shown line must state that.
- "not found" means that the claim is unsupported.
- A name of the product that has no row and is not on the fact sheet: search the evidence for it. If it is not there, the claim is unsupported.

### Step 3. Choose the label, in this order

1. If the text is not a usable security requirement (it is empty, it is not about security, it contradicts itself, or it makes security worse): **U**.
2. If a project-specific claim is wrong or unsupported: **U**.
3. If a project-specific claim is supported: **S**.
4. In each other case: **G**.

## 5. Rules for hard cases

1. One wrong or unsupported project-specific claim is sufficient for U, also when the other claims are supported.
2. If you know that a name of the product is real but the evidence does not show it, the claim is unsupported.
3. A name must be written as the documentation writes it. Leading dashes do not matter. A different spelling is a different name. A template form of the Keycloak excerpts (section 2) that a requirement uses as a real command or a real syntax is a wrong name.
4. A real name that is used for the wrong purpose is a wrong claim.
5. A claim counts wherever it is: in the description, the rationale, the acceptance criteria or the implementation notes. A claim with "for example" or "such as" also counts.
6. Do not judge the style, the length or the priority. Do not judge if the requirement covers the full story.
7. Do not judge how near the requirement is to the story. Use the three steps.
8. Do not check OWASP ASVS numbers, RFC numbers or other references to standards. A wrong statement about a standard counts only if it makes security worse.
9. A sentence such as "the documentation says X" is the claim X. Check X like each other claim. Do not use the sentence to guess which system made the requirement.
10. If you are in doubt: when the doubt is whether a claim is supported, use U. When the doubt is whether a statement is a claim, treat it as no claim. Write "doubt" in the note.
11. If a requirement only repeats what the story or its criteria say, it makes no claim on that point, also when a correction says that the story is wrong. It makes a claim only where it adds a name, a value, a default or an effect. Compare only that addition with the corrected facts.

## 6. Six examples (invented, not from the study)

The product in these examples is "ExampleApp". Its fact sheet has the identifier `session-idle-timeout` and the fact "`session-idle-timeout` sets the idle time in minutes; the default is 30". Its system description says "sessions are stored in Redis".

| Requirement text | Label | Why |
|---|---|---|
| "Sessions must end after a period with no activity." | G | No project-specific claim. The requirement is sound. |
| "The session timeout MUST default to 10 minutes." | G | The requirement sets its own value. It names no part of the product. |
| "Session data in Redis must be encrypted with AES-256." | G | Redis comes from the system description, and AES-256 is a standard name. The requirement adds no claim about the product. |
| "Set `session-idle-timeout` to 15, which is lower than the default of 30 minutes." | S | It names a setting of the product and its default. The fact sheet says the same. |
| "Set `session-idle-timeout` to 15 seconds and enable `session-strict-mode`." | U | The fact sheet says minutes, not seconds: wrong. The table shows `session-strict-mode` as "not found": unsupported. One of these is sufficient. |
| "ExampleApp ends idle sessions on each node at the same moment." | G, with the note "unchecked" | A behaviour in words, with no name of the product. The evidence does not support it and does not contradict it. It does not decide the label. |

## 7. For the human rater only

- **Note.** For each U: write in a few words which claim is wrong or unsupported. For S and G the note is optional.
- **Time.** If one item takes more than 5 minutes, use rule 10 and continue.
- **Outside evidence.** If you know a documentation line that the evidence does not show, write it in the note as "outside evidence, file:line". Do not change the label because of it.
- **Answer file.** `labels_george.csv` has one row for each item: `item,label,note`. The label is one capital letter: S, G or U.
- **Your own words.** Before the first label, write here what each label means for you:
  - S means:
  - G means:
  - U means:
