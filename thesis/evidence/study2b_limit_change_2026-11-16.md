# Study 2b: the author's message "No automatic stop," and the five-hour limit

*Record of 16 November 2026. The AI session that watches the run wrote it. It holds no generated text and no outcome value of Study 2 or of Study 2b. It holds two counts from the progress lines of the run (row of 00:16 in section 1), which the author had received before his message. It belongs to the dated line of 16 November 2026 in section 12 of `thesis/analysis_lock.md`.*

## 1. What happened

All times are Europe/Athens. The times of the messages come from the session record. The rows give the main statements of each message about the run. The full messages are in the session record.

| Time | Event |
|---|---|
| 15 November, 21:43 | Start 1 of the Study 2b run begins (330 planned generations). The script stops a start five hours after it begins, if generations are left at that time. For start 1 that time is about 02:43 on 16 November. |
| 15 November, 21:47 | The AI session tells the author: 2 of 330 steps are done. "Each step is slower than planned today, so it will end between 01:30 and 02:40. It stops by itself." It also tells him that a Homebrew upgrade changed the Ollama files (dated line of 15 November in notebook section 16). |
| 15 November, 21:54 and 21:55 | The AI session tells him: step 9 of 330. "It ends between 01:30 and 02:40." |
| 15 November, 22:34 | The AI session tells him: step 43 of 330. "I expect the end at about 02:20." |
| 15 November, 22:37 (two messages) | The AI session tells him: one step needs about 30 seconds with the model Gemma and about 70 seconds with the model Qwen. Step 48 of 330. Arm N1 runs. It describes the five arms and one step in plain words. |
| 15 November, 22:39 | The AI session tells him: step 52 of 330. "All answers so far are valid." |
| 16 November, 00:15 | The author asks: "Progress? What model are you using?" |
| 16 November, 00:16 | The AI session answers. Its statements about the run: step 191 of 330; all 191 answers are valid; two of them needed a second or third try; "It will end at about 01:45. The automatic stop is at 02:43, so there is about one hour of spare time."; three of the five parts are complete, and part four is in progress; one answer needs about 60 seconds with Qwen and about 25 seconds with Gemma. |
| 16 November, 00:19 | The author writes one message: "No automatic stop," (with the comma, and with no other word). |
| 16 November, 00:21 to 00:27 | The AI session tells him that it checks how the limit works "so that I can remove its effect without a stop of the run", that it writes his decision into the record, and that AI checkers read the text before the commit. He does not answer. |
| 16 November, 00:53 to 01:11 | The AI session sends him short status lines. He writes nothing. |
| 16 November, 01:13 | The author asks: "what is the state of the run?" The AI session answers: step 276 of 330; all 276 answers are valid; the expected end is about 01:40; the automatic stop at 02:43 will most likely not act. It asks him to confirm the reading with yes or no. When this note was committed, he had not answered. |

## 2. How the AI session reads the message

- The reading: the run must make each planned generation. The five-hour limit must not stop the run before that.
- The support for this reading: his message came three minutes after the AI session named the stop at 02:43 "the automatic stop". The registered texts do not use these words.
- The reading is not confirmed. The message ends with a comma, so it was possibly not complete. A narrower reading is possible.
- No reason of the author is on record. Rule 2 of lock section 12 asks for a reason, so this part of rule 2 is open.
- The author did not read the lock line or this note before their commit.
- The AI session asks him three questions. Is the reading correct? What is his reason? Did he open a file of the Study 2b output? A new dated line in lock section 12 gives his answers, or says that he gave none.
- Until he confirms the reading, each value that uses a generation of a new start carries the word "exploratory" (rule 2). If he rejects the reading, the registered rule applies again, and these generations do not count.

## 3. The new rule

1. The limit of a start in progress cannot change, because it is a value inside the process. The AI session does not stop start 1 to change it.
2. If a start ends with the line "Stop: hard stop: 5 hours have passed", the AI session starts the script again. It uses the command of start 1 with no option. Before the new start, it copies the six files `manifest_s2b.json` and the output file of the start that stopped into a folder of the root repository that is not the output folder. Reason: a new start writes each manifest file again with new run fields, and the output file is in a temporary folder. It also writes the stop into `final_week/study2b_starts.md`. It opens no `records.jsonl` file for this step. The new start begins only if each check of the script passes, and it writes its output into a new file.
3. A new start makes only the generations that have no final record. A final record is a parsed answer, or a recorded failure after the one retry. A generation with one failed attempt gets its second attempt.
4. The AI session does this after each hard stop. Each new start stops itself five hours after it begins, because the script refuses a larger limit for the real output folder. No new start begins after 16 November 2026 at 22:30, the time of the fallback start in plan section 6. After that time only a new dated line of the author permits a start. So the run ends at the latest on 17 November at 03:30, as the plan permitted.
5. The run has ended when a start ends with the line "Stop: the plan is done", or when the author ends the run with a new dated line. The AI session does not end the run by its own decision.
6. Before the run has ended, the AI session and its agents do not run the analysis script, and they open no record file, also not to find the cause of a stop. If the output lines of the script do not show the cause of a stop, the AI session stops and asks the author.

## 4. What does not change

- The plan: the same 330 generations in the same order. The prompts, the models and the generation options.
- The script. Its SHA-256 is `25639f289f7b3f83a4e3bb0cd0a1b01d4d91acc72ac5967f5676f192b0995e9c`. This is equal to the fingerprint in lab notebook section 16.
- "Only complete arms count" (lock section 8, point 6, second part). This rule decides the tables if the author ends the run before the plan is done.
- The other stops of the script: an HTTP error of the model server (Ollama), a server that does not answer, four failed generations in a row, a sent prompt that differs from the expected prompt, a copy of the stored passages that differs from the registered file, and a stop by the user (Ctrl-C). After such a stop the cause is found first, as before.
- The rule for a different Ollama version. The script makes each of its checks again at each new start. The words of the author do not approve the option `--allow-drift`. That option still needs a dated line with the two versions, and his approval.
- "Study 2b runs one time" (second lock line of 15 November) and "It runs one time" (notebook section 16). A new start is a part of the same run. It makes no generation again that has a final record. A new start is not a "tuning" run.
- "There is no later start" (plan section 6 and notebook section 16). This is a rule for the first start, which was on 15 November at 21:43. Notebook section 16 itself has a new start inside the run: after a stop for an error of Ollama, "a later start gives that generation its second attempt". The plan gives the purpose of the rule: the run ends before the Day 3 freeze. The time limit of section 3, point 4, keeps this purpose.

## 5. What the change can affect

The order of the plan is N1, B2, A2, I0, N0.

| Arm | Generations of the plan | State |
|---|---|---|
| N1 | 1 to 90 | complete before the message of the author |
| B2 | 91 to 120 | complete before the message of the author |
| A2 | 121 to 150 | complete before the message of the author |
| I0 | 151 to 240 | in progress at 00:19; complete before the lock line was written |
| N0 | 241 to 330 | in progress when the lock line was written |

- The four tests (lock section 8, point 2), the share S and its bands (point 3) and the drift check (point 5) use the arms N1, B2 and A2 and the registered arms A and B. The change cannot affect them.
- When the lock line was written, the limit could stop the run only inside arm N0. Point 4 of lock section 8 reports N0 as a description, with no test.
- If start 1 completes the plan before about 02:43, the change has no effect on a record. When the lock line was committed, it was not known if the limit would act. A dated line after the run says which case occurred, and it names the generations that each new start made.
- Each record holds its time (field `ts`). So a reader can separate the records of each start, and can apply the old rule to them.

## 6. What a new start can change, and what the thesis must then report

- A new start adds a time gap and one more load of a model. The plan has a load of a model at each change of model already.
- A new start can meet a different state of the model server. During start 1 the server process answers version 0.40.11, and it starts its model runner from the files of version 0.40.16 (dated line of 15 November in notebook section 16). The drift check (arms A2 and B2) ran in start 1, so it measures the state of start 1.
- If a new start makes a generation, each text about the result of Study 2b names five things:
  1. the generations that the new start made (arm, model, runs);
  2. the time between the starts;
  3. the Ollama server and runner versions of each start;
  4. the arm and the model that were not complete at the hard stop, with the sentence that the registered five-hour rule gives no value for them;
  5. the fact that the drift check ran in start 1 and does not measure the state of a new start.
- The thesis lists this change as a deviation from the registered design, also if it had no effect.

## 7. What was known and what was read

- The five-hour limit stopped the run at a fixed time. The new rule ends the run when the plan is done, or when the author ends it with a dated line. The first end uses no result of the run. For the second end, the dated line of the author says what he had read of the Study 2b output at that time. In each case only complete arms count.
- What the AI session had told the author about the run before his message is in the rows of section 1 from 21:47 to 00:16: the step number, that all answers so far were valid, how many answers needed a second or third try, the seconds for one answer of each model, which arm ran, the expected end time, that the run stops by itself, and the time of the automatic stop. It had shown him no generated text and no outcome value. An outcome value is a count of names, a rate, a contrast or a test value.
- When this note was written, no file `analysis_s2b.json` or `analysis_s2b.md` existed, and the AI session had not run the analysis script on a record of this run.
- From the run, the AI session and its agents had read three things:
  1. The output lines of the run script. A progress line holds the position in the plan, the arm, the model, the run number, the story, the attempt number, "parsed" or "failed", and the seconds. The output also holds warnings of the JSON parser. Each warning gives the position of a format error and no generated text. From these lines a reader can count the failed generations and the parse retries. The analysis table also reports these two counts. They are not outcome values.
  2. The run fields of the manifest files: times, the limit, options, versions and hashes.
  3. The names, sizes and times of the files in the output folder.
- A search of the tool calls of the AI session and of its agents found no call that opens a record file of Study 2b.
- The AI session cannot see what the author opened, or what his other AI sessions on this computer read. It asks him (section 2).

## 8. Who wrote and checked this

The AI session (Claude Fable 5.2) wrote the lock line and this note. Four AI agents checked a first draft against the run script, the output lines of the run, the lock, notebook section 16, the plan, the session record and the language rules of the author. Two more AI agents checked a second draft against the two scripts, the lock, notebook section 16, the plan, the output lines of the run, the session record and the file names of the output folder. Their orders did not permit them to open a record file of Study 2b. The AI session then made the corrections that they asked for. No agent checked the text after these corrections. The author has not read it.

Section 16 of the lab notebook is in a different repository. Decision 10 of the plan permits a commit of that section only after the approval of the author. The AI session commits a matching dated line there when he approves it. If a new start makes a generation, the analysis script runs only after that commit and after his answers.

## 9. What happened after the first commit of this note

Sections 1 to 8 are as they were at the first commit (root commit `cc5d106`, 16 November 2026, 01:14:29, when the run was at generation 277 of 330). This section was added at about 02:00.

- Start 1 completed the plan at 01:40:12 with the reason "the plan is done". It made 330 records, and each of the five arms is complete for both models. The limit did not act. No new start was made. So the change had no effect on a record. The second lock line of 16 November says this (root commit `7be42f1`, 01:42:19, before the analysis).
- The analysis script ran from 01:42:32 to 01:44:55.
- At 01:58 the author answered the first question of section 2: "Yes the timer must not end the experiment". So he confirms the reading. The third lock line of 16 November records his answer.
- At 02:00 the AI session asked him the other questions. Its words: "1. Why did you want no automatic stop? One sentence is enough. 2. Did you open a file in the output folder of the experiment tonight? Yes or no. 3. Can I write the same note into the lab notebook? It is in the code repository, so that commit needs your yes."
- At 02:09 the author answered: "1. Because i want the experiment to finish 2. No 3. I don't know?" So his reason is on record: he wanted the experiment to finish. His statement is on record: he opened no file of the output folder that night. His third answer is not an approval, so the lab notebook has no matching line. The fourth lock line of 16 November records these answers (this section was extended at about 02:11).
- At 02:11 the AI session explained the third question again and recommended yes. At 02:27 the author wrote: "Yes whatever". The AI session reads this as his permission to write and commit the matching line in lab notebook section 16. He did not read the text of that line. The line is in the notebook since commit `54d0f10` of the code repository (16 November, 02:43). The fifth lock line of 16 November records this (this bullet was added at about 02:45).
- No question about this change is open.
