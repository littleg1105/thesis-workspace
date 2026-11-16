"""Append one dated line to thesis/analysis_lock.md (run from the workspace root)."""
p = "thesis/analysis_lock.md"
s = open(p, encoding="utf-8").read()
line = (
    "- 16 November 2026 (the commit gives the time), during round 0 of the prompt loop and before round 1. "
    "Three messages of the author change the form of the loop. At 15:34: \"Is this the only difference? I asked you to research multiple options.\" "
    "At 15:37: \"The prompt is crucial. I believe. And also less is perhaps more. but it's worth finding the best possible prompt\". "
    "At 15:38: \"I want you to hyperthink, and create several different prompts, based on research\". "
    "Changes to the rules of the line above. "
    "(a) A round can test several versions in one session against `v0_old` (\"screening\"). Round 1 tests eight versions, each with one change of the old prompt or a short form of it: "
    "`v1_no_pressure`, `v1_grounding_rules`, `v1_no_token_rules`, `v1_no_examples`, `v1_format_rules`, `v1_quote_sources`, `v1_minimal` and `v1_minimal_rules`. "
    "A later round tests several complete prompts that the main AI session writes from published research on prompt design; six Sonnet agents collect that research now. "
    "(b) In a screening round one Sonnet judge labels the sample (6 requirements for each story, version and model), and the script measures are computed on each generation. "
    "A screening round selects candidates. It does not make a version \"the best\". "
    "(c) Rule (4) of the line above applies in a confirmation round only: two Sonnet judges, and 10 requirements for each story, version and model. "
    "(d) The cost limit of the loop becomes 10 dollars, because a round now holds several versions. "
    "(e) Rules (1), (2), (6) and (7) do not change: the hold-out stories stay closed, each version passes the generality check, and each result is exploratory. "
    "Round 0 (the old prompt and the old prompt with no code-search hits) was in progress when this line was written; its judging follows the line above (two Sonnet judges).\n"
)
if not s.endswith("\n"):
    s += "\n"
open(p, "w", encoding="utf-8").write(s + line)
print("appended, length", len(line), "em-dashes", line.count("—"))
