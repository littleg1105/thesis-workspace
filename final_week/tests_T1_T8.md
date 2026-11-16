# The tests T1 to T8 (Day 1, step 8)

**The goal.** You can say for each test: what it runs, what a pass proves, and what it does not prove. I run each command and save its output in `thesis/evidence/`. You watch, and then you say the meaning in your own words.

**One rule.** T5, T6 and T7 load a model. Only one of them runs at a time, and nothing else that uses a model runs then.

All commands run from `coded_project/secreqgen`, with `TOKENIZERS_PARALLELISM=false PYTHONPATH=src` before them.

| Test | Command | A pass proves | It does not prove |
|---|---|---|---|
| T1 Fast unit tests | `.venv/bin/python -m pytest tests/unit -m "not slow" -q` | Each small part of the tool does what its test says: the loader, the chunker, the retriever, the prompt builder, the parser, the metrics. About 547 tests, no model. | That the results of the thesis are true. The tests check the parts, not the science. |
| T2 Command-line tests | `.venv/bin/python -m pytest tests/unit/test_cli.py -q` | The commands `ingest`, `generate` and `evaluate` start and read their options. | That a full run gives good requirements. |
| T3 The help text | `.venv/bin/python -m secreqgen --help; echo $?` | The tool starts and prints its help. The last line must be 0. On 14 November this crashed, and the old test did not see it. The test now fails if it crashes again. | Nothing more than that. |
| T4 The retriever default | `.venv/bin/python -m pytest tests/unit/test_retriever.py -q -k "ThresholdDefault or NoChunkPasses or FrozenRetrieval"` | The retriever class now has the default 0.4 (the same as the settings). It writes a warning when no chunk passes. The six files with the stored passages of Study 2 hold real text: none has 41 characters. | That 0.4 is the best value. It was chosen from observed scores. |
| T5 The audit bug cannot come back in silence | `.venv/bin/python -m pytest -m slow "tests/unit/test_retriever.py::TestRetrievalThresholdRegression" -q` | With the real embedding model, a question that fits a document gets that document back, not the fallback sentence of 41 characters. | That retrieval finds the best passage for each story. |
| T6 Integration with Ollama | `.venv/bin/python -m pytest tests/integration -q` | The tool can talk to the local model server and read its answer. The line must show 0 skipped: a skip means that the server was down. | Anything about the quality of an answer. |
| T7 One story through the Study 2b script | `.venv/bin/python scripts/run_study2b.py --out-root <scratch folder> --stories MT-ADV-001 --max-runs 1` | The new script builds each of the five prompts, the stored passages reach the prompt (no text of 41 characters), the model answers, and the answer is parsed. It writes only into the scratch folder. Nobody reads the generated text. | Any result of Study 2b. This is a test of the pipe, not a measurement. |
| T8 The analysis gives the registered numbers again | `.venv/bin/python -m pytest tests/unit/test_study2_analysis_regression.py -q` | The registered analysis script, run again on the stored records, gives the same values as the stored analysis file and as the numbers file of the thesis. The exact test gives its two known values. | That the stored records are a good measurement. It proves that nobody changed the numbers by hand. |

After T1 to T8, I check the hash list of the registered Study 2 files one more time (`thesis/evidence/study2_registered_hashes_2026-11-14.sha256`). No line may differ.

**What you say at the end** (in your own words, 2 minutes): "The tests prove that the pipe works: retrieval returns real text, the parsers parse, the statistics code gives known values. They do not prove the scientific claim. The claim rests on the Study 2 records, the registration before the run, and the blinded review."
