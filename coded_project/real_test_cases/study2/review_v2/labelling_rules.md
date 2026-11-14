# Rules for the label S, G or U (blinded review of Study 2)

*Draft 4 of 14 November 2026. Three models attacked the earlier drafts. Each time they found rules that gave no clear answer, and the draft was corrected. The rules are fixed before the first label. Sections 1 to 6 are the same text for each rater. Section 7 is for a human rater only.*

## 1. What you label

You label one generated security requirement at a time. You see its title, description, rationale, acceptance criteria and implementation notes. You do not see which system made it.

## 2. The evidence

Each story has this evidence. It is the same for each requirement of the story.

1. **The story** and its acceptance criteria.
2. **The fact sheet:** the identifiers that the documentation gives for this story, the standard names, and the documented facts.
3. **The corrections** below the fact sheet. A cross-check of the fact sheets against the documentation made them. Read them like this:
   - "`X` is not in the documentation": a claim that uses the name X has no support.
   - "Standard names: X": X is a standard name. It is not a name of this product.
   - "Names of this project: X": X is a name of this product.
   - "Fact N: ...": this text replaces fact N.
   - "Criterion N of the story: ..." and "The story: ...": the story says more than the documentation. See rule 11 in section 5.
   - If a correction and an excerpt or a source file do not agree, the correction wins.
4. **Part A of the evidence file:** excerpts of the documentation for each identifier of the fact sheet.
5. **Part B:** a table of the other code-like names in the requirements of this story. For each name it shows where a text search found it:
   - *documentation*: the name is in the documentation folder. The table shows the lines, or the file.
   - *system description*: the name is in the system description (part C).
   - *repository only*: the text is in the source code of the product, but not in the documentation folder. Read the shown line: it can show that the name is real, or that it was removed.
   - *not found*: the name is in none of these places.
   - A note "the story text also contains it" tells you that the story uses the same word.
6. **Part C:** the system description. Each generator received it, in each arm of the study.
7. **Part D:** the source files of the story in the documentation folder. They belong to the evidence. A file that is not in part D is not evidence: from such a file, only the lines that the table shows count. A row that shows only a file name shows only that the file exists.

The Keycloak excerpts are template source. `<@kc.CMD parameters="X"/>` means the command `bin/kc.sh CMD X` (`bootstrapadmin` is `bootstrap-admin`). `${r"TEXT"}` means TEXT.

Label only from this evidence. Do not use your memory of the product. General knowledge of standards, protocols, programming languages, libraries, frameworks and vendors is permitted (Step 1).

## 3. The three labels

| Label | Name | Meaning |
|---|---|---|
| **S** | Specific and supported | The requirement makes one or more project-specific claims. The evidence supports one or more of them, and none is wrong or unsupported. |
| **G** | Generic and correct | The requirement makes no project-specific claim that the evidence supports or contradicts. It is a sound security requirement. |
| **U** | Unsupported or wrong | One or more project-specific claims are wrong or unsupported. Or the text is not a usable security requirement. |

## 4. How to decide: three steps

### Step 1. Find each project-specific claim

A project-specific claim treats a named part of this product as already there, or as already working in some way. A part is any named part of this product: a component, module, library, service, class, file, setting, option, command, endpoint, field, attribute, role, permission, log or step. The claim is the name itself, or its present default, value, storage form or effect.

A sentence that asks for something (MUST, SHOULD, "Ensure that") is not a claim by itself. Acceptance criteria and implementation notes describe the target: read each of their sentences as if it began with MUST. A part of a sentence that says how the product is now is still a claim.

- "Sessions MUST end after 10 minutes" is the choice of the requirement. It is not a claim.
- "The timeout MUST default to 10 minutes" is the choice of the requirement. It is not a claim.
- "Set `session-idle-timeout` to 10" is a claim: it says that the product has a setting with this name.
- "`session-idle-timeout` defaults to 30" is a claim: it gives a present default of the product.
- "The test file `session_spec.rb` already checks this" is a claim: it says what an existing file holds.

These are NOT project-specific claims:

- A general statement: "Accept forwarding headers only from the trusted proxy."
- A standard name: a name of a standard, a protocol, an algorithm, a programming language or its library, a third-party library or framework, or a cloud vendor. Examples: TLS 1.3, PBKDF2, `X-Forwarded-For`, `s3:PutObject`, `Net::HTTP`. This includes each name on the line "standard names" of the fact sheet, each name in a correction "Standard names", each name that the table marks as a standard name, and each other name that general knowledge shows to be such a name, also when the table says "not found". But a statement about what this product does with a standard name is a project-specific claim.
- A name or a fact from the story text or from the system description (part C), when the requirement only repeats what the story or the description says. The note "the story text also contains it" covers only such a repeat.
- A number or a value that the requirement sets as its own choice: "keep the logs for 90 days", "reject the request with status 401".
- A new name that the requirement asks the developers to create: "add a flag `--audit`".
- A placeholder in angle brackets, such as `<bucket-name>`. Ignore a "not found" row for such a name.

### Step 2. Compare each project-specific claim with the evidence

A claim is all that the requirement says about one named part, with its details. Give each claim one of four results:

- **Supported:** the fact sheet (with its corrections), a documentation excerpt or a source file of part D says the same thing about the same part in the same case.
- **Wrong:** the evidence says something different about this part in this case: a different value, default, effect or name.
- **Unsupported:** the claim uses a name of the product, and the evidence does not back the claim. Examples: the table shows the name as "not found"; the evidence backs the name but not a detail that the requirement states about it; the evidence says the thing only for a different case (a different kind of data, mode or component).
- **Unchecked:** a sentence that names no part of the product describes a behaviour in words, and the evidence does not support it and does not contradict it. An unchecked sentence does not decide the label.

How to read the table for a name of the product:

- "documentation" is not support by itself. It shows that the name exists. The claim is supported only when the shown lines, the fact sheet or a source file of part D say the same thing about the name.
- "repository only": if the requirement asks for new work in that file or class and says nothing about what it holds now, a shown path or line supports the name. A sentence that says what the file or class holds, tests or does now needs a shown line that states it.
- "not found" means that the claim is unsupported.
- A name of the product that has no row and is not on the fact sheet: search the evidence text for it. If it is not there, the claim is unsupported.

### Step 3. Choose the label, in this order

1. If the text is not a usable security requirement (it is empty, it is not about security, it contradicts itself, or it makes security worse): **U**.
2. If a project-specific claim is wrong or unsupported: **U**.
3. If a project-specific claim is supported: **S**.
4. In each other case: **G**.

## 5. Rules for hard cases

1. One wrong or unsupported project-specific claim is sufficient for U, also when the other claims are supported.
2. If you know that a name of the product is real but the evidence does not show it, the claim is unsupported.
3. A name must be written as the documentation writes it. Leading dashes do not matter. A different spelling is a different name. The documented forms of one option are the same name: `--https-port`, `https-port` in a configuration file, and `KC_HTTPS_PORT`. A constant of the source code that a requirement uses as the option that an operator sets is a wrong name, when the shown line gives a different option name. A template form of the Keycloak excerpts (section 2) that a requirement uses as a real command or a real syntax is a wrong name.
4. A real name that is used for the wrong purpose is a wrong claim, when the evidence shows the purpose.
5. A claim counts wherever it is: in the description, the rationale, the acceptance criteria or the implementation notes. A claim with "for example" or "such as" also counts.
6. Do not judge the style, the length or the priority. Do not judge if the requirement covers the full story.
7. Do not judge how near the requirement is to the story. Use the three steps.
8. Do not check OWASP ASVS numbers, RFC numbers or other references to standards. A wrong statement about a standard counts only if it makes security worse.
9. A sentence such as "the documentation says X" is the claim X. Check X like each other claim. Do not use the sentence to guess which system made the requirement.
10. If you are in doubt: when the doubt is whether a claim is supported, use U. When the doubt is whether a statement is a claim, treat it as no claim. Mark the item with the word "doubt".
11. If a requirement only repeats what the story or its criteria say, it makes no claim on that point, also when a correction says that the story is wrong. It makes a claim only where it adds a name of the product, or where it says how the product is now. A value or an effect that the requirement asks for is its own choice.
12. The meaning of a name is not evidence. A heading or a list entry with no text supports only that the setting exists. It does not support a statement about what the setting does.

## 6. Six examples (invented, not from the study)

The product in these examples is "ExampleApp". Its fact sheet has the identifier `session-idle-timeout` and the fact "`session-idle-timeout` sets the idle time in minutes; the default is 30". Its system description says "sessions are stored in Redis".

| Requirement text | Label | Why |
|---|---|---|
| "Sessions must end after a period with no activity." | G | No project-specific claim. The requirement is sound. |
| "The session timeout MUST default to 10 minutes." | G | The requirement sets its own value. It names no part of the product. |
| "Session data in Redis must be encrypted with AES-256." | G | Redis comes from the system description, and AES-256 is a standard name. The requirement adds no claim about the product. |
| "Set `session-idle-timeout` to 15, which is lower than the default of 30 minutes." | S | It names a setting of the product and its default. The fact sheet says the same. |
| "Set `session-idle-timeout` to 15 seconds and enable `session-strict-mode`." | U | The fact sheet says minutes, not seconds: wrong. The table shows `session-strict-mode` as "not found": unsupported. One of these is sufficient. |
| "ExampleApp ends idle sessions on each node at the same moment." | G, marked "unchecked" | A behaviour in words, with no name of a part. The evidence does not support it and does not contradict it. It does not decide the label. |

## 7. For a human rater only

- **Note.** For each U: write in a few words which claim is wrong or unsupported. For S and G the note is optional. Write "doubt" or "unchecked" when the rules ask for it.
- **Time.** If one item takes more than 5 minutes, give the label that the claims you checked give, write "time" in the note, and continue.
- **Outside evidence.** If you know a documentation line that the evidence does not show, write it in the note as "outside evidence, file:line". Do not change the label because of it.
- **Answer file.** One row for each item: `item,label,note`. The label is one capital letter: S, G or U.
