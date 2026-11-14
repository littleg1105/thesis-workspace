# System Architecture

This chapter describes the design of SecReqGen: what each part does and why it exists. Chapter 5 gives the libraries and the code structure. Chapter 6 gives the results.

SecReqGen is a command-line interface (CLI) tool. It generates security requirements from user stories with local large language models (LLMs) that Ollama [@ollama2026ollama] serves, with or without project documentation. The version with documentation uses retrieval-augmented generation (RAG) [@lewis2020retrieval]. Sections 4.1 to 4.5 follow the chapter outline of the registered plan of 3 January 2026. Section 4.6 (the evaluation code) and Section 4.7 (the configuration of the experiments) are new.

## Architecture overview

The tool has four stages. Each stage reads the output of the stage before it.

1. **Ingestion** reads the documentation of a project, cuts it into chunks, turns each chunk into a vector and stores the vectors in a database.
2. **Retrieval** takes a user story, builds a query, and returns the chunks that are most similar to the query.
3. **Generation** puts the story, the system description and the retrieved text into a prompt. It sends the prompt to a local model and reads the reply as structured requirements.
4. **Evaluation** compares the generated requirements with a ground truth. It computes precision, recall and F1 (the harmonic mean of precision and recall).

{{fig:fig-pipeline}} shows how the data moves. Retrieval is optional. A run with no retrieval is the baseline arm, and a run with retrieval is the RAG arm. The evaluation stage runs both arms on the same stories.

[[FIGURE: fig-pipeline | The four stages of SecReqGen and the data between them. | A left-to-right flow. Documentation files go to ingestion (loader, chunker, embedder) and then to the vector store. A user story and a system description go to retrieval (query, dense search, threshold, optional reranker) and to generation (prompt builder, Ollama client, parser). Generation outputs structured requirements. Evaluation (matcher, metrics, repeated runs) reads the requirements and the ground truth and outputs scores. Mark the baseline arm as a path that skips retrieval.]]

The design has one risk that this chapter returns to. A stage can fail and still pass a valid-looking value to the next stage. Section 4.3 describes the most important case.

## Document ingestion pipeline

Ingestion turns documentation files into searchable chunks in three steps: load, chunk and embed. Section 4.3 describes the store.

### Loading

The loader reads a file and returns its text with a few metadata fields. The tool has loaders for Markdown, PDF (Portable Document Format), Word and YAML (YAML Ain't Markup Language) files. A registry picks the loader from the file extension. The experiment script of Section 4.7 loads only Markdown files, and it stores every chunk with the type "architecture".

### Chunking by headings

The chunker cuts a document along its heading structure, so that one section becomes one chunk. This keeps a topic together. A fixed window of characters would cut a topic at a random place. The chunker follows these rules.

- It removes the YAML front matter at the top of a file. Front matter is short and holds security words in its title and description, but no real content. In a check after the audit of 19 May 2026, front matter was the top chunk for some Mastodon stories.
- It starts a new chunk at a heading of level one, two or three. Text under a deeper heading stays in the chunk of its parent. The parameter `max_chunking_level` sets this limit to {{lit:3}}.
- It puts the heading path in front of the chunk text, for example "Section: Parent > Child". The embedding then carries the position of the section in the document.
- It splits a section that is longer than {{lit:512}} tokens at paragraph breaks. Neighbouring parts overlap by {{lit:50}} tokens. The `cl100k_base` encoding counts the tokens.

### Embeddings

The embedder turns each chunk into a vector with the model all-mpnet-base-v2 [@sentencetransformers2026mpnet]. This model comes from the Sentence-BERT family [@reimers2019sentence] and uses the MPNet architecture [@song2020mpnet]. It gives a vector of {{lit:768}} numbers, and the embedder normalises each vector to length one. The same model embeds the retrieval queries and, in the evaluation stage, the generated requirements.

## Vector database and retrieval

Retrieval finds the chunks that are most relevant to a user story. It has four steps: query building, dense search, a threshold filter and an optional reranker.

### Vector store

The vector store is ChromaDB [@chroma2026chroma]. It keeps one collection for each document type: policies, architecture, standards and system context. A search can cover one type or several types. The registered plan asked for ChromaDB with several indexes, and this design delivers that. The experiments used only the collection for architecture documents.

### Query building

The retriever builds one query text from a story, in three parts. The first part is a list of security keywords. A fixed dictionary maps words of the story, such as "password" or "upload", to security terms. The retriever takes at most {{lit:3}} terms for each matched word. The second part is the story title, and the third part is the list of acceptance criteria.

### Dense search

The retriever embeds the query and asks the vector store for the nearest chunks. This is dense retrieval [@karpukhin2020dense]: the search compares vectors, not words. The store returns the squared Euclidean distance. For vectors of length one, this distance equals two times one minus the cosine similarity. So the retriever computes the cosine similarity as one minus half the distance. For one query, the audit compared this value with a direct cosine computation, and the two agreed.

### The similarity threshold

The retriever keeps only the chunks with a cosine similarity at or above a threshold. The locked value is {{n:fact.threshold.locked}}. Until the audit of 19 May 2026, the value was {{n:fact.threshold.old}}.

The old value was too high for this embedding model. A query of keywords and criteria and a paragraph of documentation have a low cosine similarity, even when the chunk is the right one. In the audit, the best matches scored about {{n:fact.audit.top_cosine_min}} to {{n:fact.audit.top_cosine_max}}. So in the audited matrix of 17 to 19 May, no chunk passed the filter. The value {{n:fact.threshold.locked}} came from the observed top scores, with no held-out set. It is a gate for retrieval, not an outcome measure.

### The silent fallback

When no chunk passes the threshold, the retriever returns a fixed text: "{{n:fact.retriever.fallback_string}}" The text has {{n:fact.retriever.fallback_length}} characters. The retriever gives no error and no log line, and its module has no logger. The code path is normal: the filter keeps nothing, and the formatting function turns the empty list into this sentence.

This design hid the audit bug. The RAG prompt told the model to use the project documentation, and the fallback sentence stood under that instruction. The model still returned valid JSON (JavaScript Object Notation), and the parser, matcher and metrics ran as usual. The RAG template also had more instructions than the baseline template. So the scores differed between the arms, but no documentation reached the model. In the audited matrix, each of the {{n:fact.audit.queries_recounted}} logged retrievals returned the fallback.

The audit led to two changes. The default threshold in the settings is now {{n:fact.threshold.locked}}. The Study 2 script flags each retrieved text of {{n:fact.retriever.fallback_length}} characters or fewer. The May script has no such check, so the numbers script of the thesis checks the length in each raw run. One weakness remained during the experiments. The retriever class had a default threshold of {{n:fact.threshold.retriever_class_default_at_experiments}}, and it gave no warning when it returned nothing. The CLI and the experiment scripts always passed the value from the settings. On 14 November 2026, after all experiments, the default was set to {{n:fact.threshold.retriever_class_default}} and a warning was added (Section 5.5).

### The optional reranker

A reranker can follow the filter. It is a cross-encoder model [@nogueira2019passage]. Dense search embeds the query and the chunk apart. A cross-encoder reads them together and gives one relevance score. It is slower but more exact. The model is {{n:fact.params.reranker}} [@crossencoder2026minilm].

With a reranker, the dense search returns {{lit:30}} candidates, the threshold filter removes the weak ones, and the reranker sorts the rest. The retriever keeps the top {{lit:5}}. So the final order follows the cross-encoder score, not the cosine value. Without a reranker, the dense search returns the top {{lit:5}} chunks directly.

## System context module

The system context is a short YAML file that describes the system of each project. The Mastodon file, for example, names the language, the framework, the database, the cache and the search engine. It also lists the main features, the sensitivity of the data and a security profile. A requirement is only useful when it fits the technology of the system, and this file gives the model that fact without a search.

The tool can deliver the file in two ways. In the CLI, the command `ingest system-context` stores the file in its own collection, and a RAG run reads it from there. A CLI command can also take the file directly. The experiment scripts read the file from disk and pass the text to the evaluation pipeline, which gives it to both arms. When no system context exists, the prompt says "No system context provided."

So in the experiments, the baseline arm receives the system description, the system prompt and the worked examples of Section 4.7. It is a baseline with no documentation, not an arm that relies on the memory of the model alone.

## LLM integration and generation

Generation turns the story, the system context and the retrieved text into structured requirements.

### The model client

The model client talks to Ollama over its HTTP (Hypertext Transfer Protocol) interface. It sends a prompt and a system prompt and receives the text of the reply. It sets the temperature, the maximum number of output tokens and, as an option, the size of the context window. The temperature in the May matrix was {{n:fact.params.temperature_may}}. The client sends no random seed, so a run cannot be repeated bit for bit. The client can ask Ollama for its JSON mode, but some model runners reject this option. Study 2 turned it off, so its JSON came from the prompt and a parse-and-retry loop.

### The prompt builder

The prompt builder fills a template with the story, the system context and the retrieved text. There are three templates: a system prompt, a user prompt with documentation and a user prompt without documentation. The builder can read the templates from a folder. If a file is missing, it uses a built-in default and gives no warning. So a wrong folder name gives the default templates.

The default template with documentation puts the retrieved text before the story. It tells the model to use the documentation first and to add standard practice where the documentation is silent. The template with no documentation has no such block and fewer instructions. So the two templates differ in more than the retrieved text. Chapter 5 describes the templates.

### The output format

The prompt asks for a JSON object with a list called `requirements`, and the parser checks each requirement against a schema. A requirement has an identifier, the story identifier, a title, a description and a rationale. It also has acceptance criteria, an ASVS category, a priority (critical, high, medium or low), implementation notes and source references.

The category is one of the chapters V1 to V14 of the Application Security Verification Standard (ASVS), version 4.0 [@owasp2021asvs403]. OWASP (the Open Worldwide Application Security Project) publishes it. The label is a topical mapping, not a compliance verdict. The registered plan names version 5.0 [@owasp2025asvs], and no measure in this thesis checks the coverage of ASVS.

The generator makes up to {{lit:3}} attempts when the reply is not valid JSON. It looks for a fenced JSON block, then for the first JSON object in the text, then for the whole text. If one requirement fails the schema, the parser drops it with a warning and keeps the others.

The result also has a field for threat agents. Each entry has four fields: a category of agent, an attack vector, a capability level and a relevance rank from one to five. The parser fills it only when the reply has a key `threat_mappings`. No prompt of the experiments asks for this key, so the field stayed empty in each generation of the May matrix. Section 4.8 describes the later step that fills such a field.

## Evaluation pipeline

The chapter outline of the registered plan has no section for the evaluation code, but the results need it. The code has four parts: paired runs, semantic matching, metrics and repeated runs.

### Paired runs

The baseline runner runs two generators on the same stories: one with no retriever and one with a retriever. Both use the same model client and the same system context. The runner generates all stories for the baseline arm and then all stories for the RAG arm. When a story fails to generate, the runner logs a warning and continues.

### Semantic matching

The evaluation compares each generated requirement with the ground truth of its story: a short list of reference requirements. The matcher joins the title and the description of each requirement into one text. It embeds the texts with the ingestion model. Because the vectors have length one, their cosine similarity is their dot product.

The matcher takes the generated requirements in their order of output. Each one takes the most similar reference requirement that is still free. The similarity then decides the class of the match ({{tbl:matcher-classes}}). A match or a partial match uses up its reference requirement.

| Class | Rule | Effect on the counts |
|---|---|---|
| Match | similarity at or above {{lit:0.85}} | true positive |
| Partial match | similarity from {{lit:0.70}} to below {{lit:0.85}} | not a true or a false positive; its reference requirement is not a false negative |
| No match | similarity below {{lit:0.70}} | false positive |

: {{tbl:matcher-classes}}: The classes of the semantic matcher and their effect on the counts.

The two thresholds are fixed parameters of the experiments. The registered plan asked for a calibration of the value {{lit:0.85}}, and the calibration was not done. Chapter 6 explains what this means for the F1 scores.

### Precision, recall and F1

A false negative is a reference requirement that no match and no partial match used up. Precision is the true positives divided by the true positives plus the false positives. Recall is the true positives divided by the true positives plus the false negatives. F1 is the harmonic mean of the two. The pipeline also reports a field named `hallucination_rate`: the share of generated requirements with no match. It measures disagreement with a small answer key, not invention, so the thesis calls it the no-match rate.

An AI (artificial intelligence) model wrote the ground truth of the {{n:fact.may.n_stories}} May stories in {{n:fact.may.n_projects}} projects. Each story has {{n:fact.may.gt_per_story_min}} to {{n:fact.may.gt_per_story_max}} reference requirements, {{n:fact.may.n_ground_truth}} in total. So the May F1 score compares AI output with an AI-written answer key. With a match threshold of {{lit:0.85}}, F1 depends strongly on phrasing.

The pipeline computes the metrics for each story and for all stories pooled. A story whose generation failed still counts its reference requirements. So the failure lowers recall, and the metrics do not flag it.

### Repeated runs

A model at a temperature above zero can give a different reply each time. So the multi-run module repeats the paired run, {{n:fact.params.repeats_may}} times in the May matrix. For each story, it takes the mean of each metric over the runs, once for each arm. This gives one pair of values for each story.

The unit of analysis is the story. The module applies the Wilcoxon signed-rank test [@wilcoxon1945individual] of the scipy library to these pairs. It also computes Cohen's d_z, an effect size for paired data [@cohen1988statistical]. The thesis does not report the p-values of the module: it computes each p again with an exact test (Section 6.2). The module can also test each run as a pair. These tests treat near-identical repeats as cases, so they are never evidence. They appear only in an appendix, labelled "per run, not independent".

## The experiment configuration

The May matrix and the later studies did not use the default pipeline of the CLI. They used three additions: a retriever with code search, prompts with worked examples and, in Study 2, a step that extracts project names. {{fig:fig-experiment-config}} marks these additions on the pipeline.

### Retriever with code search

The class `Idea19Retriever` in the script `run_cross_family_winning_config.py` combines two searches. The name comes from the numbering of ideas in the lab notebook. The class has the same methods as the standard retriever, so the generator can use it with no change.

The first search is the document retrieval of Section 4.3, with the reranker. The second search is a code-search agent: a second language model. It reads the story and writes up to {{lit:3}} patterns for the `grep` command. The script runs each pattern against the source repository of the project and keeps at most {{lit:3}} hits for each pattern. Each hit becomes a short chunk with the file path, the line number and the matching line. The script keeps at most {{lit:5}} code chunks.

The retriever then interleaves the two lists (a document chunk, a code chunk, and so on) and cuts the result to {{lit:8}} chunks. So the model receives documentation and code, not documentation only. A code chunk has no similarity score, so the script gives each one a fixed score of {{lit:0.55}}. The prompt shows this value as the relevance of the chunk, but it is a placeholder, not a measure.

The agent and the generator come from different model families. In the May matrix, the agent is {{n:fact.params.agent_model_may}}, or qwen3.6:latest when the generator is that model. In Study 2, the agent is always the other generator model. So the model that writes the requirements is not the model that searches the code.

The agent can fail silently, like the retriever. When the repository folder is missing, the script returns no code chunks and prints nothing. When the agent reply cannot be read, it prints one line and returns no code chunks. The run then continues with document retrieval only. In the run of 20 May 2026, this happened for each Bitwarden cell. The repository folder is `bitwarden-server`, not the project key, and a map in the script now gives this name. A reader who repeats the experiments must check that code chunks appear in the retrieved text.

### Prompts with worked examples

The second addition is a set of templates in the folder `data/winning_prompts/`. Study 2 uses a later version in `data/winning_prompts_idea21/`. Each user template starts with two worked examples of a requirement list. The script says that these examples come from general ASVS practice, not from an evaluation project. They show the form, the depth and the ASVS mapping of the output. The script replaces the prompt builder of both generators after it builds the pipeline. This reaches into private attributes of the runner, so it would break if the runner changed.

The baseline and RAG templates both have the two examples. The RAG template adds instructions to use the documentation and {{lit:3}} short examples of how documentation maps to requirements. One of them repeats, word for word, the core of a Bitwarden ground-truth requirement on PBKDF2-SHA256 (Password-Based Key Derivation Function 2). Section 6.4 discusses what these differences mean for the F1 contrast.

### The step that extracts names

The third addition is a two-stage generator, the class `Idea21Generator` in the package. In the first stage, a helper model reads the retrieved text and the story. It lists the project-specific names in the text: configuration keys, environment variables, endpoint paths and class names. It must skip generic terms, such as JWT (JSON Web Token). The code also drops each name that does not occur in the retrieved text. In the second stage, the generator puts this list above the retrieved text and tells the model to cite the names. The baseline arm does not change.

This step is not part of the May matrix. A May pilot of the step (lab notebook section 12) is withdrawn. Arm C of Study 2 uses the step with repaired prompts (Section 6.5). The step works on text that is already retrieved. In Study 2, retrieval ran once for each project, model and story, and the later runs reused the stored passages.

### What the CLI does and does not do

{{tbl:cli-vs-scripts}} compares the CLI with the configuration of the experiments.

| Component | CLI commands | Experiment scripts |
|---|---|---|
| Document retrieval | dense search with threshold | dense search with threshold |
| Reranker | not used | used, over {{lit:30}} candidates |
| Code search | not available | used in the May matrix and in Study 2 |
| Prompt templates | built-in defaults | templates with worked examples, under `data/` |
| Name extraction | not available | used in arm C of Study 2 |
| Ingestion | any supported file type, with a document type | Markdown files only, as one type |

: {{tbl:cli-vs-scripts}}: The CLI compared with the configuration of the experiments.

The scripts, not the CLI, run the thesis configuration: `run_cross_family_winning_config.py` for the May matrix and `run_study2.py` for Study 2. A reader who runs `secreqgen generate` gets a simpler system than the one in the results. Three more facts matter for a reader who repeats the experiments.

- The scripts hold absolute paths to the folders of the author. They fail on another machine until the reader changes the paths.
- The ingestion function of the script clears the shared vector store before it loads a project. So two scripts that run at the same time delete the index of each other.
- The same function skips a file that fails to load, with no message. So the reader should compare the number of chunks with the number of documentation files.

[[FIGURE: fig-experiment-config | The configuration of the experiments, which differs from the default pipeline. | The pipeline figure of Section 4.1 with the three additions marked. In retrieval, a second branch with the code-search agent, grep over the source repository, and the interleave step that gives at most eight chunks. In generation, templates with two worked examples loaded by the script. An optional name-extraction stage between retrieval and generation. A label that says the additions live in scripts and not in the CLI.]]

## The threat agent mapping step

*Not drafted yet.*
