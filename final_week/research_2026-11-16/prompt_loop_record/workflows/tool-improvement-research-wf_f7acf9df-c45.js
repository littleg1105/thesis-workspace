export const meta = {
  name: 'tool-improvement-research',
  description: 'Research how to improve SecReqGen: diagnose where wrong statements start, map the pipeline, survey methods (grounding, retrieval, code graphs, self-checks, OpenRouter), then rank candidate changes and attack the ranking',
  phases: [
    { title: 'Evidence', detail: 'our own data and code: where the errors start, what the tool does today' },
    { title: 'Literature', detail: 'published methods and tools, with sources' },
    { title: 'Synthesis', detail: 'ranked list of candidate changes' },
    { title: 'Attack', detail: 'two reviewers try to break the list' },
  ],
}

const ROOT = '/Users/georgeg/Documents/Uni Docs/Thesis'
const SCRATCH = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/research'
const UJOURNAL = '/Users/georgeg/.claude/projects/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/subagents/workflows/wf_4379b4c7-ff9/journal.jsonl'

const CONTEXT = `Workspace: ${ROOT}

THE PROJECT. SecReqGen is the tool of an MSc thesis (Python package in coded_project/secreqgen). For one user story of a software product it writes security requirements with a local LLM (Ollama on a Mac; models gemma4:26b and qwen3.8:27b). It can add project documentation to the prompt: all-mpnet-base-v2 embeddings in ChromaDB, cosine threshold 0.4, optional cross-encoder rerank (ms-marco-MiniLM-L-6-v2), a markdown chunker that cuts at headings (level 3), and in one older configuration an LLM-driven grep over the product repository. Products: Mastodon (Ruby), Keycloak (Java), Bitwarden server (C#).

WHAT WE MEASURED.
- Study 2 (2 November 2026): 15 stories that were written so that a good answer needs the documentation; 2 models; arms A (no documents), B (retrieved passages), C (passages plus a list of extracted tokens), D (the whole text of the story's source files; not run for Keycloak). With documents, the share of requirements that use a documented identifier of the story rises from about 2-6% to about 50%.
- Study 2b (15 November): documents with no "use and cite" instructions give the same gain (+45 and +51 percentage points); the instructions alone give nothing. So the retrieved text causes the gain, not the instructions.
- Blinded review of 60 requirements, two AI raters (Gemini, GPT), labels S (specific and supported), G (generic and correct), U (one or more project-specific claims are wrong or unsupported). With documents: S 60% / 44%, G 9% / 5%, U 30% / 51% (Gemini / GPT). With no documents: S 6% / 12%, G 53% / 47%, U 41% / 41%. By arm, small groups, descriptive: U is B 44% / 62%, C 31% / 50%, D 9% / 36%; S is B 44% / 25%, C 62% / 50%, D 82% / 64%. The two generator models do not differ in U.
- The arm B passages held 87% of the answer-key names for Mastodon, 46% for Keycloak and 31% for Bitwarden.
- One earlier AI reading of 110 requirements found most often: general advice (31), a wrong or unsupported project claim (20), drift from the story (14); the token list of arm C had the most wrong claims.

THE GOAL OF THE AUTHOR. Improve the tool so that its requirements are specific to the product AND correct (fewer U), with a source for each requirement that a script can check. Later: a draft threat model from code and documentation. He asked if a graph of the codebase ("graphify a codebase") can help. He said: "This requires careful and dedicated research." Experiments ("tuning runs": 15 stories, one change in each run) will run on hosted open models through OpenRouter for speed (google/gemma-4-26b-a4b-it and qwen/qwen3.8-27b exist there). One final test on new stories will run on the local models. About 5 working days are left. A draft plan exists: final_week/plan_v2_draft.md, Part B (B2 the tuning series Tune-1 to Tune-5, B4 sources with an exact quote, B5 threat modelling).

WHERE THINGS ARE (read what your task needs; paths are relative to the workspace).
- Study 2 data: coded_project/real_test_cases/study2/<project>/stories.json (stories and fact sheets with the answer-key identifiers), .../results/<model>/records.jsonl (one line for each generation: story, arm, run, the prompts, the generated requirements), .../results/<model>/retrieval_frozen.json (the stored passages of each story), corpus_D.txt. Registered analysis: coded_project/real_test_cases/study2/analysis_2026-11-02.json. Study 2b: coded_project/real_test_cases/study2b/ (records, analysis_s2b.md).
- Code: coded_project/secreqgen/src/secreqgen/ (ingestion, retrieval, generation, evaluation), coded_project/secreqgen/scripts/ (run_study2.py, run_study2b.py, analyze_study2.py, study2_names.py, run_cross_family_winning_config.py with the class Idea19Retriever and the code search), prompt templates under coded_project/secreqgen/data/ (winning_prompts*, and the Study 2 prompts wherever run_study2.py takes them from).
- Lab notebook: coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md, sections 12 (idea 21, extract-then-cite), 14 (Study 2 registration), 15 (Study 2 results), 16 (Study 2b). Find a section with grep -n "^## ".
- Review result: coded_project/real_test_cases/study2/review_v2/result/review_result.md. Rules for S, G, U: coded_project/real_test_cases/study2/review_v2/labelling_rules.md.
- Product repositories: coded_project/real_test_cases/repos/. Documentation folders: find them from run_study2.py.

HARD RULES.
- The workspace is read-only for you. Create or change no file inside it. No git command that writes. Your own notes and scripts go only into ${SCRATCH}/<your key>/ (create the folder).
- Never run: run_study2.py, run_study2b.py, run_cross_family_winning_config.py, run_adversarial_probe.py, run_idea21_grounded_citation.py, any "ingest" command, score_study2_review.py, run_study2_ai_raters.py. Never call a language model: no Ollama call, no cloud API call, no embedding model. Do not open the vector store with ChromaDB (read the stored passages from retrieval_frozen.json). You may run your own read-only Python analysis: coded_project/secreqgen/.venv/bin/python (or /usr/bin/python3) on a script in your scratch folder.
- Closed places, do not open: coded_project/real_test_cases/study2/review_v2/key_do_not_open/, coded_project/real_test_cases/study2/review/, coded_project/real_test_cases/study2_threat/, coded_project/secreqgen/data/threat_prompts/, final_week/reports/_sealed/.
- Web research: use the web search and web fetch tools that you have (load a deferred tool with ToolSearch if necessary). Use general technical search words only. Never put a name of a person, a university, the thesis title or a local path into a query. Prefer primary sources: papers, official documentation, the repository of a tool. Give the URL and the date of each source. Your memory can be out of date: do not state a fact about a tool or a paper that you did not read today, or mark it "from memory, not verified".
- If a tool call is refused, do not try a different way. Say so in your answer.
- Use /bin/ls, not ls. Some files load slowly (iCloud).

HOW TO ANSWER. Be exact and short. "summary": 200 words at most, plain words. "findings": 12 at most, each with its evidence (file and line, a number that you computed, or a URL) and your confidence. "candidates": 8 at most; each is one concrete change to the tool, with the error that it targets, how it works, the evidence that it can work, the build cost in hours for this codebase, how a 15-story tuning run can measure it, and its risk. "open_questions": what you could not find out.`

const RESEARCH_SCHEMA = {
  type: 'object',
  properties: {
    summary: { type: 'string' },
    findings: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          claim: { type: 'string' },
          evidence: { type: 'string' },
          confidence: { type: 'string', enum: ['high', 'medium', 'low'] },
        },
        required: ['claim', 'evidence', 'confidence'],
      },
    },
    candidates: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          targets: { type: 'string' },
          how: { type: 'string' },
          evidence: { type: 'string' },
          build_hours: { type: 'string' },
          how_to_measure: { type: 'string' },
          risk: { type: 'string' },
        },
        required: ['name', 'targets', 'how', 'evidence', 'build_hours', 'how_to_measure', 'risk'],
      },
    },
    open_questions: { type: 'string' },
  },
  required: ['summary', 'findings', 'candidates', 'open_questions'],
}

const TASKS = [
  { key: 'origin-of-errors', phase: 'Evidence', prompt: `YOUR TASK (key: origin-of-errors): find out WHERE wrong or unsupported statements start, from the Study 2 records.
1. For arms B, C and D and each model, compute for each story: (a) coverage = the share of the story's answer-key identifiers (fact sheet) that are in the text that the model received (B: the stored passages; C: passages plus token list; D: corpus_D); (b) for the code-like names that the generated requirements use (use the helpers of scripts/study2_names.py or analyze_study2.py if they fit, by import or by reading them): how many were in the received text, how many were in the story or the system context, and how many were in neither (written from the memory of the model).
2. Relate the two: do stories or products with low coverage have more names "from memory"? Give the numbers per product and arm.
3. Read 20 requirements of arm B with a name "from memory" (spread over the three products and both models). For each, say in one line what happened: the passage held a related name and the model changed it; the passage did not hold the topic at all; the model added a default or a value that no passage states; other.
4. Say which share of the problem a better retrieval can remove at most, and which share needs a change of the generation step. State your uncertainty.` },
  { key: 'pipeline-map', phase: 'Evidence', prompt: `YOUR TASK (key: pipeline-map): describe exactly what the tool does today in arm B of Study 2, and list each knob that a tuning run could change.
1. Read run_study2.py (do not run it), the prompt templates that it uses, the retrieval code in src/secreqgen/retrieval/, the chunker in src/secreqgen/ingestion/, and the generator and its JSON parsing in src/secreqgen/generation/.
2. Describe the path of one story: how the search query is built (which fields of the story), how many candidates, the threshold, the rerank, how many passages and how many tokens reach the prompt, how a passage is formatted (does it carry its file path and heading?), what the prompt asks for (the number of requirements, the output fields, "supplement with ASVS", topic lists), temperature, seed, context window, retries.
3. List each design choice that can plausibly cause a U (a wrong or unsupported project-specific claim) or a low coverage, with file and line. Examples to check: a fixed number of requirements that forces the model to write more than the passages support; one single query for a story with several acceptance criteria; chunks that cut a setting from its default value; passages with no source header; an instruction to add generic ASVS items.
4. Say what code must be added so that the same prompts can go to an OpenAI-compatible HTTP API (OpenRouter) in place of Ollama: which class, which options must match (temperature, seed, context, JSON mode), and what cannot match (quantisation, sampler).` },
  { key: 'retrieval-misses', phase: 'Evidence', prompt: `YOUR TASK (key: retrieval-misses): explain why the arm B passages miss answer-key names, most of all for Keycloak (46% coverage) and Bitwarden (31%).
1. For each of the 15 stories, list the answer-key identifiers that are NOT in the stored arm B passages (retrieval_frozen.json). Find where each one is in the documentation folder and the repository (grep, exact match).
2. Classify each miss: (a) the name is only in source code, not in the documentation folder; (b) it is in a documentation section that was not retrieved, although the section is about the story topic (a ranking or a top-k problem); (c) it is in a section whose words are far from the story text (a query problem); (d) the chunk that holds it is very long or was cut (a chunking problem); (e) the documentation folder of that product is thin or is of a different kind (for example test data); (f) other. Give counts per product.
3. Without a model call: estimate how much an exact-word search could add. For each story, take the distinctive technical words of the story text and acceptance criteria only (never the answer key), search the documentation and the repository for them with grep, and say which share of the missed identifiers is in the top sections or files that this finds. Explain your method in two sentences so that a reader can judge it.
4. Say which retrieval change would remove most misses for each product.` },
  { key: 'grounding-and-quotes', phase: 'Literature', prompt: `YOUR TASK (key: grounding-and-quotes): survey methods that make an LLM tie each statement to a source text, and what is known about their effect on wrong or unsupported statements.
Cover: generation with inline citations and their automatic check (for example the ALCE benchmark and later work on attributed generation), "quote first, then answer" and extractive-then-abstractive pipelines, citation or quote formats that a script can verify by exact match, constrained or structured output that forces an evidence field for each claim, post-hoc attribution, and results for small open models (10 to 30 billion parameters) where they exist. Also read lab notebook section 12 (idea 21, extract-then-cite): say what this project already tried, what its result was and why that result was called confounded.
Answer: which design of a "checked quote for each requirement" has the best evidence, what failure modes are reported (for example correct quotes beside unsupported claims, quote padding, lower output quality), and how to measure the effect honestly.` },
  { key: 'retrieval-methods', phase: 'Literature', prompt: `YOUR TASK (key: retrieval-methods): survey retrieval methods for technical documentation and configuration knowledge, where the important things are exact identifiers (setting names, commands, defaults).
Cover: hybrid lexical plus dense search (BM25 with embeddings, rank fusion), identifier-aware or exact-match boosting, query decomposition (one query for each acceptance criterion of a story), query rewriting or expansion, chunking choices (heading-based chunks, parent or neighbour expansion, chunk headers with the document path and heading, "contextual retrieval"), rerankers, and "give the whole relevant document" against "give top passages" when the context window is large (the hosted models here have 262k and 1M token windows; the local ones are smaller). In this project the arm with the whole source files (D) had the best review labels and the arm with retrieved passages (B) the worst: find published evidence for or against "long context beats retrieval" and its limits (cost, "lost in the middle", distraction).
Answer: the three retrieval changes with the best evidence and lowest build cost for a ChromaDB plus Python pipeline, with the expected size of the gain where sources give one.` },
  { key: 'code-graphs', phase: 'Literature', prompt: `YOUR TASK (key: code-graphs): the author asked: "maybe if we graphify a codebase?" Find out what a graph of the codebase can do for this tool, and with which tools.
1. Find out what "Graphify" is (search for the tool; read its repository or documentation today; if several tools have this name, list them). What does it build, from which languages, does it run offline, what does it need (an LLM? which?), its licence, how its output can be queried by a script.
2. Survey the alternatives: repository maps from tree-sitter (for example the repo map of aider), universal-ctags and SCIP or LSIF symbol indexes, Microsoft GraphRAG and LightRAG style document graphs, code property graphs (Joern), and research on graph-based code retrieval for LLMs (for example RepoGraph, CodexGraph, GraphCoder; verify each by reading its source). Check support for Ruby (Mastodon), Java (Keycloak) and C# (Bitwarden server).
3. Judge three possible uses, each with evidence: (a) a symbol index as a CHECKER: does each product name in a requirement exist in the code, and what is its definition or default value; (b) the graph as a RETRIEVER: find the code and documentation that belong to a story; (c) the base of a draft THREAT MODEL: components, entry points, data flows, trust boundaries.
4. For the cheapest useful variant, give the concrete steps to build it for these three repositories (under coded_project/real_test_cases/repos/), the time, and what a small local model with a short context window gains from it.
Say plainly where a graph adds nothing over grep plus ctags.` },
  { key: 'self-checks', phase: 'Literature', prompt: `YOUR TASK (key: self-checks): survey methods that remove wrong or unsupported statements AFTER or DURING generation, with a focus on what works for small open models and in a pipeline that a student can build in two days.
Cover: chain-of-verification and self-refinement, claim decomposition with a check of each claim against the retrieved text (an LLM judge or an entailment model), "generate, verify, then repair or delete the claim", abstention rules ("if the passages do not state a default, do not state one"), a second pass that removes each product name that is not in the passages (a pure script), self-consistency over several samples, and prompt changes that reduce pressure to invent (no fixed number of requirements, permission to write fewer). Report measured effects from the sources, and reported costs (more calls, lower recall, more generic output).
In this project a generic requirement (label G) is acceptable and a wrong one (label U) is not: say which methods trade U for G, and which can turn U into S (specific and supported).` },
  { key: 'llm-requirements-research', phase: 'Literature', prompt: `YOUR TASK (key: llm-requirements-research): find what published research did on LLM-generated security requirements and on LLM-based threat modelling, 2023 to today.
Cover: studies that generate security requirements or user-story security criteria with LLMs (with or without retrieval, with OWASP ASVS or other standards), how they measure correctness, specificity and hallucination (human experts, LLM judges, rubric), what improved quality in their experiments; and LLM-based threat modelling from code, architecture descriptions or data-flow diagrams (for example STRIDE-based tools and papers), what they produce and how they are evaluated.
Answer: (a) the three evaluation ideas that this thesis can still adopt in 5 days; (b) the methods that others found to raise quality and that this tool does not have; (c) what a "draft threat model from code and documentation" realistically contains in comparable work.` },
  { key: 'openrouter', phase: 'Literature', prompt: `YOUR TASK (key: openrouter): prepare the move of the tuning runs from local Ollama to OpenRouter.
1. Read the current OpenRouter documentation today (API reference, provider routing, privacy and data policy settings, parameters, structured outputs, rate limits, the :free variants). The public model list is at https://openrouter.ai/api/v1/models (no key needed). Report for google/gemma-4-26b-a4b-it and qwen/qwen3.8-27b: context length, price, supported parameters (seed, temperature, response_format, structured outputs), and which providers serve them with which quantisation, if the documentation shows it.
2. Reproducibility: how to pin one provider and forbid fallbacks, how to record the provider and the exact model in each response, what "seed" guarantees and what it does not.
3. Privacy and security: which request fields can carry identifying data (HTTP-Referer, X-Title, user), how to forbid providers that store or train on prompts (data collection setting), and where a key should live on macOS so that it is in no repository and no log (Keychain or an environment variable).
4. Validity: the local models are 4-bit quantised builds from Ollama and the hosted ones are probably not. Find what is known about output differences between quantised and full-precision versions of the same model, and propose a cheap check that a tuning result transfers to the local model (for example one local confirmation run of the final configuration).
5. Cost: estimate the cost of one tuning run (30 generations, about 8,000 prompt tokens and 2,500 output tokens each) for each of the two models, and of 40 such runs.
Read coded_project/secreqgen/src/secreqgen/generation/ to see the Ollama client that a new client must mirror. Do not call the API.` },
]

phase('Evidence')
const research = await parallel(
  TASKS.map(t => () =>
    agent(`${CONTEXT}\n\n${t.prompt}`, { label: `research:${t.key}`, phase: t.phase, schema: RESEARCH_SCHEMA })
      .then(r => ({ key: t.key, ...(r || { summary: 'no answer', findings: [], candidates: [], open_questions: '' }) }))
  )
)
const got = research.filter(Boolean)
log(`research answers: ${got.length} of ${TASKS.length}; candidates: ${got.reduce((n, r) => n + (r.candidates ? r.candidates.length : 0), 0)}`)

const SYNTH_SCHEMA = {
  type: 'object',
  properties: {
    diagnosis: { type: 'string' },
    ranked: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          rank: { type: 'integer' },
          name: { type: 'string' },
          target_error: { type: 'string' },
          mechanism: { type: 'string' },
          evidence: { type: 'string' },
          build_hours: { type: 'string' },
          test_design: { type: 'string' },
          keep_rule: { type: 'string' },
          risk: { type: 'string' },
        },
        required: ['rank', 'name', 'target_error', 'mechanism', 'evidence', 'build_hours', 'test_design', 'keep_rule', 'risk'],
      },
    },
    not_recommended: { type: 'string' },
    code_graph_answer: { type: 'string' },
    plan_changes: { type: 'string' },
    measurement: { type: 'string' },
    open_decisions: { type: 'array', items: { type: 'string' } },
  },
  required: ['diagnosis', 'ranked', 'not_recommended', 'code_graph_answer', 'plan_changes', 'measurement', 'open_decisions'],
}

phase('Synthesis')
const synthesis = await agent(`${CONTEXT}

YOUR TASK: you are the lead researcher. Nine agents studied the question "how do we improve this tool?" Their answers are below as JSON. A separate failure analysis of the review items with the letter U may also be done: read the file ${UJOURNAL} if it exists (each line with "type":"result" holds the classification of the U items of one project: kinds of error such as name_not_found, unsupported_detail, wrong_fact) and use its counts.

Write the research result:
1. "diagnosis": in 150 words at most, where the wrong or unsupported statements come from, with the numbers that support it, and what is still not known. Separate what the data show from what is a guess.
2. "ranked": 8 candidate changes at most, best first. Rank by (expected removal of U and gain of S) divided by (build cost and risk). Each entry: the error that it targets, the mechanism in one or two sentences, the evidence (our data and the published sources, with URLs), the build cost in hours, the test design on the 15 tuning stories (what is the control, what is counted by a script, how many generations), a keep rule that is fixed before the run, and the main risk. Do not list a change that has no evidence.
3. "not_recommended": ideas that were examined and should not be done now, each with one reason.
4. "code_graph_answer": a direct answer to the author's question about a graph of the codebase: what it is good for here, in which form, and when in the week.
5. "plan_changes": how the draft plan (final_week/plan_v2_draft.md, B2 to B5: read it) should change: keep, change or drop each of Tune-1 to Tune-5, and the order of the runs.
6. "measurement": the measures that a script can compute in each tuning run so that a change cannot look good while the requirements become worse (for example name use together with a count of product names that are not in the received text), and where two AI raters are necessary.
7. "open_decisions": the decisions that only the author can make, each as one yes or no question in plain words.
Be strict about evidence. Where two agents disagree, say so.

ANSWERS OF THE NINE AGENTS:
${JSON.stringify(got)}`, { label: 'synthesis', phase: 'Synthesis', schema: SYNTH_SCHEMA })

const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string' },
    problems: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          severity: { type: 'string', enum: ['blocker', 'should_fix', 'minor'] },
          point: { type: 'string' },
          why: { type: 'string' },
          fix: { type: 'string' },
        },
        required: ['severity', 'point', 'why', 'fix'],
      },
    },
    missing: { type: 'array', items: { type: 'string' } },
    best_first_three: { type: 'string' },
  },
  required: ['verdict', 'problems', 'missing', 'best_first_three'],
}

phase('Attack')
const REVIEWERS = [
  { key: 'methodologist', prompt: `You are a research methodologist. Attack the ranked list below. Look for: a measure that can rise while the requirements get worse; a keep rule that noise can pass (15 stories, one run each); tuning on 15 stories and then claiming a general gain; a change whose evidence is from a different task or from much larger models; a difference between hosted full-precision models (tuning) and local quantised models (final test) that can undo a result; confounds between changes that are tested together; a control that is not a fair control. Check three of the cited sources yourself (open the URL) and say if they support the claim. Say which three changes you would test first and why.` },
  { key: 'engineer', prompt: `You are the engineer who must build this in the codebase in a few days. Attack the ranked list below. Read the code that each change touches (coded_project/secreqgen/src/secreqgen/ and scripts/run_study2.py, run_study2b.py; read only). Look for: build costs that are too low; a change that needs a rewrite of registered files (these must not change: new code goes into new files); hidden work (new prompt formats that break the JSON parser, token limits of the local models, a new index for three repositories in three languages); a simpler variant that gives most of the gain; missing tests. Say which three changes you would build first, in which order, and what can run in parallel.` },
]
const reviews = await parallel(
  REVIEWERS.map(rv => () =>
    agent(`${CONTEXT}

YOUR TASK (key: review-${rv.key}): ${rv.prompt}

THE RESEARCH RESULT TO ATTACK:
${JSON.stringify(synthesis)}

SHORT FORM OF THE NINE RESEARCH ANSWERS (summaries and findings):
${JSON.stringify(got.map(r => ({ key: r.key, summary: r.summary, findings: r.findings })))}`, { label: `attack:${rv.key}`, phase: 'Attack', schema: REVIEW_SCHEMA })
      .then(r => ({ key: rv.key, ...(r || {}) }))
  )
)

return { research: got, synthesis, reviews: reviews.filter(Boolean) }
