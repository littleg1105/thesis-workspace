**SecReqGen defence: presentation design and spoken notes**

**Core message:** In a focused Mastodon probe, project documentation increased the use of project-specific identifiers in generated security requirements; improved security correctness remains unestablished. [EP §8.3–8.6]

The committee should remember:

1. **Documentation’s clearest measured contribution is specificity.** The probe supports a narrower claim about identifier use, with correctness and generalisation still open. [EP §8]
2. **Different evaluation methods answer different questions.** Reference matching, judged relevance, identifier use and human correctness must remain separate. [EP §4.5–4.6]
3. **Inspecting the actual model input is essential.** Archived retrieval payloads exposed a silent failure that aggregate statistics had concealed. [EP §5]

**Sources, assumptions and conventions**

“EP” means [presentation/evidence_pack.md](/Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/evidence_pack.md). Section references below cover the associated slide’s empirical content, visual data and spoken notes. The pack provides the underlying source citations.

This design uses the evidence snapshot of **2 November 2026**. Study 2 has no results available for this presentation design. Its placeholders remain empty. [EP introductory notes; §10]

I assume the defence explicitly scopes out threat modelling. An optional demonstration is not assumed to exist. The Greek and English registered titles remain visible. [EP §2.1]

Slide counts, timings, layout dimensions, typography and rehearsal instructions are design specifications, not research findings. The main deck contains **20 slides**, followed by **8 backups**. Each main slide has a spoken-notes paragraph or a full script supplied below. Source references are not spoken.

Use **“no-documentation baseline”** throughout. The experimental baseline contains examples and is therefore not strictly zero-shot. Define **N** as repeated runs and **n** as paired stories when introducing each design. [EP §7.8; §15]

---

**Narrative arc**

| Act | Slides | Purpose | Budget | Cumulative |
|---|---|---|---:|---:|
| Establish the question | M01–M05 | Explain the practical distinction, registered questions and implemented comparison | 4:10 | 4:10 |
| Establish the evidence boundary | M06–M08 | Show what failed, what was checked and why corpus adequacy mattered | 3:15 | 7:25 |
| Present the findings | M09–M13 | Separate measurement layers, report the broad comparison and reveal the probe | 6:15 | 13:40 |
| Present controlled validation | M14–M17 | Explain the additional intervention and reserve the registered outputs | 4:05 | 17:45 |
| Answer and delimit | M18–M20 | Answer every research question, disclose deviations and close | 2:15 | 20:00 |

The argument survives without Study 2 results: the existing contribution is an implemented pipeline, an auditable evaluation and exploratory specificity evidence. Study 2 can strengthen or narrow that conclusion.

---

**Main slides**

**M01 — SecReqGen tests when project documentation adds value**  
**30 seconds · 0:00–0:30**

**Purpose:** Establish identity, subject and the actual evaluation question.

**Exact on-slide content:**

> SecReqGen tests when project documentation adds value  
>
> Αυτοματοποιημένη Παραγωγή Απαιτήσεων Ασφαλείας και Μοντελοποίηση Απειλών με χρήση RAG και LLMs στον SSDLC  
>
> Automated Generation of Security Requirements and Threat Modelling using RAG and LLMs in the SSDLC  
>
> George Georgopoulos  
> Master of Science (MSc), Cybersecurity & Data Science  
> University of Piraeus, Department of Informatics  
> Supervisor: Prof. Panayiotis Kotzanikolaou
>
> RAG: Retrieval-Augmented Generation  
> LLM: Large Language Model  
> SSDLC: Secure Software Development Life Cycle

**Visual:** Quiet typographic cover. Assertion at the top, registered titles beneath, university-logo placeholder at upper right. No decorative security imagery.

**Speaker notes:**

“Good morning. I’m George Georgopoulos. My thesis examines when a local large language model benefits from access to project documentation while generating security requirements. I built SecReqGen to make that comparison inspectable. I will distinguish what the experiments establish from what remains unresolved, including the threat-modelling promise in the registered title.”

**Sources:** Brief, “The occasion”; EP §2.1; §15.

---

**M02 — A security mechanism and a project endpoint require different evidence**  
**45 seconds · 0:30–1:15**

**Purpose:** Make the central distinction concrete before explaining retrieval.

**Exact on-slide content:**

> Example: follower synchronisation
>
> Security concern  
> Authenticate requests and restrict disclosure to the requesting domain
>
> Project detail  
> `/api/v1/follows/synchronize`
>
> Documentation example, not a generated-output comparison

**Visual:** One shortened story across the top: “A remote instance requests its followers on a local instance.” Below, two aligned text regions distinguish the security concern from the documented endpoint. Highlight only the endpoint.

**Speaker notes:**

“Consider a feature that lets one instance request follower information from another. A model can propose authentication and restricted disclosure using general security knowledge. The exact endpoint is a different kind of information. It belongs to this project. This example motivates my question: does supplying project material change the requirements in ways that matter? I am showing a documented example here, not claiming that this is a measured pair of generated outputs.”

**Sources:** EP §8.1–8.2.

---

**M03 — The registered questions require separate answers**  
**55 seconds · 1:15–2:10**

**Purpose:** Establish the contract with the committee and acknowledge scope early.

**Exact on-slide content:**

| Registered question | What must be established |
|---|---|
| ΕΕ1: Recall | Comparable coverage of reference requirements |
| ΕΕ2: False positives and hallucinations | Fewer unsupported or fabricated requirements |
| ΕΕ3: Specificity | More real project technologies, constraints and configurations |

> ΕΕ: registered research question  
> OWASP: Open Worldwide Application Security Project  
> ASVS: Application Security Verification Standard  
>
> Implemented scope: security-requirement generation  
> Threat modelling: not implemented

**Visual:** Three horizontal rows, aligned to the eventual answer slide M18. No confidence indicators yet.

**Speaker notes:**

“The registered questions concern recall, false positives and hallucinations, and implementation specificity. They are related, but success on one does not answer the others. The reference requirements use the OWASP Application Security Verification Standard. I also need to state the scope plainly: the implemented system generates security requirements. It does not perform threat modelling. I retain the registered title, disclose that deviation, and return to the remaining promises near the end.”

**Sources:** EP §2.1–2.3; §15.

---

**M04 — SecReqGen makes the information supplied to the generator inspectable**  
**75 seconds · 2:10–3:25**

**Purpose:** Explain retrieval without assuming engineering familiarity.

**Exact on-slide content:**

> Project documents → section chunks → searchable index  
> User story → document search + source-code search → retrieved context  
> Retrieved context + shared examples → local generator → requirements  
>
> Baseline: same story and shared examples; no retrieved project context
>
> Output: ASVS category · acceptance criteria · source references  
> Archive: generated text + retrieval context

**Visual:** Left-to-right pipeline with a baseline branch entering the same generator. Documents and source code are separate inputs to retrieval. An archive box receives both context and output. Label the diagram “Post-audit experimental configuration.”

**Speaker notes:**

“SecReqGen is a command-line tool. It divides project documents into sections and indexes their embeddings, which are numerical representations used for similarity search. The experimental retriever combines document passages with source-code search. A local generator then receives the story, examples and retrieved context.

“The comparison arm receives the same story and examples without that context. Those examples matter: this is a no-documentation baseline, rather than a strict zero-shot test. The system archives what the model received and what it generated. That archive became central to the validity of the work.”

**Sources:** EP §3.1–3.3; §7.1; §7.8.

---

**M05 — The broad comparison repeats the same stories across models**  
**45 seconds · 3:25–4:10**

**Purpose:** Establish scope and prevent repetitions being mistaken for independent cases.

**Exact on-slide content:**

> 5 projects × 8 stories = 40 stories  
> 4 generator models × 10 paired runs  
> 20 project–model cells  
> 3–4 reference requirements per story
>
> Mastodon · Keycloak · Bitwarden · GitLab · Mattermost  
> qwen3 · qwen3.6 · gemma4 · mistral-small3.2
>
> Repeated runs do not add new stories

**Visual:** Project rows and model columns form a neutral matrix. A small repeated-run symbol sits outside the matrix, rather than multiplying the apparent sample size.

**Speaker notes:**

“The broad comparison uses five open-source projects and eight stories per project. Each project–model cell repeats the paired comparison ten times. The reference sets contain three or four requirements per story. This gives repeated observations of a small collection of cases. It does not turn those repetitions into independent stories. That distinction becomes important when I explain the statistical results.”

**Sources:** EP §4.2; §4.4; §7.1.

---

**M06 — The audit found no retrieved documentation in the inspected matrix**  
**90 seconds · 4:10–5:40**

**Purpose:** Establish the central validity failure directly.

**Exact on-slide content:**

> “No relevant security documentation found.”
>
> 1,278 / 1,278 inspected retrievals  
> 41 characters every time
>
> Observed relevant hit: 0.586  
> Retrieval threshold: 0.7
>
> Earlier RAG findings withdrawn

**Visual:** Begin with the exact fallback string alone. Reveal its repetition count. Then reveal a similarity number line showing the observed hit below the threshold. End with “Earlier RAG findings withdrawn.” No pre-audit performance values.

**Speaker key points:** The treatment was absent; generation still completed; prompt differences could still produce statistical differences; raw payload inspection exposed the problem.

**Full speaker script:** Supplied under “Three complete scripts.”

**Sources:** EP §5.1–5.5.

---

**M07 — Recovery checks established that relevant passages could reach the model**  
**55 seconds · 5:40–6:35**

**Purpose:** Explain the evidence for recovery without claiming exhaustive correctness.

**Exact on-slide content:**

> Retrieval threshold: 0.7 → 0.4  
> 7 regression tests added  
> Keycloak validation: 8/8 stories retrieved real content  
> Unrelated query: still empty
>
> Experiment paths use 0.4  
> An unused constructor default still says 0.7

**Visual:** A short evidence chain: configuration change, query checks, end-to-end validation, archived context. Keep the residual default visible in an amber footnote.

**Speaker notes:**

“I changed the retrieval threshold and checked the behaviour at different levels. Relevant queries returned passages. An unrelated query still returned nothing. In the Keycloak validation, every story received actual retrieved content. Seven regression tests covered the configuration, similarity calculation and retrieval behaviour.

“These checks address the identified failure. They do not prove that every downstream requirement is correct. There is also a residual engineering issue: an unused constructor default still says zero point seven, although the experimental paths explicitly pass zero point four.”

**Sources:** EP §5.6–5.7; §3.5.

---

**M08 — Corpus enrichment changed what retrieval had available**  
**50 seconds · 6:35–7:25**

**Purpose:** Show why retrieval tuning alone was insufficient.

**Exact on-slide content:**

> Documentation files before and after enrichment
>
> GitLab: 1 → 47  
> Mattermost: 2 → 45
>
> 20 candidate changes explored across 5 projects  
> Exploratory selection; no definitive ranking

**Visual:** Two horizontal dumbbells, common file-count axis from zero to fifty. Distinguish earlier and enriched corpora with labels, not success colours.

**Speaker notes:**

“After restoring retrieval, I explored twenty candidate changes. Another issue became clear: some projects had almost no useful documentation in the index. GitLab had one file and Mattermost had two. I enriched those corpora before the broad comparison.

“The ablation informed the experimental configuration, but it is exploratory. The ranking used limited cases and an uncalibrated model judge, and the complete ranking was not repeated after enrichment. I therefore treat it as engineering evidence rather than a reliable league table of retrieval methods.”

**Sources:** EP §6.1; §6.7–6.8.

---

**M09 — Each evaluation layer supports a different conclusion**  
**85 seconds · 7:25–8:50**

**Purpose:** Prevent the committee from conflating measured similarity with security quality.

**Exact on-slide content:**

| Layer | Measures | Boundary |
|---|---|---|
| Content judge and qualitative read | Relevance and apparent plausibility | No human calibration |
| Identifier analysis | Project terminology used | Correct use unestablished |
| F1 reference matching | Precision–recall similarity signal | Sensitive to wording and reference coverage |
| Human review | Supported and correct use | Study 2 pending |

> Example: username validation  
> Similarity 0.84 < match threshold 0.85  
> Partial match earns no true-positive credit

**Visual:** Flat table plus one large threshold example. Define F1 in a short note: “Harmonic mean of measured precision and recall.”

**Speaker key points:** Lead with content evidence; explain its limitations; illustrate matching sensitivity; keep human validation separate.

**Full speaker script:** Supplied below.

**Sources:** EP §4.3–4.6; §7.5.

---

**M10 — The automated reviews show high relevance in both arms**  
**70 seconds · 8:50–10:00**

**Purpose:** Present the quality evidence before the secondary F1 findings.

**Exact on-slide content:**

> Content judge: 92.2–100% relevance per cell–arm  
> llama3:8b · run_001 only · 1,636 judgments
>
> RAG relative to baseline:  
> Lower in 13 cells · equal in 5 · higher in 2
>
> Claude qualitative read: approximately 920 requirements  
> AI review, not human validation  
>
> No calibrated quality advantage established

**Visual:** Three labelled count bars for lower/equal/higher, using neutral ink. Beside them, a short qualitative-review annotation. Do not graph the relevance range as a confidence interval.

**Speaker notes:**

“The content judge rates both conditions highly. The actual range is ninety-two point two to one hundred percent across cell–arm values. It assessed the first run, not every repeated run, and it has no human calibration.

“Claude, the artificial intelligence assistant, also conducted a detailed qualitative read of approximately nine hundred and twenty requirements. That read reported plausible security content and real project terminology, alongside some issues. It is an additional inspection layer, but it is still AI review. Together, these layers do not establish a calibrated quality advantage for retrieval.”

**Sources:** EP §7.6–7.7; §4.6.

---

**M11 — F1 gives no consistent advantage across projects and models**  
**70 seconds · 10:00–11:10**

**Purpose:** Report the broad result without presenting F1 as security correctness.

**Exact on-slide content:**

> Secondary outcome: F1  
> Primary test within this layer: paired per-run Wilcoxon
>
> 8/20 cells at unadjusted p < 0.05  
> 0/20 on the original per-story axis  
> 3/20 would remain under Bonferroni correction
>
> Per-run primary status was adopted after inspecting the story-level results

**Visual:** Matrix below. “+” means higher RAG F1 at unadjusted significance, “−” lower, and “·” no detected difference at that threshold.

| Project | qwen3 | qwen3.6 | gemma4 | mistral-small3.2 |
|---|---:|---:|---:|---:|
| Mastodon | + | · | · | · |
| Keycloak | · | · | · | · |
| Bitwarden | − | · | − | − |
| GitLab | − | · | + | · |
| Mattermost | + | + | · | · |

Use the path-fixed Bitwarden results. Keep signs black; colour does not imply security benefit or harm.

**Speaker notes:**

“The broad F1 comparison is mostly null and depends on the project and model. Eight cells reach the unadjusted threshold on paired run averages. None reaches it on the original story-level analysis.

“I disclose the reporting decision: the thesis uses the per-run Wilcoxon test as primary within this secondary F1 layer, after the story-level results were inspected. The twenty tests were not adjusted for multiple comparisons. A Bonferroni correction would retain three. These findings do not establish recall equivalence, and repeated generations cannot compensate for limited story diversity.”

**Sources:** EP §7.2–7.3; §4.4; §12.

---

**M12 — The probe asks for details that generic security advice cannot specify**  
**60 seconds · 11:10–12:10**

**Purpose:** Explain the focused test and its operational definition.

**Exact on-slide content:**

> Mastodon probe  
> 5 author-written stories · 2 models · N = 5 paired runs
>
> Count distinct identifiers from a fixed 19-term vocabulary  
> Exclude terms already present in the story prompts
>
> Eligibility example  
> `followers_synchronization`: supplied in story  
> `/api/v1/follows/synchronize`: documentation detail
>
> “Docs-only” does not prove absence from training data

**Visual:** A subtraction diagram: candidate vocabulary, prompt terms removed, remaining eligible identifiers. Label the endpoint example as an eligibility illustration, not an observed output.

**Speaker notes:**

“I then changed the evaluation question. These stories require configuration or interface details from Mastodon’s documentation. The analysis counts identifiers from a fixed vocabulary and removes identifiers already supplied in the story prompts.

“That subtraction matters because some stories name their headline setting. Repeating it earns no credit. The term ‘docs-only’ describes this operational rule. It does not establish that the model never encountered the identifier during training. These are also author-written cases, so they are a targeted probe rather than a representative sample.”

**Sources:** EP §8.1–8.2; §8.6; §4.3.

---

**M13 — Documentation increased identifier use in the Mastodon probe**  
**90 seconds · 12:10–13:40**

**Purpose:** Present the strongest surviving empirical finding with its denominator.

**Exact on-slide content:**

> Mean distinct eligible identifiers per run  
> Union across the 5 stories; mean across 5 runs

| Model | No documentation | RAG |
|---|---:|---:|
| qwen3 | 0.0 | 7.2 |
| qwen3.6 | 0.2 | 6.6 |

> First-run illustration only:  
> qwen3: 0 → 5  
> qwen3.6: 0 → 7
>
> Identifier presence measured; correctness remains unvalidated

**Visual:** Two horizontal dumbbells, common axis zero to eight. Baseline uses hollow slate markers; RAG uses solid teal markers. Direct-label every value. The first-run counts sit in a smaller, explicitly labelled inset. No invented uncertainty bars.

**Speaker key points:** Use all-run means as the headline; define aggregation; retain the small nonzero baseline; distinguish presence from correctness and generalisation.

**Full speaker script:** Supplied below.

**Sources:** EP §8.3–8.6.

---

**M14 — Extract-then-cite tests whether retrieved details reach the requirements**  
**60 seconds · 13:40–14:40**

**Purpose:** Motivate the controlled intervention and disclose its history.

**Exact on-slide content:**

> One login-story diagnostic:  
> 24 project tokens retrieved; approximately 8 cited
>
> Retrieved passages → extract tokens → retain verbatim tokens → generate requirements
>
> Superseded pilot: prompt leakage + baseline drift  
> Repaired variant requires controlled validation

**Visual:** A simple pipeline. The provenance filter is a gate labelled “Present in retrieved text?” The diagnostic is a small annotation, not a general utilisation estimate.

**Speaker notes:**

“One inspected login story suggested an additional bottleneck. Retrieval supplied twenty-four project tokens, while the generator cited approximately eight. This motivates an extraction step that identifies project terms before requirement generation.

“The May pilot of this variant is superseded. Its prompts leaked answer vocabulary, and its baseline had drifted. I do not report its claimed improvement. The repaired implementation removes that leakage, restores prompt parity and drops extracted tokens absent from the retrieved text. Study 2 evaluates that additional workflow under controlled conditions.”

**Sources:** EP §8.5; §9.1–9.4. This is the deck’s sole treatment of the superseded pilot; show no lift values.

---

**M15 — Study 2 holds retrieved passages fixed for its primary contrast**  
**75 seconds · 14:40–15:55**

**Purpose:** Explain what the validation study adds.

**Exact on-slide content:**

> Pre-registered design; results pending
>
> 3 projects × 5 stories  
> qwen3.8:27b and gemma4:26b  
> N = 3 repeated runs

| Arm | Information supplied |
|---|---|
| A | No project documents |
| B | Frozen retrieved passages |
| C | Same passages + token extraction |
| D | Whole documentation corpus, where it fits |

> Primary: C − B  
> Secondary: B − A; D − B  
> Keycloak D: skipped
>
> Fact sheets hidden from generators  
> Newly drafted story sets require review and freeze

**Visual:** B and C branch from the same frozen-context box. A bypasses it. D receives a whole-corpus box. Keep the primary contrast visually dominant.

**Speaker notes:**

“Study 2 separates access to documentation from the additional extraction workflow. B and C receive identical frozen passages. Their contrast is primary. B against A asks whether documentation helps at all. D compares the retrieval strategy with supplying the whole documentation corpus where it fits.

“The study uses three projects, two current models and three repeated runs. Fact sheets are prepared before generation and withheld from the models. At this evidence snapshot, the newly drafted story sets still require review and freezing. I am presenting the registered design, not completed results.”

**Sources:** EP §10.1–10.3.

---

**M16 — Study 2’s registered contrasts will be reported in either direction**  
**60 seconds · 15:55–16:55**

**Purpose:** Reserve results without implying success or manufacturing values.

**Exact on-slide content:**

> PRIMARY OUTCOME: fraction of requirements citing an eligible identifier  
> pp = percentage points  
> RESULTS PENDING

| Project / model | C − B: primary | B − A | D − B |
|---|---|---|---|
| Mastodon / qwen3.8 | `[__ pp]` | `[__ pp]` | `[__ pp]` |
| Mastodon / gemma4 | `[__ pp]` | `[__ pp]` | `[__ pp]` |
| Keycloak / qwen3.8 | `[__ pp]` | `[__ pp]` | Skipped |
| Keycloak / gemma4 | `[__ pp]` | `[__ pp]` | Skipped |
| Bitwarden / qwen3.8 | `[__ pp]` | `[__ pp]` | `[__ pp]` |

Add the sixth row:

| Bitwarden / gemma4 | `[__ pp]` | `[__ pp]` | `[__ pp]` |

> Paired by story; no pooling across models  
> Effect sizes, paired counts and p-values accompany the differences

**Visual:** One table with six rows. Placeholders are grey outlined fields, never zero-length bars.

**Speaker notes:**

“These are deliberately empty result fields. The primary outcome is the fraction of requirements containing an eligible fact-sheet identifier after subtracting terms supplied elsewhere in the prompt. The analysis compares stories within each project and model.

“I will report differences, paired effect sizes and the test results together. A null C-minus-B result would mean this study has not established an added benefit from extraction. A negative result would be reported directly. Neither outcome erases the separate question of whether document access changes identifier use.”

**Sources:** EP §10.2; §10.4.

---

**M17 — Human review must determine whether identifiers are used correctly**  
**50 seconds · 16:55–17:45**

**Purpose:** Separate automated attribution from semantic correctness.

**Exact on-slide content:**

> Planned blinded review: 60 requirements  
> Two reviewers planned
>
> Supported and correct  
> Generic but correct  
> Unsupported or wrong
>
> Per-arm label rates: `[pending]`  
> Cohen’s κ: `[pending]`
>
> κ measures reviewer agreement beyond chance  
> One reviewer only: report κ as unavailable

**Visual:** Three labelled rows with empty A/B/C/D rate fields. Place reviewer count and κ beside the table. Avoid green “correctness” graphics before results exist.

**Speaker notes:**

“A real identifier can still be used incorrectly. The planned human check addresses that distinction. Reviewers see the story, reference facts and documentation, but are blinded to the arm and model. They classify requirements using these three labels.

“The plan calls for sixty requirements and two reviewers, with agreement reported using Cohen’s kappa. If only one reviewer is available, that limitation must remain visible and kappa cannot be reported. This is a bounded correctness check, not comprehensive expert validation.”

**Sources:** EP §10.2; §10.4; §2.3.

---

**M18 — Specificity has the clearest support; the other questions remain limited**  
**55 seconds · 17:45–18:40**

**Purpose:** Explicitly answer every registered question.

**Exact on-slide content:**

| Question | Answer at this evidence snapshot | Strength |
|---|---|---|
| ΕΕ1: Recall | Comparable recall has not been established | Weak |
| ΕΕ2: False positives and hallucinations | A validated reduction has not been established | Unresolved |
| ΕΕ3: Specificity | Documentation increased identifier use in the Mastodon probe | Strongest, exploratory |

> Study 2 may strengthen or narrow these answers

**Visual:** Reuse M03’s alignment. Use words for strength, not numerical confidence scores or stars.

**Speaker notes:**

“My answer to the first question is limited. The reference-matching experiment does not establish comparable recall, and a nonsignificant result is not an equivalence test.

“For the second question, I cannot claim a validated reduction in false positives or hallucinations. The existing reviews lack human calibration.

“The third question has the clearest support: documentation increased project-identifier use in the Mastodon probe. That remains exploratory evidence about specificity. Correct use and generalisation require the additional validation.”

**Sources:** EP §2.2; §7.3; §8.4; §10.

---

**M19 — The delivered scope is narrower than the registered promises**  
**45 seconds · 18:40–19:25**

**Purpose:** State deviations and authorship without leaving them for hostile questioning.

**Exact on-slide content:**

| Registered promise | Delivered status |
|---|---|
| Threat modelling | Not implemented |
| Hallucination-rate metric | Existing field measures reference non-matches |
| 2–3 expert validators | Not delivered; human check pending |

> George: research decisions, fixes and review  
> Claude: research assistance, notebook and qualitative reads
>
> Further work: independent cases, human correctness validation, threat analysis

**Visual:** Plain disclosure table. Authorship sits in a separate, readable line.

**Speaker notes:**

“These are substantive limits to the delivered scope. The threat-mapping field remains empty. The existing hallucination-rate field is a reference non-match measure, so I do not present it as fabrication. The registered expert validation is also incomplete.

“Claude assisted with the notebook, drafting and qualitative reads. I made the research decisions and engineering corrections and remain responsible for the claims. The next work should prioritise independent cases and human correctness assessment, alongside the unimplemented threat-analysis scope.”

**Sources:** EP §2.3; §4.6; §12.

---

**M20 — The clearest measured value of documentation is project specificity**  
**35 seconds · 19:25–20:00**

**Purpose:** End with the contribution and its boundary, rather than a generic thank-you slide.

**Exact on-slide content:**

> A working local pipeline  
> An auditable evaluation  
> Exploratory evidence of greater project specificity
>
> Improved security correctness remains an open question

**Visual:** Large headline, three short contribution lines, generous whitespace. Retain this slide during questions.

**Speaker notes:**

“I built a local pipeline whose inputs and outputs can be inspected. The evaluation shows why that inspection matters and where documentation changes the generated requirements. The strongest surviving result concerns project specificity in a focused probe. I have kept that claim separate from correctness, which remains open. That is the contribution I defend: a bounded finding supported by evidence that can be examined.”

**Sources:** EP §11; §8.4; §12.

---

**Three complete scripts**

These replace the notes for M06, M09 and M13. Each is comfortably below the speaker-note character limit. Pauses and build instructions belong to the presenter’s delivery cues, not the spoken text.

**M06 — Audit**

“I want to show exactly what the model received.

This sentence appeared in every inspected retrieval: ‘No relevant security documentation found.’

Across one thousand two hundred and seventy-eight inspected queries, the supposed retrieval context was the same forty-one-character fallback. The model still generated requirements. The experiment still produced statistical differences. But the retrieval treatment was absent.

The cause was the similarity threshold. One relevant Keycloak hit scored zero point five eight six. The configured threshold was zero point seven, so the passage was rejected. When every candidate was rejected, the retriever silently returned the fallback.

This means the earlier comparison measured a prompt difference, including that notice, rather than the effect of project documentation.

I withdrew the earlier RAG findings. The directly inspected evidence covers this matrix. The same failure in earlier pilots is inferred from their shared configuration and code path.

The important methodological change was preserving the actual retrieval payload. Aggregate scores had concealed the problem. Inspecting the input exposed it. The next slide shows what I checked after correcting it.”

**Evidence:** EP §5.1–5.7.

**M09 — Evaluation layers**

“Before presenting results, I need to separate what each measurement can answer.

The content judge asks whether a requirement addresses a relevant security concern. The qualitative read examines the actual text. Those are useful checks, but both existing layers use artificial intelligence. Neither supplies independent human correctness validation.

Identifier analysis asks a narrower question: did the output use project terminology that was absent from the story prompt? A real identifier can still appear in an incorrect requirement.

F1 answers another question. Here it combines precision and recall from a semantic matcher against a small reference set.

Consider the username-validation example. Its similarity is zero point eight four. The match threshold is zero point eight five. It therefore receives partial status and no true-positive credit. Additional requirements can also lower measured precision when the reference set has no corresponding entry.

I consequently report F1 as a secondary, phrasing-sensitive signal. I lead with the content evidence and the probe, while keeping their limitations visible. The planned human review addresses the correctness question that those measurements leave open.”

**Evidence:** EP §4.3–4.6; §7.5.

**M13 — Probe**

“This is the most direct surviving evidence for the specificity question.

Each point is a mean across five runs. Within a run, the analysis counts distinct eligible identifiers across all five stories. It is not a count per requirement or per individual story.

For qwen3, the no-documentation mean is zero, compared with seven point two with retrieval. For qwen3.6, the means are zero point two and six point six. I retain that small nonzero baseline because the result is not absolute.

The smaller row shows only the first run: zero versus five, and zero versus seven. Those are illustrations. The main chart uses all runs.

My claim is that document access changed project-identifier use in these cases. This does not establish that every identifier was used correctly. It also does not prove that the models had never encountered these identifiers during training.

The stories were written from one project’s documentation, and the metric uses substring matching. Those are real limitations. Study 2 extends the comparison and adds the human correctness check that this probe lacks.”

**Evidence:** EP §8.1–8.6.

---

**Backup slides**

Backups receive **zero seconds in the main talk**. Suggested response budgets below are for questions.

**B01 — The audit has a concrete reproducer and a bounded recovery claim**  
**Suggested response: 60 seconds**

**Purpose:** Answer distrust, threshold-tuning and residual-default questions.

**Exact content and visual:** Similarity number line with observed candidates **0.586, 0.586, 0.544, 0.544, 0.532**; threshold lines at **0.7** and **0.4**. Below:

> Same query: no chunks at 0.7; five at 0.4  
> Unrelated query remains empty  
> Seven regression tests; end-to-end test excluded from the fast suite  
> Unused constructor default remains 0.7  
> Counted archive: 1,278 queries; design arithmetic: 1,280; gap unexplained

**Speaker points:** The threshold governs retrieval, not F1 matching. It was checked against actual passages; no systematic threshold sweep establishes optimality. State the count discrepancy without inventing an explanation.

**Sources:** EP §5.3; §5.6–5.7; §12; §17.

---

**B02 — The ablation informed implementation but does not establish a stable ranking**  
**Suggested response: 45 seconds**

**Purpose:** Explain the selected configuration and its limitations.

**Exact visual data:** Horizontal bars, “First retrieved chunk judged relevant, out of 40 stories.”

| Configuration | Count |
|---|---:|
| Threshold-fixed baseline | 7 |
| Cross-encoder reranking | 13 |
| No keyword expansion | 14 |
| Lexical + dense retrieval | 15 |
| Document + code retrieval | 18 |

**Exact caveat:**

> Exploratory runs; uncalibrated judge; uneven original corpora  
> Full ranking not repeated after enrichment  
> Frozen configuration retains keyword expansion

**Speaker points:** Do not read small differences as a reliable ranking. Explain why freezing the existing retriever supports the controlled comparison even though better retrieval variants remain plausible.

**Sources:** EP §6.3–6.8; §8.6.

---

**B03 — The matcher’s decisions explain why low F1 is ambiguous**  
**Suggested response: 60 seconds**

**Purpose:** Explain metric mechanics accurately.

**Exact on-slide table:**

| Similarity | Classification | Accounting |
|---|---|---|
| ≥0.85 | Match | True-positive credit |
| 0.70 to <0.85 | Partial | No true-positive credit; consumes reference |
| <0.70 | No match | False-positive count |

> Greedy one-to-one matching  
> Username validation: 0.84, therefore partial  
> `hallucination_rate` = no-match count / generated count

**Visual:** Threshold strip above the table. A separate arrow shows an additional unmatched requirement entering the precision denominator.

**Speaker points:** These are implementation-specific definitions. Explain why the field name does not justify a fabrication claim and why reference incompleteness matters.

**Sources:** EP §3.2; §4.3; §7.5; §12.

---

**B04 — The complete post-audit F1 table supports conditional conclusions**  
**Suggested response: 60 seconds**

**Purpose:** Make every broad-comparison cell available.

**Visual and exact data:** Each cell displays **baseline F1 → RAG F1; per-run p**.

| Project | qwen3 | qwen3.6 | gemma4 | mistral-small3.2 |
|---|---|---|---|---|
| Mastodon | .037 → .070; .004 | .075 → .089; .54 | .031 → .026; .46 | .069 → .079; .70 |
| Keycloak | .077 → .075; .62 | .040 → .052; .90 | .022 → .065; .06 | .047 → .070; .15 |
| Bitwarden | .101 → .027; .00195 | .005 → .036; .125 | .104 → .048; .0098 | .150 → .088; .0039 |
| GitLab | .059 → .024; .004 | .022 → .053; .07 | .000 → .067; .002 | .059 → .035; .06 |
| Mattermost | .021 → .070; .002 | .000 → .030; .016 | .034 → .031; .55 | .049 → .042; .20 |

**Footer:** “Means over N=10 runs; Bitwarden path-fixed; p-values unadjusted; original per-story analysis: 0/20 significant.”

**Speaker points:** Show the requested cell. Explain model-dependent direction, repeated cases and post-hoc promotion of the run axis. Do not rank models by security competence.

**Sources:** EP §7.2–7.4.

---

**B05 — Existing review layers leave correctness and contamination unresolved**  
**Suggested response: 60 seconds**

**Purpose:** Answer judge-validity and probe-validity objections.

**Exact content:**

| Evidence | What remains unresolved |
|---|---|
| Content judge: run_001, 1,636 calls | No human calibration |
| Retrieval calibration worksheet: 30 pairs | Still unlabelled |
| Claude close read: approximately 920 requirements | AI inspection |
| Probe: 19-term substring vocabulary | Presence rather than correct use |
| Public projects and author-written stories | Contamination and selection effects |

> Bitwarden judge archive version is not clearly recorded  
> Renamed-identifier control: planned, optional, no result

**Visual:** Evidence-to-limitation table.

**Speaker points:** The retrieval worksheet does not calibrate the content judge. Familiarity with public documentation is plausible but unproven. Identifier use alone cannot establish correct grounding.

**Sources:** EP §4.6; §7.6–7.8; §8.6; §10.2.

---

**B06 — Study 2 predefines the comparison and preserves its limitations**  
**Suggested response: 60 seconds**

**Purpose:** Explain power, provenance and what the primary contrast isolates.

**Exact content:**

> Primary C − B; secondary B − A and D − B  
> n = 5 paired stories per project and model; N = 3 repeats  
> Exact two-sided minimum p = 0.0625 with five nonzero pairs  
> Report differences, Cohen’s d_z, paired counts and direction  
> No pooling across models; no multiplicity adjustment

> Frozen passages shared by B and C  
> Extractor is the other generator model  
> Model digests and prompt hashes recorded  
> Uniform prompt-only structured-output handling across arms  
> No tuning after the first full run

**Visual:** Paired-story diagram feeding a contrast calculation. Define \(d_z\): mean paired difference divided by its standard deviation.

**Speaker points:** The final pre-registration makes automated citation fraction primary; human review is a separate check. C−B evaluates the added extraction workflow, including its other-model call. It is not a model-independent extraction effect.

**Sources:** EP §10.1–10.2; §10.5.

---

**B07 — The reserved report includes costs, errors and reduced sample sizes**  
**Suggested response: 45 seconds**

**Purpose:** Prevent selective reporting once results exist.

**Exact on-slide reporting template:**

> `[Project]` / `[Model]` — RESULTS PENDING

| Arm | Stories | Requirements citing, mean fraction | Supported, mean distinct | Unsupported | Prompt tokens | Seconds/story |
|---|---|---|---|---|---|---|
| A | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` |
| B | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` |
| C | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` |
| D | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` |

> Each contrast: `[Δ __ pp; d_z __; p __; n __; nonzero __]`  
> Errors `[__]`; reduced N `[__]`; output-format failures `[__]`  
> Human review and secondary judge results reported separately

**Visual:** One reusable report schema. M16 reserves the six project–model summaries. Mark Keycloak D “skipped,” not missing.

**Speaker points:** Use measured prompt tokens and latency. Corpus estimates are not measured costs. No cost advantage is claimed before results exist.

**Sources:** EP §10.1; §10.4.

---

**B08 — The thesis distinguishes implemented work from registered commitments**  
**Suggested response: 60 seconds**

**Purpose:** Support scope, authorship, baseline and standards questions.

**Exact content:**

| Topic | Defensible statement |
|---|---|
| Threat modelling | Schema field exists; outputs leave it empty |
| Expert validation | Registered 2–3 professionals; not completed |
| Hallucination metric | Reference non-match proxy; fabrication unvalidated |
| Dataset | Real project corpora replaced the registered recipe |
| Baseline | Shared generic examples; no project documents |
| Standard version | Schema uses ASVS v4.0 categories; proposal cites v5.0 |
| Authorship | George owns decisions and claims; Claude assisted research |

**Visual:** Plain ledger. No completion percentages.

**Speaker points:** Category mapping does not certify ASVS compliance. Shared examples improve arm parity but do not establish independent exemplar provenance. State limitations without claiming the proposed human check fulfils every registered commitment.

**Sources:** EP §2.3; §3.2; §4.6; §6.4; §15.

---

**Visual identity**

Use the brief’s **16:9, 1920×1080** canvas. These are build specifications.

- **Background:** warm white `#F7F6F2`.
- **Primary text:** deep charcoal `#17252D`.
- **Documentation accent:** teal `#007A78`.
- **Baseline and secondary text:** slate `#697684`.
- **Caveats and pending status:** amber `#B56A12`.
- **Invalidated evidence:** muted red `#A53632`, restricted to explicit invalidation.

Teal means **document access or traceable project detail**, not correctness or statistical success. Negative F1 effects remain neutral ink.

Use **Source Sans 3** for Greek and English prose and **IBM Plex Mono** for identifiers and the fallback string. Both are Google Fonts choices. Suggested sizes are 48–56 px for assertion headlines, 32–38 px for body text, and 20–24 px for source footers. Long registered titles on M01 may use a smaller secondary hierarchy.

Use flat compositions, aligned text and direct chart labels. Prefer editable SVG, meaning Scalable Vector Graphics, with HTML, meaning Hypertext Markup Language, labels where the renderer requires them. Keep the source line separate from the caveat: a limitation affecting interpretation must be readable in the body.

Charts have restrained gridlines and explicit units. Count bars begin at zero. Dumbbells use common scales. Never draw uncertainty intervals without supporting data. Pending results use text placeholders rather than plausible-looking marks.

Build animations reveal evidence in the order George explains it. Avoid decorative motion. The fallback reveal, shared-context branch and prompt-term subtraction are the only sequences needing staged builds.

---

**Anticipated committee questions**

1. **“Your title promises threat modelling. Where is it?”**  
   “It is not implemented. The mapping field remains empty. I explicitly scope it out rather than presenting requirement generation as threat modelling.” **B08.** [EP §2.1]

2. **“Where are the promised hallucination rate and expert validators?”**  
   “They are not delivered as registered. The existing field measures reference non-matches. The planned human check and unsupported-identifier analysis address narrower questions.” **B03, B08.** [EP §2.3; §10.2]

3. **“Why trust anything after the retrieval audit?”**  
   “Because the specific failure has inspectable recovery evidence: actual passages, negative-query checks, regression tests and archived context. That supports a bounded recovery claim, not an assertion that no defects remain.” **B01.** [EP §5.6–5.7]

4. **“Was lowering the threshold tuning until RAG helped?”**  
   “The change restored passage retrieval and was checked against retrieved content. It did not change the F1 threshold. There was no systematic sweep establishing optimality.” **B01.** [EP §5.3; §5.6–5.7]

5. **“Is the faulty default really gone?”**  
   “No. Experimental paths use 0.4, but an unused constructor default remains 0.7. The deck states that residual issue.” **B01.** [EP §3.5]

6. **“Why promote the per-run test after the original test was null?”**  
   “That was a reporting decision made after inspection, and it is a limitation. I disclose both axes, keep F1 secondary, and avoid treating repeated runs as new cases.” **B04.** [EP §4.4; §12]

7. **“Are eight stories per project enough?”**  
   “They support an exploratory comparison, not broad generalisation. Repeating them reduces neither selection bias nor the lack of case diversity.” **B04.** [EP §4.2; §12]

8. **“What about multiple comparisons?”**  
   “The twenty per-run tests were unadjusted. Eight cross the unadjusted threshold; three would remain under Bonferroni correction. I report that explicitly.” **B04.** [EP §7.3]

9. **“Who calibrated the judge?”**  
   “No human calibration exists for the content judge. The separate retrieval-calibration worksheet remains unlabelled and would not calibrate content correctness.” **B05.** [EP §4.6]

10. **“Who performed the manual read?”**  
    “Claude performed the qualitative read. I label it AI inspection and do not count it as human validation.” **B05, B08.** [EP §7.7]

11. **“Could the models already know these public projects?”**  
    “Yes. Training familiarity is a plausible explanation, not an established finding. The probe tests observed identifier use; it does not prove the absence of memorised knowledge.” **B05.** [EP §7.8; §8.4]

12. **“Did your prompts supply the answers?”**  
    “The original probe subtracts terms present in story prompts. Study 2 extends subtraction to the full non-documentation prompt. That addresses prompt echo, while correctness remains a separate question.” **B05, B06.** [EP §8.1; §10.2]

13. **“You and your assistant wrote the cases and judged the work. Isn’t that circular?”**  
    “It creates selection and interpretation risks. I disclose the authorship, use predetermined fact sheets in Study 2, and retain independent case construction and broader human review as necessary further work.” **B05, B08.** [EP §8.6; §12]

14. **“What does Study 2 add beyond another favourable probe?”**  
    “It predefines outcomes and contrasts, adds projects, freezes passages shared by B and C, records provenance, and plans blinded correctness review. Its primary extraction contrast is open to a null result.” **B06.** [EP §10.1–10.2]

15. **“With five stories per cell, can Study 2 establish significance?”**  
    “An exact two-sided test with five nonzero pairs has a minimum p of 0.0625. This limited design therefore emphasises differences, effect sizes and consistency, while reporting the test honestly.” **B06.** [EP §10.2]

16. **“Why retrieve when the entire corpus fits?”**  
    “Arm D tests that strategy for Mastodon and Bitwarden. Keycloak exceeds the configured budget and is skipped. The comparison includes measured token use and latency.” **B07.** [EP §10.1–10.2]

17. **“What if C is no better than B?”**  
    “Then this study has not established a benefit from the extra extraction workflow. I retain that result. It does not decide the separate B-versus-A documentation contrast.” **B06, B07.** [EP §10.2]

18. **“Can November results be compared directly with May?”**  
    “No. Models and runtime handling changed. Study 2 uses within-model contrasts, pinned provenance and consistent handling across arms; it is not a temporal performance comparison.” **B06.** [EP §10.1; §10.5]

19. **“Is this really a zero-shot baseline?”**  
    “No. It includes generic examples shared with the retrieval arm. ‘No-documentation baseline’ accurately describes the comparison.” **B08.** [EP §7.8]

20. **“Does an ASVS category mean the requirement complies with ASVS?”**  
    “No. It is a category mapping. The schema uses the earlier category version while the proposal cites a later standard version; neither fact supplies independent compliance validation.” **B08.** [EP §3.2; §15]

---

**Risks and how the talk pre-empts them**

| Risk | Prevention |
|---|---|
| The audit consumes the defence | Confine the main account to M06–M07; move reproduction details to B01 |
| The audience hears “more identifiers” as “better security” | Put the correctness boundary on M09, M13 and M17 |
| Relevance scores sound like validated accuracy | State judge identity, first-run scope and lack of calibration beside the scores |
| The statistical axis change looks concealed | Disclose it on M11, with the original result and multiplicity caveat |
| Pending results become implied findings | Use visibly empty fields; never plot blanks as zero |
| A null Study 2 result breaks the ending | M20 depends only on established work and the exploratory probe |
| Scope omissions appear only under questioning | State threat-modelling scope on M03 and the remaining commitments on M19 |
| Small-sample evidence becomes a universal claim | Keep the project, case construction and measured outcome attached to the probe |
| The presentation runs long | Shorten M08’s ablation explanation and M14’s diagnostic; preserve M18–M20 |
| Acronyms obscure the argument | Expand them on first use; prefer “reference requirements,” “document search” and “human review” thereafter |

When completed Study 2 results become available, replace placeholders only from the frozen analysis and separate review outputs. Keep the contrasts and denominators unchanged. If human review is incomplete, preserve “pending.” If reviewer agreement is unavailable, explain why rather than substituting another metric.

---

**The signature moment**

The memorable sequence is **M06 followed later by M13**.

First, the committee sees the exact sentence that every inspected “retrieval” supplied. The repetition count makes the missing treatment tangible. The speaker then explains the recovery evidence.

Later, the committee sees actual project-identifier use change under document access, with the metric and its limits stated clearly.

The connection is the defence’s central methodological lesson: a result becomes interpretable when the supplied information, the generated output and the measurement can all be inspected. [EP §5.8; §8.3–8.4]