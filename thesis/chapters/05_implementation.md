# Implementation

This chapter describes how SecReqGen is built. Chapter 4 gives the design. This chapter gives the choices behind it, the command-line interface (CLI), the structure of the code, the prompts, and the way a run is recorded. Section 5.5 reports the tests. Each statement about the code is true for the code as it stood on 14 November 2026.

## Technology choices

SecReqGen is written in Python. The virtual environment uses Python {{lit:3.13}}. The package file allows versions from {{lit:3.11}} up to, but not including, {{lit:3.14}}. All models run locally. Study 2 ran on one Apple M4 Max computer (lab notebook, section 15). Its manifests record the host name and the Ollama version ({{n:s2.run.ollama_version}}), but not the chip. The May records do not name the computer.

{{tbl:tech}} lists each component, the choice, and the reason. Retrieval-augmented generation (RAG) is the technique of Lewis et al. [@lewis2020retrieval]: the model reads retrieved passages before it answers. The embedding model all-mpnet-base-v2 [@sentencetransformers2026mpnet] is a Sentence-BERT style model [@reimers2019sentence] that builds on MPNet [@song2020mpnet]. The reranker [@crossencoder2026minilm] is a cross-encoder in the style of Nogueira and Cho [@nogueira2019passage].

| Component | Choice | Reason |
|---|---|---|
| Language | Python | The libraries for embeddings, vector search and statistics are Python libraries. |
| Command line | Typer with Rich | Typer builds commands from typed Python functions. Rich prints tables and progress bars. |
| Settings | Pydantic and pydantic-settings | Typed settings that read environment variables. The same library validates the model output. |
| Vector store | ChromaDB [@chroma2026chroma] | Runs inside the Python process and keeps its files on disk. No server is needed. |
| Embeddings | {{n:fact.params.embedding_model}} | One model embeds the passages, the queries and the requirements that the matcher compares. |
| Reranker | {{n:fact.params.reranker}} | Reads the query and one passage together, and orders the dense hits by that score. |
| Model server | Ollama [@ollama2026ollama] through the httpx library | Serves open models on the local machine. The tool calls its HTTP (Hypertext Transfer Protocol) interface. |
| Generator models | May: {{n:fact.params.may_models}}. Study 2: {{n:fact.params.study2_models}} | Open models of three families (Qwen, Gemma, Mistral) that run locally. |
| Statistics | scipy, and the module `thesis/numbers/stats.py` | scipy serves the multi-run report. The thesis p-values come from the exact test in `stats.py`. |
| Tests | pytest | One test runner for unit and integration tests. |

: {{tbl:tech}}: The technology choices of SecReqGen.

The delivered work differs from the registered plan of 3 January 2026 in five points.

1. The plan named Llama 3 8B and Mistral 7B. The experiments used the models in {{tbl:tech}}. Mistral 7B was not used. The larger model mistral-small3.2:24b served in May. The model llama3:8b stays the default of the settings object. Each Study 2 manifest lists its digest among the installed models, but no Study 2 arm used it.
2. The plan named LangChain as the framework. The package file still lists it, but no file in `src/`, `scripts/` or `tests/` imports it. The pipeline is plain Python.
3. The plan asked for JSON (JavaScript Object Notation) output with schema validation. The tool checks each requirement with Pydantic after it parses the reply. The May runs sent the JSON option of Ollama. Study 2 did not send it, because the Ollama runtime returned an error for these models. The manifests record this reason. The reply was parsed from text, with up to three attempts.
4. The plan did not name a cross-encoder reranker or a code-search agent. Both were added after the audit of 19 May 2026. The reranker is a class of the package. The code-search agent lives in the experiment scripts (Section 5.3). The CLI uses neither.
5. The plan cited version 5.0 [@owasp2025asvs] of the Application Security Verification Standard (ASVS) of the Open Worldwide Application Security Project (OWASP). The prompts and the output schema use the chapter list of version 4.0 [@owasp2021asvs403]. So each label in the code is a chapter of version 4.0.

The package file also has a gap that the plan does not cover. It does not list scipy, but `multi_run.py` imports it. The library is installed as a dependency of sentence-transformers and scikit-learn.

## The CLI tool SecReqGen

SecReqGen is a CLI tool. It generates security requirements from user stories with local large language models (LLMs) that Ollama serves, with or without project documentation. It has four stages: ingestion, retrieval, generation and evaluation. The commands follow these stages. {{tbl:cli-commands}} lists them.

| Command | What it does |
|---|---|
| `config`, `version` | Print the current settings, or the version. |
| `ingest documents DIR --type T` | Load, chunk, embed and store the files of a folder. The type is `policies`, `architecture` or `standards`. |
| `ingest system-context FILE` | Store the YAML (YAML Ain't Markup Language) file that describes the project. |
| `ingest stats`, `ingest clear` | Show the content of the vector store, or empty it. |
| `generate check-ollama` | Check that Ollama runs and that the model is available. |
| `generate requirements FILE` | Generate requirements for all stories in a file. The flag `--baseline` switches the documents off. |
| `generate single` | Generate requirements for one story. |
| `evaluate run`, `compare-runs` | Run the paired evaluation once, or many times, against a ground-truth file. |
| `evaluate compare`, `report` | Compare a generated file with a ground truth, or build a report from a result file. |

: {{tbl:cli-commands}}: The commands of the SecReqGen CLI.

### Configuration

The settings object reads environment variables. The prefix is `SECREQGEN_`. Each group has its own prefix, for example `SECREQGEN_LLM_MODEL_NAME` and `SECREQGEN_RETRIEVAL_SIMILARITY_THRESHOLD`. The nested form with a double underscore, such as `SECREQGEN_LLM__MODEL_NAME`, also works. Both forms worked in a check on 14 November 2026. The client for Ollama reads `OLLAMA_HOST` when no address is given. The defaults are not the experiment models. The scripts pass the models explicitly.

### An example run

The commands below ingest a documentation folder and a system-context file. They then generate requirements with and without documents.

```bash
cd coded_project/secreqgen
export PYTHONPATH=src TOKENIZERS_PARALLELISM=false
.venv/bin/python -m secreqgen ingest documents ./docs --type architecture
.venv/bin/python -m secreqgen ingest system-context ./system_context.yaml
.venv/bin/python -m secreqgen generate requirements stories.json -o rag.md
.venv/bin/python -m secreqgen generate requirements stories.json --baseline -o base.md
.venv/bin/python -m secreqgen evaluate run stories.json ground_truth.json -o report/
```

The CLI does not run the thesis configuration. The command `generate requirements` builds a plain dense retriever. It has no reranker, no code-search agent and no prompt folder. The scripts run the thesis configuration: `scripts/run_cross_family_winning_config.py` for the May matrix and `scripts/run_study2.py` for Study 2. Appendix J holds the user guide. The code repository is at [[CITE: the address of the code repository]].

On 14 November 2026 the help screen of the CLI fails. The commands `secreqgen --help`, `ingest --help` and `generate --help` end with a type error. The installed Typer version ({{lit:0.15.3}}) calls the Click function `make_metavar` in the old way. Click {{lit:8.2}} changed that function, and Click {{lit:8.3.1}} is installed. The command `version` runs. Section 5.5 reports what was done about this defect.

## Code structure and design patterns

{{fig:impl-packages}} shows the packages and the calls between them. The package `secreqgen` has one folder for each stage and four shared files.

[[FIGURE: impl-packages | The packages of SecReqGen and the calls between them. | Boxes for ingestion, retrieval, generation and evaluation in a row, with the arrows ingestion to vector store, vector store to retrieval, retrieval to generation, generation to evaluation. Below them the shared files config, exceptions, logging and cli. A dashed box marks the scripts folder, which adds the code-search agent, the frozen retriever and the patched prompt folder.]]

- `ingestion/` holds the loaders for Markdown, PDF, DOCX and YAML files, the chunker, the metadata tagger and the embedder.
- `retrieval/` holds the vector store, the dense retriever and the cross-encoder reranker.
- `generation/` holds the Ollama client, the prompt builder, the generator, the data schemas and the generator for extract-then-cite.
- `evaluation/` holds the baseline runner, the pipeline, the semantic matcher, the metrics, the multi-run statistics and the report writer.
- `output/` formats and exports the requirements. `verification/` holds a judge module that no other module, script or test imports.

The code uses a few plain patterns. A registry picks a loader by the file extension. The generator receives its client, retriever and prompt builder in its constructor, so a test or a script can replace each part. The prompt builder fills a text template. The CLI imports its heavy libraries inside the command functions, so a simple command does not load them.

### The settings object

`SecReqGenConfig` in `config.py` groups the settings by stage: embedding, vector store, LLM, retrieval, evaluation and verification. The locked retrieval threshold is {{n:fact.threshold.locked}}. The old value, {{n:fact.threshold.old}}, caused the audit bug. In the audited matrix of 17 to 19 May, each logged retrieval returned the fallback string of {{n:fact.retriever.fallback_length}} characters. The settings default is now the locked value. During the experiments, the constructor of `SimpleRetriever` still had the old default ({{n:fact.threshold.retriever_class_default_at_experiments}}). The CLI and the experiment scripts passed the value from the settings. Two helper functions of the package, `create_evaluation_pipeline` and `create_baseline_runner`, do not pass it. Only unit tests call them, so no experiment used the old value. Section 5.5 gives the state after the fixes of the final week: the default of the constructor is now {{n:fact.threshold.retriever_class_default}}.

### The retriever interface

The generator calls three methods of its retriever: `get_system_context`, `retrieve_for_user_story` and `format_result_for_prompt`. The code has no base class for them. Any object with these methods works. This is duck typing.

The experiment scripts use it. The class `Idea19Retriever` wraps the dense retriever and a code-search agent. A second model writes three grep patterns for a story. The script runs `grep` over the source repository of the project. Each matching line becomes a pseudo-passage, and at most {{lit:5}} code passages remain. Documentation and code passages are interleaved, and at most {{lit:8}} remain. The class has the five methods of the retriever interface, and it does not inherit from `SimpleRetriever`.

Study 2 compares four arms. Arm A gets no documentation. Arm B gets stored passages. Arm C gets the same passages and a list of names that an extractor took from them. Arm D gets the whole documentation corpus. For this, Study 2 adds `FrozenRetriever`, which serves text that was stored once for each story. So arms B and C read the same text in every repeat. Arm D uses the same class with the whole corpus.

This design has costs. The May script replaces the prompt builder of the pipeline through private attributes, so a refactoring of the runner would break it. The code agent returns an empty list on each error. An error prints at most one line. A missing repository or an empty pattern list prints nothing. The dense retriever has no log line when nothing passes the threshold. For this reason the audit bug stayed hidden. The Study 2 script prints a warning when a new retrieved text is no longer than the fallback string.

## Prompt engineering

Each prompt folder has three templates. They are a system prompt, a user prompt for the arm with documents, and a user prompt for the arm with no documents. `data/winning_prompts/` served the May matrix. `data/winning_prompts_idea21/` served Study 2. The prompt builder reads the three files from a folder. If a file is missing, it falls back to a built-in default without a warning. The templates use `$name` placeholders and the Python class `string.Template`. A missing placeholder stays in the text and raises no error.

### The content of the templates

The system prompt gives the model a role: a security requirements engineer who knows OWASP ASVS version 4.0 and the secure software development life cycle. It lists six guidelines: be specific, actionable and testable, set the priority, cite sources, and think about attackers. In the Study 2 folder it adds a citation rule for project-specific names.

Each user template starts with two worked examples (few-shot prompting). They show the depth and the form of a good answer. In the May folder, the examples follow generic ASVS practice. In the Study 2 folder, they come from an invented project, and the template marks their names as fictitious. Then the template gives the system context, the story and its acceptance criteria, the task and the output format. The Study 2 templates ask for {{lit:4}} to {{lit:6}} requirements for each story. In May, only the template with documents asks for this count.

### The output format

The model must answer with one JSON object that has a list `requirements`. Each requirement has these fields: `id`, `user_story_id`, `title`, `description`, `rationale`, `acceptance_criteria`, `asvs_category`, `priority`, `implementation_notes` and `source_references`. The field `asvs_category` takes one of the chapters V1 to V14 of OWASP ASVS version 4.0. The label is a topical mapping, not a compliance verdict. The registered plan cites version 5.0, and no measure in this thesis checks coverage of ASVS. The priority is `critical`, `high`, `medium` or `low`.

The generator first looks for a fenced code block in the reply. Else it takes the text from the first `{` to the last `}`. Else it parses the whole reply. It tries again, up to three attempts, when the JSON is broken. It checks each requirement with Pydantic. A requirement that fails the check is dropped with a log warning. An unknown ASVS label becomes V1, also with a log warning. The schema also has a field for threat mappings. No prompt asks for it, so it stays empty. Section 6.7 covers the later threat agent mapping step.

### The test against leaks

A prompt must not hold the answer. A worked example that names a real configuration key of the test project would let a model copy the key from the prompt. The council review of 25 October 2026 (lab notebook, section 13) found this fault in the prompts of extract-then-cite. The examples used the answer names of the five Mastodon probe stories, one Bitwarden name and one Keycloak name. The fix replaced them with fictitious names. The test file `tests/unit/test_prompt_leakage.py` guards the fix. It makes three checks.

1. A fixed list of known answer names must appear in no prompt source. The sources are the template files of both folders and the two extractor prompts in `grounded_citation.py`.
2. No identifier-like token of a prompt may appear in the evaluation data. These data are the documentation, ground truth and stories of the five projects, and the Mastodon probe files. The tokens are upper-case keys, API (application programming interface) paths and lower-case names with underscores. Tokens of five characters or fewer and a short list of schema field names are left out. The test skips this check when the data folders are not on disk.
3. In the Study 2 folder, the two user templates must hold the same worked examples, byte for byte. Both templates must ask for the same number of requirements.

The test has a limit. It checks identifier-shaped tokens only, so it cannot find an ordinary phrase or a number. The May template with documents holds such a case. One of its short examples is word for word a Bitwarden ground-truth requirement on key derivation. Section 6.4 treats its effect on the May results.

### Arms with documents and the arm with no documents

The registered "zero-shot" arm is a no-documentation baseline. It still receives the system prompt, the system context of the project and the worked examples, so it is not unaided memory. The arms with documents receive more than the documents. The user template of arms B, C and D adds instructions to use and cite the documentation. The user template of arm A has none. The system prompt is the same in all four arms, and it has a general citation rule. So the thesis names the treatment "documentation with instructions to use and cite it". The template of arm B also tells the model to cite a list of names that only arm C receives. So C minus B isolates the list of names together with its own cite instruction.

The two user templates of the Study 2 folder differ in five places. The template with documents changes the sentence that introduces the worked examples. It adds a block with the retrieved text before the story. It adds a sentence to the task that asks for requirements that the documentation supports. It adds five citation instructions. It changes the general instructions so that they start from the documentation. Arm D uses the template with documents and puts the whole corpus into the documentation block. In the May matrix, the template of the documented arm added instructions and three short examples that the baseline template did not have. So the May contrast of F1 (the harmonic mean of precision and recall) measures documentation together with these prompt differences.

## Testing

*Not drafted yet.*

## Reproducibility

The registered plan lists a reproducible evaluation method as an objective. This section says what a run records, what it does not record, and how to run an experiment again.

### What a run records

The May matrix stored one report for each model and project. The report holds the model name, the two match thresholds, the number of runs, the agent model and the number of ingested chunks. Each run is stored in full, with the retrieval text of each story. The same field let the audit find the fallback string in the earlier runs. It also lets the {{n:fact.retriever.fallback_length}}-character check run on each May cell. The May runs have no manifest, no model digest and no prompt hash. The May model builds cannot be recovered, so the thesis calls the May results repeatable, not reproducible.

Study 2 records more. Each of the six cells (two models, three projects) has a folder with up to four files.

- `manifest.json` holds the digests of the installed Ollama models and the Ollama version ({{n:s2.run.ollama_version}}). It also holds the SHA-256 hash (a file fingerprint) of each prompt template, of the story file and of the corpus. It ends with the settings and the start and end times.
- `retrieval_frozen.json` holds the stored text of each story, with its hash.
- `records.jsonl` has one line for each story, arm and run. A line holds the system prompt and the part of the user prompt that is not documentation. It also holds the hash of the documentation text, the token counts, the time and the requirements. The file is append-only. A run that stopped skips each story, arm and run that already has a record with no error.
- `corpus_D.txt` holds the exact text that arm D received. It exists only where arm D ran.

No seed was sent to the models. The temperature was {{n:fact.params.temperature_may}} in May and {{n:fact.params.temperature_study2}} in Study 2. So a run cannot be repeated bit for bit. The stored passages and the stored prompts let a reader inspect what each model received.

### The fixed parameters

{{tbl:fixed-params}} lists the parameters that the experiments held fixed. Changing one of them needs a new justification in the lab notebook.

| Parameter | Value | Used in |
|---|---|---|
| Embedding model | {{n:fact.params.embedding_model}} | Both |
| Reranker | {{n:fact.params.reranker}} | Both |
| Documentation passages kept, candidates reranked | {{n:fact.params.top_k_and_candidates}} | Both |
| Passages in the prompt after interleaving, at most | {{lit:8}} | Both |
| Retrieval similarity threshold | {{n:fact.params.retrieval_threshold}} | Both |
| Chunk size, overlap, heading level | {{lit:512}} tokens, {{lit:50}} tokens, level {{lit:3}} | Both |
| Match and partial-match threshold | {{n:fact.params.match_threshold}} and {{n:fact.params.partial_threshold}} | May matrix |
| Temperature | {{n:fact.params.temperature_may}} (May), {{n:fact.params.temperature_study2}} (Study 2) | Both |
| Largest reply | {{n:s2.run.max_tokens}} tokens | Study 2 |
| Context window | {{n:s2.run.num_ctx}} tokens (arms A, B, C), {{n:s2.run.num_ctx_d}} tokens (arm D) | Study 2 |
| Runs for each story | {{n:fact.params.repeats_may}} (May), {{n:fact.params.repeats_study2}} (Study 2) | Both |
| Code-search agent | May: {{n:fact.params.agent_model_may}} (qwen3.6:latest when mistral generates). Study 2: the other generator model | Both |

: {{tbl:fixed-params}}: The fixed parameters of the experiments.

### The numbers file and the build script

Each number in this thesis comes from `thesis/numbers/numbers.json`. A script, `build_numbers.py`, makes the file from the raw records. A second script, `check_numbers.py`, computes the keys again with independent code and compares the values. Each p-value, interval, effect size and kappa comes from one module, `stats.py`. The chapter sources hold keys, not numbers. The build script `thesis/build.py` replaces each key with its display string. It also checks the text for banned claims and typed results. When the raw records change, a new run of both scripts changes the text.

### How to run an experiment again

Appendix D gives the commands. The steps are these.

1. Create the environment with `scripts/setup-venv.sh`. Set `PYTHONPATH=src` and `TOKENIZERS_PARALLELISM=false`.
2. Pull the Ollama models. Compare their digests with the Study 2 manifests. The May runs recorded no digest.
3. Run `scripts/run_cross_family_winning_config.py` for the May design. For a smoke test, use one model, one project and two runs (`--n 2`). Run `scripts/run_study2.py` for Study 2 only in a copy of the workspace.
4. Run the build scripts for the numbers, then the build script of the thesis.

Three warnings apply. The scripts hold absolute paths of the author's machine, so they need an edit on another machine. Each script clears the shared vector store before it ingests a project. So two experiment scripts must never run at the same time. Each run of the registered Study 2 script writes over the manifest of its cell, and a dry run does too. So that script is not edited and is not run again on the finished cells.
