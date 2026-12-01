# Thesis text: sentence-by-sentence pass (1 December 2026)

File: `thesis/Georgopoulos_SecReqGen_Thesis_Paper.docx` and its PDF. Scope: chapters 1 to 8 and appendices A to C. Copy of the Word file before this pass: `Thesis_Paper_before_sentence_pass_2026-12-01.docx` in this folder.

## Coverage

- 270 paragraphs, 1,551 sentences. Each sentence got a verdict from a Sonnet reviewer; a script confirmed that the reviewed sentences rebuild every paragraph exactly.
- 90 sentences were marked for a fix, and 8 more were flagged as odd but left. Two Opus checkers decided each: 48 kept, 27 corrected, 15 dropped (taste, a lost number or hedge, or an actor the thesis does not support), and 7 of the 8 flags fixed.
- A script rejected any change to a number, citation, § or [D] reference, name, negation or hedge; the 11 cases it stopped were checked one by one.
- All remaining en dashes in the body were replaced ("63.0 to 63.3%", "model and product combinations", "key-value").
- Layout unchanged: both abstracts on page 2, Introduction pages 9 to 11, all 100 contents numbers match the 68-page PDF.

## The 81 changed sentences

**§ 1  Introduction**

- Before: It drew another 50 stories from public feature requests across 10 open-source projects to test proposed changes the manuals might cover only in part (§6.8).
- After: Another 50 stories came from public feature requests across 10 open-source projects, to test proposed changes the manuals might cover only in part (§6.8).
- Why: removes 'It drew' (study as actor); table: 'Sonnet screened tracker and forum posts and wrote stories', so a neutral form is right

**§ 1  Introduction**

- Before: The study used 14 stories about features already described in the Mastodon, Keycloak and Bitwarden manuals so reviewers could verify claims about each application (§6.6).
- After: In one comparison, 14 stories concerned features already described in the Mastodon, Keycloak and Bitwarden manuals, so reviewers could verify claims about each application (§6.6).
- Why: AGT fixed; reviewer's 'The 14 stories' is a first mention with a definite article; gate 'about' was a preposition (false alarm)

**§ 1.2  Research questions**

- Before: The list can also omit useful safeguards, so the study separately assessed factual support and the quality of general advice.
- After: The list can also omit useful safeguards, so factual support and the quality of general advice were assessed separately.
- Why: neutral passive; model reviewers did the factual review ('Model reviewers assessed factual support')

**§ 3.3  Comparing outcomes across studies**

- Before: Table 1 compares 6 related studies with SecReqGen.
- After: Table 1 lists 6 related studies and SecReqGen side by side.
- Why: removes a table doing a human action; meaning unchanged

**§ 3.4  Relating the literature to the research questions**

- Before: Section 1.2 asks whether a requirement identifies a relevant part of the software and whether it describes that part accurately.
- After: One research question in Section 1.2 asks whether a requirement identifies a relevant part of the software and whether it describes that part accurately.
- Why: 'the author asks' not needed; a research question asking is literal and neutral

**§ 3.4  Relating the literature to the research questions**

- Before: Section 1.2 also asks how many expected controls a draft covers.
- After: Another research question in Section 1.2 asks how many expected controls a draft covers.
- Why: same neutral form as the paragraph before; matches question 1 'Coverage'

**§ 4  System architecture**

- Before: Figure 4 follows the retrieved passages into requirements and candidate threats and shows the additional checks on the threat path.
- After: Figure 4 shows the path from retrieved passages to requirements and candidate threats, with the additional checks on the threat path.
- Why: 'Figure 4 follows' personifies; 'shows the path' is clearer, same content

**§ 4.1  From a user story to a reviewable requirement**

- Before: It takes a check of the application’s behaviour to establish compliance.
- After: Establishing compliance takes a check of the application’s behaviour.
- Why: removes the dummy 'It' that could be read as the label

**§ 4.1  From a user story to a reviewable requirement**

- Before: Counting it establishes that the model mentioned it.
- After: Counting a listed name establishes that the model mentioned it.
- Why: resolves 'Counting it'

**§ 4.1  From a user story to a reviewable requirement**

- Before: Figure 5 shows why its role matters.
- After: Figure 5 shows why the role given to the named component matters.
- Why: 'the role of a name' is unclear (names have no role); the figure compares the roles drafts give to components ('role assigned to a named component', para 273)

**§ 4.3  Retrieval by meaning and by product vocabulary**

- Before: Figure 7 follows the selected sections into the prompt in their original page order.
- After: Figure 7 shows the selected sections entering the prompt in their original page order.
- Why: 'Figure 7 follows' personifies; meaning unchanged

**§ 4.4  How the generator handles evidence**

- Before: The remaining 5 stories tested the selected instructions against the original prompt, which asked the writer to use product names (§6.6).
- After: On the remaining 5 stories, the selected instructions were tested against the original prompt, which asked the writer to use product names (§6.6).
- Why: reviewer's placement made 'on the remaining 5 stories' attach to 'use product names'; actor stays neutral

**§ 5.1  The research package and the experiment drivers**

- Before: A folder of manuals invokes the word search in Figure 4.
- After: Given a folder of manuals, the package runs the word search in Figure 4.
- Why: 'the package' is the subject of the paragraph's first sentence; matches 'Given a folder of manuals, SecReqGen searches' in para 276

**§ 5.1  The research package and the experiment drivers**

- Before: One supplied page-grouped manual excerpts.
- After: One version supplied page-grouped manual excerpts.
- Why: 'One version' avoids reading 'One' as a numeral; refers to 'both versions'

**§ 5.2  Local and hosted generation**

- Before: The study kept both to check whether the evidence findings held across 2 model families.
- After: Both were kept to check whether the evidence findings held across 2 model families.
- Why: neutral passive; 'Both' clearly points to Qwen 3.8 27B and Gemma 4 26B

**§ 5.2  Local and hosted generation**

- Before: The study moved tuning to hosted inference to shorten turnaround.
- After: Tuning was moved to hosted inference to shorten turnaround.
- Why: neutral passive; no actor is named in the thesis for this decision

**§ 5.2  Local and hosted generation**

- Before: The 14-story and 50-request comparisons therefore held the model and provider fixed within each pair.
- After: In the 14-story and 50-request comparisons, the model and provider were therefore fixed within each pair.
- Why: closer to the original meaning than 'Each pair ... used one fixed model'; passive removes the comparisons as actor

**§ 5.3  Reproducibility and failure detection**

- Before: Matching fingerprints allowed the study to vary the writing instructions while checking that the model received identical evidence (§6.4) [D1] [D3].
- After: Matching fingerprints made it possible to vary the writing instructions while checking that the model received identical evidence (§6.4) [D1] [D3].
- Why: reviewer's 'showed that the model received identical evidence' states a check result the paragraph does not give; keep 'checking'

**§ 5.4  From experiment scripts to a review interface**

- Before: Figure 11 follows a Mattermost requirements run from choosing the story and its manuals to reading the draft.
- After: Figure 11 shows a Mattermost requirements run from choosing the story and its manuals to reading the draft.
- Why: 'Figure 11 follows' personifies; meaning unchanged

**§ 6.1  Projects, stories and reference material**

- Before: A draft could therefore address a real risk that the list omitted.
- After: A proposed requirement could therefore address a real risk that the list omitted.
- Why: 'A draft' could be read as one of the model-drafted reference requirements in the same paragraph; §6.2 heading uses 'proposed requirements'

**§ 6.1  Projects, stories and reference material**

- Before: The study added manuals for GitLab and Mattermost and expanded the Mastodon collection from 2 files to 20.
- After: Manuals were added for GitLab and Mattermost, and the Mastodon collection grew from 2 files to 20.
- Why: neutral passive; facts (GitLab, Mattermost, 2 files to 20) kept

**§ 6.1  Projects, stories and reference material**

- Before: This measured whether the passages helped the models name relevant settings and components.
- After: Scoring this way measured whether the passages helped the models name relevant settings and components.
- Why: 'This' now clearly means the scoring rule

**§ 6.1  Projects, stories and reference material**

- Before: Keycloak and Bitwarden extended the test to new stories on 2 other products.
- After: The new Keycloak and Bitwarden stories extended the test to 2 other products.
- Why: reviewer dropped 'new'; the paragraph contrasts them with the Mastodon stories 'from a separate test in May 2026'

**§ 6.1  Projects, stories and reference material**

- Before: The study excluded sections that reused identifiers from the earlier fact sheets.
- After: Sections that reused identifiers from the earlier fact sheets were excluded.
- Why: neutral passive; actor not given in the thesis

**§ 6.1  Projects, stories and reference material**

- Before: The study excluded 7 stories where a reviewer disputed more than 20% of the names.
- After: Of the candidates, 7 stories were excluded because a reviewer disputed more than 20% of the names.
- Why: reviewer's 'A reviewer disputed ... for 7 stories' suggests one reviewer for all 7; thesis style spells a number at sentence start ('Four model reviewers')

**§ 6.2  Matching proposed requirements to expected controls**

- Before: One Bitwarden example shows why the distinction matters.
- After: One Bitwarden example shows why the passages’ effect must be separated from the other prompt changes.
- Why: reviewer's 'shows the effect of the additional examples' claims a measured effect; the paragraph says only 'could recover'; the fix names the distinction from 'Any difference in coverage reflects these changes together'

**§ 6.3  Measuring the use of product identifiers**

- Before: All used the story, its acceptance criteria and a system description.
- After: All conditions used the story, its acceptance criteria and a system description.
- Why: 'All conditions' makes clear that A to D, not only the two additional ones, are meant

**§ 6.3  Measuring the use of product identifiers**

- Before: The B–C comparison measures the effect of supplying the list [D2].
- After: Comparing B with C measures the effect of supplying the list [D2].
- Why: removes the en dash between B and C and keeps 'measures' (reviewer's 'estimates' changed the verb)

**§ 6.4  Separating the effects of passages and citation instructions**

- Before: Altogether, the experiment scheduled 330 new answers.
- After: Altogether, 330 new answers were scheduled.
- Why: neutral passive; 330 and 'scheduled' kept

**§ 6.4  Separating the effects of passages and citation instructions**

- Before: A further source review asked what errors a name-use score could miss.
- After: A further source review checked for errors that a name-use score could miss.
- Why: removes the review as an asking actor; meaning unchanged

**§ 6.5  Reviewing names and factual claims**

- Before: Figure 13. The same 60 sampled requirements supported 2 separate reviews (§6.5).
- After: Figure 13. Two separate reviews used the same 60 sampled requirements (§6.5).
- Why: gate false alarm: '2' became 'Two' at sentence start, as in 'Two reviews covered' (para 718)

**§ 6.5  Reviewing names and factual claims**

- Before: Each model completed both exercises twice.
- After: Each of the two model raters completed both reviews twice.
- Why: gate flagged the added digit; 'two model raters' is the thesis wording (para 474: 'The author and two model raters'); clarifies 'model' (not a generator)

**§ 6.5  Reviewing names and factual claims**

- Before: Individual label proportions have 95% Clopper–Pearson intervals [39] [D4].
- After: Individual label proportions have 95% Clopper-Pearson intervals [39] [D4].
- Why: removes the en dash; name and [39] [D4] kept

**§ 6.6  Comparing retrieval methods and withholding project passages**

- Before: The study selected 10 name-list stories for development based in part on their earlier errors and tuned the instructions on them.
- After: The instructions were tuned on 10 name-list stories, selected in part for their earlier errors.
- Why: removes 'The study' as actor; 10, 'in part' and 'earlier errors' kept

**§ 6.6  Comparing retrieval methods and withholding project passages**

- Before: The other 5, chosen to reflect product and the earlier rate of unsupported claims, were reserved for a check.
- After: The other 5, chosen by product and by the earlier rate of unsupported claims, were reserved for a check.
- Why: matches the split rule in the record: within each product, stories were sorted by earlier unsupported share

**§ 6.6  Comparing retrieval methods and withholding project passages**

- Before: The gain in specificity was smaller than on the development stories, although the comparisons used different starting instructions and tuning targeted the errors on the development stories (§4.4).
- After: The gain in specificity was smaller than on the development stories. The comparisons used different starting instructions, and tuning targeted the errors on the development stories (§4.4).
- Why: removes the illogical 'although'; no fact added

**§ 6.6  Comparing retrieval methods and withholding project passages**

- Before: The input check asked how often each search put a documented name in front of the writer.
- After: The input check measured how often each search put a documented name in front of the writer.
- Why: removes the check as an asking actor

**§ 6.6  Comparing retrieval methods and withholding project passages**

- Before: Before comparing the draft requirements, the study counted how many entries from the 15 stories’ lists appeared in the manual passages selected by each search.
- After: Before the draft requirements were compared, the entries from the 15 stories’ lists that appeared in the manual passages selected by each search were counted.
- Why: reviewer's 'the number ... was counted' is wrong (entries are counted, not a number); actor not given in the thesis, so passive

**§ 6.6  Comparing retrieval methods and withholding project passages**

- Before: In the main 14-story comparison, the author tested which way of supplying project evidence yielded more accurate, application-specific requirements.
- After: The aim of the main 14-story comparison was to find which way of supplying project evidence yielded more accurate, application-specific requirements.
- Why: table gives the author only 'Approved the plan and reviewed the results' for §6.6, so 'the author tested' overstated

**§ 6.6  Comparing retrieval methods and withholding project passages**

- Before: The 15-story name-list test (§6.3) instead calculated differences separately for each generator.
- After: In the 15-story name-list test (§6.3), differences were instead calculated separately for each generator.
- Why: reviewer dropped 'instead', which marks the contrast with the 14-story method

**§ 6.6  Comparing retrieval methods and withholding project passages**

- Before: Each supplementary story contributed 3 per generator and method.
- After: Each supplementary story, a one-sentence version or one of the 9 further stories (§6.1), contributed 3 per generator and method.
- Why: 'supplementary' is first defined in §7 ('one-sentence versions of the 14 full stories' plus 6 tasks and 3 features); §6.1 gives 'a one-sentence version' and 'Another 9 stories'

**§ 6.7  Reviewing generated threat lists**

- Before: The author swapped roles to see whether the pairing affected which entries the checker accepted.
- After: The roles were swapped in a second pairing to see whether the pairing affected which entries the checker accepted.
- Why: running the swapped pairing was AI work; passive is safe; 'then' removed (adds a time order), 'second pairing' supported by 'Both ... pairings' in para 497

**§ 6.7  Reviewing generated threat lists**

- Before: Both writer–checker pairings were tested on the same 16 stories from 5 products.
- After: Both pairings of writer and checker were tested on the same 16 stories from 5 products.
- Why: removes the en dash; 16 stories and 5 products kept

**§ 6.8  Testing the 2 methods on 50 public feature requests**

- Before: The test asked whether the difference between the 2 retrieval methods carried over from 14 documented features to feature requests filed publicly in a project tracker or forum.
- After: The aim was to test whether the difference between the 2 retrieval methods carried over from 14 documented features to feature requests filed publicly in a project tracker or forum.
- Why: removes the test as an asking actor; apply with item 51, which replaces the following 'It'

**§ 6.8  Testing the 2 methods on 50 public feature requests**

- Before: It retained Mastodon, Keycloak and Bitwarden, added GitLab and Mattermost from the earlier search comparison, and included 5 new projects: Grafana, Discourse, Joomla, Nextcloud and Strapi.
- After: The projects were the original 3 (Mastodon, Keycloak and Bitwarden), GitLab and Mattermost from the earlier search comparison, and 5 new projects: Grafana, Discourse, Joomla, Nextcloud and Strapi.
- Why: reviewer's list nested 'and' inside items and lost 'retained'; 'the original 3' matches 'Keeping the original 3' later in the paragraph

**§ 6.8  Testing the 2 methods on 50 public feature requests**

- Before: Figure 16 follows each opening post into a story.
- After: Figure 16 shows how each opening post became a story.
- Why: 'Figure 16 follows' personifies; meaning unchanged

**§ 6.8  Testing the 2 methods on 50 public feature requests**

- Before: Figure 16. The tracker experiment selected 5 security-related requests per project (§6.8).
- After: Figure 16. Each project contributed 5 security-related requests to the tracker experiment (§6.8).
- Why: neutral; the table says 'Sonnet screened tracker and forum posts', not the experiment

**§ 6.8  Testing the 2 methods on 50 public feature requests**

- Before: The analysis kept stories if the search found no excerpts.
- After: The analysis kept stories even when the search found no excerpts.
- Why: 'if' could be read as 'only if'; 'even when' gives the intended meaning

**§ 6.8  Testing the 2 methods on 50 public feature requests**

- Before: For the other 4, the study obtained official snapshots after seeing results for the first 6, using a rule set in advance to choose official documentation dated on or before the matching source checkout.
- After: For the other 4, official snapshots were obtained after the results for the first 6 were known, under a rule set in advance to choose official documentation dated on or before the matching source checkout.
- Why: neutral passive; 'rule set in advance', 4 and 6 kept

**§ 6.8  Testing the 2 methods on 50 public feature requests**

- Before: At that stage, the study chose folders within those documentation repositories before searching the added snapshots.
- After: At that stage, folders within those documentation repositories were chosen before the added snapshots were searched.
- Why: neutral passive; actor not given in the thesis

**§ 7.1  Ratings on 50 public feature requests**

- Before: The 50 public feature requests from 10 open-source projects tested changes that manuals might cover only in part.
- After: The 50 public feature requests from 10 open-source projects described changes that manuals might cover only in part.
- Why: Requests do not test; 'described' keeps the fact and the qualifier 'might ... only in part'.

**§ 7.1  Ratings on 50 public feature requests**

- Before: On Grafana, the same count fell from 15 to 11. Adverse ratings also fell, from 9 to 0, while general requirements rose from 6 to 19.
- After: On Grafana, the same count fell from 15 to 11, adverse ratings fell from 9 to 0 and general requirements rose from 6 to 19.
- Why: Merges 2 sentences so the adverse and general counts clearly belong to Grafana (15+9+6 = 11+0+19 = 30 per method).

**§ 7.1  Ratings on 50 public feature requests**

- Before: The remaining Grafana requirement said a file managed a credentials field.
- After: The unresolved Grafana requirement said a file managed a credentials field.
- Why: 'remaining' could mean another Grafana item; 'unresolved' matches 'left 1 open' and the Table 14 caption 'The unresolved Grafana item'.

**§ 7.1  Ratings on 50 public feature requests**

- Before: Another reads its value and passes it on with the request.
- After: Another file reads its value and passes it on with the request.
- Why: 'Another' now points clearly to a file, not a field or requirement.

**§ 7.1  Ratings on 50 public feature requests**

- Before: The tracker experiment (§6.8) scheduled 600 answers across the 2 methods and 2 generators.
- After: The tracker experiment (§6.8) included 600 scheduled answers across the 2 methods and 2 generators.
- Why: Removes experiment-as-actor; 600, 2 methods, 2 generators and §6.8 kept.

**§ 7.2  Coverage of expected security controls**

- Before: The two missing Mistral results on Keycloak scored 0 on recall, precision and F1.
- After: The two missing Mistral results on Keycloak were counted as 0 on recall, precision and F1.
- Why: A missing result cannot score; 'were counted as 0' states how they entered the means. Note: the same paragraph still has en dashes in 'model–product pairs' and 'story–model pairs'.

**§ 7.5  Checking names and checking claims against the sources**

- Before: The analysis plan fixed this two-sided Fisher test in advance for descriptive reporting. The test gave p < 0.0001.
- After: A two-sided Fisher test, fixed in advance in the analysis plan for descriptive reporting, gave p < 0.0001.
- Why: Merged with the next sentence: removes plan-as-actor and the unanchored 'this'; passive, since the §6.5 author part is only 'Rated names from the search table'.

**§ 7.5  Checking names and checking claims against the sources**

- Before: A larger exploratory check looked for errors that a name lookup alone would miss (§6.4).
- After: A larger exploratory check was aimed at errors that a name lookup alone would miss (§6.4).
- Why: 'covered errors' can read as 'hid errors'; passive avoids the check-as-actor and keeps 'exploratory' and §6.4.

**§ 7.6  Comparing searches with the writing instructions held fixed**

- Before: To check other model families in a comparable size range, the study held BM25, the writing prompt and 38 stories fixed and compared the hosted settings of Mistral Small 3.2 24B and NVIDIA Nemotron 3 Nano 30B with those of Qwen and Gemma (§6.6).
- After: To check other model families in a comparable size range, the hosted settings of Mistral Small 3.2 24B and NVIDIA Nemotron 3 Nano 30B were compared with those of Qwen and Gemma, with BM25, the writing prompt and 38 stories held fixed (§6.6).
- Why: Reviewer's passive left 'To check' dangling on BM25; reordered passive; actor neutral (author only 'Approved the plan' for §6.6).

**§ 7.7  Requirements for 14 stories drawn from manuals**

- Before: The 14-story experiment also scored whether drafts mentioned any name from the story identifier list (Table 8, §6.6).
- After: Drafts in the 14-story experiment were also scored on whether they mentioned any name from the story identifier list (Table 8, §6.6).
- Why: Reviewer's 'The 14 stories were scored' is wrong: drafts were scored, not stories; passive kept neutral ('A script counted names').

**§ 7.7  Requirements for 14 stories drawn from manuals**

- Before: The main factual review (§6.6) sampled 168 requirements per retrieval method from the 14 full stories, 6 per story and generator.
- After: The main factual review (§6.6) used 168 requirements per retrieval method, sampled from the 14 full stories, 6 per story and generator.
- Why: Removes review-as-actor; 168 = 14 stories x 6 x 2 generators, all kept.

**§ 7.7  Requirements for 14 stories drawn from manuals**

- Before: Both methods in the separate 50-request comparison (§6.8) searched project sources [D6].
- After: Unlike the version without excerpts, both methods in the separate 50-request comparison (§6.8) searched project sources [D6].
- Why: Links the closing sentence to the paragraph topic, the version without excerpts; same treatment as paragraph 906; no new fact.

**§ 7.8  What the threat checker accepted**

- Before: 12 of the 16 stories had been used to choose the writing prompt.
- After: Of the 16 stories, 12 had been used to choose the writing prompt.
- Why: Avoids a sentence opening with a numeral; 12 and 16 kept.

**§ 7.8  What the threat checker accepted**

- Before: The Gemma–Qwen pairing became the default because a smaller share of its accepted entries was wrong or unsupported.
- After: The pairing of Gemma as writer and Qwen as checker became the default because a smaller share of its accepted entries was wrong or unsupported.
- Why: Removes the en dash and states the roles, as in 'Gemma drafted candidate threats and Qwen checked each entry' (paragraph 731); longer but needed.

**§ 7.8  What the threat checker accepted**

- Before: Table 10 measures the entries the models drafted (§6.7).
- After: Table 10 covers the entries the models drafted (§6.7).
- Why: 'counts' keeps the table-as-actor problem; 'covers' is literal and keeps the contrast with missed threats in the next sentence.

**§ 7.9  Limits of the evaluation**

- Before: The 14-story comparison paired 14 story scores on 3 projects that had contributed to tuning (§6.6).
- After: The 14-story comparison used 14 paired story scores from 3 projects that had contributed to tuning (§6.6).
- Why: Removes comparison-as-actor; 14 scores, 3 projects and §6.6 kept.

**§ 7.9  Limits of the evaluation**

- Before: The 60-item name and factual review drew several requirements from the same stories and used unadjusted item-level p-values (§6.5).
- After: In the 60-item name and factual review, several requirements came from the same stories and the item-level p-values were unadjusted (§6.5).
- Why: Removes review-as-actor; facts (same stories, unadjusted item-level p-values, §6.5) kept.

**§ 7.9  Limits of the evaluation**

- Before: A separate check of 30 items (§6.8) revisited original ratings on which both initial reviewers agreed (1 item per rating category and project).
- After: A separate check of 30 items (§6.8) covered original ratings on which both initial reviewers agreed (1 item per rating category and project).
- Why: Accepts 'covered' but restores 'A'; actor per §6.8: 'The development session also checked 30 requirements on which both original reviewers agreed'.

**§ 8  Conclusions**

- Before: After a subset of ratings was rechecked (§6.8), the combined shares were 97.0% and 63.0–63.3%, respectively [D9].
- After: After a subset of ratings was rechecked (§6.8), the combined shares were 97.0% and 63.0 to 63.3%, respectively [D9].
- Why: Removes the en dash; 97.0%, 63.0, 63.3% and [D9] kept.

**§ 8.1  Accuracy of claims about the product**

- Before: The 50-request test also shows why counts per answer matter.
- After: Counts per answer also matter in the 50-request test.
- Why: Removes the 'shows why X matter' setup; same meaning in context.

**§ 8.2  What documentation adds**

- Before: A later factual review used the drafts from both versions, which gave Qwen and Gemma the same stories and instructions (§6.6).
- After: A later factual review used the drafts from both versions; Qwen and Gemma received the same stories and instructions in both (§6.6).
- Why: 'which' was ambiguous; §6.6: 'Both versions gave Qwen and Gemma the story, acceptance criteria, system description and citation instructions'.

**§ 8.2  What documentation adds**

- Before: It met both conditions.
- After: The grouped method met both conditions.
- Why: Gate length rejection is a false alarm on a 4-word sentence; 'It' could point to 'the author's rule'.

**§ 8.3  Coverage of the expected controls**

- Before: Both prompts scored zero on F1 for 84 of 160 story–model pairs.
- After: Both prompts scored zero on F1 for 84 of 160 pairs of a story and a model.
- Why: Removes the en dash; 84 and 160 kept.

**§ 8.4  Threats and the limits of automated review**

- Before: Letting both models take each role on the same stories tested the writer and checker as a pairing.
- After: Each model was given both roles on the same stories to test the writer and checker as a pairing.
- Why: Reviewer's version gives the models the purpose 'to test'; passive fits 'The author swapped roles to see whether the pairing affected ...' (§6.7) without naming an actor.

**§ 8.4  Threats and the limits of automated review**

- Before: Gemma became the default writer and Qwen the checker because a smaller share of its accepted entries was wrong or unsupported.
- After: Gemma became the default writer and Qwen the checker because a smaller share of this pairing’s accepted entries was wrong or unsupported.
- Why: 'its' could mean Gemma or Qwen; shorter than the reviewer's 'of that pairing' wording.

**§ Appendix B. Precision and F1 for the reference requirements**

- Before: The coverage experiment asked whether a draft recovered the security controls in each story’s reference set.
- After: The coverage experiment measured whether a draft recovered the security controls in each story’s reference set.
- Why: Removes 'experiment asked'; 'the coverage experiment measured recall' is already the thesis wording (paragraph 789); shorter than the reviewer's version.

**§ Appendix B. Precision and F1 for the reference requirements**

- Before: The study calculated F1 for each answer, then averaged the 10 runs per story and the 8 story means per product.
- After: F1 was calculated for each answer and then averaged over the 10 runs per story and the 8 story means per product.
- Why: 'The scripts' has no antecedent here; passive is neutral (§6.2: 'The script returned 0 for a zero denominator').

**§ Reproducing the factual ratings and name counts**

- Before: Their factual rating was added after the main results.
- After: The factual rating of these drafts was added after the main results.
- Why: 'Their' could point to the plan items; 'these drafts' matches §6.6 'Factual rating of the no-excerpt drafts was added after the main results'.

**§ Reproducing the factual ratings and name counts**

- Before: Both methods in the 50-request comparison received project evidence [D6] [D9].
- After: Unlike NEW-0, both methods in the 50-request comparison received project evidence [D6] [D9].
- Why: Links the sentence to the paragraph: the 50-request test had only the 2 retrieval prompts (§6.8), so no no-excerpt version; no new fact.

**§ Checking disagreements against the project sources**

- Before: Both CSVs expose the ratings and method [D9].
- After: Both CSVs, however, reveal the ratings and the method [D9].
- Why: Makes the contrast with 'The masked sheet and sources are suitable for independent review' clear; 'expose' could read as a security exposure.

**§ 6.8** (footnote kept in place)

- Before: The 95% bootstrap intervals resampled stories within each project 10,000 times, keeping all 12 ratings per story.
- After: The 95% bootstrap intervals came from resampling stories within each project 10,000 times, keeping all 12 ratings per story.
