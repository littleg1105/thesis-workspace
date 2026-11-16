# Research on prompt design (six Sonnet agents, 16 November 2026, 15:40 to 15:44)

*Each agent read its sources on that day. A result for another model or task is marked. The main AI session used these answers to write the prompt versions of round 2.*


## prompt-research:length-and-structure

**Summary.** Evidence supports a short prompt (documents plus about 2,000 characters of rules), with documents first, each in its own tagged block with a source label, and the task and a few key rules last. Compliance falls as rules multiply (10 models, up to 10 rules; a 2026 test reached zero perfect responses at 80 rules). Vendors (Anthropic, OpenAI) say capital-letter emphasis now causes over-literal behaviour; use plain rules with a reason. Lost-in-the-middle is real but measured on older models with 10 to 30 documents; 4 to 8 short passages is a mild case. System versus user placement has no consistent winner, so test it on both 27B models. No tag format wins everywhere. Most vendor claims are for large closed models; none was measured on 27B models for this task.

**Findings.**

- [medium] Lost in the middle: accuracy in multi-document QA and key-value retrieval is highest when the relevant item is at the start or end of the context and drops when it is in the middle.
  - Effect: Significant drop for middle position. The abstract gives no numbers. (The paper used 10 to 30 documents; from memory, not verified today.) Confidence: high for the direction, low for transfer to 4 to 8 short passages on a 2026 27B model.
  - Models and task: Several LMs including long-context ones (names not on the abstract page). Multi-document QA and key-value retrieval.
  - Source: https://arxiv.org/abs/2307.03172 (read 2026-11-16; paper from 2023)
- [medium] Reasoning degrades at much shorter inputs than the context limit, and padding with irrelevant text alone causes it. With longer inputs models also follow instructions less and use the relevant facts less.
  - Effect: Average accuracy fell from about 0.92 to about 0.68 at about 3,000 tokens (number from a search summary, not the paper text). Next-word perplexity did not predict the loss. The 3,000-token point matters because the present prompt is about 4,000 tokens before documents.
  - Models and task: Several 2023-era LLMs (not named on the abstract page); FLenQA true/false reasoning with padded facts.
  - Source: https://arxiv.org/abs/2402.14848 (ACL 2024, abstract read 2026-11-16)
- [high] More simultaneous instructions give lower compliance, even for simple checkable ones.
  - Effect: Performance 'consistently degrades as the number of instructions increases'. Count-based logistic regression predicts results with about 10% error. No size of loss on the abstract page.
  - Models and task: 10 LLMs (not named on the page); ManyIFEval (up to 10 rules, text) and StyleMBPP (up to 6 rules, code).
  - Source: https://arxiv.org/abs/2509.21051 (EMNLP 2025, read 2026-11-16)
- [medium] At very high rule density the best models reach only about 68% accuracy at 500 instructions; models are biased toward earlier instructions; model size and reasoning correlate with the shape of the decay.
  - Effect: 68% at 500 rules for the best of 20 models. Primacy bias: put the most important rules early. 500 rules is far beyond this prompt.
  - Models and task: 20 models from 7 providers; keyword-inclusion rules inside a report-writing task (not a factual-grounding task).
  - Source: https://arxiv.org/abs/2507.11538 (IFScale, read 2026-11-16)
- [medium] 2026 pre-registered study of prompt format, rule count and placement: perfect-response rate is zero by 80 rules for every model, format and placement. No reliable markdown advantage; plain text was best for the 35B model and uses 22 to 37% fewer tokens. System-versus-user placement effects are as large as format effects at 160 rules, with direction varying by model.
  - Effect: Zero perfect responses at N=80; format spread up to 48 points at 128k context for one model. Placement direction: user-turn helped Haiku and a Qwen 35B, hurt Gemini Flash and a Qwen 27B, no effect on Sonnet (placement detail from a search summary). Fabrication was 0 of 5,760 probes, so it does not test grounding errors.
  - Models and task: Five models including Qwen 27B and 35B (names not on the abstract page); synthetic rule following and entity recall.
  - Source: https://arxiv.org/abs/2607.19257 (abstract read 2026-11-16)
- [medium] Anthropic guidance: put long documents at the top, above the query and instructions; the query at the end can improve quality by up to 30% in tests, mostly for complex multi-document inputs. Wrap each document in a <document> tag with <source> and <document_content>. Ask the model to quote relevant parts first.
  - Effect: Up to 30% (vendor claim, no model or task named on the page).
  - Models and task: Claude models. Vendor test, not published. Transfer to a 27B open model is untested.
  - Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (read 2026-11-16)
- [medium] Anthropic guidance on emphasis: soften aggressive language for newer models. 'Where you might have said CRITICAL: You MUST use this tool when..., you can use more normal prompting such as Use this tool when...'. Giving the reason behind an instruction helps the model aim at the goal. Over-prompting causes over-triggering.
  - Effect: Qualitative. No numbers. The cause is higher system prompt responsiveness of Opus 4.5 and later; 27B open models may behave differently.
  - Models and task: Claude Opus 4.5/4.6 and later; tool use.
  - Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (read 2026-11-16)
- [medium] OpenAI guidance for GPT-4.1: place instructions at both the beginning and the end of long context; if only once, above the context is better than below. Markdown is a good start and XML performed well; JSON performed particularly poorly for large document sets. All caps and tips are generally not needed and can make the model follow too strictly.
  - Effect: Qualitative (vendor test). No numbers.
  - Models and task: GPT-4.1, long-context tests.
  - Source: https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide (read 2026-11-16)
- [medium] Prompt formatting changes with unchanged meaning alter accuracy. The effect does not vanish with model size, few-shot examples or instruction tuning, and format effects correlate only weakly between models.
  - Effect: Up to 76 points (LLaMA-2-13B); average spread about 10 points over 50+ tasks; GPT-3.5 median spread 6.4, max 56 points. Lesson: test the format on your own two models.
  - Models and task: LLaMA-2, GPT-3.5, classification-style tasks. Old models. Seen through a search summary only.
  - Source: https://arxiv.org/abs/2310.11324 (v2 July 2024; search summary on 2026-11-16, not read in full)
- [low] Repeating the whole input prompt twice improves accuracy for non-reasoning use, with no extra output tokens; neutral or slightly positive with reasoning on. Reason: a causal model cannot see later tokens when it reads earlier ones.
  - Effect: Reported 47 wins in 70 tests and no losses (secondary source; headline gains of 'up to 76%' are doubtful). Short tasks only; doubling 4,000 tokens adds length, which other findings say hurts.
  - Models and task: Gemini, GPT, Claude, Deepseek. Short multiple-choice and retrieval tasks, not long documents with a JSON output.
  - Source: https://arxiv.org/abs/2512.14982 (Dec 2025; abstract read 2026-11-16)

**Patterns.**

- **Documents first, task and rules last, one block each**

  ```
  <documents>
<document index="1"><source>[file or page title]</source><document_content>[passage text]</document_content></document>
... (4 to 8 documents)
</documents>
<story>[user story and acceptance criteria]</story>
<task>Write security requirements for the story. Use only the documents above as facts about the product.</task>
<rules>
1. Name a setting, file, command or default value only if it appears in a document, in the form written there.
2. If the documents do not state a detail, write a general requirement without it. A general correct requirement is better than a specific one that is not supported.
3. Give the document index in the source references for every product name you use.
</rules>
  ```
  - When: Always: it follows the vendor advice (long data at the top, query at the end) and puts the 3 to 5 key rules last.
  - Risk: The 30% vendor gain was measured on Claude, not on 27B open models, and tag format is a free variable; test it on both models.
- **Reason attached to the rule (replaces capital-letter orders)**

  ```
  Use a name only in the exact form that a document shows. Reason: a name in a wrong form, such as raw template markup or a code constant, sends the operator to a setting that does not exist, and a reviewer cannot find it in the documentation.
  ```
  - When: For each of the 3 to 5 key rules, in place of CRITICAL or MUST; vendor guidance says reasons help the model aim at the goal.
  - Risk: Small models may follow a long reason less well than a short order; keep each reason to one sentence and test against a plain version.
- **Short end reminder of the key rule**

  ```
  Before you answer: check that each product name in your requirements appears in a document in the same form. If a detail is not in a document, remove it or make the sentence general.
  ```
  - When: As the last lines of the user turn, after the story, because OpenAI advises instructions at both ends of long context.
  - Risk: The repeat adds to the rule count, and compliance falls with rule count; repeat one rule only. A check without reasoning is weak.
- **Number of requirements as a range, general fallback allowed**

  ```
  Write between 1 and 4 requirements. Write fewer if the documents support fewer. Do not add a requirement to reach a count.
  ```
  - When: To remove the forced 4 to 6 on fixed topics and the top-up order that push the model to invent details.
  - Risk: The model may return too few requirements and lower recall; measure recall against ground truth.

**Avoid.**

- Two long invented examples (10,000 characters) placed before the documents: the model can copy invented names, and they push the real documents far from the task. If an example is needed, use one short one with clearly fake labelled names, after the rules.
- Capital-letter orders (CRITICAL, MUST): Anthropic and OpenAI say they cause over-literal or over-strict behaviour in newer models. Use plain rules with a reason.
- Many rules: compliance falls as the count rises (arXiv 2509.21051; zero perfect responses at 80 rules in arXiv 2607.19257). Keep to about 5 rules, most important first and last.
- Rules that conflict with the grounding goal: 'supplement with ASVS best practices for any gaps' and 'use SPECIFIC values' ask for facts that no passage states. This matches the observed error type.
- Padding: reasoning drops at about 3,000 tokens in old models (arXiv 2402.14848). Cut the prompt from 15,000 characters to the documents plus about 2,000 characters of rules.
- JSON as the document wrapper (OpenAI reports poor results for large sets). Use XML-style tags or markdown headings.
- Copying a vendor format without a test: format and placement effects differ per model (arXiv 2310.11324, 2607.19257).
- Trusting the system prompt to outrank the user prompt for rules: no consistent winner (arXiv 2502.15851, 2607.19257).

**Open questions.** "1) No source tested Gemma 4 26B or Qwen 3.8 27B on a grounded generation task with 4 to 8 passages; every number here is from other models. 2) Whether rules belong in the system turn or the user turn is unknown per model (a 2026 study shows opposite directions for Qwen 27B and Qwen 35B); run a small A/B on both models. 3) Gemma 4 has a native system role (Google page, seen in search results only); older Gemma docs say to put system text in the first user turn. 4) Whether one short end reminder helps or only adds rule count is untested. 5) Lost-in-the-middle for 4 to 8 passages is probably mild; test by shuffling passage order and comparing errors. 6) Mistral and Qwen vendor advice on emphasis was not found. 7) Several arXiv items were read at abstract level only and model names are missing; check full papers before citing in the thesis."


## prompt-research:self-check-and-noise

**Summary.** Evidence for a self-check in one call is weak. CoVe works best when verification answers are made apart from the draft. A joint single-call version gains least, because the check copies the draft's errors. The nearest single-call form is evidence first, then the answer, with a script as the real check. For noisy context, irrelevant or distracting passages hurt every model tested, and position matters (best at the ends). A plain "ignore irrelevant text" order is only weakly supported. Labels per passage have no direct measured effect that I found. The best-supported moves: fewer and cleaner passages, structured passage tags, a short relevance note per passage before use, and a rule to drop unsupported claims. Most sources use old or small models. Nothing was measured on 27B models with reasoning off. Treat all patterns as hypotheses to test on the 60 labelled items.

**Findings.**

- [medium] Chain-of-Verification (draft, plan check questions, answer them, revise). Variants: joint (plan and answer in one prompt), 2-step, factored (each question alone), factor+revise. Joint is the weakest because the answers sit next to the draft and copy its hallucinations.
  - Effect: Llama 65B few-shot baseline vs joint vs 2-step vs factored: Wikidata list precision 0.17 / 0.29 / 0.36 / 0.32; Wiki-Category 0.12 / 0.15 / 0.21 / 0.22; MultiSpanQA F1 0.39 / 0.46 / n.r. / 0.48; biography FActScore 55.9 / 60.8 / n.r. / 63.7, and 71.4 for factor+revise.
  - Models and task: Llama 65B (base, few-shot); list questions, closed-book QA, biographies. No documents were given, so checks used the model's own memory. Not tested on 27B models, JSON output or document-grounded checks.
  - Source: https://arxiv.org/abs/2309.11495 (v2, 25 Sep 2023). Numbers read today via the ar5iv copy (https://ar5iv.labs.arxiv.org/html/2309.11495), summarised by the fetch tool, not by me. Read 2026-11-16.
- [medium] Self-correction with no outside evidence is unreliable, and small models need a strong verifier. The check must compare against given text, not the model's own belief.
  - Effect: Gemma-7B and LLaMA-2-13B gained about +8.3 and up to +14.6 only when a GPT-4 verifier or a tuned verifier decided when to correct. With a weak self-verifier they struggled.
  - Models and task: Gemma-7B-it, LLaMA-2-13B-chat; math and commonsense QA (GSM8K, CommonsenseQA). Not requirement writing.
  - Source: https://arxiv.org/abs/2404.17140 (ar5iv copy read 2026-11-16; page gave no date, ID suggests April 2024). Earlier note in research_answers.md covers 2310.01798 (self-correction fails).
- [medium] Strict JSON format can lower reasoning accuracy, but a two-step 'answer in plain language, then convert to JSON' recovers it. Constrained formats helped on classification.
  - Effect: GSM8K: GPT-3.5 about 76.6 (text) vs 49.3 (JSON); Claude 3 Haiku about 86.5 vs 23.4 with a JSON schema. The NL-to-format two-step matched free text for most models; LLaMA-3-8B was slightly lower because the conversion added errors.
  - Models and task: gpt-3.5-turbo, claude-3-haiku, gemini-1.5-flash, Llama-3-8B, Gemma-2-9B (more in appendix); math, last-letter and classification tasks. Reasoning is switched on in those tests. For us, reasoning is off, so a visible plan field is the only place to think. The loss from format limits may be smaller for our task, which is extraction and writing, not arithmetic.
  - Source: https://arxiv.org/abs/2408.02442 (Aug 2024). Read 2026-11-16 via ar5iv: https://ar5iv.labs.arxiv.org/html/2408.02442
- [low] Field order in JSON: reasoning before answer may help small models, but results disagree. A search summary says an AACL 2026 paper found reasoning-first equals or beats free-form and answer-first drops sharply for small models. A GPT experiment found no clear gain. Some serving stacks sort schema keys alphabetically.
  - Effect: No numbers read. I could not open the AACL PDF (binary), so this is a search snippet only.
  - Models and task: Unknown from my reading. Open-model test of key order mentioned for Llama3-8B and Gemma-2-9B on Gemini API (a blog).
  - Source: Search result list for https://aclanthology.org/2026.aacl-long.209.pdf and https://dylancastillo.co/posts/gemini-structured-outputs.html (not read in full, 2026-11-16). Treat as from search, not verified.
- [medium] Irrelevant context lowers accuracy sharply. Telling the model to ignore it and self-consistency are the two mitigations the authors name.
  - Effect: Abstract: performance is 'dramatically decreased' with irrelevant sentences. No numbers on the page I read.
  - Models and task: GSM-IC, grade-school arithmetic with added irrelevant sentences, large closed models of 2022 to 2023. Not retrieval or 27B open models.
  - Source: https://arxiv.org/abs/2302.00093 (ICML 2023, v3 6 Jun 2023). Read 2026-11-16 (abstract only).
- [medium] Passages that score high but lack the answer ('distracting') hurt much more than random passages. Random passages sometimes help. Position: best next to the query, worst in the middle.
  - Effect: One distracting passage dropped accuracy by up to 0.24 (-25%); more of them, up to over -67%. Random passages gave up to +35% in some models, but not all (Falcon did not gain next to the gold passage). Advice: 3 to 5 passages.
  - Models and task: Llama2-7B, Falcon, Phi-2, MPT; open-domain QA (NQ-open). Old small models. The 'random helps' result is odd and unexplained; do not rely on it for us.
  - Source: https://arxiv.org/abs/2401.14887 (SIGIR 2024). Read 2026-11-16 via ar5iv https://ar5iv.labs.arxiv.org/html/2401.14887
- [medium] Models lose accuracy in the middle of long context and with more documents. Order alone changes results.
  - Effect: GPT-3.5 worst-case 61.2% (10 docs) to 50.5% (30 docs), below its closed-book 56.1%. MPT-30B-Instruct worst-case 56.2% to 49.0%. Llama-2 7B showed recency bias only.
  - Models and task: MPT-30B-Instruct, LongChat-13B, Llama-2 7B/13B/70B, GPT-3.5, Claude 1.3; multi-document QA and key-value retrieval. 2023 models. Our prompt has 4 to 8 passages, so the effect should be smaller, but the 10,000-character example block placed before the documents is a risk.
  - Source: https://arxiv.org/abs/2307.03172 (read via ar5iv https://ar5iv.labs.arxiv.org/html/2307.03172, 2026-11-16; page gave no date).
- [medium] Reading notes per passage before answering makes models more robust to noise and better at saying they do not know. This is the closest published form of 'label each passage first'.
  - Effect: +7.9 exact match on average when all retrieved documents are noisy; +10.5 in rejection rate for questions beyond the model's knowledge.
  - Models and task: LLaMA-2 7B fine-tuned on notes made by ChatGPT; four open-domain QA sets. It is fine-tuning, not a prompt. Whether a prompt-only version works on a 27B model is not shown.
  - Source: https://arxiv.org/abs/2311.09210 (EMNLP 2024, v2 3 Oct 2024). Read 2026-11-16 (abstract).
- [medium] Training or filtering for irrelevant context works. An NLI filter on passages avoids the drop but also discards useful passages. 1,000 examples of mixed relevant and irrelevant context are enough for fine-tuning. Distracting-passage score is shared across LLMs; fine-tuning on hard distractors gave up to +7.5%.
  - Effect: As stated in abstracts. No prompt-only result.
  - Models and task: Open-domain QA, Llama-2 class (Yoran et al.), Llama-3, Falcon-3 and Qwen-2.5 (per a search summary, not read in full). Both are about training, so they bear on prompts only as a hint: a hard distractor is a passage that is close in topic but lacks the answer, which is our 'passage about a different feature'.
  - Source: https://arxiv.org/abs/2310.01558 (v2 5 May 2024) and https://arxiv.org/abs/2505.06914 (11 May 2025). Read 2026-11-16 (abstracts).
- [medium] Vendor guidance: put long documents first and the task last; wrap each document in tags with a source field; ask for relevant quotes first, then work from the quotes. Ask the model to verify against criteria before finishing.
  - Effect: Query at the end 'up to 30 percent' better in the vendor's own tests (no model list on the page). The guide says a verify step catches errors, especially in code and math, and it warns that carried-over verify steps can over-verify on the newest models.
  - Models and task: Claude models only. Transfer to Gemma and Qwen is untested. Context-faithful prompting (narrator style, 'according to the passage') was tested on other models; see https://arxiv.org/abs/2303.11315 (EMNLP Findings 2023, no numbers on page).
  - Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (current page, read 2026-11-16).

**Patterns.**

- **Names allowed list first, then requirements**

  ```
  Step 1, field "allowed_names": list every product name, setting, file, command or value that you will use. For each, copy a short exact phrase from a passage that explains it, and give the passage number. A name that appears only as a heading, a list entry or a single code line, with no sentence that explains it, goes in the field "name_only" and you must not state what it does, what it holds or what its default is. Step 2, field "requirements": use only names from "allowed_names". If a detail is not in a quoted phrase, write it in general words or leave it out. A general requirement that is correct is better than a specific one that is not supported.
  ```
  - When: Put these fields first in the JSON schema, before the requirements, so the model writes the evidence before the claims. Also check that the serving stack keeps the key order.
  - Risk: The model can copy a phrase correctly and still add a claim that the phrase does not make (quotes do not prove support). Open models also copy quotes inexactly, so a script must check that each phrase is in the passage.
- **Cite or drop, per requirement**

  ```
  For each requirement, fill "support": a list of passage numbers and exact phrases. Then fill "unsupported_claims": every statement in the requirement that no phrase states. If this list is not empty, rewrite the requirement without those statements before you end. Write the final requirement text only after this check. Do not remove the check field.
  ```
  - When: Use it when the schema can hold a check field that a script reads. Then a script can drop any requirement whose unsupported list is not empty.
  - Risk: CoVe results show that a check in the same context as the draft copies the draft's errors. The model may write an empty list to be quick. The signal is weak without a script or second model to check it, and it costs output tokens (4,096 limit).
- **Passage notes before use**

  ```
  Each passage has a tag with its number, its source type (documentation text, heading only, code line, list entry) and its file. First, in "passage_notes", write one line per passage: what it states, in your own words, and whether it helps this user story (yes, partly, no). Some passages may be about a different feature, or be raw template markup, or be a single code line with no context. Mark those "no" or "partly" and do not use them to state facts. Use only passages marked "yes" or "partly" in the requirements.
  ```
  - When: Use when the passages are mixed in quality. The script that builds the prompt should add the source-type tag, because the model cannot see it otherwise.
  - Risk: No source shows that a prompt-only version works on a 27B model; the supporting evidence is fine-tuned (Chain-of-Note) or from other models. The model may mark everything 'yes'. Raw template markup should be fixed or removed by a script, not left to the model.
- **Two-pass in one call: plain plan, then JSON**

  ```
  Before the JSON, write a short plan in plain text inside <plan> tags: for each passage, the one fact it states. Then write the JSON. Every fact in the JSON must appear in your plan. Do not add a fact that is not in your plan.
  ```
  - When: Use if the JSON schema lowers quality on this model. The format-limits paper found that answering in plain language first recovers accuracy for most models.
  - Risk: Extra parsing (strip the plan before JSON) and extra output tokens. LLaMA-3-8B lost a little in the conversion step. It is an untested option for Gemma and Qwen with reasoning off.

**Avoid.**

- A check step placed in the same context as the draft, with no evidence field. CoVe joint gains least because the check copies the draft's errors (https://arxiv.org/abs/2309.11495).
- Self-correction with no outside text. It fails or harms small models (https://arxiv.org/abs/2404.17140, and 2310.01798 from the earlier note).
- A schema where the answer field comes before reasoning or evidence fields (weak evidence, answer-first drops reported for small models; not verified).
- Many passages, or near-topic passages that lack the answer. Distracting passages cut accuracy by up to 25% for one passage in the Power of Noise study; accuracy also falls with more documents and in the middle position.
- Adding random filler passages as padding. The gain is model-specific and unexplained, and does not suit a task where a wrong claim is costly.
- Long invented examples before the documents. The long-context lesson is to keep key text near the ends and the task last; a 10,000-character example block is the middle of the prompt.
- Relying on 'you may say that you do not know' alone. The earlier note shows open models often ignore a permission to abstain; the script must enforce the rule.
- Using a result from Claude or GPT-4 guidance as proof for Gemma or Qwen 27B.

**Open questions.** "1) No source I read tests a single-call, document-grounded self-check on a 27B open model with reasoning off. Only a test on the 60 labelled items can answer it. 2) I found no controlled test of source-type labels on passages; the pattern is a hypothesis. 3) Field order in structured output: I could not read the AACL 2026 paper (PDF would not load); check it, and check whether the serving stack sorts keys. 4) The 'ignore irrelevant text' instruction: only the GSM-IC abstract names it, with no numbers; no RAG test was found. 5) CoVe numbers came through a ar5iv fetch summary; the numbers were not checked against the PDF. 6) Notes in /private/tmp/.../prompt_research/ hold no files (PDF text extraction tools are missing)."


## prompt-research:quote-first

**Summary.** Evidence-first prompting has the best support among faithfulness methods, but almost no result exists for 27B open models writing structured lists. Vendor guidance (Anthropic, Google) says: put documents first, quote word for word before the task, allow "no relevant quotes", base the answer only on the quotes. Field order has real support: reasoning or evidence fields before the answer keep accuracy; answer first causes steep drops, especially in small models. Hard evidence on cost: one-pass citing lowers correctness in untrained models (86% to 99% of baseline), and quoting does not stop extra claims. "According to" prompting was shown for parametric memory, not for context, and weakly for small models. Use quote fields placed before each description, a "none" option, and a script check for quotes. Prompt text alone cannot remove wrong details about real names. Most numbers below are for other models and tasks.

**Findings.**

- [high] Vendor guidance: for long documents ask the model to extract word-for-word quotes first, allow the answer 'No relevant quotes found', then analyse 'referencing the quotes by number. Only base your analysis on the extracted quotes.' Also: verify after drafting by finding a supporting quote for each claim, and remove claims with no quote. Vendor says it 'significantly reduces' hallucination but gives NO numbers, and the quote step is advised for inputs above 20k tokens (this task has far less). Also 'put long documents at the top, above query and instructions'.
  - Effect: No measured effect given by the vendor.
  - Models and task: Claude models; examples on policy and report analysis. Not tested on 27B open models.
  - Source: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations and https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (both read 16 Nov 2026)
- [high] Google guidance for Gemini: system line 'strictly grounded assistant limited to the information provided in the User Context'; fallback 'If the exact answer is not explicitly written in the context, you must state that the information is not available'; report facts as they appear, without inferring or adding; context first, question last, with a bridge like 'Based on the information above'; use the API structured-output feature for complex schemas.
  - Effect: No numbers.
  - Models and task: Gemini family; general guidance.
  - Source: https://aistudio.google.com/docs/prompting-strategies (read 16 Nov 2026; page date not shown)
- [high] 'According to' prompting raises exact quoting from pre-training data. Best wording: 'Respond to this question using only information that can be attributed to Wikipedia.' Gains grow with model size and with instruction tuning; the paper says small models needed two-step prompting and the effect is brittle (one prompt on most models). Quoting does not guarantee correctness: both models quoted wrongly in an example.
  - Effect: QUIP score +5% to +35% for Koala 7B, +12% to +18% for GPT-J-Instruct, +14% to +17% for text-davinci-003; end-task EM +5 to +21 on some sets, ROUGE-L down 2 to 4 points on long-form answers. Only one prompt tested on most models.
  - Models and task: Memory quoting of Wikipedia, PubMed, tax code; models 220M to 175B (Koala 7B, FLAN-T5, GPT-J, ChatGPT, GPT-4). It is NOT a test of grounding in a given context, so transfer to this task is unproven.
  - Source: https://arxiv.org/html/2305.13252v2 (v1 22 May 2023, v2 26 Feb 2024, EACL 2024; read 16 Nov 2026)
- [medium] Field order: reasoning or evidence fields before the answer field keep accuracy at or above free-form; answer first causes steep drops, especially in smaller models. The authors say the loss comes from schema design, not from JSON itself. Another account explains it: in left-to-right decoding a field written after the answer cannot change the answer. I could not read the tables (model names and numbers not read).
  - Effect: Direction only. Answer-first 'steep drops'; no figures read. A small separate test (painting classification) found negligible difference, so the effect is task dependent.
  - Models and task: 'A battery of models, datasets and schemas' per the abstract; reasoning-type tasks, not requirement writing.
  - Source: https://aclanthology.org/2026.aacl-long.209/ (AACL-IJCNLP, Nov 2026; abstract only). Practitioner post (no numbers): https://dev.to/ji_ai/why-json-schema-field-order-breaks-structured-output-accuracy-2985 (post date not shown).
- [medium] Format cost is real for small and open models. Prompt-level JSON demands cause most of the loss; constrained decoding explains only a part. Closed frontier models show little or no tax. Fixes: free reasoning then format, or delay the structure. For sub-3B Qwen models a hard schema cut accuracy 9 to 20 points; the schema was answer-only there, with no rationale field.
  - Effect: Constraint-tax paper: prompt-only JSON 19.7% answer accuracy vs hard schema 11.0%; calendar task 91.5% vs 48.0% (Qwen2.5-1.5B). Rationale-plus-answer schema 36.5%, delayed constraint 40.7%, prompt-only 31.5% (4 small models, 20 examples per family, design evidence only).
  - Models and task: Qwen2.5 0.5B to 3B, SmolLM2; arithmetic, logic, tool arguments. Six open-weight models in the other paper (unnamed). Far below 27B; effect at 27B is not measured.
  - Source: https://www.alphaxiv.org/abs/2605.26128.md (20 May 2026); https://arxiv.org/abs/2604.03616 (4 Apr 2026, abstract); https://arxiv.org/abs/2606.09410 (8 Jun 2026, closed models). All read 16 Nov 2026.
- [high] Citing in the same pass as the answer lowers correctness in models not trained for it; adding citations after the answer (post-hoc) keeps correctness at 100% of the baseline, but citations are then added after the claim is decided. Sentence-level citing was easier than chunk-level in one-pass mode.
  - Effect: One-pass sentence citing: citation F1 65.4, correctness 95% of baseline; chunk-level 51.6 and 95%; retrieve-then-answer variants 87% and 79%. Post-hoc: 100%.
  - Models and task: GLM-4 backbone, long-context QA with sentence citations (LongBench-Cite). Not a 27B test.
  - Source: https://arxiv.org/html/2409.02897v3 (LongCite, Sep 2024; read 16 Nov 2026)
- [low] Faithfulness prompts for context: re-framing the context as a narrator's statement ('opinion-based prompt') and counterfactual demonstrations improved context faithfulness without training, mostly for cases where context and model memory disagree. No numbers on the page; prompt wording not shown.
  - Effect: 'Significant improvement' (abstract only).
  - Models and task: LLMs unnamed on the abstract page; reading comprehension and relation extraction.
  - Source: https://arxiv.org/abs/2303.11315 (20 Mar 2023, EMNLP 2023 Findings; read 16 Nov 2026, abstract only)
- [medium] Quote-first as a pipeline: a small fine-tuned model extracts quotes, then another model answers from quotes only. Quotes beat full context for answers, but the result used GOLD quotes from a teacher, no faithfulness measure, one dataset, judge not validated. The effect came from training, not from prompting.
  - Effect: Answer accuracy with gold quotes vs full context: 3B 57.7 to 83.0; GPT-3.5 75.8 to 88.5.
  - Models and task: Llama 3.2 1B/3B and GPT-3.5, HotpotQA, 600 test items.
  - Source: https://arxiv.org/html/2501.05554v1 (LLMQuoter, 9 Jan 2025; read 16 Nov 2026)
- [medium] Reading-notes before answer (note per document: is it relevant, what it says) helps small models with noisy retrieval and with unanswerable questions. Trained, not prompted.
  - Effect: +7.9 EM when all documents are noisy; +10.5 points in refusal rate on questions outside the knowledge.
  - Models and task: Llama-2 7B, trained on ChatGPT notes; open-domain QA.
  - Source: https://arxiv.org/abs/2311.09210 (Nov 2023, rev. Oct 2024, EMNLP 2024; read 16 Nov 2026)
- [medium] Qwen docs have no guidance on grounding, JSON or hallucination in the page checked (concepts page). I found no Qwen or Gemma vendor measurement of quote-first prompts. Earlier research today already covers: Attribute-First-then-Generate, FRONT, VeriCite, copy accuracy of quotes by small models (0.64 to 0.87), and that real quotes still leave unsupported claims (98.0% quoted, 37.1% supported); I did not repeat or re-verify them.
  - Effect: None found.
  - Models and task: Gemma 4 26B and Qwen 3.8 27B: no result found for quote-first prompting.
  - Source: https://qwen.readthedocs.io/en/latest/getting_started/concepts.html (read 16 Nov 2026); local file research_answers.md, section research:grounding-and-quotes

**Patterns.**

- **Evidence field before each statement**

  ```
  For every requirement, write the fields in this order. First, "evidence": one to three sentences copied word for word from the numbered passages, each with its passage number. Second, "title". Third, "description", which may state only what the evidence sentences say. If no passage supports a requirement, write "none" in "evidence" and keep the description general, with no names, defaults or values. Do not write a name, setting or file in any field unless it appears in an evidence sentence.
  ```
  - When: Use it as the schema order and the main rule, since evidence fields placed before the text it supports follow the field-order result and the vendor quote-first advice.
  - Risk: The model may copy long or bare-heading text to pass the check, may still add details beyond the quote, and the extra field uses output tokens; a script must check the quotes.
- **Quote step with permission to find nothing**

  ```
  Step 1: from the passages, pick the sentences that are relevant to this user story. Copy them exactly and number them. If a passage has nothing relevant, write "No relevant quotes found." Step 2: write the requirements. Base each one only on the numbered quotes and refer to them by number. A general requirement that needs no product detail is allowed and is better than a requirement with a guessed detail.
  ```
  - When: Use it when you want the quote list inside the same JSON answer (a first "quotes" array before the "requirements" array), keeping one call.
  - Risk: One-pass quote plus writing may lower quality or cause fewer requirements; fixed quotes can raise the share of generic requirements.
- **Context first, instruction last, strict grounding line**

  ```
  [system] You write security requirements only from the information provided in the passages. Report product facts as the passages state them. Do not infer or add facts. If the passages do not state a detail, leave it out. [user] <passages>...</passages> <story>...</story> Based on the information above, write the requirements.
  ```
  - When: Use it as the base layout, with passages above the story and the task at the end, following Google and Anthropic guidance for long context.
  - Risk: The effect on 27B open models is not measured; a strict line can cut useful content or be ignored for names the model knows from memory.
- **Post-draft support check inside the schema**

  ```
  After the "description" field, add "unsupported_details": a list of every name, default value, setting effect or file content in the description that no evidence sentence states. If the list is not empty, the requirement is not valid.
  ```
  - When: Use it when a script can drop or rewrite requirements with a non-empty list, as a cheap form of the 'find a quote or retract the claim' step.
  - Risk: The same model that made the error may not see it (it is a self-check); a late field cannot change the text already written, so use it only as a flag.

**Avoid.**

- Answer or description field before the evidence or reasoning field (steep drops reported, mainly for smaller models).
- Asking for citations in the same pass without a quote field and without a script check: one-pass citing lowered correctness in untrained models (86% to 99% of baseline in the LongCite study).
- Long invented examples that show source fields with project names that are not quotes (the earlier data shows models copy this form).
- A bare 'according to the documentation' sentence as the only fix: the evidence is for memory quoting, one prompt, weak for small models, and quoting did not make answers correct.
- Rules like 'use specific values' next to 'only use the passages': they conflict and push the model to guess details.
- Letting a quote check pass on whitespace-exact match only (earlier data: rejects 23% of real copies) or accepting a bare heading as a quote.
- Relying on 'real quote exists' as proof of support (98.0% quoted, 37.1% supported in one study).
- Hard answer-only schema with no free-text reasoning or evidence field for small models (9 to 20 points loss for sub-3B models).

**Open questions.** "No source measures per-item quote-before-description inside a JSON list of requirements for 27B models, so the effect size is unknown; test it by changing only the field order and the quote field in a paired run. I could not read the Structure Tax tables (PDF unreadable here), so the model sizes and effect sizes for field order are unknown. The reported field-order losses come from reasoning tasks, and writing requirements may behave differently. Open questions: how many quote sentences per requirement are best; whether a 'none' option makes the model write more generic requirements (which is acceptable here); whether the quote field raises padding with bare headings; whether Gemma 4 and Qwen 3.8 follow the field order when thinking is off. The Anthropic quote advice is for inputs over 20k tokens, while this prompt has 4 to 8 passages."


## prompt-research:abstain

**Summary.** Prompt text alone helps only a little with invention, and it is not reliable for open models. Best-supported wording: put the permission to say "not stated" next to the exact task, define a fixed fallback sentence, and give no fixed count of items. Abstention prompts raised "no answer" accuracy by large amounts on older models (GPT 30.6 to 87.8, LLaMA-2 14.3 to 36.7) but are unreliable on small open models. Stating the cost of an error is weak: frontier models ignored penalty size, and one prompt-only study found that the relative payoff of "I don't know" matters most. Over-refusal is real, mostly when retrieval is bad. Tell the model that the documents are the facts, even when memory disagrees. Counterfactual examples work best but conflict with a no-example plan. Use a script to check names after generation. All results below are for other models and tasks, so test each wording on your own judged set.

**Findings.**

- [medium] Opinion-style framing of the context plus an instruction reduces use of memory over the supplied context. The context is quoted as a statement by a named narrator and the question asks for the narrator's view. Factual (non-counterfactual) demonstrations helped little or hurt. Counterfactual demonstrations gave the largest gain.
  - Effect: Memorization ratio (lower is better), reading task: GPT zero-shot 35.2 to 11.0 (opinion) to 9.1 (opinion + instruction); LLaMA-2-7B-chat 44.6 to 16.4 to 15.1. With counterfactual demos: GPT 7.0 to 3.0, LLaMA-2 8.4 to 5.2. Relation extraction gain is smaller (22.5 to 15.9).
  - Models and task: text-davinci-003 (175B) and LLaMA-2-7B-chat; Natural Questions, Re-TACRED. Only two models; paper says small models did not benefit consistently. Text and tables do not always match.
  - Source: https://ar5iv.labs.arxiv.org/html/2303.11315 (arXiv 2303.11315, v2 Oct 2023), read 2026-11-16
- [medium] Same paper, abstention: adding an explicit 'I don't know' option plus opinion framing plus an instruction raised correct refusal on unanswerable items a lot for the large model and modestly for the 7B chat model.
  - Effect: RealTime QA no-answer accuracy: GPT 30.6 to 87.8; LLaMA-2-7B-chat 14.3 to 36.7. Test set is only 113 items (50 unanswerable).
  - Models and task: text-davinci-003, LLaMA-2-7B-chat; multiple-choice style question answering with news context. Old models, small test set.
  - Source: https://ar5iv.labs.arxiv.org/html/2303.11315, read 2026-11-16
- [high] Open models of 8B to 27B often fail to say 'unknown' even when told to. Scale helps inside a family but not across families.
  - Effect: Unanswerable-context accuracy (strict): Gemma-2-27B 0.546, Gemma-2-9B 0.503, Llama-3.1-70B 0.479, Llama-3.1-8B 0.376, Mistral-Nemo-12B 0.280, Phi-3-medium-14B 0.074. Prompt used: 'using only the information provided in the context' and 'If there is no information available from the context, the answer should be unknown'. The same models score 13.6 to 68.4 points higher on the original (answerable) context. Chain of thought helped on this task. Adding a task instruction lowered accuracy for GPT-4o and Claude 3.5 Sonnet on normal contexts (paper calls it sycophancy).
  - Models and task: 11 open chat models, 3.8B to 70B, plus closed models; short-answer questions with unanswerable, inconsistent and counterfactual contexts. Gemma 4 and Qwen 3.8 not tested.
  - Source: https://arxiv.org/html/2410.03727v3 (FaithEval, ICLR 2025), read 2026-11-16
- [high] Prompting for refusal is unstable. Prompted models either refuse almost everything or answer almost everything. Training (preference tuning), not wording, fixed it.
  - Effect: Refusal F1 on ASQA with a two-example prompt: LLaMA-2-7b 26.3, LLaMA-3-8b 28.6, Qwen-2.5-7b 54.3, Phi3.5-mini 52.0; after Trust-Align tuning 64 to 66 for all. Answered ratio under prompting: LLaMA-2-7b 0.0% (refuses all); LLaMA-3.2-1b answers 88.4% of ELI5 although 20.7% are answerable. Paper: models 'become overly sensitive to the prompt, leading to exaggerated refusals or excessive responsiveness'. Exact refusal prompt not read (appendix cut off).
  - Models and task: LLaMA-2/3/3.2, Qwen-2.5 (0.5B to 13B), Phi3.5; long-form RAG question answering with citations (ASQA, QAMPARI, ELI5).
  - Source: https://arxiv.org/html/2409.11242v4 (ICLR 2025), first 100k characters read 2026-11-16
- [low] Instruction-tuned open models still answer when told to refuse on insufficient evidence. Report from a 2026 preprint; I only read a search summary, not the paper.
  - Effect: No number read. Claim: prompting and instruction tuning alone do not ensure refusal.
  - Models and task: Llama 3, Gemma 2, Qwen 2.5, DeepSeek-R1; RAG question answering with gold and distractor documents.
  - Source: Found via search 2026-11-16 (paper ID not confirmed, secondary summary only; from search snippet, not verified)
- [medium] The cost of over-refusal depends on retrieval quality. When all retrieved passages are irrelevant, models refuse questions they could have answered. Refusal training (R-tuning) made this worse. Prompting alone was not tested.
  - Effect: Qwen-2.5-7B over-refusal rate with all-negative context: 0.355 vanilla, 0.678 R-tuning, 0.270 or 0.000 with in-context fine-tuning variants (table alignment uncertain). One positive passage restores good calibration.
  - Models and task: Qwen-2.5-7B and LLaMA ~7B; NQ, CRUD, RGB.
  - Source: https://arxiv.org/html/2509.01476v3, read 2026-11-16
- [medium] Telling the model the cost of a wrong answer does little for frontier models. Models were 'penalty-blind'. In a different prompt-only study, the reward for 'I don't know' was the strongest lever, and changing only the wrong-answer penalty mattered less.
  - Effect: Penalty 1, 5, 25, 100: abstention stayed under 1% and error stayed above 10% (GSM8K). In the other study (PopQA, GPT-5 mini) payoff prompt cut coverage from 0.97 to 0.564 and false-answer rate among answers from 0.533 to 0.355; Llama-3-8B with a plain 'I don't know' option collapsed to 0.002 coverage. Short factual questions only.
  - Models and task: Frontier closed and reasoning models (GSM8K, MedQA, GPQA); GPT-5 mini, Gemini-3.1-Flash-Lite, Llama-3-8B-Instruct (PopQA). No 27B open model. Reasons given for blindness: training rewards any answer.
  - Source: https://arxiv.org/html/2511.11500v2 and https://arxiv.org/html/2604.03904, both read 2026-11-16 (first 100k characters)
- [medium] Vendor guidance converges on four things: allow 'I don't know' explicitly, extract quotes first, then answer only from the quotes, have the model find a supporting quote per claim and remove claims with no quote, and restrict to the provided documents. OpenAI adds that forcing an output (a tool call) makes models invent inputs unless you allow 'ask for missing information'; put instructions at the start and the end of long context. These are recommendations, not measured effects.
  - Effect: Anthropic says the techniques 'significantly reduce' but do not remove hallucination; no numbers given. OpenAI page is archived and undated.
  - Models and task: Claude and GPT-4.1. Applicability to 27B open models is untested.
  - Source: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations ; https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide ; both read 2026-11-16
- [medium] Reasoning-tuned models abstain less. A tailored abstention system prompt raised abstention for standard and reasoning models without big loss of abstention precision, but the wording and the numbers were not in the text I read.
  - Effect: Reasoning fine-tuning lowers abstention by 24% on average (abstract). Scale does not fix it.
  - Models and task: 20 models: Mistral 7B, Llama 3.1/3.3 8B to 405B, Qwen 2.5 32B, s1.1 32B, DeepSeek-R1-distill 70B, GPT-4o, o1; 20 datasets of unanswerable, underspecified and false-premise questions.
  - Source: https://arxiv.org/html/2506.09038 (AbstentionBench, 2025), first 100k characters read 2026-11-16
- [low] Models comply with a stated count even when the content does not exist: they invent items instead of flagging the gap. Models also detect an impossible task when asked to judge it, but not while generating. From search summary only.
  - Effect: No number read.
  - Models and task: HALoGEN false-presupposition tasks; a 2026 study on unsolvable problems.
  - Source: https://arxiv.org/pdf/2501.08292 (PDF not readable by the tool; from search summary, not verified)

**Patterns.**

- **Gap channel with a fixed phrase**

  ```
  Use only the provided passages for every name, setting, default value, file content and behaviour. If the passages do not state a detail, do not write it. Write the requirement in general words and put the exact text 'not stated in the provided documents' where the detail would go. A short, general requirement that is correct is better than a long one that contains one unsupported statement. Write as many requirements as the passages support, including fewer than usual or only one.
  ```
  - When: Place it right before the user story and repeat one line of it after the schema; it removes the pressure to fill every field and gives the model a cheap way out.
  - Risk: Over-refusal and generic output: models may refuse answerable items, and 7B to 27B open models can ignore the phrase, so count its use in a pilot.
- **Quote first, then claim**

  ```
  Step 1: for each requirement, copy the exact words from a passage that support each product name and each product-specific fact. Step 2: write the requirement using only what the copied words say. If you cannot copy supporting words for a detail, remove the detail. Every name you write must appear in a copied quotation.
  ```
  - When: Use when a script can check that each quotation occurs in the passages; vendor guidance recommends it for long documents.
  - Risk: Models quote correctly and still add claims beyond the quote, so keep a script check of names and one more pass that removes unsupported sentences.
- **Why sentence in plain words**

  ```
  Why this matters: the reader will treat every product name and every product-specific statement as true and will configure a real system from it. A wrong name or default value causes a wrong configuration and wastes the reader's time. A general statement that is true causes no harm.
  ```
  - When: Use as one short block near the rules; cheap, and it frames what 'correct' means.
  - Risk: Weak effect on frontier models (penalty-blind, penalty size did not change behaviour) and no test on 27B open models; do not use it in place of the gap channel or a script check.
- **Context is the fact base**

  ```
  Treat the passages as the only true description of this product, even if you remember something different. If your memory and the passages disagree, follow the passages. If the passages are silent, do not fill the gap from memory; write the general rule without product names.
  ```
  - When: Use when the model prefers memory for names and defaults, and place it before the passages and again after them.
  - Risk: Instruction alone was weak for 7B to 27B models; counterfactual examples work better but conflict with a short prompt, and a generic rule can encourage memory-based names, so check the name overlap by script.

**Avoid.**

- Fixed counts of items and fixed topics: forcing output makes models invent inputs (OpenAI guide warns for tool calls; the HALoGEN summary suggests the same for counts, not verified).
- An order to 'supplement from best practices' or 'use specific values': it asks for memory and gives the model a reason to invent defaults.
- Capital-letter orders alone: no source tested them, and one paper found added instructions made strong models more sycophantic on normal contexts.
- Large penalty numbers or threats ('you lose 100 points') as the only measure: frontier models did not react to size.
- Factual (not counterfactual) examples to teach faithfulness: they gave little or negative effect. Long invented examples may also be copied as content.
- A plain 'say I don't know' alone: Llama-3-8B abstained almost never (0.002 coverage), and ICL-prompted LLaMA-2-7b refused nearly all.
- Trusting abstention from reasoning-mode or tuned refusal: reasoning tuning lowers abstention by about 24% on average; R-tuning raised over-refusal.
- Putting the only copy of the rules above a very long context: place at start and end.

**Open questions.** "No source tested Gemma 4 26B or Qwen 3.8 27B, nor long structured JSON output with many claims per answer. Almost all measured results are short factual questions. No paper I read measured 'it is correct to write less' wording or a 'why' sentence on a 27B open model. The exact abstention system prompt of AbstentionBench and the Trust-Align refusal prompt were not read (appendices cut off). Does the gap phrase reduce 'wrong' items or only move them into 'generic' items? A pilot on the judged set with and without each pattern, plus a script check for names, would answer this. Three findings rest on search summaries only (marked low confidence)."


## prompt-research:requirement-form

**Summary.** No source I read measures EARS or ISO 29148 templates against factual errors in LLM output. The templates fix the form of a requirement (clear trigger, one "shall", one response, testable). They do not make claims about the product true. One read paper shows an EARS rewrite inventing a trigger. The best-supported use is therefore to split each answer into an obligation (what the system shall do, in template form) and a separate evidence field (what the documents say about the present product), and to derive the count from the acceptance criteria instead of ordering a fixed number. Sources agree that models cannot count reliably, that more simultaneous orders lower compliance, and that more output means more plausible false claims. I found no study that compares "write 5" with "as many as needed" on requirement quality. Several key papers were unreadable today; they are marked.

**Findings.**

- [medium] EARS (Mavin et al.) is a small set of structural rules that fit a requirement into one of five templates. It targets eight common problems, such as ambiguity, complexity and vagueness. Confidence is high for what the template is and low for any size of effect.
  - Effect: The abstract says 'qualitative and quantitative improvements' against a conventional text specification. I did not read the numbers. Humans wrote the requirements. No LLM and no factual-correctness measure.
  - Models and task: Human authors, extraction of aero-engine control requirements from an airworthiness regulation.
  - Source: https://research.manchester.ac.uk/en/publications/easy-approach-to-requirements-syntax-ears/ (IEEE RE conference, 17 Nov 2009; read 2026-11-16, abstract only)
- [medium] An EARS rewrite by an LLM can change the content. The chapter prompt gave a BNF grammar of the five EARS patterns and asked for a rewrite of 'patients should not receive notifications when busy'. The example output changed 'busy' to 'driving'.
  - Effect: No rate measured. The chapter does not measure specification quality. It shows that template pressure can make the model invent a trigger. Single example.
  - Models and task: ChatGPT (GPT-3.5); rewriting an informal requirement into EARS. Small illustrative case study.
  - Source: https://arxiv.org/html/2310.13976 (v2, 1 Nov 2023; read 2026-11-16)
- [low] Studies of LLM conversion to EARS or similar templates exist, but I could not read them (snippets only, NOT verified). An INCOSE 2024 case study on 148 automotive requirements lists common EARS errors (missing 'shall', duplicated conditions) and says LLMs shorten requirements. A KIT study found LLM rephrasing into templates rated similar to human rephrasing, best for short requirements. A MoDRE 2026 avionics study found few-shot best for template-based specification. A Springer 2024 experiment (43 mostly student participants) found templates need training.
  - Effect: Not verified. Do not cite numbers. Direction: the model can obey the form, and short input is easier.
  - Models and task: GPT, Llama, Mistral (MoDRE); rewriting or generating requirements in templates. Not security, not grounded in documents.
  - Source: https://www.incose.org/wp-content/uploads/legacy/presentation/is2024-pdf/paper_505.pdf (403 error); https://publikationen.bibliothek.kit.edu/1000194588/183886163 and https://www.modre2026.ece.mcgill.ca/proceedings/MoDRE2026_4.pdf (PDF not readable); https://link.springer.com/article/10.1007/s00766-024-00427-0 (login redirect). Search snippets, 2026-11-16.
- [medium] ISO/IEC/IEEE 29148 criteria used to judge LLM-written requirements: necessary, singular, unambiguous, verifiable (plus appropriate, complete, conforming, correct, feasible). Recent LLM studies judge mainly unambiguity, verifiability and singularity. Only 'correct' and 'necessary' touch truth about the product, and a form template does not enforce them.
  - Effect: The one paper I opened (arXiv 2408.10886, RE 2024 track) gives no numbers in its abstract. Agreement of LLM judges with human raters was seen only in snippets (QUARE, arXiv 2603.11890; a Springer 2026 paper).
  - Models and task: Llama 2 70B and other LLMs; assessing and rewriting requirements. Not generation from documents.
  - Source: https://arxiv.org/abs/2408.10886 (submitted 20 Aug 2024; read 2026-11-16); snippets from https://arxiv.org/pdf/2603.11890
- [medium] Requirements engineering separates two kinds of statement. A requirement is optative (prescriptive): what stakeholders want the system to do. A domain assumption is an indicative property of the environment as it is. Zave and Jackson formulation: specification S plus domain assumptions K must entail requirements R.
  - Effect: No measured effect. It is the theoretical basis for putting product facts in a different field from obligations. The fetched page confirms 'all requirements are prescriptive (Zave and Jackson use the term optative)'.
  - Models and task: Theory, not LLMs.
  - Source: https://ar5iv.arxiv.org/html/1209.1551 (the page showed date 'August 9, 2026', which looks wrong; date unclear). Foundational paper 'Four dark corners of requirements engineering', TOSEM 1997: from memory, not verified.
- [medium] More output means more plausible false statements. Ensembling 24 runs of below-frontier models for system-specific security requirements: pooling all runs recovered all 72 gold requirements but also produced 111 hallucinations. A single run missed valid safeguards and added plausible hallucinations.
  - Effect: Pooled recall 100% with 111 hallucinations. A fusion method that rewards agreement across runs improved AUPR by 0.142 over the best single configuration.
  - Models and task: 12 configurations of 4 model families (names not on the page); ISO 27002 controls turned into system-specific requirements, 10 controls.
  - Source: https://www.emergentmind.com/papers/2609.10316 (arXiv 2609.10316, 9 Sep 2026; read 2026-11-16, summary page)
- [medium] Models cannot reliably count or hit an exact length, so a fixed count order ('write 5 requirements') is fragile. LLMs do not spontaneously count when asked to enumerate. Naive prompts for exact length gave under 30% strict compliance for GPT-4.1; a countdown-marker prompt gave over 95%. I found no study that compares a fixed count with 'as many as needed' on requirement quality or padding; that part is my inference.
  - Effect: Under 30% to over 95% (length in words, not item count). No padding rate measured.
  - Models and task: Five LLMs (proprietary, open, reasoning) on letter and word lists; GPT-4.1 on exact-length text. Neither is requirements writing.
  - Source: https://arxiv.org/abs/2512.04727 (4 Dec 2025, v2 13 Jan 2026); https://arxiv.org/abs/2508.13805 (19 Aug 2025); both read 2026-11-16 (abstract)
- [medium] Compliance falls as the number of simultaneous instructions rises. The present prompt has many orders (capital-letter rules, count, four topics, OWASP, specific values).
  - Effect: Performance 'consistently degrades' with instruction count (up to 10); a logistic model on instruction count alone predicts compliance with about 10% error. No per-model numbers read.
  - Models and task: Ten LLMs on ManyIFEval (text) and StyleMBPP (code). Model sizes not stated on the abstract page.
  - Source: https://arxiv.org/abs/2509.21051 (25 Sep 2025, EMNLP 2025; read 2026-11-16)
- [low] Strict JSON output can lower reasoning quality. With reasoning switched off in this task the risk is small, but a short first field that holds the evidence is the safer design. Transfer to 27B models on this task is low-confidence.
  - Effect: 'Significant decline' in reasoning under format restrictions, larger for stricter formats. The tested schemas had only two fields (reasoning, answer). Classification can improve.
  - Models and task: Older models such as GPT-3.5 (per a secondary summary; names not on the abstract page); maths and reasoning sets.
  - Source: https://arxiv.org/abs/2408.02442 (v3, 14 Oct 2024; read 2026-11-16)
- [low] Decomposing into small, source-linked units gives high grounding. ReqGenX split legacy requirement documents into atomic statements, then generated artifacts from them with constrained prompts and a judge loop. This is not a controlled test of 'one requirement per criterion'.
  - Effect: Atoms: AlignScore median 0.96 to 0.99. Generated artifacts: AlignScore 0.80 to 0.94, but pass rates under a stricter judge ranged 54.8% to 97.1%. Authors say usable decomposition needs a balance of faithfulness, coverage and atomicity.
  - Models and task: Several LLMs (not named on the abstract) on seven PURE requirement documents. The atoms come from existing text, so this is not generation from documentation.
  - Source: https://arxiv.org/abs/2607.16564 (18 Jul 2026, ESEM 2026; read 2026-11-16, abstract)

**Patterns.**

- **Obligation in the requirement, facts in an evidence field**

  ```
  Write each requirement as an obligation about what the new system must do, in the form: 'When <event from the user story or a criterion>, the system shall <one response>.' Do not state facts about the present product inside the requirement text. Put every statement about the present product (names, settings, defaults, behaviour) only in the field 'evidence'. In that field, give a short quote from one passage and the passage number. If no passage supports a statement about the present product, leave it out and write the obligation in general words.
  ```
  - When: Use it for every requirement, with the evidence field placed before the description field in the schema.
  - Risk: The model may copy a quote and still add a claim that the quote does not make, so a script must check each quote and each product name; the template can also push the model to invent a trigger.
- **One requirement for each acceptance criterion, count derived**

  ```
  Go through the acceptance criteria one by one. For each criterion, write exactly one requirement that makes that criterion testable, and name the criterion it covers. Add a further requirement only if the user story states a security need that no criterion covers. Do not add requirements to reach a number. If a criterion has no support in the passages, write a general requirement for it.
  ```
  - When: Use it when stories have 2 to 6 acceptance criteria; it replaces the fixed count and the four fixed topics.
  - Risk: Weak or vague criteria give weak requirements and few criteria give few requirements; no study tested this against a free list.
- **Singular and verifiable form check**

  ```
  A good requirement has one subject, one 'shall', and one response. Do not join two duties with 'and' or 'or'. A tester must be able to say pass or fail from the text. If a value is not in the passages, name the thing the operator must decide, for example 'the configured limit', and do not give a number.
  ```
  - When: Use it to keep form quality (singular, verifiable) and to stop invented defaults in one short rule.
  - Risk: More rules lower compliance with each rule (ManyIFEval), so keep the block to a few lines and drop the capital-letter orders.
- **Permission for a generic but correct requirement**

  ```
  A general requirement that is correct is better than a specific one that you cannot support. Use a product name only if it appears in a passage, written exactly as it appears there, and use it only for the thing that the passage says it is.
  ```
  - When: Use it as the closing rule, positive in form, to replace 'use SPECIFIC values' and 'supplement with best practices for any gaps'.
  - Risk: The model may become too generic and lose specificity; the trade-off between generic and wrong is not measured in these sources.

**Avoid.**

- Fixed count orders ('write 4 to 6') and fixed topic lists: models count badly, a count invites padding, and no source supports it for quality. The ensemble study shows more output adds more hallucinations.
- Capital-letter orders ('CRITICAL, you MUST'). Vendor guidance for current Claude models says to soften them to normal wording (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, read 2026-11-16). This is Claude-specific; no measurement for Gemma or Qwen was found.
- Many simultaneous orders in one prompt (ManyIFEval shows decline with instruction count).
- Negative-only instructions. The same Anthropic page advises 'tell Claude what to do instead of what not to do'. Claude-specific guidance, not tested on the target models.
- Asking for 'specific values' or 'fill gaps with best practices': no source supports it, and the ensemble study shows added content brings plausible false statements.
- Treating a template (EARS) as a truth check. It fixes form only. The one LLM example I read changed the trigger.
- Citing the INCOSE, KIT, MoDRE or Springer numbers: I could not read those papers.

**Open questions.** "No source compares a fixed count with 'as many as needed' for requirement quality; a small own test is needed (same stories, count order against criterion-derived count, same blind judging). No study measures EARS or 29148 form against factual error in grounded generation; the form may help (one claim per sentence, easier to check) or hurt (pressure to invent a trigger). Do 27B open models keep an evidence-first field order, and does it cut the wrong-statement rate? Earlier research of today suggests yes; not measured for this schema. The full texts of the INCOSE 2024, KIT, MoDRE 2026 and Springer 2024 papers were not readable today; read them before the thesis cites any number. The date of the ar5iv page for the Zave and Jackson style source looks wrong; cite the 1997 TOSEM paper after checking it."


## prompt-research:examples

**Summary.** No source I read tests the exact case: 27B open models, grounded generation with JSON output, invented examples near the real topics. The evidence points one way. Examples mostly teach format and label space. They do not teach facts. Models copy from examples that are similar to the input, and this grows with model size. Factually plausible examples pushed a model toward memory and away from the given context (one 175B study). Zero-shot often equals few-shot for strong instruction-tuned models on reasoning. So: remove the two 10,000-character examples. Do not shorten them while keeping the same topics. If you need a format anchor, use one short example from a far domain, with fake facts that no real product uses, plus one short negative example (evidence lacks the value, so the answer omits it). Test this with a zero-example arm. Nothing here is proven for Gemma 4 or Qwen 3.8.

**Findings.**

- [high] Demonstrations teach the label space, the input distribution and the output format. Wrong labels in the examples barely hurt. So examples are a format tool, not a fact tool. Your JSON schema may already supply most of the format.
  - Effect: Random labels in demonstrations cost little accuracy on classification and multiple choice. No exact number was read.
  - Models and task: 12 models including GPT-3 class. Classification and multiple-choice. Not generation of grounded text.
  - Source: https://arxiv.org/abs/2202.12837 (EMNLP 2022, v2 20 Oct 2022; read 2026-11-16, abstract only)
- [medium] Similar examples get copied. When the model cannot infer the task, it replicates the labels of demonstrations that resemble the input. Larger models recognise similar examples better and copy more. An example whose topic is near a real story is the worst case.
  - Effect: Accuracy follows the correctness of the similar examples' labels. No percentage read. Tests used 12 examples and 5 seeds.
  - Models and task: GPT2-XL, GPT-J, Llama-2 7B/13B, Falcon-40B (and instruct versions). Classification plus one translation case. Not 27B and not requirement generation, so this is an indirect match.
  - Source: https://arxiv.org/html/2407.17011v2 (Zhao et al., EMNLP 2024, 9 Oct 2024; read 2026-11-16, last 20k characters not read)
- [medium] Examples that look factually true can push the model toward memory and away from the supplied context. In a knowledge-conflict test, plain original (true-world) demonstrations raised memorisation. Counterfactual demonstrations, which show the model following the given text over what it knows, cut it sharply. This supports examples where the answer follows the passage, with invented facts that are clearly not real world facts.
  - Effect: MRC memorisation ratio (lower is better): 35.2 zero-shot, 53.3 with original demos, 7.0 with counterfactual demos. EM 6.2, 35.1, 80.2. 16 demos.
  - Models and task: text-davinci-003 (175B), Natural Questions reading comprehension and relation extraction. Very large closed model, so a 27B open model may differ.
  - Source: https://arxiv.org/html/2303.11315v1 (Zhou et al., 20 Mar 2023; read 2026-11-16)
- [medium] Few-shot can teach abstention. Examples raised accuracy on unanswerable questions. But a strong instruction (answer only from context, abstain if unsure) gave most of the gain, and examples added little on top.
  - Effect: NoAns accuracy: base prompt 30.6 zero-shot, 73.5 few-shot (3 demos). With the context-faithful instruction: 87.8 zero-shot, 89.8 few-shot. Authors note opinion-style prompts did not help consistently on smaller models.
  - Models and task: text-davinci-003 (175B) on RealTime QA. Not tested for 27B models.
  - Source: https://arxiv.org/html/2303.11315v1 (read 2026-11-16)
- [medium] Retrieval-based few-shot examples helped open models handle unanswerable questions and conflicting passages, but the gain was small for the open models on unanswerable items. The examples were all answerable SQuAD cases. No explicit 'no answer' example was used. Conflict examples helped more than plain ones.
  - Effect: Unanswerable accuracy, zero-shot to best: Llama3-70B 35.6 to 40.8; Qwen1.5-72B 31.1 to 42.0; GPT-3.5 45.6 to 67.3. Conflict items: Llama3-70B 10.7 to 35.2 with 3 plain + 2 conflict examples.
  - Models and task: Llama3-70B, Qwen1.5-72B, GPT-3.5. Open-domain QA over 5 passages. 70B+ open models, not 27B.
  - Source: https://arxiv.org/html/2408.04414v1 (Park et al., 8 Aug 2024; read 2026-11-16)
- [medium] For strong instruction-tuned open models, zero-shot often matches or beats few-shot. Attention to the example block was low. Weak small models (1B to 7B) did gain from examples. A 27B model sits between these.
  - Effect: Qwen2.5-72B GSM8K: 95.75 (8-shot) vs 95.83 (zero-shot, corrected); MATH 81.30 vs 81.64. Retrieval-chosen 8-shot was equal or worse than zero-shot in most cells.
  - Models and task: Qwen2.5 0.5B to 72B, Llama3, Gemma2, Ministral-8B. Math reasoning (GSM8K, MATH), not grounded generation. Chain-of-thought, so a loose match.
  - Source: https://arxiv.org/html/2506.14641v3 (v3 8 Jan 2026; read 2026-11-16)
- [medium] A check of what citation work found: a demonstration count of zero versus two did not change correctness, and at least one demo helped citation recall. Fluency fell with demos. So in grounded generation, examples bought citation format, not truth.
  - Effect: ChatGPT on ASQA: correctness (EM) 41.9 (0 demos), 39.8 (1), 40.4 (2). Citation recall 69.3, 74.6, 73.6. Fluency 74.5, 68.9, 66.6. The main runs used 2 demos drawn from a pool of 4. The paper says more demos helped original LLaMA.
  - Models and task: ChatGPT (gpt-3.5-turbo-0301) on ASQA, with LLaMA, Vicuna, LLaMA-2-Chat and others in the wider study. Question answering with citations.
  - Source: https://arxiv.org/html/2305.14627v2 (ALCE, EMNLP 2023; read 2026-11-16, last 27k characters not read)
- [high] Vendor guidance: examples should be relevant, diverse and wrapped in tags; 3 to 5 is the Anthropic default advice. Anthropic also says to allow the model to say it does not know and to retract claims without a quote. Google says always include few-shot but warns too many cause overfitting to the examples. Vendor advice is general and not measured for 27B grounded tasks. Its 3 to 5 advice conflicts with removing examples, which is why you need your own test.
  - Effect: No measured effect given. Anthropic claims allowing uncertainty 'can drastically reduce false information' (no number).
  - Models and task: Claude models (Anthropic); Gemini (Google). Not Gemma or Qwen docs. I did not read Qwen or Gemma vendor pages.
  - Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices and https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations and https://aistudio.google.com/docs/prompting-strategies (all read 2026-11-16; Google page shows no date)
- [medium] A prompt rule to abstain works when evidence is missing but fails when passages look plausible and are wrong. This matters for your case, because template markup and code constants look like valid names. A negative example cannot fix this alone.
  - Effect: Missing evidence: answer rate 1 percent or less in most cells under an abstain rule. Misleading evidence: 13.6 to 74.3 percent still answered; macro average 41.6 percent with the rule vs 58.2 percent without. All zero-shot, no examples tested.
  - Models and task: Phi-4-mini 3.8B, Llama-3.1-8B, Qwen2.5-7B (Q4), extractive QA on NQ and HotpotQA. Small models, short answers.
  - Source: https://arxiv.org/html/2608.22228 (v2, 12 Nov 2026; read 2026-11-16, last 2.5k characters not read)
- [low] A SemEval 2026 RAG system used 4 exemplars (medoid-picked) and says they improve robustness, especially on unanswerable cases. But it gives no ablation number for that claim and does not study copying. Treat as anecdote.
  - Effect: Few-shot gains reported only for answerable (+0.4, +2.3) and underspecified (+3.7, +2.1) items on two models. No unanswerable-specific number.
  - Models and task: Claude 4.5 Haiku, Qwen2.5-32B-Instruct, others. Multi-turn RAG answers.
  - Source: https://arxiv.org/html/2605.04523v1 (read 2026-11-16, last 18k characters not read)

**Patterns.**

- **One short far-domain format anchor**

  ```
  Here is ONE short example that shows only the form of a good answer. Its subject is a made-up kitchen appliance with made-up setting names. It has nothing to do with the product you will work on. Do not reuse its names, numbers or sentences. The wanted answer for the real task uses only names and facts from the passages below.
  ```
  - When: Use if the JSON schema alone gives badly shaped output and a zero-example arm loses on format.
  - Risk: The model may still copy phrases or the example's length and tone. Keep the example under about 800 characters and put it after the documents.
- **Negative example: the evidence is silent, so the answer is silent**

  ```
  Example of missing evidence. Passage: 'The device log file records each login.' Requirement text to avoid: 'The log rotates every 7 days.' Reason: no passage gives a rotation period. Good requirement: 'Check that each login is written to the device log. Verify the rotation period against the product settings.' When a passage does not state a value, write the requirement without the value, or write 'verify the value'.
  ```
  - When: Use when errors are details that no passage states, such as defaults and what a setting does.
  - Risk: Models may become vague or copy the 'verify' phrase everywhere. A fixed rule of abstention failed on plausible wrong text in small models, so a script check is still needed.
- **Counterfactual form: follow the passage over memory**

  ```
  Example. Passage: 'The tool keeps sessions open for 3 hours.' Question from memory: sessions usually last 30 minutes. Right answer: use 3 hours, because the passage says so. If the passage and your memory differ, the passage wins. If the passage is silent, do not fill the gap from memory.
  ```
  - When: Use when a name or value from memory shows up in answers (46 of 100 wrong in your data).
  - Risk: The evidence is from a 175B model on question answering. A 27B model may not generalise, so measure it.
- **No examples, strong rule instead**

  ```
  Use only names, settings and values that appear in the passages below. Copy each name exactly as the passage writes it. If a template tag, constant or code line is the only place a name appears, say so and do not present it as the operator setting. If the passages do not support a detail, leave the detail out. A general but correct requirement is better than a specific one that you cannot support.
  ```
  - When: Use as the zero-example arm. Evidence says strong instruction-tuned models often do as well without examples, and that an instruction gave most of the abstention gain.
  - Risk: A rule that says 'leave out' can lower the count of specific requirements. A rule alone cannot catch plausible wrong text in the passages.

**Avoid.**

- Long examples with topics near the real stories. Similar examples are copied, and larger models copy more (Zhao et al. 2024).
- Examples with realistic, true-sounding facts. They raised memory use (memorisation 35.2 to 53.3) in the one study that tested this.
- Examples that show a default value, a source-code-style name or a 'Project config: NAME' source reference with no passage behind it. These teach the model to state details without evidence. This matches what your own audit found in the current examples.
- Examples placed before the documents. Anthropic advises long documents first, then the query and examples.
- Mixed formatting between examples. Google warns about differing structure and about too many examples.
- Counting on 'do not copy' notes. I found no test that shows such a note stops copying. The present prompt has one and copying still happens.
- Relying on any rule or example to catch plausible but wrong passage text. Abstain rules fail there (41.6 percent still answered on average).

**Open questions.** I found no paper that measures example copying in grounded generation with Gemma 4 26B or Qwen 3.8 27B. I found none on negative examples in a structured-output task with several requirements per call. The Gemini page showed no date and no negative-pattern text, so I do not state a Google claim on that. I did not read Qwen or Gemma vendor guides. Two PDFs (ALTA 2024 'Lesser the Shots' and arXiv 2402.12091 details) did not parse, so I do not use their numbers. What the evidence supports: remove the two long examples, and do not shorten them in place. Test three arms on the same stories: no example; one short far-domain example; that example plus one negative example. Measure the rate of copied strings from the example and the wrong or unsupported share. The result decides; the sources do not.
