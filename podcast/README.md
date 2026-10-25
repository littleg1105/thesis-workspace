# The Null Result

*A podcast about one master's thesis, every wrong turn included.*

**Listen:** the full series is voiced and hosted — [series index with all 8 episode players](https://claude.ai/code/artifact/29b80f38-bd21-4f1e-91a3-2479b14047ea) (each player has audio + a transcript that follows along and seeks on click). Local copies: podcast-quality audio in [audio/](audio/) (AAC m4a, −16 LUFS, embedded cover), caption-burned videos in [video/](video/). Voices are synthetic (Chatterbox v3, two fixed cloned hosts), rendered and mixed locally on this Mac.

Eight scripted episodes telling the story of the SecReqGen thesis — from the recorded first meeting on 20 November 2025 to the handoff note of 25 May 2026 that says "Write Chapter 7," and the three months of silence after it. Two hosts: **Nora** (read every file, owns the timeline and the receipts) and **Theo** (security practitioner, keeps asking whether the tool actually helps anyone). Each episode is 2,400–2,900 words of dialogue — roughly 17–20 minutes read aloud — followed by show notes with the exact figures and source files behind every claim.

## Episodes

1. **[The Other Thesis](ep01-the-other-thesis.md)** — Two topics walk into a supervisor's office. One is a manager's idea about RAG and security requirements. The other is a dream about a cyber range. Only one walks out.
2. **[Five Days in December](ep02-five-days-in-december.md)** — The whole system gets built over Christmas break, the dataset gets hand-curated on New Year's Eve, and the first results are coin flips wearing exclamation marks.
3. **[The 3 A.M. Veto](ep03-the-3am-veto.md)** — An AI council George built for fun vetoes an AI's implementation of his own thesis goal, and the methodology that will carry the thesis is designed, validated, and rebuilt inside thirteen hours.
4. **[It Depends](ep04-it-depends.md)** — Pilot v1 kills the best headline the project ever had. Path A runs N=20 on ten projects and the answer comes back: four positives, two negatives, four nulls. The split *is* the finding.
5. **[Swap the Brain](ep05-swap-the-brain.md)** — A second model re-grades the same ten projects and six of ten verdicts move. The anchor collapses. And George quietly asks for a patch that archives every raw output.
6. **[Forty-One Characters](ep06-forty-one-characters.md)** — A sanity check on a Tuesday afternoon: the average retrieval context is exactly 41 characters, in every cell. All 1,278 retrievals, every experiment, ever: empty. The climax of the series.
7. **[The Rebuild](ep07-the-rebuild.md)** — Six days: the fix, the ablation that convicts a New Year's Day "improvement," a 30-hour re-run, the discovery that F1 was grading phrasing rather than quality, and the cleanest result in the thesis — five stories the model can't answer without the docs.
8. **[Chapter Seven](ep08-chapter-seven.md)** — Three months of silence, four loose ends, two closing arguments about what this thesis actually is, and a to-do list that starts with `git commit`.

## How this was made

Compiled 2026-08-23 from the project's own files — the dev logs, the status report, the council records, the audit doc, HANDOFF.md, the raw `multi_run_report.json` files, and the Whisper transcript of the first supervisor meeting. Every load-bearing number in the dialogue is traceable through the episode's show notes to a source file. Where the scripts contradict the frozen NotebookLM knowledge base or `docs/thesis_status_report.md`, the scripts follow the later evidence: those documents predate the 2026-05-19 retrieval audit, and the series treats `docs/HANDOFF.md` (2026-05-25) as the latest authored state. Episodes 1–5 narrate the pre-audit era as it was believed at the time — if you already know what happens on May 19, episodes 4 and 5 read differently. That's deliberate.

## Turning scripts into audio

- **NotebookLM**: upload an episode script as a source and generate an Audio Overview with instructions like "perform this script verbatim as written, two hosts, do not summarize." Results vary; the scripts were written to be better than what it improvises.
- **TTS**: two distinct voices (e.g. ElevenLabs), split on the `**NORA:**` / `**THEO:**` markers. Strip the stage directions like `(dry)` and `(beat)` or map them to delivery settings.
- **Humans**: the scripts are written for reading aloud — contractions, interruptions marked with em-dash cutoffs, no tongue-twisters. Two people and two microphones beat every option above.
