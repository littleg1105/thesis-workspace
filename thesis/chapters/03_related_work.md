# Related Work

This chapter reviews work that is close to this thesis. Artificial intelligence (AI) models ran the literature search on 14 November 2026. They searched six topics:

- retrieval-augmented generation (RAG), where a model reads retrieved passages before it answers;
- how large language models (LLMs) generate security requirements;
- LLMs in requirements engineering, the work to find and write requirements;
- how to evaluate studies that use LLMs;
- background standards and methods;
- LLMs in threat modelling, the analysis of threats to a system.

A search string joins groups of terms with AND and OR. The record of the search holds search strings for the last four topics only. One string joins terms for user stories, security requirements and LLMs. Most sources came from web search, from leads of the model that directed the search, or from known pages.

The search kept 81 source entries. A second model checked each entry against the page of its source. It confirmed 77 entries and corrected 4. The record does not count the results of each search string.

The author reads the abstract, the method and the limits of three of the closest papers. Section 3.5 compares this work with them.

## LLMs in software security

Researchers now use LLMs for many tasks in software security. This section describes what studies report about these uses and about the reliability of LLM output. Section 2.2 defines LLMs, and Section 2.3 defines RAG.

Xu et al. wrote a systematic review of LLMs in cybersecurity [@xu2024large]. They collected over 40,000 papers and analysed 185 of them [@xu2024large]. They report that LLMs are used for a growing range of tasks, such as vulnerability detection and malware analysis [@xu2024large]. A vulnerability is a weakness in software that an attacker can use. Malware is harmful software. The review also reports that researchers adapt LLMs with fine-tuning, prompt engineering and external augmentation [@xu2024large]. Fine-tuning is more training of a model for one task. Prompt engineering is careful design of the input text. External augmentation connects the model to external data and tools [@xu2024large].

Shi and Zhang state that LLMs still generate vulnerable code [@shi2026rescue]. They propose RESCUE, a new RAG framework for secure code generation [@shi2026rescue]. In RESCUE, the knowledge base holds security guidelines and short code examples [@shi2026rescue]. The authors tested RESCUE on four benchmarks, which are fixed sets of test tasks, and with six LLMs [@shi2026rescue]. SecurePass@1 is a metric that balances the security and the correctness of code [@shi2026rescue]. They report that, on average, RESCUE scores {{lit:4.8}} percentage points higher on this metric than the second-best method [@shi2026rescue].

Fan et al. survey LLMs in software engineering [@fan2023large]. They state that the properties that make LLMs useful in software engineering also bring serious technical challenges [@fan2023large]. One challenge is the need for techniques that reliably remove incorrect solutions, such as hallucinations [@fan2023large]. A hallucination is content that a model invents (Section 2.2). The authors state that hybrid techniques, which combine traditional software engineering with LLMs, have an important role in reliable LLM-based software engineering [@fan2023large].

Sallou et al. discuss threats to the validity of research that uses LLMs [@sallou2024breaking]. Such a threat is a reason why a conclusion can be wrong. They focus on three threats: closed-source models, possible data leakage between training data and evaluation data, and the reproducibility of results over time [@sallou2024breaking]. A closed-source model keeps its weights private. The weights are the trained parameters of a model (Section 2.2). The researcher has no control over how such a model changes [@sallou2024breaking]. These changes can make published results obsolete [@sallou2024breaking]. Section 2.2 gives the reasons why the tool of this thesis uses local open-weight models only. Section 6.2 describes how the thesis evaluates the generated requirements.

In summary, the studies report that LLM output can be wrong or unsafe. This matters for security requirements. A generated requirement can sound correct and still be wrong for the product. For example, a model can write a requirement about a session timeout option that the product does not have.

## RAG for technical documentation

Lewis et al. built RAG models from a trained text generator and an index of Wikipedia [@lewis2020retrieval]. A trained retriever finds passages in the index [@lewis2020retrieval]. On language generation tasks, the authors report that the RAG models wrote more specific, diverse and factual text than a leading model with no retrieval [@lewis2020retrieval].

This thesis retrieves passages from product documentation and, in its experiments, from source code (Section 4.7). Sharma et al. build a question-answering system for Adobe products [@sharma2024retrieval]. The sources of its retrieval index include the titles and descriptions of Adobe help documents [@sharma2024retrieval]. Section 3.3 describes one study that uses RAG to write requirements from source code.

Studies also show where retrieval fails. From three case studies in research, education and biomedical work, Barnett et al. present seven failure points of RAG systems [@barnett2024seven]. One key lesson is that validation of a RAG system is possible only while the system is in use [@barnett2024seven]. Cuconasu et al. study which passages a RAG retriever should return [@cuconasu2024power]. They find that top-ranked passages that do not contain the answer make the LLM less effective [@cuconasu2024power]. For example, a passage about a session timeout option can rank high and still not state the default timeout. They also find that random documents in the prompt raised the accuracy of the LLM by up to {{lit:35%}} [@cuconasu2024power].

A second question is whether retrieval is needed when a long-context model can read a very long input (Section 2.3). Liu et al. test language models on question answering over several documents [@liu2023lost]. They find that performance drops significantly when the relevant information is in the middle of a long input, even for models built for long inputs [@liu2023lost]. Section 2.2 describes this position effect. In a comparison by Li et al., long-context models gave better average performance when resources were sufficient, but RAG cost much less [@li2024retrieval]. They also propose Self-Route, a method that sends each query to RAG or to the long-context model [@li2024retrieval]. Section 6.2 describes how this thesis compares retrieved passages with the whole documentation in one prompt.

## Automated requirements generation

One systematic review covers 74 studies from 2023 and 2024 on LLMs in requirements engineering [@zadenoori2025large]. Most of the studies focus on requirements elicitation and validation [@zadenoori2025large]. Elicitation collects requirements. Validation checks them. The studies mostly rely on GPT-based models (GPT: Generative Pre-trained Transformer), and they often use zero-shot or few-shot prompting [@zadenoori2025large]. These prompts hold no worked examples or a few (Section 2.2). The studies are usually evaluated in controlled environments, with limited use in industry [@zadenoori2025large].

### Systems for security requirements

Three systems are close to SecReqGen, the tool of this thesis. Each one gives the model text from the Application Security Verification Standard (ASVS) of the Open Worldwide Application Security Project (OWASP), or from another OWASP source [@lian2025incorporating; @sabetta2026enhancing; @michlin2024rags]. The ASVS is an open standard of security requirements (Section 2.4).

Lian et al. describe F2SRD (Function to Security Requirements Derivation), which derives security requirements from functional specifications [@lian2025incorporating]. The authors train a retriever on a custom database of pairs of functional requirements and ASVS verification requirements [@lian2025incorporating]. The retrieved verification requirements go into structured prompts for GPT-4 [@lian2025incorporating]. In a comparison with two established models, the authors report that the F2SRD requirements excel in inspiration, diversity and specificity [@lian2025incorporating].

At a 2026 workshop, Sabetta and colleagues presented a RAG framework with a curated OWASP knowledge base [@sabetta2026enhancing]. A feedback loop checks which security categories the first output covers and generates more requirements for the under-represented ones [@sabetta2026enhancing]. On one web application, UniClass, over repeated runs, they report a mean coverage of {{lit:72%}} of the relevant categories [@sabetta2026enhancing]. They report an applicability of {{lit:81%}}, as verified by one project developer [@sabetta2026enhancing]. The abstract does not define applicability [@sabetta2026enhancing].

Michlin and Spiridenkovas describe an ASVS chatbot in a blog post of Neo4j [@michlin2024rags]. A blog post is not peer reviewed. The tool embeds a feature description of a paragraph or two and gives the LLM the ASVS requirements above a similarity threshold (Section 2.3) [@michlin2024rags]. In a first attempt without retrieval, ChatGPT hallucinated about the requirements, and prompt engineering did not fix this [@michlin2024rags]. The authors state that their approach finds relevant requirements much better than full text search or a chat with ChatGPT [@michlin2024rags]. The page shows examples, but no precision or recall score (Section 2.6) [@michlin2024rags].

### Generation from code

Korn and colleagues test an LLM-based and RAG-supported agentic approach that generates requirements from source code [@korn2026viability]. In this chapter, an agent is a language model with one task in a larger system. Separate LLM agents generate the requirements and check them against the code [@korn2026viability]. The generator agent retrieves chunks of the code base of the target project [@korn2026viability]. The findings suggest that generating code-to-requirements datasets with LLMs is not yet viable and requires human supervision [@korn2026viability]. The paper does not address security [@korn2026viability].

### Position of this tool

SecReqGen takes as input a user story, a short text that says what a user wants (Section 2.1). It retrieves passages from the documentation of the project under study, not from a standard. In the configuration of the experiments, a code-search agent also searches the source code of the project (Section 4.7). The aim is requirements that name real settings of the product.

## Threat modelling with language models

Section 2.5 defines threat modelling. Some studies use language models for parts of this task.

Wu et al. build ThreatModeling-LLM, which automates threat modelling for banking systems in three stages: dataset creation, prompt engineering and model fine-tuning [@wu2024threatmodeling]. They first make a benchmark dataset with the Microsoft Threat Modeling Tool [@wu2024threatmodeling]. This study is a preprint.

STRIDE is a threat modelling technique that Microsoft employees developed [@owasp2026threat]. Pourhanifeh et al. test eight language models on STRIDE threat classification for fifth-generation (5G) mobile networks [@pourhanifeh2026threatb]. The authors report that models adapted to a specific field do not consistently outperform general-purpose models [@pourhanifeh2026threatb]. This study is also a preprint.

Martins and Venson evaluate an LLM-based assistant that generates candidate security requirements and STRIDE threat models from business documents [@martins2026empiricalb]. In their hybrid workflow, specialists review and validate this output [@martins2026empiricalb]. The authors report {{lit:18.3%}} less time on average to make these outputs and {{lit:13.6%}} more STRIDE threat coverage [@martins2026empiricalb]. This hybrid workflow was better than the fully manual process in completeness and overall quality [@martins2026empiricalb].

These three studies work on threats. For each user story, the threat agent mapping step of this thesis lists only threat agents: who or what can cause a threat (Section 2.5). It is not a threat model. Sections 4.8 and 6.7 describe the step.

## How this work differs

Two papers on systems and one practitioner blog post are close to SecReqGen. {{tbl:related_work_compare}} compares them with this work on five points. "Not stated" means that the opened source does not give the point. For the workshop paper, that source is the abstract.

In the table, a ground truth is a list of reference requirements for each story. Precision is the share of the output that matches the ground truth. Recall is the share of the ground truth that the output matches. F1 is their harmonic mean (Section 2.6). An arm is one way to run the stories in a comparison, for example with no documentation. A registered study has its design fixed before its run. In a blinded review, the raters do not see the arm or the model.

| Point | F2SRD [@lian2025incorporating] | RAG with feedback loop [@sabetta2026enhancing] | ASVS chatbot [@michlin2024rags] | This work |
|---|---|---|---|---|
| Input | Functional specifications | Not stated | A feature description of one or two paragraphs | User stories of open-source projects |
| Knowledge source | ASVS, through a trained retriever | A curated OWASP knowledge base | ASVS requirements in a graph database | Project documentation and, in the experiment configuration (Section 4.7), a search of the source code |
| Models | GPT-4 | Not stated | gpt-4o in the sample code | Generators: local open-weight models only |
| What is measured | Inspiration, diversity and specificity, against two established models | Mean coverage of security categories; applicability | No score; a statement of much better results | Precision, recall and F1; whether the output names documented settings; review labels |
| Control of the evaluation | 22 human raters; the source of each requirement hidden | Repeated runs on one case study; one developer verified applicability | Examples of use | Arms paired by story; a registered second study; blinded review by raters |

: {{tbl:related_work_compare}}: The closest systems and this work, on five points.

Section 3.3 describes F2SRD. This thesis differs in its input (a user story, not a functional specification), its knowledge (project documentation, not the ASVS) and its generator (a local open-weight model, not GPT-4). The F2SRD authors hide the source of each requirement from their raters [@lian2025incorporating]. The review of this thesis also hides it (Section 6.6).

Sabetta and colleagues test their framework on one case study [@sabetta2026enhancing]. One project developer verified the applicability of its output [@sabetta2026enhancing]. This thesis uses several open-source projects and adds a registered second study (Section 6.2). The review of this thesis is the blinded review by raters. Part 1 has one human rater and two AI raters. Part 2 has two AI raters and no human rater. The registered validation by two human reviewers was not delivered.

Baltes and colleagues wrote guidelines for empirical studies in software engineering that involve LLMs (Section 2.6) [@baltes2025guidelines]. One guideline is to include an open LLM as a baseline [@baltes2025guidelines]. All generator models of this thesis are local open-weight models. Another guideline is to validate LLM outputs against human judgment [@baltes2025guidelines]. In this thesis, only part 1 of the review has a human rater. Section 6.8 compares this thesis with the guidelines.

The chatbot of Michlin and Spiridenkovas keeps the ASVS requirements above a similarity threshold (Section 3.3) [@michlin2024rags]. The retriever of SecReqGen also has a similarity threshold (Section 4.3).
