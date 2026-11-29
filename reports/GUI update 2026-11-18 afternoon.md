# GUI update, 18 November 2026 (afternoon)

State: 18:22. Your GUI at `http://127.0.0.1:8200` runs version `4c44d60` from the folder `~/secreqgen-app`. The same version is on GitHub (`gui` and `master`). Reload the page in the browser to see it.

## 1. What you asked for, and its state

| Your words | State |
|---|---|
| "see ... the cli command that is being built behind the scenes ... close to the execute button and it dynamically changes" (12:50) | In your GUI since 14:28. See `Plan 2 2026-11-18.md`, section 13. |
| "like the system context, add a feature that generates this too" (the field "About the product", 14:36) | In your GUI since 16:12. Section 2 below. |
| Your red notes "AI PROSE" on 6 screens, and "one more tab with critical documentation. Dont overdo it, main instructions" (15:15) | In your GUI since 16:12, corrections since 16:30. Sections 3 and 4. |
| "1. sure (No co-authored by claude)" (push) | Done at 15:53, 16:36, 17:05 and 18:18. No co-author line. |
| "2. ... Yes I guess, as long as it is correct" (exact commands) | In your GUI since 18:18. Section 5. |
| "3. yes of course." (a folder that survives a restart) | Done. Your GUI runs from it since 16:41. Section 6. |
| Your mark "AI prose" on the line "Paragraph about the product: 53 words. Background, not a source." (about 16:50) | In your GUI since 17:05. Section 3, the last table. |
| "the exact commands can be whatever makes sense more. Ideally someone should be able to copy paste the command and it'll work on a terminal" (about 16:50) | Done and tested in a real terminal. Section 5. |

## 2. The model writes the paragraph "About the product"

Where: the form "New threat list", the button "Write one with the model" under the paragraph field.

How it works:

1. The model writes a system context for the codebase folder, and plain code checks each line. This is the feature of last night.
2. Plain code makes the paragraph from the checked lines: "Name: description. Main parts: ... Features: ...". No model writes the paragraph.

Why this form: the test of 17 November used paragraphs of exactly this form. Plain code made them from the system context files that you wrote. I found that rule again in the session record. The new code gives back the 4 test paragraphs word for word (Bitwarden 80 words, GitLab 76, Mastodon 72, Mattermost 70). So there is no new prompt to test.

Real model (gemma4:26b), 3 codebases:

| Codebase | Words | Time | Check |
|---|---|---|---|
| Mastodon | 71 | 22 seconds | Each of its 11 claims is in the README |
| Bitwarden server | 50 | not measured | The description is a sentence of the README; the features come from file paths |
| Gotify | 43 | not measured | All from the README |

The paragraph for Mastodon:

> Mastodon: A free, open-source social network server based on ActivityPub where users can follow friends and discover new ones. Main parts: Social Networking, Federation, Safety and Moderation, Developer Tools. Features: Follow and discover friends; Publish links, pictures, text, and video; Real-time, chronological timeline updates; Interoperable federated network; Based on ActivityPub open standards; Private posts; Locked accounts; Phrase filtering, muting, and blocking; Reporting and moderation system; OAuth2 provider; REST API; Streaming API.

In the dialog you see each line with its source file, the features that did not fit ("Left out for length"), and the lines that the check removed ("Failed the check"). You can change the text. "Use this paragraph" puts it into the form.

A run with such a paragraph gets the tag "generated paragraph". The tag stays when you change a word. It goes away when you empty the field.

Command line: `secreqgen generate about FOLDER` (the model writes the facts), or `secreqgen generate about system_context.yaml` (no model, the rule of 17 November).

Checked by: 4 Sonnet agents (2 builders, 1 checker, 1 for corrections). 3 faults found, all corrected.

## 3. The texts ("AI PROSE")

Your 6 marks all hit texts that had passed my rule of yesterday ("one short help line"). That rule was too generous. The rule now:

1. No text where a label is enough.
2. A caption is a fragment, not a sentence.
3. A status is a state word and data.
4. Reference text goes to the page "Help".
5. A description in a list has 2 to 6 words.
6. A full sentence only for an error with what to do, or for a warning that you must not miss.

What I did: I listed all 637 texts of the GUI and changed about 70. Two critics (1 Opus editor, 1 Sonnet first-time reader) checked the new wording against your marks. They found 3 places where my short version had changed a fact, and 7 more texts of the same kind. Then 4 Sonnet agents applied and checked it. The checker searched for the 116 old texts: none is left.

| Place | Before | Now |
|---|---|---|
| Home, under the title | "Get a draft threat list or security requirements for your user stories. The models run locally in Ollama." | "Threat lists and security requirements from your user stories." |
| Home, status | Three lines: "Ollama is running." / "gemma4:26b is ready." / "qwen3.8:27b is ready." | One row: "Ollama OK" and "Models: llama3:8b, gemma4:26b, qwen3.8:27b" |
| Under "Stories file" | "JSON or YAML, with a list named user_stories" | Nothing. The format is on the page "Help". |
| Under "About the product (optional)" | "What the product does and who uses it. The writer reads this." | "What it does and who uses it" |
| Under "Writer", "Checker", "Documentation folder" | One sentence each | Nothing |
| Prompts, each file | Name and hash | Name, a description such as "Checker task: accept or flag", hash |
| How it works, step 1 | "Your story and the documentation" / "You pick a user story and the folder with the product documentation." | "Story and documentation" / "One user story and the documentation folder." |
| Settings, "About" | The version and three sentences | The version |
| Settings, "Data folder" | The path and two sentences | The path |
| Threat list page, notice | "This is a draft, not a complete threat model. It covers only what your documentation says. Check each threat against its quote." | "Draft, not a complete threat model. Covers only your documentation." |

One fact stays on each screen where it matters, in short form: the threat list is a draft; check each threat against its quote; which model was tested (on Settings: "Tested: gemma4:26b").

After your mark of about 16:50 (in your GUI since 17:05). The rule that I took from it: a fact stays, the sentence that explains the fact goes.

| Place | Before | Now |
|---|---|---|
| Threat list page, under the list | "Paragraph about the product: 53 words. Background, not a source." | "Paragraph about the product: 53 words" |
| Threat list page, notice | "Draft, not a complete threat model. Covers only your documentation." | "Draft, not a complete threat model." |
| Threat list page, the groups "Flagged by the checker" and "Weak support" | A note under each head: "Wrong more often than accepted ones in the tests." and "Wrong more often than the others in the tests." | No note |
| Prompts, the tested set | "Locked. Used in the thesis tests." | "Locked" |

If you want one of these back, tell me which.

If a text still reads as AI prose to you, send the picture. The rule and your marks are in the record, so the next text follows them.

## 4. The page "Help"

One page, in the menu between "How it works" and "Settings". I read your two notes about a documentation tab as one tab. The menu word is "Help", because the forms already have a section "Documentation" for the documentation of the product.

Its parts: Start (4 steps), Stories (the format, with an example), Documentation folder, System context, About the product, Models, Read the result, Privacy.

## 5. The exact commands

In your GUI since 18:18. Reload the page.

Before, the block "Command" had a gap in three cases. Now the command gives the run of the form in each case. The caution lines under the block are gone.

| Case | Before | Now |
|---|---|---|
| You pick 2 of 8 stories | The command ran all 8. A line under it said so. | `--story-id GEN-001 --story-id GEN-004` |
| You use a prompt set of your own | The command used the tested prompts. A line said so. | `--prompts-dir` and the folder of your set |
| The model of a requirements run | A variable in front: `SECREQGEN_LLM_MODEL_NAME=gemma4:26b secreqgen ...` | `--model gemma4:26b` |

Example: the 8 example stories, 2 of them picked.

```
secreqgen generate threats ~/.secreqgen/examples/generic_stories.json --docs ~/secreqgen-demo/docs/mattermost --story-id GEN-001 --story-id GEN-004 --model gemma4:26b --checker-model qwen3.8:27b --other-formats
```

What you see in a command:

- The models, always. A terminal can have a model setting of its own, so the command names them.
- `--other-formats`, when the switch "Read other file types too" is on. It is on by default in the GUI and off on the command line.
- The address of Ollama, only when you changed it in Settings. Then it stands in front: `SECREQGEN_LLM_BASE_URL=http://10.0.0.5:11434 secreqgen ...`.

One decision of mine, from your words "whatever makes sense more": the default address does not stand in front of each command. The limit: when a terminal sets `SECREQGEN_LLM_BASE_URL` itself, the command uses that address. Your terminal does not set it (checked in a login shell).

The new options of the command line. You can use them without the GUI too.

| Option | Where | Meaning |
|---|---|---|
| `--story-id ID`, one time for each story | `generate threats`, `generate requirements` | Only these stories run. An ID that is not in the file stops the command before a model call. |
| `--model NAME` or `-m NAME` | `generate requirements` | The model that writes |
| `--prompts-dir FOLDER` | both commands | Your prompt files in place of the tested prompts. Outside the tested setup. |

"As long as it is correct": the checks.

| Check | Result |
|---|---|
| Stand-in models record each prompt that they get. The checker agent ran 103 form states through the GUI and through the command (412 command runs). | 0 differences |
| The same check with one option taken out of the command | The prompts differ. So the check can find a wrong command. |
| This check is now part of the test suite (37 tests for the GUI path, 87 for the code that builds the commands) | All pass |
| Real browser: a click on "Copy" on the threat form, the requirements form and the page of a run | The clipboard holds the text of the block, 3 of 3 |
| Real terminal, real models: the command of the threat form (2 of 8 stories), pasted into a clean zsh | It ran the 2 stories in 104 seconds. Compared with the GUI run of the same form: the stories, the two models, the prompt set and each of the 36 search passages are the same. |
| The same for the requirements form (1 of 8 stories) | It ran the 1 story. The story, the model and the length of the search text (18,018 characters) are the same as in the GUI run. |
| Your real terminal: the name `secreqgen` in a login shell, with the new options and the real models | It ran 1 story |
| 30 command lines through the old and the new code | 26 give the same output. The other 4 are the planned changes: the 2 help pages, `--story-id` two times (before, only the last one counted), and `-m` for requirements (before, an error). |

The answers of a model differ from run to run. So the real test compares what goes into the model calls, not the answers.

Who did it: 2 Sonnet agents built it and 1 checked it. The agent for the corrections stopped (its login reached a time limit). I finished that part myself.

## 6. The folder `~/secreqgen-app`

| What | Where |
|---|---|
| The program (a copy of GitHub `master`) | `~/secreqgen-app/secreqgen` |
| Its Python environment (Python 3.13, the 189 exact packages of the tested GUI) | `~/secreqgen-app/venv` (1.5 GB) |
| Start the GUI after a restart of the Mac | `~/secreqgen-app/start-gui.sh` |
| Get the newest version from GitHub | `~/secreqgen-app/update.sh` |
| The command line in each new terminal | `secreqgen --help` |

The name `secreqgen` is one small file in `~/.local/bin`, which was on your path already. `~/.zshrc` did not change. Your data is in `~/.secreqgen` and is not part of this folder.

To remove all of it: delete `~/secreqgen-app` and `~/.local/bin/secreqgen`.

Your GUI on port 8200 runs from this folder since 16:41. Before the switch, the folder passed its tests with its own Python environment (523 GUI tests, 391 tool tests of the new features). A restart of the Mac stops the GUI: start it again with `~/secreqgen-app/start-gui.sh`.

## 7. Numbers of the checks

| Check | Result |
|---|---|
| Tool tests | 3,056 pass (this morning: 2,853) |
| GUI tests | 566 pass (this morning: 367) |
| The 275 frozen files of the lab record | The same, byte for byte |
| The command line | One new command, `generate about`, and the new options of section 5. One old behaviour changed: `--story-id` two times on `generate threats` now runs the two stories (before, only the last one). |
| Agents used this afternoon | 20, all Sonnet apart from 2 Opus editors for the wording. One more Sonnet agent stopped before its end (login time limit). |

Both guards were green on a clean copy at 18:15, before the push.

## 8. Pictures

In `reports/GUI screenshots 2026-11-18/`, from the clean demo copy (no data of yours):

| Picture | What it shows |
|---|---|
| 43 | Home: the status in one row |
| 44 | The page "Help" |
| 45 | The threat list form: no help lines, the new button |
| 46 | The paragraph dialog: the draft with the source of each line (Mastodon, real model) |
| 47 | Prompts: a short description of each file |
| 48 | Settings |
| 49 | How it works: the short step text |
| 50 | The form with the paragraph from the dialog |
| 51 | The page of a run of 2 of 8 stories: the command names the 2 stories |

Pictures 38 to 42 (the block "Command") are new since 18:21. They show the exact commands: 38 the default command, 39 two stories and more options, 40 a requirements run, 41 the dialog, 42 the page of a run.

## 9. For the thesis text

The thesis draft of today (14:47) does not know these two things of the command line:

- The new command `secreqgen generate about SOURCE`.
- The new options of section 5: `--prompts-dir` (both commands), `--story-id` several times, and `--story-id` and `--model` for `generate requirements`.

Both are outside the tested setup or change no tested behaviour. The text can name them in one sentence, or leave them out.
