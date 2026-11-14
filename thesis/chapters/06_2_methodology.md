## Evaluation methodology

This section gives the registered measures, the audit of 19 May 2026, the registration of Study 2 with its deviations, and the fixed analysis method. It ends with a table of all studies.

### The registered measures

The registered plan of 3 January 2026 named five measures and one validation step. The table below says how each one was measured, or that it was not. The matching step embeds the title and description of each generated requirement, and each ground-truth item, with all-mpnet-base-v2 [@reimers2019sentence; @song2020mpnet]. It pairs each requirement with the most similar ground-truth item that is still free. A cosine similarity of {{n:fact.params.match_threshold}} or more is a match. A similarity from {{n:fact.params.partial_threshold}} up to the match threshold is a partial match. Below that, the requirement is a no-match.

| Registered measure | How it was measured, or that it was not |
|---|---|
| Precision | Matches divided by matches plus no-matches. A partial match counts in neither group. Delivered for the May matrix (Sections 6.3 and 6.4). |
| Recall | Matches divided by matches plus the ground-truth items that no requirement used. Delivered for the May matrix. |
| F1 | The harmonic mean of the two. Delivered for the May matrix, where it is the primary measure for each story. The registered F1 on the Mastodon stories of Study 2 is "not delivered" (lock section 10, point 7). |
| Hallucination rate | Not measured as registered. The pipeline field `hallucination_rate` is the no-match rate. It measures disagreement with a small answer key, not invention. For Study 2, the review label U (unsupported or wrong) takes this role (Section 6.6). |
| Calibration of the match threshold | Not delivered. The audit found a correct requirement on PKCE (Proof Key for Code Exchange) with a similarity of [[NUMBER: similarity of the PKCE example in the audit]]. It counted as zero. |
| "Expert validation" by 2 to 3 security professionals | Not delivered. A blinded review with one human rater and two AI raters takes its place (Section 6.6). |

: The registered measures, and how each one was measured or that it was not.

Two properties of this matching affect each May result. Each ground-truth item pairs with one requirement only, so when a model writes more requirements than the key has items, the extra ones are no-matches. And with a match threshold of {{n:fact.params.match_threshold}}, F1 mostly measures phrasing, as the PKCE example shows.

### The audit of 19 May 2026

Until 19 May 2026, the retriever kept only passages with a cosine similarity of {{n:fact.threshold.old}} or more. With all-mpnet-base-v2 on these documents, the best matches scored about [[NUMBER: range of the real top cosine scores in the audit]]. So no passage passed. The retriever then returned its fallback sentence "{{n:fact.retriever.fallback_string}}" ({{n:fact.retriever.fallback_length}} characters), with no error and no warning (Section 4.3).

The audit started from doubt, not from an error. A matrix of {{n:fact.audit.cells_recounted}} cells ran from 17 to 19 May, and its statistics looked clean. The author did not trust them and asked for a manual check of the raw outputs. A change of 17 May had started to save these outputs. The check found a mean context length of {{lit:41}} characters in every cell. Single run files then showed the fallback sentence in each one.

The audited matrix holds [[NUMBER: archived story-runs of the 16 pre-audit cells]] story-runs. Of these, {{n:fact.audit.queries_recounted}} logged a retrieval, and each of these retrievals returned the fallback sentence. In the other story-runs, the reply of gemma4 failed JSON (JavaScript Object Notation) parsing before the record was saved. A recount of the raw files for this thesis agrees with the audit document ({{n:fact.audit.queries_documented}}).

The formula that turns a vector distance into a cosine similarity was correct. The cause was the threshold. The fix set it to {{n:fact.threshold.locked}}. This value came from the observed top scores, with no held-out set. It is a gate for retrieval, not an outcome measure. The constructor of the retriever class still has the old default of {{n:fact.threshold.retriever_class_default}}, so the experiment scripts pass the locked value.

[[FIGURE: audit-context-length | Length of the retrieved context before and after the fix of 19 May 2026 | for each cell of the audited matrix and of the May matrix, the length in characters of the retrieved context of each story-run, with a marked line at 41 characters]]

The figure above shows the context length before and after the fix. Earlier experiments kept no retrieval record. These are the runs of December 2025 and January 2026, and the pilots of 3 and 4 May. They also include Path A of 5 May and the qwen3.6 sub-test of 15 and 16 May. They ran with the same threshold of {{n:fact.threshold.old}}, so the thesis treats them as runs with no working retrieval. The files cannot prove this for each earlier query, but in either case these results are not valid as RAG results. Each result from before 19 May 2026 measures a change of prompt structure, because the RAG prompt held the fallback sentence and no document text. The thesis never cites such a result as a RAG result. Appendix E lists these results as not valid.

The experiments were then built again. On 19 and 20 May, a search compared {{lit:20}} retrieval and generation ideas on the five projects (lab notebook sections 1 to 8). The GitLab and Mattermost documentation was enriched (Section 6.1). The May matrix then ran with the chosen configuration (Section 4.7). Its first Bitwarden runs searched no source files because of a wrong folder name, and they are not used.

Each later run must pass one check: no story-run may have a retrieved context of {{lit:41}} characters. The check runs on each raw run before a number is used. A cell that fails it is a retrieval failure and leaves the summary. The Study 2 script also flags each short context when it stores the passages (`scripts/run_study2.py`, line 318).

The audit is a methodological finding. A manipulation check failed silently, and the invalid runs still gave repeatable statistics. Repeatable is not the same as valid [@goodman2016what]. The May model builds cannot be recovered, so the thesis calls the May results repeatable, not reproducible.

### The registration of Study 2

Section 14 of the lab notebook fixed the design of Study 2. It was committed to git (commit {{n:fact.registration.commit_hash}}) at {{n:fact.registration.commit_time}}. The first record of Study 2 came {{n:fact.registration.minutes_commit_to_first_record}} later. This is a registration inside the lab notebook, not an entry in an external registry [@ernst2023registered]. The word "pre-registered" applies only to what section 14 names:

- Question: on stories that need documented, project-specific settings, does a model with the documentation name those settings? Does an extract-then-cite step add anything?
- Arms: A, no documentation; B, stored retrieved passages; C, the same passages plus a list of names extracted from them. D gets the whole corpus where it fits {{lit:98,304}} tokens (not Keycloak).
- Runs: {{n:fact.params.study2_models}}, {{n:fact.params.repeats_study2}} runs for each story and arm, temperature {{n:fact.params.temperature_study2}}. The code-search agent and the extractor are the other model.
- Outcome: a requirement scores 1 when it names a fact-sheet identifier that the non-documentation part of the prompt did not contain, else 0.
- Contrasts in this order: C minus B (primary), then B minus A and D minus B. Each is paired by story within one model and one project. The test is the two-sided Wilcoxon signed-rank test, with Cohen's d_z (an effect size for paired data). No adjustment for three tests, and no pooling across models.
- Predictions: B minus A above zero in every project, and none for C minus B. For D minus B, a similar outcome at ten or more times the prompt tokens.
- Human validation: {{lit:60}} requirements, blind to arm and model, labelled S, G or U by two reviewers (the second reviewer is not delivered).
- Stop rules: one retry for a failed generation, and no tuning after the first full run. No new inference after Friday 6 November 2026. Each deviation is dated before results are read.

### Deviations from the registration

The thesis lists these deviations from section 14. (a) The p-values come from the exact test, not from the default of the scipy library. (b) No JSON-mode option was sent, because the runtime of these models does not support it. All arms used prompt-only JSON with up to three parse attempts. (c) The Keycloak and Bitwarden stories ran while their status was "DRAFT". (d) Arms B, C and D also received instructions to use and cite the documentation. (e) The pooled tests were added after the results were read. (f) The review sheet does not show the documentation that the model received, and the raters are one human and two AI raters. (g) The registered name "unsupported" changes to "documented names absent from the supplied documentation". (h) Study 2b and the threat agent mapping step break the rule "no new inference after Friday 6 November 2026". (i) The content-quality judge is not delivered.

Section 14 says that the arms differ only in the project information supplied. Point (d) shows that this is not true, so the thesis names the treatment "documentation with instructions to use and cite it". Also, no changed story ran again after the check of the fact sheets, although the notebook had promised it (Section 6.1).

An addendum of 14 November 2026 changed the human validation. It was written after the Study 2 results were read, and before any review label existed. The first review sheet showed the documentation that each generator had received, so it revealed the arm. The addendum made a new sheet with a new seed ({{lit:20261114}}), the same evidence for each item of a story, and written label rules. The raters are the author and two AI raters, Gemini 4 Argon and GPT (Section 6.6).

### The fixed analysis method

The file `thesis/analysis_lock.md` (the "lock") fixes how each number is computed. It was committed on 14 November 2026, before any review label. For the May matrix and Study 2 it came after their results were read, so it is not a pre-registration. For the review, Study 2b and the threat agent mapping step it came before their data existed.

The unit of each test is the story. The runs of a story share the story and the passages, so they are repeats, not new cases. Tests with runs as cases appear only in an appendix, labelled "per run, not independent".

The test is the exact two-sided Wilcoxon signed-rank test [@wilcoxon1945individual], in `stats.wilcoxon_exact`. It drops zero differences, gives tied values their mean rank, and computes p from all 2^n sign patterns. The scipy defaults silently use a normal approximation when there are ties or zeros, so the thesis does not use them. The smallest two-sided p is 2 / 2^n: {{lit:0.0625}} for 5 stories and {{lit:0.0078}} for 8. So no single project of Study 2 can pass {{lit:0.05}}, whatever the data. The thesis writes this floor with its meaning: "p = {{lit:0.0625}}, the smallest value that 5 stories can give". It never uses the words "almost significant", "trend" or "marginal".

A worked example shows the test. The five differences below are invented, in percentage points (pp: 100 times the difference of two rates).

| Story | Difference (pp) | Absolute value | Rank | Sign |
|---|---|---|---|---|
| S1 | +4 | 4 | 4 | + |
| S2 | +1 | 1 | 1 | + |
| S3 | -2 | 2 | 2 | - |
| S4 | +6 | 6 | 5 | + |
| S5 | +3 | 3 | 3 | + |

: A worked example of the exact Wilcoxon test with five invented differences.

W+ is the sum of the ranks with a plus sign: 4 + 1 + 5 + 3 = 13. W- is the sum of the others: 2. If the arms do not differ, each sign is plus or minus with a chance of one half. So all 2^5 = 32 sign patterns are equally likely. The test counts the patterns at least as extreme as the data: W+ of 2 or less, or of 13 or more. Three patterns give 2 or less (no plus sign, or a plus sign on rank 1 only, or on rank 2 only). By symmetry, three give 13 or more. So p = 6 / 32 = {{lit:0.1875}}. Even five plus signs give only p = 2 / 32 = {{lit:0.0625}}. That is the floor.

There are three effect sizes. The mean paired difference is 12 / 5 = 2.4 pp here. The counts of positive, zero and negative differences are 4, 0 and 1. Cohen's d_z [@cohen1988statistical] is the mean difference divided by the standard deviation of the differences, about {{lit:0.79}} here. With 5 stories, one story can change the spread a lot, so each d_z carries the warning "not stable with 5 stories". There are no bootstrap intervals.

A method that the lock does not name is "exploratory", and it carries that word each time. The pooled tests of Study 2 are exploratory, because they were added after the results were read. No exploratory p enters a verdict. The verdicts follow the rules of lock section 11 (Section 6.5).

Each number in Chapter 6 comes from `thesis/numbers/numbers.json`, which a script builds from the raw records. Each p-value, interval, d_z and kappa comes from `thesis/numbers/stats.py`, and a second script computes each key again with its own code. The chapter sources hold only keys, so each number has one source.

### The studies of this thesis

The table below lists the studies. The registered plan named Llama 3 8B and Mistral 7B as the models. The delivered studies used the models in the table.

| Study | Question | Data | Models | Status |
|---|---|---|---|---|
| May matrix | Does retrieval change precision, recall and F1? | {{n:fact.may.n_stories}} stories, AI-written ground truth, {{n:fact.params.repeats_may}} paired runs | {{n:fact.params.may_models}} | Not registered. Ran in May 2026, after the audit. Reporting method fixed on 14 November 2026, after the values were read. |
| Probe (notebook section 11) | Do runs with documentation cite names that only the documentation contains? | {{lit:5}} AI-written Mastodon stories, {{lit:5}} paired runs | qwen3:30b-a3b-instruct-2507-q4_K_M, qwen3.6:latest | Not registered. Ran on 24 May 2026. |
| Study 2 (notebook section 14) | Does a model with the documentation name documented settings, and does extract-then-cite add anything? | {{n:fact.study2.n_stories}} stories with fact sheets, arms A to D, {{n:fact.params.repeats_study2}} runs | {{n:fact.params.study2_models}} | Registered before the run, with the deviations above. |
| Study 2b (notebook section 16) | Did the documents, or the instructions to cite them, make the models name documented settings? | The same stories and stored passages; arms A, N1, I0, B and N0 | The same two models | Planned. Added in the final week. A dated note must register it before the run. |
| Threat agent mapping step (notebook section 17) | Is the list of threat agents stable across repeats and specific to the story? | The same stories, {{lit:3}} repeats, {{lit:72}} entries rated blind | The same two models | Planned. Added in the final week, after the main results were known. A dated note must fix it before the run. |
| Blinded review (lock section 7) | Is each requirement labelled S, G or U? | {{lit:60}} Study 2 requirements | The author, Gemini 4 Argon, GPT | Registered in section 14 with two reviewers (the second is not delivered). Changed by the addendum of 14 November 2026, before the first label. |

: The studies of this thesis: question, data, models and status.

A second table compares each registered item with what was delivered.

[[FIGURE: table-registered-delivered | Registered against delivered | built on Day 3]]
