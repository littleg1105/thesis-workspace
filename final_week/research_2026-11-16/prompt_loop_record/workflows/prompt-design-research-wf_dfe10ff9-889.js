export const meta = {
  name: 'prompt-design-research',
  description: 'Six Sonnet researchers collect published evidence on how to write a prompt for grounded generation with open models, each with a ready pattern. The main session designs the prompts.',
  phases: [{ title: 'Research', detail: 'six topics, primary sources read today', model: 'sonnet' }],
}

const ROOT = '/Users/georgeg/Documents/Uni Docs/Thesis'
const SCRATCH = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/prompt_research'

const CONTEXT = `You research one topic of PROMPT DESIGN for a thesis project. A senior model will write several complete prompts from your answer today, so it needs facts from sources, measured effects, and wording that it can use.

THE TASK OF THE PROMPT. A tool writes security requirements for one user story of a software product. The prompt gives the model: a short system description, 4 to 8 passages of the product's own documentation (sometimes also single lines of source code), the user story with its acceptance criteria, and a JSON schema for the answer (a list of requirements; each has title, description, rationale, acceptance criteria, implementation notes and source references). The models are open models of about 27 billion parameters (Gemma 4 26B and Qwen 3.8 27B), temperature 0.1, reasoning switched off, one call, at most 4,096 output tokens.

WHAT GOES WRONG TODAY (measured on about 800 judged requirements). With documentation, about half of the requirements are specific and supported, and about one third hold a wrong or unsupported statement about the product. Kinds of error: a real name in a wrong form (raw template markup of the documentation copied as a command; a source-code constant used as the operator setting); a real name used for a different feature; a detail that no passage states (a default value, what a setting does, what a file holds); a name that exists nowhere. Requirements that use only names from documentation passages are wrong in 21 of 100 cases; with a name from a single code line, 53 of 100; with a name from the model's memory, 46 of 100. The present prompt is 15,000 characters: two long invented examples (10,000 characters, placed before the documentation), orders in capital letters ("CRITICAL - You MUST use this"), an order to write 4 to 6 requirements on four fixed topics, an order to "supplement with OWASP ASVS best practices for any gaps", and an order to "use SPECIFIC values". A generic but correct requirement is acceptable. A wrong one is not.

HOW TO WORK.
- Use the web search and web fetch tools that you have (load a deferred tool with ToolSearch if necessary). Use general technical search words only. Never put a name of a person, a university or a thesis into a query, and no local path.
- Prefer primary sources: papers (arXiv, ACL Anthology, conference pages), and the official prompt-engineering documentation of model vendors (Anthropic, OpenAI, Google, Meta, Mistral, Qwen). Read each source today. Give its URL and its date. Do not state a result that you did not read today, or mark it "from memory, not verified".
- Say for which models and tasks a result was measured. A result for a very large closed model can fail for a 27B open model: say so.
- You may read these local files for context (read only, change nothing): ${ROOT}/coded_project/secreqgen/scripts/tuning_lib/prompt_versions/v0_old/rag_user_prompt.txt and system_prompt.txt (the present prompt), and ${ROOT}/final_week/research_2026-11-16/research_answers.md (earlier research of today; search in it with grep for "## research:grounding-and-quotes" and "## research:self-checks" so that you do not repeat it, and build on it).
- Do not create or change a file in ${ROOT}. You may write notes below ${SCRATCH}/ . Do not call a language model or a paid API. If a tool call is refused, do not try a different way.

YOUR ANSWER: "summary" (150 words at most); "findings" (10 at most; each with the claim, the measured effect if there is one, the models and task, the URL and date, and your confidence); "patterns" (4 at most: each is a piece of prompt text that the senior model can use, written in general words with no product name, with one sentence on when to use it and one on its risk); "avoid" (things that sources show to hurt); "open_questions".`

const SCHEMA = {
  type: 'object',
  properties: {
    summary: { type: 'string' },
    findings: { type: 'array', items: { type: 'object', properties: { claim: { type: 'string' }, effect: { type: 'string' }, models_and_task: { type: 'string' }, source: { type: 'string' }, confidence: { type: 'string', enum: ['high', 'medium', 'low'] } }, required: ['claim', 'effect', 'models_and_task', 'source', 'confidence'] } },
    patterns: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, prompt_text: { type: 'string' }, when: { type: 'string' }, risk: { type: 'string' } }, required: ['name', 'prompt_text', 'when', 'risk'] } },
    avoid: { type: 'array', items: { type: 'string' } },
    open_questions: { type: 'string' },
  },
  required: ['summary', 'findings', 'patterns', 'avoid', 'open_questions'],
}

const TOPICS = [
  { key: 'quote-first', prompt: `YOUR TOPIC: evidence-first prompting. The model first selects or quotes the source text, and then writes only from it. Cover: "according to" prompting, "extract the relevant quotes first, then answer" (vendor guidance for long documents), attribute-first-then-generate, quote or citation fields in structured output, and the order of fields in JSON output (evidence or reasoning before the answer against after it). What exact wording and what output layout gave the best faithfulness, and what did it cost in quality or length? What is known for open models of 7 to 30 billion parameters?` },
  { key: 'abstain', prompt: `YOUR TOPIC: prompts that stop a model from inventing when the context does not hold the answer. Cover: instructions to answer only from the context, permission to say "not stated" or to stay general, refusal and abstention benchmarks for retrieval-augmented generation, the effect of telling the model WHY (the cost of a wrong statement), the effect of "it is correct to write less", and the cost (over-refusal, generic output). Which wording works for open models, and which is ignored? Include results on models that prefer their memory over the context ("knowledge conflict") and prompts that reduce this.` },
  { key: 'length-and-structure', prompt: `YOUR TOPIC: prompt length and prompt structure ("less is more"). Cover: evidence on the number of instructions and compliance, long prompts against short prompts, the position of the documents and of the instructions (documents first and the question last; "lost in the middle"), delimiters and tags around documents, capital-letter emphasis such as CRITICAL and MUST in newer models (vendor guidance says what?), system prompt against user prompt for rules, and repeating a key instruction at the end. Give concrete rules for a prompt with 4 to 8 passages and a 27B open model.` },
  { key: 'examples', prompt: `YOUR TOPIC: examples in the prompt (few-shot) for grounded generation. Cover: do examples help or do models copy their content and their format (anchoring, example leakage); zero-shot against few-shot for retrieval-augmented tasks; how many examples; examples from a near domain against a far domain; examples that show the wanted behaviour for missing evidence (a "negative" or contrastive example: the passage does not state the value, so the answer does not state it); examples with invented facts and their effect on hallucination. The present prompt has two long invented examples whose topics are near two of the real stories, and requirements copy text from them. Say what the evidence supports: remove them, shorten them, or rewrite them, and how.` },
  { key: 'requirement-form', prompt: `YOUR TOPIC: the form of a requirement, from requirements-engineering research, and prompts that use it. Cover: the EARS syntax (Easy Approach to Requirements Syntax: "When <trigger>, the <system> shall <response>") and its measured effects on requirement quality; ISO/IEC/IEEE 29148 quality criteria for a single requirement (necessary, unambiguous, verifiable, singular); studies where LLMs write requirements with such templates; the separation of an obligation ("the system shall ...") from a statement of fact about the present system; and decomposition: one requirement for each acceptance criterion against a free list. Say how a prompt can make the model write obligations and keep facts about the present product in a separate evidence field, and what studies say about fixed counts ("write 5 requirements") against "as many as needed".` },
  { key: 'self-check-and-noise', prompt: `YOUR TOPIC: (a) a self-check inside ONE call, and (b) noisy context. For (a): prompts that make the model check each statement against the given text before it gives the final answer, in a single call with structured output (a check list field, "cite or drop", a list of the names it is allowed to use that it writes first); evidence on single-call chain-of-verification variants and on "plan first, then write" in JSON; what works with reasoning switched off. For (b): the passages hold irrelevant or misleading text (single code lines with no context, passages about a different feature, raw template markup). Cover prompts and results on robustness to irrelevant or distracting context, on telling the model that some passages can be irrelevant, and on labelling the kind of each passage. Give patterns for a 27B open model.` },
]

phase('Research')
const out = await parallel(TOPICS.map(t => () =>
  agent(`${CONTEXT}\n\n${t.prompt}`, { label: 'prompt-research:' + t.key, phase: 'Research', schema: SCHEMA, model: 'sonnet' })
    .then(r => ({ key: t.key, ...(r || { summary: 'no answer', findings: [], patterns: [], avoid: [], open_questions: '' }) }))
))
return out.filter(Boolean)
