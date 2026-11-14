# Related Work

This chapter reviews work that is close to this thesis. AI models ran the literature search on 14 November 2026. They searched six angles: how retrieval-augmented generation (RAG) grounds a model in documents, how large language models (LLMs) generate security requirements, LLMs in requirements engineering, how to evaluate LLM output, background standards and methods, and LLMs in threat modelling.

The record holds search strings for five of the six angles. One string joins three groups of terms: "security requirements", "user stories" and "large language model". Another joins "retrieval-augmented generation" with "requirements engineering" and "hallucination". The models found sources by web search and by leads from the orchestrating model. They opened the page of each source, for example an arXiv abstract page.

The search kept 81 source entries. A second model then opened each source again. It checked the entry against the page. It confirmed 77 entries and corrected 4. [[NUMBER: number of search results is not in the record]]

The AI models only found and checked the sources. The author reads the closest papers himself. Section 3.5 compares this work with them.

## LLMs in software security

Researchers now use LLMs for many tasks in software security. This section describes what studies report about these uses and about how far people can trust the output. Section 2.2 defines LLMs, and Section 2.3 defines RAG.

Xu et al. wrote a systematic review of LLMs in cybersecurity [@xu2024large]. They collected over 40,000 papers and analysed 185 of them [@xu2024large]. They report that LLMs are used for a growing range of tasks, such as vulnerability detection, malware analysis and network intrusion detection [@xu2024large]. A vulnerability is a weakness in software that an attacker can use. The review also reports that researchers adapt LLMs with fine-tuning, prompt engineering and external augmentation [@xu2024large]. Fine-tuning means more training of a model on data for one task. Prompt engineering means careful design of the input text.

Other studies look at the reliability of the output. Shi and Zhang state that LLMs still generate vulnerable code [@shi2026rescue]. They propose RESCUE, a method that adds security knowledge to the prompt. This method is a form of RAG: the system finds text in a knowledge base and gives it to the model together with the task. In RESCUE, the knowledge base holds security guidelines and short code examples [@shi2026rescue]. The authors tested RESCUE on four benchmarks and six LLMs [@shi2026rescue]. They report an average gain of {{lit:4.8}} points on the SecurePass@1 metric [@shi2026rescue]. Section 3.2 discusses RAG in more detail.

Fan et al. survey LLMs in software engineering [@fan2023large]. They note that the emergent abilities of LLMs also bring technical challenges [@fan2023large]. Section 2.2 describes one of them, hallucination. The authors also find that hybrid methods, which combine classic software engineering with LLMs, have an important role in reliable LLM-based tools [@fan2023large].

Sallou et al. discuss the validity of research that uses LLMs [@sallou2024breaking]. They name three threats: closed-source models, possible data leakage between the training data of the model and the data of the evaluation, and the reproducibility of results [@sallou2024breaking]. Closed-source models can change without notice, and the researcher cannot inspect them. Section 2.2 gives the reason why this thesis uses local open-weight models only. Section 6.2 describes how the thesis evaluates the generated requirements.

In summary, the studies show that LLMs reach many security tasks, and that their output needs checks. This second point matters for security requirements. A generated requirement can sound correct and still be wrong for the product. For example, a model can write a requirement about a session timeout option that the product does not have.

## RAG for technical documentation

Lewis et al. built RAG models that join a pre-trained generator with a dense vector index of Wikipedia [@lewis2020retrieval]. On language generation tasks, the authors report that RAG models write more specific, diverse and factual text than a baseline that uses weights only [@lewis2020retrieval].

This thesis retrieves product documentation and source code. [[CITE: a study of RAG over product documentation]] Section 3.3 describes one study of RAG over source code.

Studies also show where retrieval fails. Barnett et al. report on three case studies from research, education and biomedical work. They name seven failure points of RAG systems. They conclude that a RAG system can be validated only while it runs [@barnett2024seven]. Cuconasu et al. study which passages a retriever should return. They find that top-ranked passages that do not contain the answer lower the quality of the LLM answer [@cuconasu2024power]. They also find that random documents in the prompt raised accuracy by up to {{lit:35%}} [@cuconasu2024power]. For example, a passage about a session timeout option can rank high for a query about login rules, but not state the default value of the option. Such a passage matches the topic and does not hold the answer.

A second question is whether retrieval is needed at all when a model can read a very long input. This is the long-context approach (Section 2.3). Liu et al. test models on question answering over several documents. Section 2.2 describes the position effect that they found. They report that it holds even for models built for long inputs [@liu2023lost]. Li et al. compare RAG with long-context models. They report that long-context models give better average performance when resources are sufficient, but that RAG costs much less [@li2024retrieval]. They also propose Self-Route, a method that sends each query to RAG or to the long-context model [@li2024retrieval]. Section 6.2 describes how this thesis compares retrieved passages with a longer input.

## Automated requirements generation

Researchers now use LLMs in requirements engineering. One systematic review covers 74 primary studies from 2023 and 2024 [@zadenoori2025large]. It reports that most of them focus on requirements elicitation and validation [@zadenoori2025large]. The review also reports that the studies mostly use GPT-based models, and that they often use zero-shot or few-shot prompting (Section 2.2) [@zadenoori2025large]. The review adds that the studies are usually evaluated in controlled environments, with limited use in industry [@zadenoori2025large].

### Systems for security requirements

Three systems are close to SecReqGen. Each one grounds the model in the Application Security Verification Standard (ASVS) of the Open Worldwide Application Security Project (OWASP), or in a similar OWASP source. The ASVS is a public list of security checks (Section 2.4).

F2SRD takes functional specifications as input and derives security requirements from them [@lian2025incorporating]. Its knowledge is the ASVS. The authors train a retriever on a custom database of pairs of functional requirements and verification requirements [@lian2025incorporating]. They use the retrieved items to build structured prompts for GPT-4 [@lian2025incorporating]. They compare F2SRD with two established models, and they judge inspiration, diversity and specificity [@lian2025incorporating].

A 2026 workshop paper combines RAG with a curated OWASP knowledge base [@sabetta2026enhancing]. The system checks the coverage of the first output against a security taxonomy and generates more text for the gaps [@sabetta2026enhancing]. The authors test it on one web application, UniClass, across repeated executions [@sabetta2026enhancing]. They report {{lit:72%}} mean coverage and {{lit:81%}} applicability, and one project developer verified the applicability [@sabetta2026enhancing].

A practitioner blog from Neo4j describes an ASVS chatbot. The user describes a feature in a paragraph or two, like the text on a Jira or Trello card [@michlin2024rags]. The tool embeds this text and retrieves the ASVS requirements above a similarity threshold [@michlin2024rags]. The authors say that ChatGPT without this step hallucinates about the requirements [@michlin2024rags]. The blog is not peer reviewed. The authors say that their approach gives much better results in identifying the relevant requirements [@michlin2024rags]. The page shows no precision or recall score.

### Generation from code

Korn and colleagues test an LLM-based, RAG-supported agentic approach that writes requirements from source code [@korn2026viability]. They conclude that generating code-to-requirements datasets with LLMs is not yet viable [@korn2026viability]. This work does not cover security requirements. Its knowledge source is code, not a standard.

### Position of this tool

The three security systems use a public standard as their knowledge. SecReqGen takes a user story as input. Its knowledge is the documentation of one project and, in one configuration, the code of that project. A requirement can then name a real setting, such as a session timeout option, and not only a generic control. Section 3.5 compares the systems with this work. Section 6.2 describes how this thesis tests the tool.

## Threat modelling with language models

Section 2.5 defines threat modelling. Some studies use language models for parts of this work. They differ in what the model produces and in how the authors check it.

Wu et al. build ThreatModeling-LLM, which works in three stages: dataset creation, prompt engineering and model fine-tuning [@wu2024threatmodeling]. They first make a benchmark dataset with Microsoft's Threat Modeling Tool [@wu2024threatmodeling]. This study is a preprint.

Pourhanifeh et al. compare domain-adapted language models with general-purpose models. They report that domain-adapted models do not consistently outperform their general-purpose counterparts [@pourhanifeh2026threatb]. They also report that decoding strategies significantly affect model behaviour and output validity [@pourhanifeh2026threatb].

Martins and Venson report {{lit:18.3%}} less time to make the artifacts and {{lit:13.6%}} more STRIDE threat coverage [@martins2026empiricalb]. Their hybrid approach of human and AI beat the fully manual process [@martins2026empiricalb].

These studies work on threats. The threat agent mapping step of this thesis is not a threat model. Section 6.7 describes how this thesis tests the step.

## How this work differs

Two papers on systems and one practitioner blog post are close to SecReqGen. {{tbl:related_work_compare}} compares them with this work on five points. "Not stated" means that the page that was read does not say.

| Point | F2SRD [@lian2025incorporating] | RAG with feedback loop [@sabetta2026enhancing] | ASVS chatbot [@michlin2024rags] | This work |
|---|---|---|---|---|
| Input | Functional specifications | Not stated | A feature description of one or two paragraphs | User stories of open-source projects |
| Knowledge source | ASVS, through a trained retriever | A curated OWASP knowledge base | ASVS requirements in a graph database | Project documentation and, in the main configuration, a search of the source code |
| Models | GPT-4 | Not stated | gpt-4o in the sample code | Local open-weight models only |
| What is measured | A comparison with two established models | Coverage of security categories, judged by one developer | A qualitative statement of better results; no scores on the page | Precision, recall and F1 against a ground truth; labels from a blinded review |
| Control of the evaluation | Not stated | Repeated runs on one case study | Not stated | Paired by story; a second study registered before its run; blinded review by raters |

: {{tbl:related_work_compare}}: The closest systems and this work, on five points.

Section 3.3 describes F2SRD. This thesis differs in design. Its input is a user story of an open-source project. Its generator is a local open-weight model. Each story is run with and without documentation, and the tests pair the two runs for each story (Section 6.2).

Section 3.3 also describes the framework of Sabetta and colleagues. This thesis differs in design. It uses the documentation of several open-source projects, not one case study. It adds a second study that was registered before its run. Its review of generated requirements is the blinded review by raters. Part 1 has one human rater and two AI raters. Part 2 has two AI raters and no human rater. The registered validation by two human reviewers was not delivered.

Baltes and colleagues wrote guidelines for empirical studies in software engineering that use LLMs (Section 2.6) [@baltes2025guidelines]. One guideline is to include an open LLM as a baseline [@baltes2025guidelines]. This is a paper about method, not a system. This thesis uses local open-weight models only, so all of its models are open. It also compares model output with labels from raters. Section 6.2 describes how the thesis tests this.

The blog post of Michlin and Spiridenkovas describes a chatbot that retrieves ASVS requirements above a similarity threshold (Section 3.3). SecReqGen also uses a similarity threshold in its retriever, but it adds a reranker and a measured evaluation (Chapter 4).
