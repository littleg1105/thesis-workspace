# System Architecture

This chapter describes the design of SecReqGen. It explains what each part does and why the part exists. Chapter 5 gives the libraries and the code structure. Chapter 6 gives the results.

SecReqGen is a command-line interface (CLI) tool. It generates security requirements from user stories with local large language models (LLMs) that Ollama serves, with or without project documentation. The version with documentation uses retrieval-augmented generation (RAG) [@lewis2020retrieval]. The registered plan of 3 January 2026 describes a tool with these parts. Two parts of this chapter are new. Section 4.6 describes the evaluation code, and Section 4.7 describes the configuration that the experiments used. The registered plan has neither.

## Architecture overview

The tool has four stages: ingestion, retrieval, generation and evaluation. Each stage reads the output of the stage before it.

1. **Ingestion** reads the documentation of a project, cuts it into chunks, turns each chunk into a vector and stores the vectors in a database.
2. **Retrieval** takes a user story, builds a query, and returns the chunks that are most similar to the query.
3. **Generation** puts the story, the system description and the retrieved text into a prompt. It sends the prompt to a local model and reads the reply as structured requirements.
4. **Evaluation** compares the generated requirements with a ground truth and computes precision, recall and F1.

The first figure below shows how the data moves. The documents enter at the left. The requirements and the scores leave at the right. Retrieval is optional. A run with no retrieval is the baseline arm. A run with retrieval is the RAG arm. The evaluation stage runs both arms on the same stories.

[[FIGURE: fig-pipeline | The four stages of SecReqGen and the data between them. | A left-to-right flow. Documentation files go to ingestion (loader, chunker, embedder) and then to the vector store. A user story and a system description go to retrieval (query, dense search, threshold, optional reranker) and to generation (prompt builder, Ollama client, parser). Generation outputs structured requirements. Evaluation (matcher, metrics, repeated runs) reads the requirements and the ground truth and outputs scores. Mark the baseline arm as a path that skips retrieval.]]

The design has one risk that this chapter returns to. A stage can fail and still pass a valid-looking value to the next stage. Section 4.3 describes the most important case.

## Document ingestion pipeline

Ingestion turns documentation files into searchable chunks. It has four steps: load, chunk, embed and store.

### Loading

The loader reads a file and returns its text with a few metadata fields. The tool has loaders for Markdown, PDF, Word and YAML files. A registry picks the loader from the file extension. The experiments used only Markdown files, because the documentation of the five projects exists as Markdown. The experiments did not label documents by type. The script of Section 4.7 stores every chunk with the type "architecture".

### Chunking by headings

The chunker cuts a document along its heading structure. A section that starts at a heading becomes one chunk. This keeps a topic together. A fixed window of characters would cut a topic at a random place.

The chunker follows these rules.

- It removes the YAML front matter at the top of a file. Front matter is short and holds security words in its title and description, but it has no real content. The audit of 19 May 2026 found that front matter ranked above real content in the search.
- It starts a new chunk at a heading of level one, two or three. Text under a heading of level four or deeper stays inside the chunk of its parent. The limit is the parameter `max_chunking_level`, and its value is {{lit:3}}.
- It puts the heading path in front of the chunk text, for example "Parent > Child". The embedding then carries the position of the section in the document.
- It splits a section that is longer than {{lit:512}} tokens. The split follows paragraphs. Neighbouring chunks overlap by {{lit:50}} tokens. The tokens are counted with the `cl100k_base` encoding.

### Embeddings

The embedder turns each chunk into a vector with the model all-mpnet-base-v2. This model comes from the Sentence-BERT family [@reimers2019sentence] and uses the MPNet architecture [@song2020mpnet]. It gives a vector of {{lit:768}} numbers, and the embedder normalises each vector to length one. The same model embeds the retrieval queries and, later, the generated requirements for the evaluation stage. One model for both uses keeps the similarity values comparable.

### Vector store

The vector store is ChromaDB. It keeps one collection for each document type: policies, architecture, standards and system context. A search can cover one type or several types. The registered plan asked for a store with several indexes, and this design delivers that. The experiments used one collection only, the one for architecture documents, as Section 4.7 explains.

## Vector database and retrieval

Retrieval finds the chunks that are most relevant to a user story. It has four steps: query building, dense search, filtering by a threshold, and an optional reranker.

### Query building

The retriever builds one query text from a story. The query holds three parts. The first part is a list of security keywords. A fixed dictionary maps words of the story, such as "password" or "upload", to security terms. The retriever takes at most {{lit:3}} terms for each matched word. The second part is the story title. The third part is the list of acceptance criteria.

### Dense search

The retriever embeds the query and asks the vector store for the nearest chunks. This is dense retrieval [@karpukhin2020dense]: the search compares vectors, not words. The store returns a distance for each chunk. The store is set to the squared Euclidean distance. For vectors of length one, the squared distance equals two times one minus the cosine similarity. So the retriever computes the cosine similarity as one minus half the distance. The audit checked this formula against a direct computation.

### The similarity threshold

The retriever keeps only the chunks with a cosine similarity at or above a threshold. The locked value is {{n:fact.threshold.locked}}. Before the audit of 19 May 2026 the value was {{n:fact.threshold.old}}.

The old value was too high for this embedding model. A query is a short list of keywords, a title and some criteria. A chunk is a paragraph of documentation. The cosine similarity between texts of such different shape is low even when the chunk is the right one. In the audit, the best chunks scored below the old threshold on every corpus that was checked. So no chunk passed the filter. The value of {{n:fact.threshold.locked}} came from the top scores that the audit observed. It was not tuned on a held-out set. It is a gate for retrieval, not a measure of results.

### The silent fallback

When no chunk passes the threshold, the retriever returns a fixed text: "{{n:fact.retriever.fallback_string}}" The text has {{n:fact.retriever.fallback_length}} characters. The retriever does this with no error and no log line. The code path is normal: a filter that keeps nothing returns an empty list, and the formatting function turns an empty list into this sentence. The retriever module has no logger.

This design made the audit bug invisible. The prompt of the RAG arm still said that the model must use the project documentation, and it placed the fallback sentence under that instruction. The model still returned valid JSON. The parser, the matcher and the metrics all ran as usual. The RAG arm still differed from the baseline arm, because its template was longer and had more instructions. So the scores differed between the arms, and nothing showed that the arms did not differ in documentation. The audit recounted the archived matrix of May and found that each of the {{n:fact.audit.queries_recounted}} logged retrievals returned the fallback.

The audit led to two changes in the design. The default threshold in the settings is now {{n:fact.threshold.locked}}. The experiment scripts also check the retrieved text. The Study 2 script prints a warning when a retrieved text has the length of the fallback. The author also checks the length in each raw run before he uses a number. One weakness remains in the library. The retriever class still has a default threshold of {{n:fact.threshold.retriever_class_default}} when a caller passes no value. The retriever also still gives no warning when it returns nothing. The experiment scripts always pass the value from the settings.

### The optional reranker

A reranker can follow the filter. It is a cross-encoder model [@nogueira2019passage]. The dense search embeds the query and the chunk apart. A cross-encoder reads the query and the chunk together and gives one relevance score. It is slower but more exact. The model is {{n:fact.params.reranker}}.

With a reranker, the dense search returns {{lit:30}} candidates instead of five. The threshold filter removes the weak ones. The reranker sorts the rest and the retriever keeps the top {{lit:5}}. The threshold acts before the reranker, so the final order follows the cross-encoder score and not the cosine value. Without a reranker, the dense search returns the top {{lit:5}} chunks directly.

## System context module

The system context is a short description of the system that the requirements are for. It is a YAML file for each project. In the Mastodon file, for example, it names the language, the framework, the database, the cache and the search engine. It also lists the main features and gives a security profile.

A requirement is only useful when it fits the technology of the system. The system context gives the model this fact without a search.

The tool supports two ways to deliver the file. In the CLI, the command `ingest system-context` stores the file in its own collection of the vector store. The generator reads the stored text and puts it at the top of each prompt. In the experiment scripts, the script reads the YAML file from disk and passes the text to the evaluation pipeline. The pipeline gives the same text to both arms. When no system context exists, the prompt says "No system context provided."

The baseline arm therefore receives the system description, the system prompt and the worked examples. It is a baseline with no documentation search. It is not an arm that relies on the memory of the model alone.

## LLM integration and generation

Generation turns the story, the system context and the retrieved text into structured requirements.

### The model client

The model client talks to Ollama over its HTTP interface. It sends a prompt and a system prompt, and it receives the text of the reply. The client sets the temperature, the maximum number of output tokens and, as an option, the size of the context window. The temperature in the experiments was {{n:fact.params.temperature_may}}. The client sends no random seed. A run is therefore not exact to the bit, and the evaluation stage repeats each run (Section 4.6). The client can ask Ollama for grammar-constrained JSON. Some model runners reject this option. The experiments of Study 2 turned it off, so JSON came from the prompt alone and from a parse-and-retry loop.

### The prompt builder

The prompt builder fills a template with the story, the system context and the retrieved text. There are three templates: a system prompt, a user prompt with documentation and a user prompt without documentation. The builder reads the templates from a folder. If a file is missing, it uses a built-in default and gives no warning. A wrong folder name therefore gives the default templates.

The documented template puts the retrieved text before the story. It tells the model to use the documentation first and to add standard practice where the documentation is silent. The template with no documentation has no such block and fewer instructions. So the two templates differ in more than the retrieved text. Chapter 6 treats this as a limit of the May comparison. Chapter 5 describes the templates in detail.

### The output format

The prompt asks for a JSON object with a list called `requirements`. The parser checks each requirement against a schema. Each requirement has an identifier and the story identifier. It also has a title, a description and a rationale. The other fields are acceptance criteria, an ASVS category, a priority, notes on implementation and source references. The category is one of the chapters V1 to V14 of the OWASP Application Security Verification Standard (ASVS), version 4.0. The label is a topical mapping, not a statement of compliance. The registered plan names version 5.0, and no measure in this thesis checks the coverage of ASVS. The priority is critical, high, medium or low.

The generator retries when the reply is not valid JSON, with up to {{lit:3}} attempts. It looks for a fenced JSON block, then for the first JSON object in the text, then for the whole text. If one requirement fails the schema, the parser drops it and writes a warning. The other requirements stay.

The result also has a field for threat agents. Each entry has four fields: a category of agent, an attack vector, a capability level and a relevance rank from one to five. The parser reads these entries when the reply has a key `threat_mappings`. No prompt in the experiments of this chapter asks for this key. The JSON description in the prompt does not list it, and the prompt files of the experiments have no instruction for it. The field exists in the schema, and it stayed empty in the experiments. Section 4.8 describes the later step that fills such a field.

## Evaluation pipeline

The evaluation stage is new in this thesis. The registered plan did not describe it, but the results need it. It has four parts: paired runs, semantic matching, metrics and repeated runs.

### Paired runs

The baseline runner runs two generators on the same stories. One generator has no retriever and one has a retriever. Both use the same model client and the same system context. The runner generates all stories for the baseline arm and then all stories for the RAG arm. A story that fails to generate is logged and skipped. The runner continues with the next story.

### Semantic matching

The evaluation compares each generated requirement with the ground truth of its story. The ground truth is a short list of reference requirements for the story. The matcher joins the title and the description of each requirement into one text. It embeds the texts with the same model as in ingestion. The cosine similarity of two texts is the dot product of their vectors.

The matcher assigns the generated requirements one by one in their order of output. Each one takes the most similar reference requirement that is still free. A reference requirement can be used once. The similarity then decides the class of the match, as the first table below shows.

| Class | Rule | Effect on the counts |
|---|---|---|
| Match | similarity at or above {{lit:0.85}} | true positive |
| Partial match | similarity from {{lit:0.70}} to below {{lit:0.85}} | neither true nor false positive; uses up one reference item |
| No match | similarity below {{lit:0.70}} | false positive |

: The classes of the semantic matcher and their effect on the counts.

The two thresholds are fixed parameters of the experiments. The registered plan asked for a calibration of the value {{lit:0.85}}. The calibration was not done. Chapter 6 explains what this means for the F1 scores.

### Precision, recall and F1

The metrics follow from the counts. Precision is the true positives divided by the true positives plus the false positives. Recall is the true positives divided by the number of reference requirements. F1 is the harmonic mean of the two [@cohen1988statistical]. The pipeline also reports a field named `hallucination_rate`. It is the share of generated requirements with no match. This field measures disagreement with a small answer key. It does not measure invention, so the thesis calls it the no-match rate.

The reference requirements for the 40 stories of May were written by an AI model. The key has {{n:fact.may.n_ground_truth}} items for {{n:fact.may.n_stories}} stories in {{n:fact.may.n_projects}} projects. So the F1 score compares AI output with an AI-written key. With a match threshold of {{lit:0.85}}, F1 mostly measures phrasing.

The pipeline computes the metrics for each story and for the whole set. The whole-set values pool all stories. A story whose generation failed still counts its reference items, so a failure lowers recall without a message.

### Repeated runs

A model at a temperature above zero gives a different reply each time. One run is therefore a weak basis for a claim. The multi-run module repeats the paired run {{n:fact.params.repeats_may}} times in the May matrix. For each story it takes the mean of each metric over the runs, once for each arm. This gives one pair of values for each story.

The unit of the statistical test is the story. The test is the exact Wilcoxon signed-rank test on the paired values [@wilcoxon1945individual], with Cohen's d_z as the effect size. The module can also test each run as a pair. The runs of one story are not independent, so the thesis uses this per-run test only as a labelled sensitivity check. Section 6.2 gives the full analysis method.

## The experiment configuration

The experiments of May and the later studies did not use the default pipeline of the CLI. They used a configuration with three additions. These are a retriever with code search, prompts with worked examples and, in later studies, a step that extracts project names before generation. This configuration lives in scripts, not in the package and not in the CLI.

### Retriever with code search

The class `Idea19Retriever` in the script `run_cross_family_winning_config.py` combines two searches. The name comes from the numbering of ideas in the lab notebook. The class has the same methods as the standard retriever, so the generator can use it with no change.

The first search is the standard document retrieval of Section 4.3, with the reranker. The second search is a code-search agent. The agent is a second language model. It reads the story and writes up to {{lit:3}} patterns for the `grep` command. The script runs each pattern against the source repository of the project. It keeps at most {{lit:3}} hits for each pattern. Each hit becomes a short chunk with the file path, the line number and the matching line. The script keeps at most {{lit:5}} code chunks.

The retriever then interleaves the lists: first a document chunk, then a code chunk, and so on. It cuts the list to {{lit:8}} chunks. So the model receives documentation and code, not documentation only. A code chunk has no similarity score, so the script gives each one a fixed score of {{lit:0.55}}. The prompt shows this value as the relevance of the chunk. It is a placeholder and not a measure.

The agent and the generator come from different model families. The agent model is {{n:fact.params.agent_model_may}}. When the generator itself is mistral-small3.2:24b, the agent is qwen3.6:latest. This rule keeps the model that writes the requirements apart from the model that searches the code.

The agent shows the same silent-failure pattern as the retriever. When the agent reply is unreadable or the repository folder is missing, the script returns no code chunks and prints one line. The run continues as plain document retrieval. This happened in an earlier run for Bitwarden, because the repository folder has a different name from the project key. A reader who repeats the experiments must check that code chunks appear in the retrieved text.

### Prompts with worked examples

The second addition is a set of templates in the folder `data/winning_prompts/`. Each user template starts with two worked examples of a requirement list. The examples come from general ASVS practice, not from any evaluation project. They show the form, the depth and the ASVS mapping that the output must have. The script loads these templates into both generators. For this it replaces the prompt builder of each generator after the pipeline is built. This reaches into private attributes of the runner, so it would break if the runner changed.

The templates of the baseline arm and the RAG arm both have the examples. The RAG template adds instructions to use the documentation, and it adds {{lit:3}} further examples of how documentation maps to requirements. Section 6.4 discusses what this difference means for the F1 contrast.

### The step that extracts names

The third addition is a two-stage generator, the class `Idea21Generator` in the package. In the first stage, a helper model reads the retrieved text and the story. It lists the project-specific names that appear in the text: configuration keys, environment variables, endpoint paths and class names. It must skip generic terms, such as TLS or JWT, and it must return only names that occur in the text. In the second stage, the generator puts this list above the retrieved text and asks the model to cite the names. The baseline arm is not changed.

This step is not part of the May matrix. It is part of the later probe and of Study 2, which Section 6.5 describes. Study 2 also stores the retrieved passages once for each story and reuses them in later runs. The step therefore differs from the code-search retriever in a second way: it works on a text that is already retrieved.

### What the CLI does and does not do

The CLI wires the standard classes together. The second table below compares it with the configuration of the experiments.

| Component | CLI commands | Experiment scripts |
|---|---|---|
| Document retrieval | dense search with threshold | dense search with threshold |
| Reranker | not used | used, over {{lit:30}} candidates |
| Code search | not available | used, in the May matrix |
| Prompt templates | built-in defaults | worked examples from the script folder |
| Name extraction | not available | used in the probe and Study 2 |
| Ingestion | any document type | Markdown files only, as one type |

: The CLI compared with the configuration of the experiments.

The scripts, not the CLI, run the thesis configuration. The scripts are `run_cross_family_winning_config.py` for the May matrix and `run_study2.py` for Study 2. A reader who runs `secreqgen generate` gets a simpler system than the one in the results. The CLI has no reranker, no code search, no worked examples and no name extraction.

Three more facts matter for a reader who repeats the experiments.

- The scripts hold absolute paths to the folders of the author. They fail on another machine until the reader changes the paths.
- The ingestion function of the script clears the shared vector store before it loads a project. Two scripts that run at the same time delete the index of each other. The scripts must run one at a time.
- The same function skips a file that fails to load, and it writes no message. The reader should compare the number of chunks with the number of documentation files.

[[FIGURE: fig-experiment-config | The configuration of the experiments, which differs from the default pipeline. | The pipeline figure of Section 4.1 with the three additions marked. In retrieval, a second branch with the code-search agent, grep over the source repository, and the interleave step that gives at most eight chunks. In generation, templates with two worked examples loaded by the script. An optional name-extraction stage between retrieval and generation. A label that says the additions live in scripts and not in the CLI.]]

## The threat agent mapping step

*Not drafted yet.*
