# Replication of the final test on ten products (18 November 2026)

Read `report/REPORT.md` for the result. Read `PROTOCOL.md` for the rules. This page says where each record is and how to run the work again.

## What is in this folder

| Path | Content |
|---|---|
| `PROTOCOL.md` | The dated protocol with its addenda. `protocol_versions/` keeps each version by hash. |
| `protocol_facts.json` | Source commits, documentation snapshots, code and prompt hashes, model settings, software versions, hashes of the thesis Word and PDF files. |
| `stories/` | `frame/` (the sampling frames), `candidates/` (first posts in the seeded order), `story_writer_rules.md`, `screening/` (each decision of the writers and the stories with their source URL), `overlap_check.json`, `removed.json`, `stories_index.json`. |
| `docs_snapshots/` | Phase 2: the manual pages of Discourse, Joomla, Nextcloud and Strapi at fixed commits, with a manifest and a hash list for each product. |
| `inputs/<product>/` | What both methods read: `user_stories.json` and `system_context.yaml`. |
| `old_search/<product>/<model>/` | Method OLD: the passages for each story (`retrieval_frozen.json`) and a manifest with counts of documentation passages, code hits and failures. |
| `word_search/word_3000/` | Method NEW: the passages for each story. |
| `runs/rp_<product>/` | The generations: `manifest.json`, `report.md`, and `<product>/<model>/records.jsonl` (prompt sent with its passages, raw answer, parsed requirements, attempts, errors, tokens, cost). `judging/main/` holds the blind sample (`batches/`) and its key (`private/`). |
| `logs/` | Output of each search and run, with the errors of the code-search agent. |
| `judging/` | Judge instructions, the rows of the two judges, the final labels, decisions and the audit of the main session. |
| `review_sheet/` | The blinded sheet for a human reviewer (100 items, 10 for each product). Do not open `key_do_not_open/` before the labels are given. |
| `analysis/` | `results.json`, `results.md`, `figure_s_difference.png` and `.pdf`. |
| `report/REPORT.md` | The short report. |
| `scripts/` | The scripts below. |

Not copied here: the vector stores of the old search (derived data, about 150 MB). The old search builds them again.

## How to run it again

The scripts import the frozen lab code of `coded_project/secreqgen` (commit `6742916`) and change no lab file. They need the tested Python 3.13 environment of the lab, Ollama with `qwen3.8:27b` and `gemma4:26b` for the code-search agent, and the OpenRouter key (environment variable `OPENROUTER_API_KEY` or the macOS Keychain). Run them in a copy of the workspace that is not inside iCloud Drive, and never together with another experiment script.

```bash
cd coded_project/real_test_cases/replication_2026-11-18
```

One command runs the searches and the generations of both methods for the named products:

```bash
scripts/run_all.sh /path/to/venv/bin/python mastodon keycloak bitwarden gitlab mattermost grafana discourse joomla nextcloud strapi
```

The steps before and after it (each one from `coded_project/secreqgen`, with `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts`, and `R=../real_test_cases/replication_2026-11-18/scripts`):

| Step | Command |
|---|---|
| Sampling frame of feature requests | `python3 $R/repl_candidates.py` |
| Overlap check, then the input files | `python $R/repl_overlap.py` then `python3 $R/repl_inputs.py` |
| Phase 2: documentation snapshot from a checkout of the documentation repository | `python3 -I $R/repl_docs_snapshot.py --product <name> --checkout <folder> --subdir <folder> --format md --repository <owner/name>` |
| Fixed facts of the protocol | `python $R/repl_snapshot.py --thesis-dir <thesis folder>` (`--check` compares) |
| Blind sample and the folder of the judges | `python $R/repl_judging.py batches --products <list> --judge-root <folder outside>` |
| Join the two judges, list the disputes | `python $R/repl_judging.py merge --products <list> --judge-root <folder> --answers <folder>` |
| Final labels | `python $R/repl_judging.py final --products <list> --answers <folder>` |
| Blinded human sheet | `python $R/repl_review_sheet.py --products <list>` |
| Analysis and figure | `python $R/repl_analysis.py` |
| Checks of the saved records | `python $R/repl_verify.py --products <list>` |
| After the human labels | `python3 $R/repl_review_score.py` |

A step never replaces a file that exists. The generated answers of a hosted model are not the same in a second run (temperature 0.1, no seed), so a second run gives new answers, not the same ones. The analysis, the sample draw and the sheet give the same output from the same records.

The judges are Claude agents (Sonnet for the two seats, Opus for disputes). Each one gets the text of `judging/JUDGE_INSTRUCTIONS.md`, a story id, a seat and a path for its answer file.
