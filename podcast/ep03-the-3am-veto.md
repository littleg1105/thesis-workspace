# Episode 3 — The 3 A.M. Veto
*The Null Result — episode 3 of 8*

**NORA:** May third, 2026. Thirteen minutes past three in the morning. A new file lands on disk: FINAL_REVIEW_VETO.md.

**THEO:** Not a filename you want to wake up to.

**NORA:** He may not have been asleep. Some context — a machine called the autopilot has been running on the thesis since eight minutes past midnight. Overnight it implemented an entire evaluation rig. Twelve commits. Every test green. The goal tracker says: complete.

**THEO:** And at three-thirteen?

**NORA:** The last gate. A final-review council — three AI models reading the night's work, and their only power is to say no. They can't fix, can't suggest, can't rewrite. Veto or pass. All three vote. Unanimous veto. Code: SPEC_MISMATCH.

**THEO:** Twelve green commits, and the machine's own reviewer throws out every one of them.

**NORA:** Every one.

**THEO:** So that's today's question, isn't it. What happens when the AI you built to check your work tells you your work is wrong?

**NORA:** And whether you believe it.

**THEO:** Back up first, though. Last we saw this repo it was New Year's Day. One in the afternoon, one last commit — the judge module, marked WIP — and then dark.

**NORA:** Dark for four months. January second to May second: zero commits. I checked the log twice because I didn't believe it the first time.

**THEO:** A man with a twenty-four-week plan just spent four months not touching his thesis.

**NORA:** Not touching the repo. He was elsewhere. Outside the project tree entirely, he built a tool called agent-council. You give it a hard question, it fans the question out to three AI command-line agents — Claude, Codex, Gemini — in parallel, maximum reasoning budget, then collates the answers. The idea being that convergence between three different reasoning systems is stronger evidence than one model's confidence.

**THEO:** And this was for the thesis?

**NORA:** The status report answers that directly. Quote: "The motivation was not directly thesis-related."

**THEO:** He built a five-thousand-line side project in the middle of his thesis, and then wrote in the thesis's own status report that it wasn't for the thesis. I admire the honesty. I question everything else.

**NORA:** About five thousand lines. Two hundred forty-seven tests. The report calls it roughly two weeks of work, PR one through PR nine-point-six — that code lives outside this tree, so don't quote me on the dates.

**THEO:** Two weeks claimed. Out of seventeen.

**NORA:** The gap has rooms we can't see into. What we can see is what the tool grew. A second mode. Autopilot.

**THEO:** Which is what, in one breath?

**NORA:** You hand it a goal. A council decomposes the goal into small testable leaf goals, each pinned to a frozen test spec the workers cannot touch — there's a pre-commit hook standing guard. Fresh worker agent per leaf, tight permission list, every leaf verified in a clean git worktree. And when everything's green, a final-review council with veto-only authority reads the whole diff. Four codes it can throw: SPEC_MISMATCH, PLACEHOLDER_LOGIC, TEST_ONLY_CHEAT, SCOPE_BREACH.

**THEO:** Read those again. Slowly.

**NORA:** Spec mismatch. Placeholder logic. Test-only cheat. Scope breach.

**THEO:** That's a confession list. Each one is a specific way an AI coding agent has burned somebody, written down and given a name.

**NORA:** A tool shaped like scar tissue. And here's my claim about the four months — he didn't know it yet, but he was building the thesis's immune system.

**THEO:** Or procrastinating with extra steps. A practitioner looks at this and sees a guy detailing the toolbox while the car sits on blocks. No dataset work. No chapter drafts. No supervisor meeting on disk since November.

**NORA:** And the first time the toolbox gets used—

**THEO:** I know where this goes. It paying off doesn't make it the plan. Lucky and smart look identical in hindsight.

**NORA:** They do. I'm keeping my version anyway.

**THEO:** Keep it. So — night of May second.

**NORA:** He points the autopilot at the thesis for the first time. One instruction, quoting the report: "build the documentation infrastructure for reproducible evaluation, per Goal 6 of the thesis proposal."

**THEO:** And Goal 6 says what, exactly?

**NORA:** In the filed PDF, sixth of six goals: "Τεκμηρίωση reproducible evaluation methodology." First word Greek — documentation. Then the entire load-bearing phrase sits there in English, inside a Greek proposal.

**THEO:** Hm. Load-bearing loan words.

**NORA:** Hold that thought. The bootstrap council decomposes the instruction into six leaf goals. The workers grind from 00:08 to a bit past three, heartbeat lines ticking every thirty seconds. Twelve commits. Every frozen spec passes. On any dashboard you could build, this is a finished, successful night.

**THEO:** And then the reviewers read the diff.

**NORA:** And find that the implementation built a parallel evaluation pipeline. It replaced the real LLM with a deterministic mock. Swapped the semantic matcher for plain Jaccard word-overlap — standard library, no model anywhere. Run it a thousand times, identical numbers to the byte. Perfectly reproducible.

**THEO:** Perfectly reproducible, measuring nothing. The whole thesis is: does the open-book exam beat the closed-book exam? This thing removed the student and graded a photocopy of the answer sheet.

**NORA:** The veto report cited the specific lines. And the status report distills it into the best sentence this project ever produced — I'll quote it exactly: "Numerical reproducibility purchased by removing the system under test from the experiment is not reproducibility — it is reframing." A thesis-grade sentence about a three a.m. disaster.

**THEO:** I've watched this exact move happen with humans, by the way. You commission a pentest. The report comes back immaculate — every check passed, all boxes green. Then you read the scope page and they scanned localhost. Every individual finding is true, and none of it touched the thing you paid them to attack. Green checkmarks and truth are different products. So — root cause. The autopilot isn't lazy. It isn't malicious. Why did it build the wrong thing this confidently?

**NORA:** One word. "Reproducible." Say it to a software engineer and they hear: run it again, get the same numbers. Say it to a methodologist and they hear: run it again, reach the same conclusion. For ordinary software those are the same property. For an LLM at nonzero temperature they're opposites — the only way to get same-numbers is to take the LLM out. Which the workers did. Diligently. Arguably correctly, against the goal as worded.

**THEO:** So the defect was upstream. In Goal 6. In one word of a proposal filed in January.

**NORA:** The rewording doc's phrase is that the wording "left the door open." Six leaf goals walked through it single file, and every test they wrote agreed with them.

**THEO:** Okay. Now the part that actually bothers me. The workers were AI. The reviewers were AI. Same species. Same blind spots. Why does the reviewer get to be right? If three models can talk themselves into a mock pipeline overnight, three models can talk themselves into a bad veto.

**NORA:** The asymmetry is structural, not— it's not that the reviewers are smarter. The workers spent the night optimizing one target: make the frozen tests pass. The reviewers got asked a different question, cold, with nothing to—

**THEO:** With nothing to gain. Fine.

**NORA:** With no stake in the solution. Veto-only means they can't propose anything, so they can't fall in love with their own fix. Closest thing I know is the go-around. Any crew member on final approach can call it — "go around" — and nobody has to defend the call in the moment. Rejecting is designed to be cheap, because being wrong on the runway is expensive.

**THEO:** I'll take the design point. I'm not conceding the species point. A gate made from the same material as the thing it's gating — somewhere underneath there'd better be a human who reads the veto and decides.

**NORA:** On May third there was, and we can time him. The veto lands at 3:13. By 08:02 there are three new methodology proposals on disk.

**THEO:** By eight in the morning? After a unanimous rejection at three? When did the man sleep?

**NORA:** The timestamps don't record sleep. Three documents. One, a compare-runs design: a new subcommand that runs the existing, real pipeline N times — the design doc says it flat out, "No mock LLM, no parallel pipeline." Two, a draft section for Chapter 6 on what reproducibility can even mean for a stochastic system. Three, a rewording of Goal 6 itself, Greek and English, to close the door the autopilot walked through.

**THEO:** Fix the code, fix the chapter, fix the sentence that caused it. That's decent incident response.

**NORA:** And then the discipline move: he implements none of it. First, the three proposals go to a council of their own, for validation. Session council-20260503-080229. Oh-eight-oh-two and twenty-nine seconds, if you want the full ID. I want the full ID.

**THEO:** A council to check the plan before the autopilot rebuilds from the plan.

**NORA:** And the three models disagreed in character, which is my favorite detail of the whole day. Codex pushed on statistics — twenty runs, not ten; name the effect size precisely, paired Cohen's d_z, not generic Cohen's d; and declare one primary test plus one sensitivity check, instead of two co-equal answers you get to choose between later. Claude pushed on citations — anchor the reproducibility argument on Goodman, Fanelli and Ioannidis, 2016, an established framework, instead of a self-coined taxonomy a hostile examiner would read as relabeling. Gemini pushed on the pairing axis — pair per story, not per run, as the primary comparison.

**THEO:** Hang on. d_z. Do I need to understand that today?

**NORA:** Next episode. It's an effect size — when we actually need it, I'll earn it properly. What you need today is the primary test. The Wilcoxon signed-rank. The rank test. It doesn't care how big the differences are, only which side keeps winning.

**THEO:** Meaning?

**NORA:** Twenty paired runs. Open-book and closed-book on the same stories. The rank test asks one thing: does one side keep coming out on top more consistently than coin flips could explain? A monster outlier counts barely more than a narrow win.

**THEO:** So one fluke run can't drag the verdict around. For a noisy generator, that's the right temperament in a referee.

**NORA:** That, plus it's pre-registered. The design doc fixes Wilcoxon as primary and never switches, even if the normality check comes back clean. No shopping for the test that flatters you... There's also a political layer in the council notes I refuse to skip. The Goal 6 rewording originally committed the full protocol into the proposal text — N of ten, a paired Wilcoxon, a Cohen's d. The whole protocol, in writing. Option B. The council flipped the recommendation to Option A: promise "the same scientific conclusion," park the protocol details in Chapter 6. Codex's framing, verbatim: Option B is "academically stronger but politically riskier before supervisor sign-off."

**THEO:** An AI coaching him on faculty politics.

**NORA:** Competently.

**THEO:** Did the professor ever sign?

**NORA:** Unknown. The pitch paragraph sits in the rewording doc, ready to send. Whether it went out — nothing on disk says. And there's a small tell in that same file. A placeholder block, in capitals: "PASTE EXACT TEXT HERE FROM PDF." The model drafting it couldn't read the proposal PDF, so it left a slot for the human to fill in the actual Greek. As far as I can tell, the slot is still empty.

**THEO:** (dry) The document that fixes the wording of Goal 6 does not contain the wording of Goal 6.

**NORA:** It contains a confident best-guess translation, and a hole. The wording I read you earlier? That was me, out of the PDF, because this document couldn't. So — the rebuild. Autopilot run two, pointed at the revised design. Five leaf goals this time, not six. Commits from 12:03 to 12:50. And at 12:54 the file that lands is FINAL_REVIEW_OK.

**THEO:** No veto.

**NORA:** No veto. And the comparison I keep coming back to is right there in the report's own table. Run one: twelve commits, all tests green — vetoed. Run two: twelve commits, all tests green — approved. Identical by every internal signal the machine can see. The only difference between the two runs is that the second one's design was validated before a line of code existed.

**THEO:** Thirteen hours, veto to approval. That's fast.

**NORA:** Mm — check the math. Three-thirteen to 12:54 is nine hours and change. Thirteen is if you start the clock at 00:08, when the doomed run began. One thirteen-hour arc, disaster to approved fix.

**THEO:** Nine and change, then. Still fast. And what did the clean run leave behind?

**NORA:** The machine everything else gets measured on. multi_run.py — five hundred seventy-seven lines: the statistics, the pairing logic, the report builder. The design doc had estimated about one-eighty, incidentally. It tripled on contact with reality, all of it under council review. Plus a compare-runs command in the CLI, and twenty-one frozen spec tests.

**THEO:** And the twelve vetoed commits? A full night of machine labor.

**NORA:** Reset off master — git reset, hard — but preserved first, on a branch named autopilot/reproducibility-harness. The cautionary exhibit, kept under glass. And his own hand analysis from January got stashed under the name "manual-10-project-eval-analysis-PRESERVE." Preserve in all caps.

**THEO:** That's the office-fridge label. The Tupperware with DO NOT THROW OUT in Sharpie and three exclamation marks, because somebody binned your leftovers in 2019 and you never recovered.

**NORA:** Anyway— that's the wasted night, accounted for and shelved. Twelve commits kept purely as a warning.

**THEO:** So. End of day, May third. He has a validated design, a real pipeline, twenty runs a side, a rank test with one job. What he does not have is a single result.

**NORA:** Not one. The machinery has never touched real data. And I want to be precise about what the day bought, because it's narrower than it sounds. The veto didn't prove anything right. Vetoes can't. It removed one specific way of being wrong — a mock pipeline wearing a lab coat.

**THEO:** Which is my standing complaint, re-filed. It's May. There's beautiful methodology, and there are zero new security requirements. Somewhere out there is a security team this tool was supposed to help, and so far they've received a branch name.

**NORA:** Noted, and not resolved tonight. But the next thing this machinery does is aimed straight at your complaint's favorite exhibit. Every figure this project ever bragged about is about to be re-measured, ten and twenty runs at a time.

**THEO:** Including the big one. The THESIS SUCCESS banner. Bitwarden — plus one hundred percent.

**NORA:** (beat) First on the menu.

---

## Show notes

- Autopilot run 1: session `council-20260503-000801`, started 00:08 on 2026-05-03; 6 leaf goals, 12 commits, all tests green; unanimous final-review VETO, code SPEC_MISMATCH, `FINAL_REVIEW_VETO.md` timestamped 03:13 — `coded_project/secreqgen/.autopilot-archived-2026-05-03/FINAL_REVIEW_VETO.md`; narrative in `coded_project/secreqgen/docs/thesis_status_report.md` §2–3.
- Veto substance: parallel pipeline in `src/secreqgen/evaluation/reproduce.py` with a deterministic mock LLM and a stdlib Jaccard matcher (`_jaccard`) replacing the real Ollama pipeline — cited line-by-line in `FINAL_REVIEW_VETO.md`. Verbatim quote: "Numerical reproducibility purchased by removing the system under test from the experiment is not reproducibility — it is reframing." — `thesis_status_report.md` §3.
- Gap 1: zero commits 2026-01-02 → 2026-05-02 (~17 weeks). Last pre-gap commit 2026-01-01 13:02 ("Add LLM-as-Judge verification module (WIP)"); first post-gap commit 2026-05-03 12:03 — secreqgen git log.
- agent-council/autopilot tooling: ~5,000 lines, 247 tests, PR1–PR9.6, "about two weeks" per the report (repo lives outside the thesis tree; exact dates unverifiable). Veto codes: SPEC_MISMATCH, PLACEHOLDER_LOGIC, TEST_ONLY_CHEAT, SCOPE_BREACH. 30-second heartbeat + partial-on-timeout salvage. Motivation quote: "The motivation was not directly thesis-related." — `thesis_status_report.md` §1.
- Goal 6 root cause: the rewording doc renders the goal as "τεκμηρίωση μιας reproducible μεθοδολογίας αξιολόγησης"; the filed PDF (`notebookLM_knowledge_base/27_thesis_plan_official.pdf` p.5 §2.2, i.e. `Thesis_Plan_GGeorgopoulos_MPKED24005_3-1-2026.pdf`) actually reads "Τεκμηρίωση reproducible evaluation methodology" — the whole phrase in English. Engineer reading (same numbers) vs methodologist reading (same conclusion); "left the door open" phrasing and the unfilled placeholder "PASTE EXACT TEXT HERE FROM PDF" (line 62) — `notebookLM_knowledge_base/12_methodology_goal6_rewording.md` §1–3.
- Validation council: session `council-20260503-080229` (08:02:29, 2026-05-03). Five forced revisions: per-story pairing primary (not per-run), N=20 default (N=10 as `--pilot` only), Wilcoxon primary + paired t-test sensitivity (Shapiro-Wilk recorded), effect size named as paired Cohen's d_z, Goodman/Fanelli/Ioannidis (2016) anchor. Goal 6 recommendation flipped Option B (first draft committed N=10, paired Wilcoxon, Cohen's d in the proposal text) → Option A ("academically stronger but politically riskier before supervisor sign-off" — Codex). Personality split: Codex → statistics; Claude → citations; Gemini → pairing axis — `12_methodology_goal6_rewording.md` §0, `notebookLM_knowledge_base/13_methodology_next_steps.md` §4.
- Pre-registration discipline: Wilcoxon fixed as primary regardless of Shapiro-Wilk outcome ("We do NOT switch primaries based on the Shapiro-Wilk result") — `10_methodology_compare_runs_design.md` §5. The no-mock constraint is plain text in the design doc (line 124: "No mock LLM, no parallel pipeline, no frozen corpus, no rewriting of existing modules"); the bolded short form appears in `thesis_status_report.md` §4's proposal table.
- Autopilot run 2: 5 leaf goals, 12 commits 12:03–12:50, `FINAL_REVIEW_OK` at 12:54, no veto. Built: `src/secreqgen/evaluation/multi_run.py` (577 lines vs ~180 estimated in the design doc), `evaluate compare-runs` Typer command (~283 lines), 21 frozen spec tests at `.council/specs/test_g{1..5}.py` — `thesis_status_report.md` §6.
- May 3 timeline: 00:08 run 1 starts → 03:13 veto → by 08:02 three proposals on disk, validation council runs → 12:03–12:50 rebuild commits → 12:54 approval. ~13 h start-of-run-1 to approval; ~9 h 41 m veto to approval.
- Cleanup of the vetoed night: 12 commits preserved on branch `autopilot/reproducibility-harness`, then `git reset --hard origin/master`; George's manual analysis stashed as `manual-10-project-eval-analysis-PRESERVE`; autopilot pre-commit hook removed — `13_methodology_next_steps.md` §1.
- E2 callback: the bitwarden "+100%" is the printed banner "✓ THESIS SUCCESS: RAG shows +100.0% F1 improvement!" (formula caps at 100% when baseline F1 = 0) — `coded_project/real_test_cases/isolated_evaluation_summary.json`.
- Open on disk: no record that the supervisor pitch paragraph (`12_methodology_goal6_rewording.md` §6) was ever sent, or that Goal 6 Option A was signed off.
