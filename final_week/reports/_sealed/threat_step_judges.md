
================================================================================
## JUDGE:SECURITY_METHODOLOGIST

DESIGN: 1. Threat agent mapping (registered item) on stored Study 2 generations, with a rated sample and rat… | score 7
 STRENGTHS:
  - It builds the one registered bullet ('threat category mapping') and fills the existing ThreatAgentMapping schema. It follows the supervisor's own words: agents, attack vector, capability, relevance, and an add-on that can feed risk assessment.
  - The name is honest. It bans 'threat model', 'likelihood' and 'risk assessment', and it lists what a full threat model needs.
  - It uses closed lists from recognised sources (a reduced NIST SP 800-30 Rev. 1 Appendix D list of threat sources, and the CVSS attack vector values; both to be verified). An 'other' value makes taxonomy misfit measurable.
  - Its checks can fail. The between-story floor B (W minus B) detects the most likely failure, one generic list for every story, with no rater. A fixed generic table in the blind sample is a real counterfactual: the model must beat a checklist.
  - There are no silent defaults. A strict validator replaces the registered parser, which hides bad values as 'unknown', 'intermediate' and 3.
  - Every outcome has a sentence written before the run, the negative ones included.
  - It is the cheapest design: 120 calls, 0.8 machine hours, 2.9 author hours. It needs no src change and no ingestion.
 WEAKNESSES:
  - Outcome true by construction: the threat call sees the requirement titles and must return requirement_ids. The link from threat to requirement is then made by the same call, and the agents can simply echo the requirements. This repeats a known fault.
  - It has no system representation, so the result is a list of labels with one-phrase techniques. A risk-assessment professor will see it as an input to a threat model, not an analysis.
  - The capability field merges CVSS attack complexity with NIST adversary capability. The relevance rank is an uncalibrated ordinal guess. Neither is validated, and they are the values the supervisor cared about most.
  - CVSS Attack Vector describes how a vulnerability is reached, not a property of an agent. Borrowing its values needs a sentence of caveat.
  - The T0 against TD contrast adds a new post-hoc RAG claim that the thesis does not need. It also increases what an examiner can attack.
  - The generic baseline table is written by the AI. If the AI writes it after it sees outputs, or makes it weak on purpose, the comparison is rigged.
  - Plan row 14 says Gemini 4 Argon and GPT are raters 'for the review, and nothing else'. Their use here needs the author's explicit approval.
  - The thresholds (0.60, 0.80, 0.20) are conventions, and with 72 entries in 9 stories only gross failures show.
 FATAL:

DESIGN: 2. Story-level STRIDE threat lists linked to requirements (traceability step) | score 6
 STRENGTHS:
  - Best anti-circularity design: the threat call never sees the requirements, a separate link call does. It adds a wrong-story control and sentinel pairs, so a linker that says yes to everything is caught.
  - It has a quote check (word-for-word grounding) and a cross-story stability baseline. Both are checks that can fail.
  - The traceability table (threats with no requirement, requirements with no threat) is useful to an engineer who writes requirements.
  - The N and D conditions keep the same instruction text and change only the documents. This avoids the Study 2b confound.
 WEAKNESSES:
  - STRIDE letters per story, with no data flow diagram, is the weak per-requirement classification that the design itself cites as a warning (Pourhanifeh et al. 2026). The 'system view' of a few assets and entry points is thin, so a professor will call the STRIDE…
  - It is the heaviest design: 270 calls and 3.1 author hours, including learning STRIDE. It uses about 2.7 of the 6 buffer hours, so a failed drill has less room.
  - Capability and relevance are carried along but never checked, so the supervisor's risk-assessment use is not served.
  - The D-list linking is inflated by passages shared with arm B, so a secondary number has a known bias.
  - The STRIDE definitions are not in the verified file, and Shostack's publisher page does not mention STRIDE. A core term rests on 'to be verified'.
 FATAL:

DESIGN: 3. Mastodon one-system threat model: curated DFD, STRIDE per element, checked trace to stored requir… | score 4
 STRENGTHS:
  - It is the only design with a system representation, threats per element and a link to responses, so it is the only one that comes near the Manifesto and OWASP sense of 'threat model'.
  - The judge comes from the other family, so a model never judges its own requirements. It also has a cosine baseline and missed-link pairs.
  - Mastodon has no hand-written threat block, so there is no Keycloak-style answer key.
  - It has a mechanical STRIDE-per-element template as a baseline, so 'the model only restated STRIDE' can be detected.
 WEAKNESSES:
  - It covers one project and 5 stories. The 30 threats and 30 links are labelled by one human, which gives an interval of about plus or minus 17 points.
  - The design moves away from what the supervisor asked for. The agents and capability arrive only as a roll-up of unvalidated guesses.
  - Learning to defend DFD, trust boundaries and STRIDE per element in less than 1 hour is not realistic for a junior engineer who faces a security professor.
  - The models know Mastodon from training, so a threat can come from memory and not from the docs. The quote check cannot separate the two.
 FATAL:
  - The central artefact of a threat model, the system representation, is drafted by AI from docs that have no architecture page. A junior author checks it in 45 minutes and no one else validates it. The thesis would then call 'threat model' something whose foundation is neither the author's work nor checked. This is the same class …
  - The name 'lightweight threat model' invites a full threat-model examination: trust-boundary choices, completeness, asset value. The author cannot defend that in this week within 3.5 hours.

DESIGN: 4. CAPEC-grounded attack-pattern mapping with misuse cases linked to requirements (Z versus R) | score 5
 STRENGTHS:
  - The taxonomy comes from a recognised public catalogue. Capability and likelihood come from a catalogue lookup, not from the model, so the model invents no risk values.
  - An invalid CAPEC id is a hard check that can fail, and the misuse-case format has a real lineage in requirements work (Sindre and Opdahl 2005; McDermott and Fox 1999).
  - It excludes all system contexts, so the Keycloak confound disappears.
 WEAKNESSES:
  - Z and R differ in more than one thing. R gets a list of 10 candidates and must choose from it, while Z must recall ids from memory. 'in_candidates' and id validity are close to true by construction in R. This repeats the arm-confound fault that Study 2b exists…
  - The requirement links come from the same call that writes the entries, so coverage is built in.
  - CAPEC skills and likelihood are catalogue-level, not tuned to an organisation, and many patterns lack those fields. The supervisor's 'tuned to the organisation' point is lost.
  - It needs a new external download and a new embedding index. The catalogue version, its licence and its field coverage are unverified, and the Last-Modified date (2023) looks old. This adds build risk at 7.7 of 8 AI hours.
  - Literature in the file (Alam et al. 2024) reports weak id mapping for small models, so the likely result is an id-hallucination finding, not a threat artefact.
  - It introduces a second RAG pipeline that the examiner can question, outside the registered research questions.
 FATAL:

RULING: Choose Design 1, the threat agent mapping (registered item). Add two parts of Design 2 that remove its construction fault. It is the only form that matches the registered bullet, the existing schema and the supervisor's own request, and it stays inside every limit. A security professor will accept it as an input to a threat model, but only under its honest name. Its checks can fail on their own. The between-story floor detects a generic list with no rater, and the blind rating against a fixed generic table tests whether the model beats a checklist. Design 3 is the only design that would earn the word 'threat model', but its system representation is AI-made and not validated, and the author cannot defend it this week. That is worse than an honest smaller claim. Design 2 has the best control logic, but per-story STRIDE with no DFD is labels with more cost. Design 4 repeats the arm confound. Final shape: 15 stories x 2 models x 3 repeats of a threat call that does NOT see the requirements (90 calls). Then one link call per story on run 1, by the model of the other family (30 calls), plus 15 wrong-story control link calls. Total 135 calls, about 0.8 to 1.0 machine hours, about 7.5 to 8.0 AI build hours, about 3.0 author hours.

CHANGES TO THE WINNER:
 - Remove the requirement list from the threat call. The threat call gets only the story, the acceptance criteria, the system context (Keycloak threat_model and known_vulnerabilities removed in memory) and the frozen passages. It returns no requirement_ids. Reason: if the call sees the requirements, the agents can echo them and the links are true by construction.
 - Add a separate link call (from Design 2). It runs on run 1 only. It receives the threat entries and the arm B run 1 requirements (id, title, description) of the same story. The model of the other family does the linking: qwen links the entries for gemma's requirements and gemma links the entries for qwen's. Add 15 control calls that link requirements to the entries of another story of the same project. FAIL if the control link rate is more than half the true link rate. Report Keycloak alone, because its Study 2 requirement prompts contained the threat bl…
 - Drop arm T0 and the documents-against-no-documents contrast. It is a new post-hoc RAG claim outside RQ1 to RQ3, and it adds attack surface. Use the freed calls and build time for the link step. If an examiner asks whether RAG helps threat mapping, the answer is: not measured, future work.
 - Change the rated sample to 8 entries per story for 9 stories (72 in all): 3 from qwen, 3 from gemma, 1 from the fixed generic table and 1 real entry from another story of the same project (a sentinel). If the sentinel entries are rated S about as often as the true entries, the specificity claim fails. That gives a human version of the W minus B check.
 - Fix the generic baseline table before the run. It has 6 rows from the reduced NIST list, it is project-neutral, a model of a different family from the generators drafts it, and the author approves it. Commit it and record its hash in the lab notebook note before any output exists.
 - Rate the links in pass 2 on about 30 pairs (24 true, 6 control). Hide the arm, the model and which pairs are controls. Use the labels Y, P and N. Pass needs Y+P of at least 0.60 on true pairs and at most 0.20 on control pairs.
 - Wording. Call the field 'model-assigned capability level (three levels)'. Do not claim a mapping to the five levels of NIST SP 800-30 Table D-3 unless a second model verifies the source. Call attack_vector the 'access route (values borrowed from the CVSS Attack Vector metric)', and state that CVSS AV describes the path to a vulnerability, not a property of an agent. Call relevance_ranking the 'relevance rank (ordinal, uncalibrated, not a likelihood)'.
 - Validation must stop loudly. A wrong top-level key, a wrong enum value, a rank outside 1 to 5 or an unknown id is an invalid entry. Count each one in the manifest and never fill it with a default. The script also fails if Keycloak's threat_model text appears in any prompt it builds (unit test plus a runtime assert).
 - The AI raters (Gemini 4 Argon, GPT) are used only if the author approves it in the decision table, because plan row 14 limits them to the review. Without that approval, the thesis reports one human rater and says so. In either case the author rates first, commits his labels and records their hash. Report Gemma rows and Qwen rows apart.
 - The per-project roll-up is called an 'agent profile draft for analyst review'. It has no likelihood, no risk score and no aggregate rank beyond medians.
 - The note in the lab notebook also states the worst case in advance: 'generic list, not better than a checklist'. It says that this result will be reported in section 6.7 with the same prominence as a pass.

TITLE ADVICE: Keep the registered title on the cover until a change is approved. Do not plan around the supervisor's answer. In the text, say once and plainly that the thesis supports the threat-modelling part of the title in a partial form: a threat agent mapping step, not a threat model in the sense of Shostack 2014, the Threat Modeling Manifesto and the OWASP Threat Modeling Cheat Sheet. The handover e-mail should no longer propose dropping the topic. It should offer 'Automated Generation of Security Requirements and Threat Agent Mapping using RAG and LLMs in the SSDLC' as the title that names what was delivered, and leave the decision with the supervisor. Change Decision row 2 to: 'threat agent mapping built and checked on a small scale; a full threat model not built'. The registered-against-delivered table gets the row 'threat category mapping: delivered as threat agent mapping, exploratory, post hoc'.

WHAT TO CUT:
 - Arm T0 and the descriptive documents contrast for threats (cut from the design, not deferred).
 - Cut-list item 1, Demo C, moves first (about 0.5 h back).
 - Cut-list item 2, the human pass over the list of invented-looking names, moves first (about 0.5 h back).
 - Day 3 research block: the fourth paper becomes an AI summary (0.5 h back).
 - Talk: 90 seconds of Study 2b detail make room for one threat slide. One backup slide holds the numbers. No live threat demo: an offline printout of one stored mapping table answers 'show me a threat model'.
 - Any NIST five-level mapping claim, any likelihood or risk wording, and any second RAG pipeline (for example CAPEC retrieval).
 - The remaining author time (about 1.4 h) comes from the 6 h buffer. A failed drill keeps first claim on what is left of the buffer.

KEEP STUDY 2B: Yes, Study 2b stays, and it runs first. It answers a confound inside the registered research questions: did the gain come from the documents or from the instruction to use them? The threat step sits outside RQ1 to RQ3 and must never replace Study 2b or delay it. The threat run chains after Study 2b ends, on Day 2 night, and it must end before Day 3 22:00. If Study 2b slips so far that the threat run cannot finish before the freeze, the threat run is dropped by a dated 'not run' line in the notebook, and Decision row 2 goes back to the scope-out wording.

CONDITIONS BEFORE THE RUN:
 - Lab notebook section 17 is committed before the first call. It holds what is generated, the taxonomy with sources, the seed, every threshold, every outcome sentence including the worst case, and the 'what a full threat model needs' list. The author has read and approved it.
 - The prompts in data/threat_prompts/ (outside the data/winning_prompts* glob) and the generic baseline table are committed and their sha256 is in the note. The prompt examples use only fictitious tokens.
 - The hash list of all registered Study 2 files and prompts is taken before the run, and taken again after it, with no change.
 - The Study 2b manifest says complete. No other experiment script is running. The new script imports no ingestion code and never opens data/vectordb.
 - All 485 existing tests plus the new test_threat_mapping_step.py pass, and test_prompt_leakage.py passes. The new tests cover: wrong key, wrong enum, rank 0 and 6, unknown id, the Keycloak block stripped, no requirement text in the threat prompt, round trip into ThreatAgentMapping, and no write outside study2_threat/.
 - A smoke test of 4 calls (1 story per model) goes to a scratch folder and parses under the strict validator. No one reads the content beyond the keys.
 - The NIST SP 800-30 Rev. 1 Appendix D and CVSS v3.1 Attack Vector sources are opened by a second model, or the note uses the fallback wording 'adapted from common practice' and names no standard.
 - The author records his decision on whether the AI raters may rate threats (plan row 14).
 - The run order is: threat calls run 1, 2, 3 for qwen, then for gemma, then the cross-family link and control calls. The hard stop is 2 hours, and the run must finish before Day 3 22:00. A cut by the time cap is reported as a cut.

ABSTRACT SENTENCE: As an exploratory addition made after the main results, the tool also maps each user story to threat-agent categories adapted from NIST SP 800-30, to access routes and to a model-assigned capability level and relevance rank; on 15 stories and two local models these mappings were [stable / not stable] across repeats and [more / not more] specific than a fixed generic table in a blinded rating of 72 entries, but they are a threat agent mapping, not a threat model, and were not validated against real attacks.

================================================================================
## JUDGE:EXAMINER_MANAGER

DESIGN: 1. Threat agent mapping (registered item) as a second step on stored Study 2 generations, with a rat… | score 8
 STRENGTHS:
  - It builds the registered bullet 'Υλοποίηση threat category mapping' as written. It fills the ThreatAgentMapping schema that already exists, so the author can say 'the plan promised this, the code had the empty field, now it is filled and checked'.
  - It follows the supervisor's own words from the first meeting: threat agents, an attack vector, a capability level and a relevance, as an add-on that a risk method can read. A professor of risk assessment knows these words as his own idea.
  - A junior engineer can explain it in two minutes: 'For each story, the model picks who attacks, by which route, with what skill, and how relevant it is, from closed lists, and links each entry to the requirements.'
  - Its evaluation does not depend only on raters. Structure, stability between repeats (W), a between-story floor (B) and cross-model agreement need no rater. The fixed generic table in the rated sample answers the hard question 'what does the model add over a ch…
  - It is the cheapest design: 120 calls, about 0.8 machine hours, no src change, no ingestion, a new folder outside the data/winning_prompts* leakage glob.
  - It handles the Keycloak confound (it strips the hand-written threat_model block in memory and reports Keycloak alone).
  - Every outcome has a sentence written before the run, and the name 'threat agent mapping' is honest under every outcome.
 WEAKNESSES:
  - It is not a threat model by the Shostack, Manifesto and OWASP definition: there is no system representation, no per-element analysis, no response design and no validation. The title word is earned only in part.
  - Rating 72 entries plus 48 link judgements in 1.0 h is tight (about 30 s per decision). Pass 2 (links) is the first item to overrun.
  - It uses Gemini 4 Argon and GPT as raters for a second task. Plan section 14 says they rate the review 'and nothing else'. The author must change that row on purpose, or rate alone.
  - The requirement list is in the prompt, so the requirement_ids links are made with the answer in view. Without a check, an examiner can call the links decoration.
  - The per-project roll-up is described as 'the part that could feed a risk-assessment tool'. That framing invites the question 'where is the likelihood?'.
  - The T0 arm (no passages) adds a second, small 'RAG for threats' claim. It costs no author time but it is one more thing to defend.
  - The capability field merges CVSS attack complexity with NIST adversary capability. An examiner can attack that, and the author needs one prepared sentence for it.
  - NIST SP 800-30 and CVSS are not in the verified literature file.
 FATAL:

DESIGN: 2. Story-level STRIDE threat lists linked to requirements (traceability step) | score 6
 STRENGTHS:
  - The threat call never sees the requirements, so overlap is measured, not built in. This is the cleanest design against circularity.
  - The wrong-story linker control and the sentinel pairs are good, cheap checks.
  - The 'threats with no requirement' table gives a visible output (candidate gaps) that an examiner can understand.
  - N and D use the same instruction text, so it does not repeat the instruction confound that Study 2b exists to measure.
 WEAKNESSES:
  - It uses STRIDE labels per story with no data flow diagram. Design 1 itself names this as the weak classification that Pourhanifeh et al. 2026 warns about. A security professor can ask 'STRIDE per element of what?'.
  - 270 calls and two stages give more ways to fail on the night of Day 2.
  - The author must learn STRIDE and traceability on top of the plan, and STRIDE definitions are not in the verified file.
  - It moves away from what the supervisor asked for. The agent and capability fields become side fields on each threat, not the main output.
  - Its own estimate takes about 2.7 of the 6 buffer hours, and the plan's honest note says that the buffer is already needed for code and statistics drills.
  - Embedding-based matching at 0.70 borrows an uncalibrated threshold from F1 matching. That is one more number to defend.
 FATAL:

DESIGN: 3. Mastodon one-system threat model: curated DFD, STRIDE-per-element threats and a checked trace | score 5
 STRENGTHS:
  - It is the only design that has a system representation, per-element threats and a link to responses. On paper it earns the words 'threat model' best.
  - The quote checker on the DFD is a good honest device.
  - Mastodon has no hand-written threat block, so it has no Keycloak-type confound.
  - A cross-family judge for the links and a mechanical STRIDE template baseline are sound ideas.
 WEAKNESSES:
  - The DFD is drafted by AI from documents that have no architecture page. The author reviews 28 items in 0.75 h, and no architect checks it. The whole 'threat model' claim rests on the weakest artefact.
  - It covers one system and 5 stories. Its 30 plus 30 labels can catch only gross failure (plus or minus 17 points).
  - It drifts from the supervisor's request (agents and capability from requirements). The agent layer becomes a thin roll-up.
  - It adds the most new concepts for a junior to defend in one week: DFD notation, trust boundaries, the STRIDE-per-element table and link strength.
  - It needs a Day 2 18:00 DFD approval gate. That gate sits on top of Module 2, the Word block and the Study 2b read.
  - Its AI build estimate of 7.5 h must also cover drafting and quote-checking the DFD, so it will probably overrun the 8 h cap.
 FATAL:
  - It makes the claim 'a lightweight one-system threat model'. That claim invites the examiner to judge it as a threat model, and the system representation was made by AI and checked by a junior in 45 minutes. One question, 'who validated this DFD, and is it Mastodon or the model's memory of Mastodon?', removes the claim that justi…

DESIGN: 4. CAPEC-grounded attack-pattern mapping with misuse cases linked to requirements (Z versus R) | score 4
 STRENGTHS:
  - Capability and likelihood come from a public catalogue by lookup, not from model guesses. This is the one design where these values do not rest on model opinion.
  - The misuse-case format ties to verified sources (Sindre and Opdahl 2005, McDermott and Fox 1999).
  - An id-validity check against the catalogue gives a hard, rater-free measure of invented ids.
 WEAKNESSES:
  - It downloads a new external knowledge base on a pinned version that is not verified. The Last-Modified date looked old in the spot-check. CAPEC is not in the verified literature file.
  - It builds a new embedding index. That is a new ingestion path in the final week, with its own risks, even outside data/vectordb.
  - Z against R is a second RAG experiment with a new corpus. It reopens the main thesis question on new ground, after the results are known, and it competes with Study 2b for attention.
  - Many CAPEC patterns may lack Skills_Required, Likelihood_Of_Attack and Typical_Severity, so the 'catalogue capability' may be mostly empty.
  - CAPEC likelihood is catalogue-level and not tuned to an organisation. The supervisor asked for organisation-tuned agents.
  - Its AI build estimate is 7.7 of 8 h, the highest of the four, so it has no room for a slip.
  - The literature it cites (Alam et al. 2024) shows that small models map ids poorly, which predicts a weak result on the main measure.
 FATAL:
  - It adds a new corpus, a new index and a second RAG contrast in the final week, and it depends on a source that is not verified. For a junior author who must defend everything orally, this is a new study, not the smallest honest form of the registered item.

RULING: Choose Design 1, the threat agent mapping, shrunk a little, and borrow one control from Design 2. It is the smallest form that answers the registered bullet, uses the schema that already exists, and follows the supervisor's own words (agents, vector, capability, relevance). The author can explain it in two minutes. Under questioning, the honest answer is always the same: "This is a threat agent mapping, not a threat model, and here is what a full model would need." Designs 3 and 4 claim more and are harder to defend. Design 3 rests the word "threat model" on an AI-drafted DFD. Design 4 opens a new corpus and a second RAG study. Design 2 is sound but heavier, and its STRIDE-without-DFD labelling is the weak point an examiner will find. From Design 2, take only the wrong-story link control (a rater-free check that the requirement_ids links are not given to everything). Answer to "your title says threat modelling, show me": show one stored mapping table offline, the closed taxonomy and the four checks, then say plainly which of the four Manifesto questions it answers (part of question 2, and question 3 only through the stored requirements). Budget after the changes below: about 2.8 author hours (cap 3.5), about 0.9 machine hours including the control calls (cap 2), about 7.5 AI build hours (cap 8).

CHANGES TO THE WINNER:
 - Add a rater-free link check from Design 2. For 15 stories per model, give the arm B run 1 requirement list of a different story in the same project with the same threat entries, and ask for links again (30 extra short calls, about 5 to 8 machine minutes). Fixed rule: if the link rate with the wrong story is more than half of the rate with the right story, the requirement_ids links are not reported as a result. This answers 'the links were made with the answer in view' without author time.
 - Pass 2 (the 48 link judgements by the author) becomes optional and is the first cut if the rating block reaches 1.0 h. The link control above carries the link claim if pass 2 is cut.
 - Do not use Gemini 4 Argon or GPT as raters for this step unless the author changes plan section 14 in writing (one line in the decisions table) before the note is committed. Default: the author rates alone, and the thesis says 'one human rater' for this step. If the author approves the AI raters, they rate only after his file is committed and hashed, and Gemma and Qwen rows stay separate.
 - Keep the rated sample at 9 stories and 72 entries (6 per story from the models, 2 from the fixed generic table). Write a cut in the note in advance: if Day 3 slips, use 6 stories and 48 entries. Do not change the sample after the run.
 - Rewrite the per-project roll-up as 'a descriptive agent profile for each project'. Remove every phrase that says it 'feeds' a risk assessment. The thesis says that a risk method would need expert-set values and a likelihood, and that this tool computes neither.
 - Keep T0 (no passages), but run it last and label it 'descriptive, exploratory, one run'. It is the first machine item dropped at the time cap. Never state a test or a p-value on it.
 - Rename the capability field in the text 'capability level (three levels, a merge of attack complexity and adversary capability)', and put one sentence on this merge in the appendix. Do not claim a mapping to the five NIST levels unless a second model verifies NIST SP 800-30 Rev. 1 Table D-3 on Day 2. If it cannot be verified, the text says 'three levels, the author's convention'.
 - Mark NIST SP 800-30 Rev. 1 (threat sources, Appendix D) and the CVSS attack vector metric (FIRST) as 'to be verified'. A second model opens each source on Day 2. If either fails, the taxonomy is described as 'adapted from common practice' and names no standard.
 - Lab notebook section 17 (section 16 is Study 2b). It is dated, written and committed before the smoke test. It names the seed, the sample, every threshold as a convention set in advance, every outcome sentence, the cut order, and the line 'added in the final week after the main results were known; reported whatever the result'.
 - The safe-wording file gets four new banned terms for this step: 'threat model' (alone), 'threat modelling component', 'likelihood' and 'risk assessment' (as a claim). 'Validated' is banned too. Allowed name: 'threat agent mapping step'.
 - In the run script, raise an error on a wrong top-level key, a value that is not in the closed lists, a rank outside 1 to 5 or an unknown requirement id. Store the raw responses. Never use the registered _parse_threat_mapping for scoring, because it silently fills in defaults.
 - In plan section 2 ('done') and in the registered-against-delivered table: 'threat category mapping: delivered as a threat agent mapping step, checked on a small scale; a full threat model not delivered'. Decision row 2 changes to that text.

TITLE ADVICE: Keep the registered title on the cover. The plan already says so, and the registered bullet is now built. Still offer a change in the one handover e-mail on Day 7, as an option and not a request: "Automated Generation of Security Requirements and Threat Agent Mapping using RAG and LLMs in the SSDLC". Reason: a professor of security and risk assessment knows that a threat agent mapping is not a threat model. Offering the narrower word yourself is safer than having an examiner say that the title is oversold. The thesis must not depend on his answer (feedback rule: no interim contact). Chapter 1 and Chapter 7 state in one paragraph which part of threat modelling was delivered (who attacks and by which route, at story level) and what a full threat model would still need (a system representation such as a data flow diagram with trust boundaries, threats per element, a designed response for each threat, expert validation, and a likelihood or risk step).

WHAT TO CUT:
 - Demo C (the prompt subtraction on one record). It is item 1 on the plan's own cut list. It saves about 0.5 h of the Day 7 demo block and some AI build time.
 - The fourth Day 3 research paper (Goodman 2016, the least central to the defence) becomes a 10-minute AI summary. It saves about 0.5 h on Day 3. Day 3 then has room for the 1.0 h rating block (0.8 h free plus 0.5 h saved), and the Day 3 evening stays rest.
 - Move the 0.3 h read of the rater-free threat results from Day 3 morning to Day 4 morning (1.55 h free), so that Day 3 does not go past 9 h.
 - The remaining author time (Day 2 note read 0.4 h, Day 4 threat questions 0.2 h, Day 5 key-part review 0.4 h, Day 7 mock-exam questions inside the existing 2.5 h block) comes from each day's free hours. The net draw on the 6 h buffer is about 1.8 h. About 4 h of buffer stays for failed drills.
 - Do NOT cut the human pass over the invented-looking names (Day 4, Module 5 part 2). It backs the EE2 hallucination verdict, which is a registered research question. A post-hoc add-on must not weaken a registered verdict.
 - Talk: give the threat slide 90 seconds and take it from the audit story or from Study 2b detail, so the talk stays at about 27 minutes. One slide and one backup slide. No live demo: an offline printout of one stored mapping table answers the mock-exam question 'show me a threat model'.

KEEP STUDY 2B: Yes, Study 2b stays, and it runs first. It tests the instruction-versus-documents confound inside the EE3 verdict, and EE3 is a registered research question. The threat step sits outside RQ1 to RQ3, so it must never displace Study 2b. Order: Study 2b on Day 1 at 22:30. The threat run goes on Day 2 night, after Study 2b is complete and its manifest is written. If Study 2b slips to Day 2 at 22:30, the threat run chains right after it (about 02:15 on Day 3). It must start by 06:00 on Day 3 and end before 22:00 on Day 3. If it cannot start by then, section 17 gets a dated "not run" line, and the thesis goes back to the scope-out wording of decision row 2 as written on 2 November. Do not report the step as a demonstration with no check.

CONDITIONS BEFORE THE RUN:
 - Study 2b is complete, its manifest says complete, and no other script that calls a model or writes the vector store is running.
 - The author's 60 review labels are locked (commit and hash), and the Day 1 key read is done. The new rating sheet for threats shows no model, arm or source, and a second model has checked it for cues.
 - Lab notebook section 17 is committed with the author's approval. It holds the taxonomy, the seed, the sample (9 stories, 72 entries, with the 6-story fallback), every threshold and every outcome sentence, the cut order, and the post-hoc statement.
 - A hash list of every registered Study 2 file (stories, records, manifests, prompts, retrieval_frozen) is saved before the run and checked after the run. They must be unchanged.
 - The new prompt folder is data/threat_prompts (outside the data/winning_prompts* glob). It uses only fictitious example tokens. test_prompt_leakage.py still passes.
 - All 485 tests (452 fast unit and 33 CLI) pass after the build, plus the new test_threat_mapping_step.py. That file tests the strict validator, the removal of the Keycloak threat_model and known_vulnerabilities blocks, that T0 equals TD except for the passage block, the wrong-story control pairing, and a round trip into ThreatAgentMapping.
 - The script has no ingestion import and never opens data/vectordb. It writes only under real_test_cases/study2_threat/. It stops itself after 2 hours, in the order TD runs 1 to 3, then the link control, then T0.
 - The Ollama version and both model digests match the Study 2 manifests, or the difference is written in section 17 before the run.
 - A smoke test of 1 story per model goes into a scratch folder. It checks only that the keys parse. Nobody reads the text.
 - NIST SP 800-30 Rev. 1 and the CVSS attack vector metric were opened by a second model, or the note says that the taxonomy names no standard.
 - If AI raters are used for this step, plan section 14 has been amended by the author in writing first.

ABSTRACT SENTENCE: As an exploratory addition outside the three research questions, the thesis implements the registered threat category mapping as a threat agent mapping step, which assigns each user story agent categories, attack vectors, a capability level and a relevance rank linked to its generated requirements, and reports its structural validity, stability, story specificity and a small blinded plausibility check, without claiming a full threat model or a risk assessment.
