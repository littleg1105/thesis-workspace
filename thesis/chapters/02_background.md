# Background

This chapter gives the background that the later chapters use. SecReqGen is the command-line tool of this thesis. It generates security requirements from user stories with local language models. Section 2.1 explains security requirements and where they come from. Section 2.2 explains large language models, and Section 2.3 explains retrieval-augmented generation. Section 2.4 describes the ASVS standard, and Section 2.5 describes threat modelling. Chapter 4 uses Sections 2.1 to 2.5. Section 2.6 defines the measures and methods of evaluation that Chapter 6 uses.

## Security requirements engineering

### Terms

A functional requirement states a behaviour that a user can see. An example is "A user can sign in." A security requirement states how the system must protect its assets from misuse. Firesmith says that a security requirement is typically a detailed requirement that implements an overriding security policy [@firesmith2003engineering]. An example is "The system must end a session after a set idle time."

A security control is a measure that meets a requirement. In this thesis, a control can be a technical measure or a process step. A session timeout option in a product is a control. The requirement states the need. The control is one way to meet it.

Firesmith writes that engineers confuse security requirements with the architectural security mechanisms that fulfil them, and so they specify design constraints and not true security requirements [@firesmith2003engineering]. A good requirement says what must hold. It does not say which mechanism to use.

### Where security requirements come from

Security requirements have five common sources. One is a standard, such as the Application Security Verification Standard (ASVS) of the Open Worldwide Application Security Project (OWASP). Section 2.4 describes it. Another is threat analysis, which asks who can attack the system and how. Section 2.5 describes it. A third is regulation. Firesmith notes that privacy requirements may overlap legal constraints, such as laws that require certain data to be kept private [@firesmith2003engineering]. [[CITE: a regulation or law, for example from the European Union, that obliges software makers to define security requirements]]

A fourth is the misuse case. In a use case, a user reaches a goal. In a misuse case, a misuser, such as a cracker or a disgruntled employee, replaces the user [@firesmith2003engineering]. Firesmith states that narrative security requirements can often be analysed, refined and specified as misuse or abuse cases [@firesmith2003engineering]. The fifth is the user story, which the last part of this section describes.

### The secure software development life cycle

A software development life cycle (SDLC) is the set of stages through which software passes, from idea to release and upkeep. The Secure Software Development Framework (SSDF) of the National Institute of Standards and Technology (NIST) says that few SDLC models explicitly address software security in detail, so secure practices usually need to be added to each model [@souppaya2022ssdf]. The SSDF is a core set of high-level secure software development practices that fit into each SDLC implementation [@souppaya2022ssdf].

Two maturity models help an organisation to see how far it has come. The OWASP Software Assurance Maturity Model (SAMM) is a prescriptive model [@owasp2020samm]. It has 15 security practices in 5 business functions, and each practice has 3 maturity levels [@owasp2020samm]. The Building Security In Maturity Model (BSIMM) is descriptive [@blackduck2025bsimm]. It documents the practices that organisations actually use, based on observation of more than 100 organisations [@blackduck2025bsimm]. The source is a vendor page.

### Why requirements are written late or not at all

Mead and Stehney state that requirements engineering often neglects security concerns, and that industry lacks a useful model for adding security requirements to a project [@mead2005security]. This thesis treats this gap as the reason for the tool.

### User stories as the input of this tool

A user story is a short text, written in the words of a user, that says what the user wants. User stories are a widely used way to write requirements in agile development, but they are often poorly written [@lucassen2016improving]. A user story states a function. It may not state a security need. The tool in this thesis reads user stories and proposes security requirements for each one. Chapter 4 describes this step.

## Large language models (LLMs)

A large language model (LLM) is a neural network that is trained on very large amounts of text. It writes text one small unit at a time. These units are called tokens. A token is a word or a part of a word. At each step, the model computes which token is likely to come next and adds one to the text. [[CITE: a primary source on the transformer architecture and next-token training of LLMs]]

### Prompts and the context window

The input text of a model is the prompt. A prompt can hold an instruction, background text and data. In this tool, a prompt holds an instruction, one user story and a description of the system. In the RAG arm, it also holds retrieved text (Section 2.3). In zero-shot prompting, the prompt gives only the task. In few-shot prompting, the prompt also gives a few solved examples of the task. Section 3.3 reports how studies of LLMs in requirements engineering use these two styles.

The context window is the largest amount of text that a model can read at one time. The prompt and the answer must both fit in it. A larger window does not mean that the model uses all of the text well. One study found that performance is often highest when the relevant information is at the beginning or at the end of the input, and that it drops when the information is in the middle [@liu2023lost]. This matters when a tool adds project documentation to the prompt (Section 2.3).

### Local open-weight models

An open-weight model is a model whose trained parameters, called weights, anyone can download. A user can then run the model on their own computer. A local runtime is a program that does this work. Ollama is such a runtime. Its project page says that it gives access to open models locally or in the cloud [@ollama2026ollama]. This thesis uses local open-weight models only.

A project can prefer local models for one reason: its data stays on the machine. User stories and product documentation can be confidential. A study of code refinement states that proprietary models such as ChatGPT pose risks to data privacy, and that open-source models offer privacy-conscious solutions [@caumartin2024exploring]. A second reason concerns research. Closed-source models raise threats to the validity of a study [@sallou2024breaking]. Section 3.1 describes more of these threats.

### Limits

First, a model can invent content. People often call this hallucination. A survey of LLMs for software engineering warns that we need techniques that can reliably weed out incorrect solutions, such as hallucinations [@fan2023large]. For example, a model can invent a setting name that a product does not have.

Second, the answer changes between runs. A study of ChatGPT on 829 code generation problems reports that the ratio of tasks with zero equal test output across different requests is {{lit:75.76%}} for one benchmark, CodeContests. The same study reports that a temperature of 0 does not guarantee determinism [@ouyang2023empirical]. Temperature is a setting that controls how random the choice of the next token is. Section 6.2 describes how the thesis handles this limit.

Third, the answer depends on the wording of the prompt. [[CITE: a source that shows that LLM output changes with small changes in the wording of the prompt]]

Fourth, structured output may not parse. A program often needs the answer in a fixed format, for example JSON (JavaScript Object Notation), with fields such as priority. A model can break the format, and the program then cannot read the answer. [[CITE: a source on LLM failures to follow a requested output format]]

## Retrieval-augmented generation (RAG)

### The idea

A language model keeps its knowledge in its weights. It does not know the private documents of a project. RAG adds a search step. The original RAG paper describes models that combine "pre-trained parametric and non-parametric memory for language generation" [@lewis2020retrieval]. The system first searches a collection of documents, called the corpus. Then it gives the best passages and the question to the model. The same paper states that providing provenance for model decisions and updating the knowledge of a model remain open research problems [@lewis2020retrieval]. In SecReqGen, the question is a user story. The corpus is the documentation of one product, for example a page that describes a session timeout option. A run without retrieval is the baseline arm. A run with retrieval is the RAG arm (Chapter 4).

### Embeddings, chunks and vector search

A text embedding is a list of numbers (a vector) that stands for the meaning of a text. A sentence encoder is a model that makes such vectors. Sentence-BERT makes sentence embeddings that can be compared with cosine similarity [@reimers2019sentence]. Cosine similarity measures the angle between two vectors. A value near one means that the two texts are close in meaning. The same paper states that finding the most similar pair in 10,000 sentences with plain BERT needs about {{lit:50 million}} inference computations [@reimers2019sentence]. So a retrieval system computes the vector of each text once and compares the vectors later.

A document is long, so the system cuts it into chunks and embeds each chunk. Section 4.2 describes how SecReqGen cuts a document along its headings.

Dense retrieval compares vectors, not words. One study shows that retrieval can use dense representations alone, with embeddings that a dual-encoder framework learns from a small number of questions and passages [@karpukhin2020dense]. The system embeds the query and returns the chunks with the highest cosine similarity. A similarity threshold adds a rule: the system keeps only the chunks with a score at or above a fixed value. The threshold can remove every chunk. A designer must then decide what the retriever returns. Section 4.3 describes what SecReqGen does.

### Reranking with a cross-encoder

A bi-encoder embeds the query and the chunk apart. A cross-encoder reads both together and gives one relevance score. A study of passage re-ranking describes a re-implementation of BERT for query-based passage re-ranking [@nogueira2019passage]. A cross-encoder is slower, so a system often applies it only to the best candidates of the vector search. A model that does this is a reranker. Section 4.3 gives the settings of SecReqGen.

### Known failure points

A RAG system can fail at many steps, and Section 3.2 reports studies of such failures. A builder must therefore check what the retriever returns in each run. Chapter 6 describes the checks of this thesis.

### The whole corpus in a long context

A second option skips retrieval. The system puts the whole corpus into the context window of a long-context model (Section 2.2). Section 3.2 reports studies that compare this option with RAG. Section 6.2 describes how the thesis tests retrieval.

### Search in source code

Source code is also a corpus. A search tool such as `grep` finds lines that match a pattern. It matches characters and does not compare meaning. A model can write the patterns, and a script can run them on a repository. Each hit then becomes a short chunk with a file path and a line number, for example the line that reads a configuration key. Section 4.7 describes this code-search agent. [[CITE: a source that describes search in source code, or agent-driven search over a repository, as a form of retrieval for language models]]

## The OWASP ASVS standard

The ASVS is an open standard of OWASP. The project aims to provide an open application security standard for web apps and web services of all types [@owasp2021asvs403]. The current stable version of the standard, 5.0.0, provides a basis for testing the technical security controls of web applications [@owasp2025asvs].

### Who uses the ASVS

The ASVS site lists three uses. First, it gives application developers and application owners a yardstick. Second, it guides the developers of security controls on what to build into them. Third, it gives a basis to specify application security verification requirements in contracts [@owasp2025asvs].

### Structure

The ASVS groups its requirements into chapters. Each requirement has an identifier in the format chapter.section.requirement, where each part is a number [@owasp2025asvs]. In version 5.0.0, all requirements that start with 1 belong to the chapter "Encoding and Sanitization" [@owasp2025asvs]. In version 4.0.3, the same prefix meant the chapter "Architecture" [@owasp2021asvs403]. For this reason, a bare identifier is not enough. A text must also name the version.

The ASVS also has verification levels. Version 4.x describes them as L1 ("Minimum"), L2 ("Standard") and L3 ("Advanced") [@owasp2025asvschanges]. A higher level asks for more requirements. Version 5.0.0 has 70 level 1 requirements out of 345 in total, which is {{lit:20%}} [@owasp2025asvschanges]. [[CITE: a source page that states the number of chapters of version 5.0.0 and the definition of the three levels]]

### Versions

Version 4.0.3 is dated October 2021 [@owasp2021asvs403]. Version 5.0.0 was published on 30 May 2025 [@owasp2025asvs].

The OWASP page "Changes Compared to v4.x" states several differences. Of the 286 requirements in version 4.0.3, only 11 remain unchanged [@owasp2025asvschanges]. In total, 109 requirements ({{lit:38%}}) are no longer separate requirements in version 5.0 [@owasp2025asvschanges]. The former chapter "V1 Architecture" has been removed, and new chapters exist, such as "Self-contained Tokens" and "Web Frontend Security" [@owasp2025asvschanges]. Direct mappings to the Common Weakness Enumeration (CWE) and to NIST are no longer maintained in the main body of the standard [@owasp2025asvschanges].

### The version in this tool

The tool asks the model to label each requirement with an ASVS category. Chapter 4 describes the category as one of the chapters V1 to V14 of ASVS version 4.0, cited as version 4.0.3. The registered plan of the thesis names version 5.0. The label is a topical mapping, not a compliance verdict. No measure in this thesis checks how well the output covers the ASVS. For example, a requirement about a session timeout option can carry the label for session management. The label shows the topic only. It does not show that the product meets the standard.

## Threat modelling and threat agents

Threat modelling is a way to find security problems in a system before an attacker finds them. The Threat Modeling Manifesto defines it as "analyzing representations of a system to highlight concerns about security and privacy characteristics" [@braiterman2020threat].

### What a threat model contains

The Manifesto gives four questions: "What are we working on?", "What can go wrong?", "What are we going to do about it?" and "Did we do a good enough job?" [@braiterman2020threat]. Each question points to one part of a threat model.

The first part is a model of the system. The OWASP Threat Modeling Cheat Sheet says that data flow diagrams "visually model a system, its data flows, and interactions with external entities" [@owasp2026threat]. It also says that the diagram should give "a clear view of trust boundaries, data flows, data stores" [@owasp2026threat]. A trust boundary is a place where data passes between parts of the system that have different levels of trust. One example is the line between the browser of a user and the server.

The second part is the list of threats. The cheat sheet calls STRIDE "a mature and popular threat modeling technique and mnemonic originally developed by Microsoft employees" [@owasp2026threat]. It adds that "Each STRIDE threat may be considered a violation of a desirable security attribute" [@owasp2026threat]. A threat for a login page is a flood of password guesses.

The third part is a response to each threat. The cheat sheet names four options: mitigate, eliminate, transfer and accept [@owasp2026threat]. It describes mitigation as "Take action to reduce the likelihood that the threat will materialize" [@owasp2026threat]. A security requirement is one written form of a response. For example, a requirement can say that a product ends an idle session after a set time.

The fourth part is a check of the work. It answers the last question of the Manifesto: did the team do a good enough job?

### Threat agents

Standards also describe who or what causes a threat. NIST SP 800-30 states: "Threat events are caused by threat sources" [@jointtaskforce2012guide]. It defines a threat source as "(i) the intent and method targeted at the exploitation of a vulnerability; or (ii) a situation and method that may accidentally exploit a vulnerability" [@jointtaskforce2012guide]. This thesis uses the term threat agent for a threat source.

The same standard gives properties to a threat source. It says that "a threat source of type adversary has associated characteristics of capabilities, intent, and targeting, which are directly assessable characteristics" [@jointtaskforce2012guide]. Capability is what the adversary can do. Intent is what the adversary wants. Targeting is whom the adversary aims at. An appendix of the standard gives assessment scales for these three properties [@jointtaskforce2012guide].

Another property is the route by which an agent reaches the system. The Common Vulnerability Scoring System (CVSS) names this route the attack vector [[CITE: CVSS 3.1 specification, definition of the Attack Vector metric; the entry first2019cvss31 is not yet verified]].

### The place of this thesis

This thesis adds a threat agent mapping step (Sections 4.8 and 6.7). For each user story, the step fills a short list of threat agents. It is not a threat model. It has no system diagram with trust boundaries. It has no threats for each element of the system. It has no designed response, and it gives no risk value. It also has no check against real attacks. Section 6.7 describes how the thesis tests the step.

## How studies with language models are evaluated

Chapter 6 uses several measures and methods. This section defines each one in plain words.

### Matching, precision, recall and F1

A ground truth is a list of answers that people wrote and accepted as correct. Here, it is a short list of requirements for each user story. The tool generates requirements, and each one is compared with the ground truth. Matching by meaning does not need equal words. A model turns each text into a vector of numbers. Two texts match when the cosine similarity of their vectors reaches a threshold. For example, "Set the session timeout to 15 minutes" can match a ground-truth item about a session timeout. [[CITE: matching by embedding similarity]]

Precision is the share of generated requirements that match a ground-truth item. Recall is the share of ground-truth items that a generated requirement matches. The F1 score is the harmonic mean of the two. [[CITE: precision, recall and F1]]

### Paired designs and tests

In a paired design, the same story is scored under two conditions, for example with and without project documentation. The analysis then uses the difference for each story. Miller presents formulas for "measuring differences between two models" in language model evaluations [@miller2024adding]. [[CITE: paired design]]

The Wilcoxon signed-rank test works on such differences. It ranks the size of the differences and compares the ranks of positive and negative differences. [[CITE: Wilcoxon signed-rank test]] The exact form lists all possible sign patterns. With n pairs, there are 2^n patterns. With 5 pairs, there are 32. Two of them are the most extreme: all differences positive, or all negative. If no difference is zero or tied, the smallest two-sided p-value is therefore 2 divided by 32, which is {{lit:0.0625}}. With 5 pairs, no result can reach the usual limit of {{lit:0.05}}.

The effect size d_z is the mean of the paired differences divided by their standard deviation. [[CITE: d_z]]

### Proportions and several tests

The Clopper-Pearson interval is an exact confidence interval for a proportion. [[CITE: Clopper-Pearson interval]] Fisher's exact test compares two proportions in a table of counts. [[CITE: Fisher's exact test]]

When a study runs several tests, the chance of a false positive grows. The Bonferroni correction divides the allowed error rate by the number of tests. [[CITE: Bonferroni correction]]

### Agreement between raters

Cohen's kappa measures how much two raters agree, after it removes the agreement that chance alone gives. [[CITE: Cohen's kappa]] Fleiss' kappa does the same for more than two raters. [[CITE: Fleiss' kappa]] Landis and Koch gave named bands for the size of kappa, from slight to almost perfect. [[CITE: Landis and Koch bands]]

### Independent units

Repeated runs of one story use the same story text. They are not independent units. Treating them as independent is called pseudo-replication. [[CITE: pseudo-replication]] Miller treats evaluation questions as "drawn from an unseen super-population" [@miller2024adding]. In this view, the story is the unit that the study samples. Runs are still needed, because the output of a model changes between runs (Section 2.2).

### A language model as judge

A judge model rates the output of another model. Zheng and colleagues report that strong judges such as GPT-4 reached {{lit:over 80%}} agreement with human preferences, the same level as agreement between humans [@zheng2023judging]. The same paper names limits: position, verbosity and self-enhancement biases, and limited reasoning ability [@zheng2023judging]. The figure comes from strong judges. It does not transfer by itself to a small local model. Ahmed and colleagues tested six models on ten annotation tasks in software engineering. They found that agreement with humans can be equal or close to human agreement on some tasks [@ahmed2024can].

### Registration, reproducibility and guidelines

In a registered report, peers review the research protocol before the study runs [@ernst2023registered]. Ernst and Baldassarre state that registered reports "can prevent several questionable research practices" [@ernst2023registered].

Goodman and colleagues write that the language of reproducibility is "nonstandard and unsettled across the sciences" [@goodman2016what]. Section 3.1 names threats to the validity of studies with language models. Bean and colleagues reviewed 445 benchmarks and found patterns in scoring that undermine the validity of claims [@bean2025measuring].

Baltes and colleagues wrote eight guidelines for empirical studies in software engineering with language models. They ask authors to declare model versions and configurations, to document the prompt design and to validate outputs against human judgment [@baltes2025guidelines]. Section 6.2 describes how the thesis tests this.
