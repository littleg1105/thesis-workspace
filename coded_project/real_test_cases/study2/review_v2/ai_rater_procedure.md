# How the AI raters run (procedure)

*Fixed on 14 November 2026, before the first label. This page gives the exact steps for section 7, points 4 and 5, of the analysis lock. The script is `coded_project/secreqgen/scripts/run_study2_ai_raters.py`. This page has no results.*

**Words.** A call is one message to one rater, and its answer. A log is the list of events that the rater command writes during a call. A tool step is an action of a rater that is not writing text: for example a web search, a shell command or a file read. A start is one run of the script from its begin to its end. UTC is Coordinated Universal Time. SHA-256 is a hash of a file or of a text: if one character changes, the hash changes.

## 1. The raters and their settings

| | Gemini | GPT |
|---|---|---|
| Model | Gemini 4 Argon, thinking level "high" (`gemini-4-argon-high`) | GPT-6 Astra (`gpt-6-astra`), reasoning effort "high" |
| Command on this computer | `agy` (Antigravity) | `codex` (Codex) |
| How tools are stopped | A guard refuses each tool call, except a read inside the empty folder of the call. | Each tool feature is switched off. The user settings are not loaded. |
| What the log of a call names | The model and the mode of the command | Not the model: the model and the effort are the values that the command line asks for |

The two commands give no switch for the sampling settings (for example the temperature), so the defaults are used. The record of each start holds the versions of the commands, and the hashes of the script, of the scoring tool and of the guard files.

A check of 14 November 2026 showed that the effort value on the command line reaches the GPT service: the service refused two values that do not exist and named the permitted values. The record of that check is in `ai_runs_smoke/effort_check_2026-11-14`.

## 2. What a rater receives

1. One message for each story. Part 1: the text below the line of `ai_rater_prompt_names.md`, filled with sections 1 to 6 of `names_rules.md`, the story, and each requirement of that story with its table of names. Part 2: the text below the line of `ai_rater_prompt.md`, filled with sections 1 to 6 of `labelling_rules.md`, the story with its fact sheet, the evidence, the requirements, and the source files of the story.
2. The form of the items. Each requirement stands under a heading `### R07` (its item number). In part 1 the table follows under the label "**Names in this requirement.**", as in `names_sheet.md`. In part 2 each source file stands between a line "===== Start of the file NAME =====" and a line "===== End of the file NAME =====".
3. The human sheet and the message of part 1 hold the same stories, requirement texts and tables. The form differs in small points: the story has plain labels ("Project:", "Story:") in the message and bold labels in the sheet, and the sheet puts a backslash before some characters for the Markdown preview.
4. Both raters and both runs get the same message. The script saves each message with its SHA-256.
5. Each call starts in a new empty folder outside the thesis folder. Only ten basic variables of the system go to the rater (for example PATH and HOME). No variable that the work session added goes to it. The message for GPT goes to its command through a file, so the command reads the whole message also when the script dies.
6. The two commands add their own system text to each call, and they run under the accounts of the author. That text holds the name of the local user account in file paths. The message itself holds no name and no personal data.

## 3. The order

1. The human file `labels_names_george.csv` is locked and committed. The script checks the lock record, and that the last commit holds the locked file and its lock. If one is missing, it makes no call.
2. The script checks that the sheet, the rules, the instruction texts, this page, the scoring tool and the script itself are the files that `manifest.json` records.
3. A test with invented items (section 8) must have passed with this script, these rules and instruction texts, these versions of the two commands, the long message and the time limit of the run. If one of them changed, the test runs again first.
4. Calls of an earlier start that have no record yet are read first (section 5, point 1).
5. One short test call for each rater ("Reply with the single word OK"). If a rater fails it, no story is sent.
6. For each rater: part 1 and part 2, run 1 and run 2, each of the 15 stories. That is 60 calls for each rater and 120 calls in all. Up to three calls of one rater run at the same time.
7. When each story of a label file has its result, the script writes the file. Then each file is locked with the scoring tool.

Only one start (a run, or a test with invented items) can use the review folder at one time. A second start is refused. The run command starts with `caffeinate -i`, so that the computer does not sleep.

## 4. When a call gives an answer, and when it does not

The log of the call decides. A call gives an **answer** when its log shows all of these:

1. the event of a completed turn (for Gemini: one result with the status SUCCESS, one turn, and no reason for an early end; for GPT: a completed turn and no failed turn);
2. no tool step, also not a refused one, and no step or event of a kind that the script does not know (also: two results, two conversations, a step with no type);
3. a final text that is not empty (for GPT: its last message of the call);
4. for Gemini: the model and the mode that were tested (section 1). If a log names no mode, the mode is not checked. If it names no model, the call is not used, and the script stops that rater (section 5, point 4).

Each other call gives **no answer**. Examples: the command ends with an error before the turn is complete; the time limit of 30 minutes ends before the turn is complete; the answer is empty; the log shows a tool step. A rater must work only with the message, so the text of a call with a tool step is never read.

Two cases that do not change the decision: for GPT, a notice of the command about an error (for example a new connection attempt) with a completed turn after it; and an error of the command after the turn was complete.

A call with no answer is sent again: three more times at most, after a wait of 1, 5 and 15 minutes. After four calls with no answer, each item of that story gets X. The limit of four calls has no exception. At its end the script prints the number of stories that got X in this way.

## 5. When the script stops or a rater is down

1. A call that was open when the script stopped (Ctrl-C, a crash, a power cut) counts as one of the four calls. The command writes its log straight to a file. So the next start reads that log: if it holds a completed answer, the answer is used, and the story is not sent again. If not, the call is a call with no answer. If the command of that call still runs, the next start waits for it, at most for the rest of its 30 minutes, and prints a line. Ctrl-C stops that wait; the call then stays open for a later start. A start reads the calls of earlier starts one after the other, before it sends a new call. So one call of an earlier start that still runs can hold back both raters for some minutes. One limit stays: if the system kills the script in the first thousandths of a second of a call, before the script has written the process number of the command, the next start cannot see that the command still runs. It then sends the story again, although the first command can still answer. The record shows such a case: the log of call 1 holds a completed answer, and the final record names call 2. Ctrl-C and the stop signals do not cause this.
2. After a call with no answer, the short test call goes first. If the rater fails it, the rater is down (for example: no network, or a usage limit). The script stops that rater. It writes no X for the open stories. A later start continues from the record. The calls that were made stay counted.
3. The script stops a rater in the same way after three calls in a row that ended with an error of the command or at the time limit. A usage limit can refuse long messages while the short test call still passes: this rule covers that case. A call that ended with an error of the command or at the time limit counts for this rule also when its log holds a part that the script does not know.
4. If the log of a Gemini call names another model or another mode than the tested ones, the answer is not used, the call counts, and the script stops that rater.
5. If a command does not start at all, nothing was sent. This is not a call, and the rater is stopped in the same way. If this computer cannot prepare a call (for example a full disk), this is not a call either, and the script ends with an error.
6. If the script itself has a fault in one call, no new call starts, the open calls end in the normal way and are recorded, and the script ends with an error. No answer on disk is lost.

## 6. How an answer is read

1. A label line has the form `R07,P,reason`: the item number, a comma, one capital letter, and then the end of the line or a comma with the reason. Before the item number, a list number ("1.", "1)" or "(1)") is permitted. Characters that are not letters, digits or commas around the number and the letter are ignored (spaces and Markdown marks).
2. Part 1 accepts P, N and G. Part 2 accepts S, G and U.
3. An item gets its letter when each of its label lines has the same valid letter.
4. An item gets X (missing) in these cases: the answer has no label line for it; a label line has a word that is not a valid letter (for example a letter in lower case); two label lines differ; or another line of the answer names the item together with a different valid letter that stands alone (for example "Correction: R07 should be N"). In a label line of another item, only its reason counts for this. A letter that is part of a name, such as the P of P-256, does not stand alone.
5. Each other form gives no label line: a table, a colon in place of the comma, text before the item number. A line with several items gives a letter to its first item only. A change of the letter inside the reason of the item's own line, or in a line with no item number, is not seen: the letter of the label line counts.
6. A line for an item of another story is ignored. Its reason still counts for the items of this story that it names (point 4).
7. The reason goes into the note column. A comma in it becomes a semicolon.

## 7. What is never done

- A story that has an answer is never sent again, also when one of its items has X, and also when the answer has no label line at all.
- A label file that exists is never written again.
- The instruction texts, the rules and the reading rules of section 6 do not change after the first label.
- If the script must change after the first label (a fault), the change is a dated line in the analysis lock, and the start records the reason and both hashes of the script.
- The script prints counts and states. It does not print a label.

## 8. The test with invented items

The sub-command `smoke` sends an invented product ("ExampleApp") with the examples of the two rules files: six items for each part, and one long invented file. No item of the study is in it, so it can run before the human file is locked. It also tests memory: one call gives an invented code word, and a second call asks for it. The test passes when each story needs one call and gets a valid letter for each item, no log of any call shows a tool step, and the second call does not know the code word.

Tests of 14 November 2026 (folder `ai_runs_smoke`):

- Both raters gave an answer in the right form for each invented item, also for a message of about 106,000 characters.
- Neither rater knew the code word of the call before. This shows that a call does not see the text of a call a few seconds earlier. It cannot show what a provider stores.
- In one test, the memory question had no sentence "Do not use tools". Gemini then tried to list a folder of its own storage and its work folder. The guard refused the first and permitted the second (the folder is empty). The script saw both tool steps in the log and did not read the answer. The test message now has the sentence, as the rater messages have.

## 9. The record

The folder `ai_runs` holds:

- `settings.json`: the models, the settings, the command lines, and for each start the time, the versions, the hashes of the tools and of the instruction texts, the test of section 8 that was used, and how the start ended;
- `prompts/`: each message and its hash;
- for each call: a marker that is written before the command starts (with the process number and its start time), the log, the error output, and a record with the times in UTC, the model and the mode that the log names, the outcome with its reason, the tool steps, the token counts, the hash of the message and the hash of the log at the moment of the decision;
- for each story: the final record with the letters, and the hash of the script that read the answer;
- `label_check.json`: the hash of each label file and of each final record.

What the record can show: which message went to which rater at which time, with which command line and version; that the log of each call that was used holds no tool step; how many calls each story needed; that each label file is equal to the stored answers. What it cannot show: what the provider did with the message, the system text that the two commands add, and, for GPT, the model that answered (the log does not name it).
