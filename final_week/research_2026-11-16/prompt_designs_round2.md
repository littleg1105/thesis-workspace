# The new prompts of round 2: what each one does, and the research behind it

*Written on 16 November 2026 by the main AI session, after the author's order at 15:38: "I want you to hyperthink, and create several different prompts, based on research". Six Sonnet agents collected the research (file `prompt_design_research.md` in this folder, with each source and its link). The main session wrote the prompts. An Opus agent reviewed them, and its points are in the texts. Each result of a run with these prompts is exploratory.*

*One caution for each source below: the results were measured on other models and other tasks. No source tested Gemma 4 or Qwen 3.8 on security requirements. So each design is an idea to test, not a proven method.*

## 1. What all seven versions share (the "frame")

The old prompt has 15,148 characters. Each new version has 1,700 to 3,300.

| Choice in the frame | The research behind it |
|---|---|
| Short: the documents and about five rules | Models follow fewer rules better. In one study, no model gave a perfect answer when a prompt held 80 rules. Text that is not needed lowers the quality of reasoning. |
| The documents stand first, and the task stands last | Guidance of two model makers; one reports up to 30% better answers with the question at the end. |
| Plain wording, no orders in capital letters | Two model makers say that words such as "CRITICAL, you MUST" make newer models follow orders too literally. A reason with each rule works better. |
| No fixed number of requirements, no fixed topics | Models cannot count well, and a fixed count makes a model fill the list. One study on security requirements: more output brought more invented content. |
| No order to "supplement from best practices" or to "use specific values" | These orders ask for facts that no passage states. This is the error that the judges found. |
| No long example from a near topic | Models copy examples that look like the real input. The two examples of the old prompt are about SSO login and about object storage with a CDN host, and two real stories have nearly these topics. |
| "The documentation is your only source of facts. Your memory can be wrong." | Models prefer their memory over the given text. A clear statement that the given text is the source reduced this in one study. |
| Rule: a name with no description proves only that the name exists | Our own data: requirements with such a name were wrong in 53 of 100 cases, against 21 of 100. |
| Rule: template markup is not a command | Our own data: about 17 of the 125 errors with documents were raw template text of the Keycloak documentation used as a command. |
| No single code lines in the passage block | Round 0 of 16 November: wrong answers fell from 33 to 25 of 100 with no loss of good answers (good direction, not confirmed). |

The system prompt of the frame, in full:

> You are a security requirements engineer. You write security requirements for one user story of a software product.
>
> The documentation, the system context and the user story in the prompt are your only sources of facts about this product. Do not use what you remember about the product: your memory can be wrong, or it can describe a different version. Where the documentation is silent, a general requirement is correct. A wrong statement about the product is worse than a general requirement, because developers lose time when they follow it.
>
> Two rules for the documentation:
> - A name that a passage shows with no description (a heading, a list entry, a line of source code) proves only that the name exists. Do not say what it does or what its default is.
> - Template markup (for example text in braces or in tags) is not a command and not a setting for the operator. Do not copy it into a requirement.
>
> Always respond with valid JSON matching the specified schema.

## 2. The seven versions

| Version | The idea | What the AI must do | The research behind it | Its risk |
|---|---|---|---|---|
| `v2_core` | The frame alone | "Write the security requirements that this user story needs." | Section 1. It is the control: it shows what the frame does with no extra method. | Possibly too generic. |
| `v2_evidence_first` | Evidence first | Each requirement starts with at most two exact quotes and their passage numbers. Then the AI writes the requirement from these quotes only. With no quote, it writes a general requirement. | Two model makers advise: extract word-for-word quotes first, and answer only from them. Studies on the order of fields: evidence before the answer keeps the quality, and the answer before the evidence lowers it, most of all for smaller models. | A true quote does not make a statement true (one study: 98 of 100 answers had a quote, 37 of 100 were supported). A quote can break the output format. |
| `v2_names_first` | Names first | The answer starts with a list of at most 10 names that the AI can use. Each name has the exact words of the documentation about it, or "no description". The requirements use only these names. | A self-check works only when the evidence is written before the text (a check after the text copies the errors of the text). Our own data: names from documentation passages are the safe kind. | The longest extra output of all versions. |
| `v2_passage_notes` | Passage notes first | The AI writes one note for each passage: what is it about, and does it fit the story ("yes", "partly", "no")? It uses only the passages that fit. | One passage that looks relevant and is not lowered the accuracy by up to 25% in one study. Notes for each passage made a small model more robust against such passages. | The model can mark each passage "yes". |
| `v2_obligations` | Obligations and facts apart | Each sentence of the description says what the system shall do ("The system shall ..."). Facts about the present product stand only as exact quotes in the sources. | Requirements engineering separates what the system shall do from statements about how things are (Zave and Jackson). The EARS form gives the sentence patterns. | It lowers wrong statements partly by form: the AI states fewer facts. The output can become generic. A study showed that such a pattern can make a model invent a trigger, so "When ..." is permitted only for a trigger of the story. |
| `v2_by_criterion` | Criterion by criterion | One requirement for each acceptance criterion of the story, and no other. If a passage is about the criterion, the AI uses it. If not, it writes in general words. | No fixed count: the story gives the count. Our own data: the first requirement of a list uses a needed name in 86 of 100 lists, and the last one in 42 of 100. | It can repeat the criterion in other words. |
| `v2_contrast_example` | One contrast example | One short invented example about a greenhouse controller shows four cases: a supported statement, a name with no description, a point with no passage, and a code line that is not used. | Examples teach the form of an answer, not facts. Examples from a far domain are not copied. Examples that show "follow the text, not your memory" cut the use of memory strongly in one study (from 35 to 7 of 100). | The model can copy the short form of the example. |

## 3. How round 2 runs

- Nine versions in one session: the old prompt, the old prompt with no code lines, and the seven versions above.
- The 10 development stories, both hosted models, 3 runs each: 540 answers.
- One Sonnet judge reads a blind sample of each version (screening). The best versions go into a confirmation round with two judges.
- The 5 hold-out stories stay closed.

## 4. Where the texts are

Each version is a folder below `coded_project/secreqgen/scripts/tuning_lib/prompt_versions/`, with `system_prompt.txt`, `rag_user_prompt.txt` and `version.json`.
