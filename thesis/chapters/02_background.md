# Background

This chapter gives the background that the later chapters use. SecReqGen is the command-line tool of this thesis. It generates security requirements from user stories with local language models. Section 2.1 defines security requirements and user stories. It also says where security requirements come from. Section 2.2 explains large language models. Section 2.3 explains retrieval-augmented generation. Section 2.4 describes a security standard for web applications. Section 2.5 describes threat modelling. Chapter 4 uses Sections 2.1 to 2.5. Section 2.6 defines the measures and methods of evaluation that Chapter 6 uses.

## Security requirements engineering

### Terms

Requirements engineering is the work to find, write and manage the requirements of a system. A functional requirement states what the system must do. An example is "A user can sign in." A security requirement states what the system must do to protect its assets against misuse. Firesmith says that a security requirement is typically a detailed requirement that implements an overriding security policy (a set of high-level security rules) [@firesmith2003engineering]. An example is "The system must prevent another person from using an open session."

In this thesis, a security control is a technical measure or a process step that meets a requirement. An example is a setting that ends idle sessions.

Firesmith writes that most requirements engineers often confuse security requirements with the architectural security controls that fulfil them, such as passwords and encryption [@firesmith2003engineering]. As a result, they specify architecture and design constraints, not true security requirements [@firesmith2003engineering]. So, in this thesis, a good security requirement says what must hold, not which control to use.

### Where security requirements come from

This section names five sources of security requirements. The first is a standard, such as the Application Security Verification Standard (ASVS) of the Open Worldwide Application Security Project (OWASP). The second is threat analysis, which asks who can attack the system and how. Sections 2.4 and 2.5 describe these two sources.

The third is regulation. In the European Union, the Cyber Resilience Act sets essential cybersecurity requirements for software and hardware products [@eu2024cra]. A manufacturer must ensure that the products that it places on the market meet them [@eu2024cra].

The fourth is the misuse case. In a use case, a user reaches a goal. In a misuse case, a misuser, for example an attacker or a disgruntled employee, replaces the user [@firesmith2003engineering]. The misuser attempts to violate the security of the application [@firesmith2003engineering]. Firesmith states that narrative security requirements can often be analysed, refined and further specified as misuse cases [@firesmith2003engineering]. He adds that misuse cases may suit threat analysis better than the specification of security requirements [@firesmith2003engineering]. The fifth is the user story, which the last part of this section describes.

### The secure software development life cycle

A software development life cycle (SDLC) is the set of stages through which software passes, from idea to release and maintenance. In its Secure Software Development Framework (SSDF), the National Institute of Standards and Technology (NIST) says that few SDLC models explicitly address software security in detail [@souppaya2022ssdf]. So secure development practices usually need to be added to each SDLC model [@souppaya2022ssdf]. The SSDF is a core set of high-level secure software development practices that can be integrated into each SDLC implementation [@souppaya2022ssdf].

A maturity model defines levels of security practice. The OWASP Software Assurance Maturity Model (SAMM) has 15 security practices in 5 business functions (categories of activities) [@owasp2020samm]. Each practice has activities at 3 maturity levels [@owasp2020samm]. SAMM is a prescriptive model: it gives advice on how to implement its activities [@owasp2020samm]. The Building Security In Maturity Model (BSIMM) is descriptive: it documents the actual practices of an organisation [@blackduck2025bsimm]. BSIMM is built on observed practices from more than 100 organisations [@blackduck2025bsimm]. The BSIMM source is a vendor page.

### Why security requirements get too little attention

Mead and Stehney state that requirements engineering often gives too little attention to security concerns [@mead2005security]. They add that industry lacks a useful model for incorporating security requirements into project development [@mead2005security]. This gap motivates the tool.

### User stories as the input of this tool

A user story is a short text, written in the words of a user, that says what the user wants. Agile development builds software in short, repeated cycles. Lucassen and colleagues write that user stories are widely adopted in agile development, but are too often poorly written [@lucassen2016improving]. A user story states a function. It may not state a security need. The tool reads each user story and generates security requirements for it. Chapter 4 describes this step.

## Large language models (LLMs)

A large language model (LLM) is an artificial intelligence (AI) model that is trained on large amounts of data and can generate text in a human-like way [@fan2023large]. It writes its answer one token at a time. A token can be a word, a part of a word, a character or another piece of text [@fan2023large]. Ouyang and colleagues state that LLMs predict the probability of a word or token given the context [@ouyang2023empirical].

### Prompts and the context window

The prompt is the input text of a model. It may include instructions, task context, input data and a specification of the output format [@baltes2025guidelines]. In SecReqGen, a prompt holds an instruction, one user story and a description of the system. With retrieval (Section 2.3), it also holds text that the system retrieved from the project documentation or code. In zero-shot prompting, the prompt gives only the task. In few-shot prompting, it also gives a few worked examples. The prompts of the experiments in this thesis hold two worked examples (Section 4.7).

The context window is the largest number of tokens that a model can read at one time. It must hold the prompt and the answer. A long-context model has a large window. On two tasks of finding information in the input, Liu and colleagues found that performance is often highest when this information is at the beginning or at the end [@liu2023lost]. Performance drops significantly when the information is in the middle of a long input, even for long-context models [@liu2023lost]. This matters for retrieval (Section 2.3).

### Local open-weight models

An open-weight model is a model whose weights anyone can download. The weights are the main parameters of a model: numerical values that training adjusts [@fan2023large]. A local runtime runs such a model on the computer of the user. SecReqGen uses one such runtime, Ollama (Chapter 4). Its project page says that it gives access to open models locally or in the cloud [@ollama2026ollama]. SecReqGen uses local open-weight models only.

With local models, the data of a project stays on its own machine. User stories and product documentation can be confidential. A closed-source, or proprietary, model keeps its weights private, so the data usually goes to its owner. Caumartin and colleagues state that proprietary models such as ChatGPT pose risks to data privacy, and that open-source models have potential as privacy-conscious solutions [@caumartin2024exploring]. A second reason comes from research. Sallou and colleagues name closed-source models as one possible threat to the validity of research with LLMs [@sallou2024breaking]. A threat to validity can make the conclusions of a study wrong. Section 3.1 describes more such threats.

### Limits

First, a model can invent content. This is called hallucination. A survey of LLMs for software engineering by Fan and colleagues states a need for techniques that can reliably remove incorrect solutions, such as hallucinations [@fan2023large]. An invented setting name is one example of hallucination.

Second, the answer can change between runs. Ouyang and colleagues gave ChatGPT each of 829 coding problems five times [@ouyang2023empirical]. At the default settings, no test output was equal across the five answers for {{lit:75.76%}} of the tasks in one test set, CodeContests [@ouyang2023empirical]. Temperature is a setting that controls the randomness of the predictions [@ouyang2023empirical]. A temperature of {{lit:0}} gave less variation than the default temperature, but it did not guarantee determinism, that is, the same answer for the same prompt [@ouyang2023empirical]. Sections 4.6 and 6.2 describe how the thesis handles this.

Third, Fan and colleagues state that, whatever the temperature, subtle changes in the prompt can lead to very different outputs [@fan2023large].

Fourth, a program often needs the answer in a fixed format, for example JSON (JavaScript Object Notation) with fields such as priority. A model can break this format, and the program then cannot read the answer (Section 4.5). In 24 experiments with two models, Shorten and colleagues found an average success rate of {{lit:82.55%}} in following instructions for a JSON answer [@shorten2024structuredrag].

## Retrieval-augmented generation (RAG)

### The idea

A language model keeps its knowledge in its weights (Section 2.2). It does not know the private documents of a project. RAG adds a search step. The retriever, the search part of the system, uses the input text as a query (a search text). It searches a collection of documents, called the corpus. Then the system gives the best passages and the input text to the model. In the RAG models of Lewis et al., a pre-trained neural retriever searches an index of Wikipedia, and a pre-trained model generates the text [@lewis2020retrieval].

In SecReqGen, the input text is a user story, and the retriever builds the query from it (Section 4.3). The corpus is the documentation of one product, for example a page on a session timeout option. An arm is one way to run the stories in a comparison. A run without retrieval is the baseline arm. A run with retrieval is the RAG arm (Chapter 4).

### Embeddings, chunks and vector search

A text embedding is a list of numbers (a vector) that stands for the meaning of a text. Sentence-BERT is a modification of the pre-trained BERT network (BERT: Bidirectional Encoder Representations from Transformers) [@reimers2019sentence]. Its sentence embeddings can be compared with cosine similarity [@reimers2019sentence]. Cosine similarity is the cosine of the angle between two vectors. A value near one means that the texts are close in meaning.

BERT must read the two sentences of a pair together [@reimers2019sentence]. So a search for the most similar pair in 10,000 sentences needs about 50 million runs of BERT [@reimers2019sentence]. A retrieval system therefore computes the embedding of each text once and compares embeddings later.

A document is long, so the system cuts it into short passages, called chunks, and embeds each chunk. Section 4.2 describes how SecReqGen cuts a document along its headings.

Dense retrieval compares embeddings, not shared words. A study of question answering shows that retrieval can use dense representations (embeddings) alone [@karpukhin2020dense]. The system embeds the query and returns the chunks with the highest cosine similarity. A similarity threshold keeps only the chunks with a score at or above a fixed value. The threshold can remove every chunk. A designer must then decide what the retriever returns. Section 4.3 describes what SecReqGen does.

### Reranking with a cross-encoder

A bi-encoder embeds the query and the chunk apart. A cross-encoder reads both together and gives one relevance score. In the system of Nogueira and Cho, a standard method first retrieves many possibly relevant passages [@nogueira2019passage]. A more computationally intensive method then scores and reranks each of them [@nogueira2019passage]. A model that does this second step is a reranker. Their reranker is BERT, which reads the query and the passage as one input [@nogueira2019passage]. It gives the probability that the passage is relevant [@nogueira2019passage]. Section 4.3 gives the settings of SecReqGen.

### Known failure points

Barnett et al. present seven points at which a RAG system can fail [@barnett2024seven]. Section 3.2 reports this study. A builder must therefore check what the retriever returns in each run. Section 6.2 describes the check of this thesis.

### The whole corpus in a long context

A second option skips retrieval. The system puts the whole corpus into the context window of a long-context model (Section 2.2). This works only when the corpus fits. Section 3.2 reports a study that compares this option with RAG. One arm of a study in this thesis gives the model the whole corpus when it fits (Section 6.2).

### Search in source code

Source code is also a corpus. A search tool such as `grep` finds lines that match a pattern of characters. It does not compare meaning. In the experiments, a second language model writes the patterns, and a script runs them on the source repository of the project. This model is the code-search agent (Section 4.7). Each hit becomes a short chunk with a file path and a line number, for example the line that reads a configuration key.

## The OWASP ASVS standard

The ASVS project aims to provide an open application security standard for web apps and web services of all types [@owasp2021asvs403]. The project provides a basis for testing the technical security controls of web applications [@owasp2025asvs]. The latest stable version is 5.0.0 [@owasp2025asvs].

### Who uses the ASVS

The ASVS home page lists three uses [@owasp2025asvs]. First, application developers and application owners can use it as a metric, to assess how much they can trust their web applications [@owasp2025asvs]. Second, developers of security controls can use it as guidance on what to build into them [@owasp2025asvs]. Third, it gives a basis to specify application security verification requirements in contracts [@owasp2025asvs].

### Structure

Version 5.0.0 divides its requirements into 17 chapters, and each chapter into sections [@owasp2025asvs]. Each requirement has an identifier in the format chapter.section.requirement, where each part is a number [@owasp2025asvs]. In version 5.0.0, chapter 1 is "Encoding and Sanitization" [@owasp2025asvs]. In version 4.0.3, chapter 1 is "Architecture" [@owasp2021asvs403]. Because identifiers can change between versions, the standard advises that other texts add the version, as in v5.0.0-1.2.5 [@owasp2025asvs].

Version 5.0.0 defines three security verification levels, and each level increases in depth and complexity [@owasp2025asvs]. Level 1 contains the minimum requirements [@owasp2025asvs]. To comply with level 2, an application needs to implement all level 1 and level 2 requirements [@owasp2025asvs]. Level 3 is for applications that aim to show the highest levels of security [@owasp2025asvs]. Version 4.x described the levels as L1 ("Minimum"), L2 ("Standard") and L3 ("Advanced") [@owasp2025asvschanges]. Version 5.0.0 has 70 level 1 requirements out of 345 in total, which is {{lit:20%}} [@owasp2025asvschanges].

### Versions

Version 4.0.3 is dated October 2021 [@owasp2021asvs403]. Version 5.0.0 was published on 30 May 2025 [@owasp2025asvs].

According to the OWASP page "Changes Compared to v4.x", only 11 of the 286 requirements in version 4.0.3 remain unchanged [@owasp2025asvschanges]. In total, 109 requirements ({{lit:38%}}) are no longer separate requirements in version 5.0 [@owasp2025asvschanges]. Version 5.0 removes the former chapter "V1 Architecture" [@owasp2025asvschanges]. It adds new chapters, such as "Self-contained Tokens" and "Web Frontend Security" [@owasp2025asvschanges]. It removes direct mappings to other standards, such as the Common Weakness Enumeration (CWE) and NIST, from its main body [@owasp2025asvschanges].

### The version in this tool

The tool asks the model to label each requirement with one of the chapters V1 to V14 of ASVS version 4.0 (Section 4.5). In the tool, V1 is "Architecture, Design and Threat Modeling", not "Encoding and Sanitization". The registered plan of 3 January 2026 names version 5.0. The label is a topical mapping: it names a topic only, for example "V3: Session Management" for a requirement about a session timeout. It is not a compliance verdict: it does not show that the product meets the standard. No measure in this thesis checks how well the output covers the ASVS.

## Threat modelling and threat agents

The Threat Modeling Manifesto defines threat modelling as "analyzing representations of a system to highlight concerns about security and privacy characteristics" [@braiterman2020threat]. NIST Special Publication 800-30, a guide for risk assessments, defines a threat as "any circumstance or event with the potential to adversely impact" an organisation, people or the nation "through an information system" [@jointtaskforce2012guide].

### What a threat model contains

The Manifesto gives four key questions: "What are we working on?", "What can go wrong?", "What are we going to do about it?" and "Did we do a good enough job?" [@braiterman2020threat]. The OWASP Threat Modeling Cheat Sheet has "four major phases", one for each question: system modelling, threat identification, response and mitigations, and review and validation [@owasp2026threat].

The first phase makes a model of the system. The cheat sheet says that data flow diagrams "visually model a system, its data flows, and interactions with external entities" [@owasp2026threat]. It says that the model should give "a clear view of trust boundaries, data flows, data stores, processes, and the external entities" [@owasp2026threat]. A trust boundary is a place where data passes between parts of the system that have different levels of trust.

The second phase identifies the threats. The cheat sheet uses the STRIDE technique, which groups threats into six categories: spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privileges [@owasp2026threat]. The first letters of the names form the word STRIDE. The cheat sheet links each category to the security attribute that it violates: spoofing violates authentication, tampering violates integrity, repudiation violates accounting, information disclosure violates confidentiality, denial of service violates availability, and elevation of privileges violates authorisation [@owasp2026threat].

The third phase gives a response to each threat [@owasp2026threat]. The cheat sheet lists four responses: mitigate, eliminate, transfer and accept [@owasp2026threat]. It describes mitigation as action "to reduce the likelihood that the threat will materialize" [@owasp2026threat]. It tells the team to "turn agreed mitigations into actionable security requirements" [@owasp2026threat].

The fourth phase is a review of the threat model by "all stakeholders, not just the development or security teams" [@owasp2026threat].

### Threat agents

The NIST guide characterises a threat source, the cause of a threat, as "(i) the intent and method targeted at the exploitation of a vulnerability; or (ii) a situation and method that may accidentally exploit a vulnerability" [@jointtaskforce2012guide]. It defines a vulnerability as "a weakness in an information system ... that could be exploited by a threat source" [@jointtaskforce2012guide]. This thesis uses the term threat agent for a threat source.

The glossary of the guide defines an adversary as an individual, group, organisation or government that "conducts or has the intent to conduct detrimental activities" [@jointtaskforce2012guide]. The guide says that "a threat source of type adversary has associated characteristics of capabilities, intent, and targeting" [@jointtaskforce2012guide]. Appendix D of the guide gives example scales for these three properties [@jointtaskforce2012guide]. For example, the scale for capability describes the resources, expertise and opportunities of the adversary [@jointtaskforce2012guide].

Another property is the route of an agent to the system. For a vulnerability, the Common Vulnerability Scoring System (CVSS) version 3.1 has a related metric, Attack Vector, which "reflects the context by which vulnerability exploitation is possible" [@first2019cvss31]. Its four values are Network, Adjacent, Local and Physical [@first2019cvss31].

### The place of this thesis

Section 4.8 describes the threat agent mapping step of this thesis. For each user story, the step asks a language model for a short list of threat agents. The step is not a threat model. It has no system diagram with trust boundaries, no threats for each element of the system, no designed response to each threat, no risk value and no check against real attacks. Section 6.7 describes how the thesis checks the step.

## How studies with language models are evaluated

This section defines the measures and methods of Chapter 6.

### Matching, precision, recall and F1

A ground truth is a list of reference answers that a study accepts as correct. Here, it is a short list of requirements for each user story. The evaluation compares each generated requirement with the ground truth. The matcher turns each text into a sentence embedding (Section 2.3). Two texts match when their cosine similarity reaches a threshold. For example, "Set the session timeout to 15 minutes" can match a ground-truth item about a session timeout.

Precision is the share of generated requirements that match a ground-truth item [@powers2011evaluation]. Recall is the share of ground-truth items that a generated requirement matches [@powers2011evaluation]. The F1 score is their harmonic mean [@powers2011evaluation].

### Paired designs and tests

In a paired design, the same story is scored under two conditions, for example with and without project documentation. The analysis then uses the difference for each story. When two models are compared, Miller recommends "statistical inference on the question-level paired differences" [@miller2024adding]. Here, the two conditions take the place of the two models.

A p-value is the chance of a result at least this extreme if the conditions do not differ. The Wilcoxon signed-rank test [@wilcoxon1945individual] ranks the size of the paired differences and compares the ranks of positive and negative differences. The exact form lists all 2^n sign patterns of n pairs. With 5 pairs, there are 32. Two of them are the most extreme: all differences positive, or all negative. If no difference is zero or tied, the smallest two-sided p-value (both directions counted) is 2 divided by 32, or {{lit:0.0625}}. So with 5 pairs, no result can reach the usual significance level (the limit for p) of {{lit:0.05}}.

The effect size d_z is the mean of the paired differences divided by their standard deviation [@cohen1988statistical]. It tells how large a difference is.

### Proportions and several tests

A confidence interval is a range that holds the true value with a stated chance. The Clopper-Pearson interval [@clopper1934use] is an exact confidence interval for a proportion. Fisher's exact test compares two proportions in a table of counts. [[CITE: original source of Fisher's exact test]]

The Bonferroni correction adjusts for the higher risk of a false positive when a study runs several tests [@armstrong2014when]. It divides the significance level by the number of tests.

### Agreement between raters

A rater is a person or a model that labels items. Cohen's kappa [@cohen1960coefficient] measures how much two raters agree, after it removes the agreement that chance alone gives. Fleiss' kappa [@fleiss1971measuring] does the same for more than two raters. Landis and Koch gave a label to each range of kappa, from "Poor" to "Almost Perfect" [@landis1977measurement].

### Independent units

Repeated runs of one story use the same story text. So they are not independent units. Miller writes that "multiple answers to the same question would violate the assumption of independent draws" [@miller2024adding]. He treats evaluation questions as "drawn from an unseen super-population" [@miller2024adding]. Here, the user story takes the place of the question and is the unit of each test (Section 6.2). Runs are still needed, because the output of a model changes between runs (Section 2.2).

### A language model as judge

A judge model rates the output of another model. Zheng and colleagues report that strong judges such as GPT-4 reached {{lit:over 80%}} agreement with human preferences, the same level as agreement between humans [@zheng2023judging]. The same paper names limits: position, verbosity and self-enhancement biases, and limited reasoning ability [@zheng2023judging]. The figure comes from strong judges. It does not transfer by itself to another judge or task.

Ahmed and colleagues applied six LLMs to ten annotation tasks on code and code-related artifacts [@ahmed2024can]. They report that "replacing some human annotation effort with LLMs can produce inter-rater agreements equal or close to human-rater agreement" [@ahmed2024can].

### Registration, reproducibility and guidelines

In a registered report, peers review and approve "the detailed research protocol" before the analysis and the results [@ernst2023registered]. Ernst and Baldassarre state that registered reports "can prevent several questionable research practices" [@ernst2023registered].

Goodman and colleagues write that the language of research reproducibility is "nonstandard and unsettled across the sciences" [@goodman2016what]. Here, a result is repeatable when the same setup gives it again. It is reproducible when another person can rebuild the setup and get it.

A benchmark is a fixed set of test tasks. Bean and colleagues reviewed 445 LLM benchmarks and found patterns in the measured phenomena, tasks and scoring metrics "which undermine the validity of the resulting claims" [@bean2025measuring].

Baltes and colleagues wrote eight guidelines for designing and reporting empirical studies in software engineering that involve LLMs [@baltes2025guidelines]. They recommend that researchers report model versions and configurations, document the prompt design and validate LLM outputs against human judgment [@baltes2025guidelines].
