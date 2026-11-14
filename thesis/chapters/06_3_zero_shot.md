## Zero-shot baseline results

This section reports what the models wrote without project documentation. It uses only the May 2026 matrix that ran after the audit of 19 May 2026 (Section 6.2). Earlier results measure a change of prompt structure, not retrieval-augmented generation (RAG), so this section does not use them.

### What the baseline arm received

After the audit, the May matrix ran {{lit:4}} generator models on {{lit:5}} projects (20 cells). Each project has {{lit:8}} stories (40 stories in total), and each story ran {{lit:10}} times in each arm. The generators were {{n:fact.params.may_models}}, run locally through Ollama at temperature {{n:fact.params.temperature_may}}. The tables use the short names {{lit:qwen3}}, {{lit:qwen3.6}}, {{lit:gemma4}} and {{lit:mistral}}. The registered plan named Llama 3 8B and Mistral 7B; the delivered matrix used these four models instead.

The registered "zero-shot" arm is a no-documentation baseline. It still receives the system prompt, the system context of the project and the worked examples, so it is not unaided memory. The thesis keeps "zero-shot" only as the registered name. Its template (`data/winning_prompts/zero_shot_user_prompt.txt`) holds the system context, the story and two worked examples. The examples follow generic practice of the Open Worldwide Application Security Project (OWASP) Application Security Verification Standard (ASVS). The RAG template shares these two examples (Section 6.4 lists what it adds).

### How a story value is made

The pipeline compares each generated requirement with the ground truth of its story. It embeds the title and the description of each requirement with all-mpnet-base-v2 [@song2020mpnet; @reimers2019sentence] and computes the cosine similarity to each ground-truth item. The matcher is greedy (`src/secreqgen/evaluation/semantic_matcher.py:251-275`). It takes the generated requirements in order and pairs each one with the most similar ground-truth item that is still free. A similarity of {{n:fact.params.match_threshold}} or more is a match. A similarity from {{n:fact.params.partial_threshold}} up to the match threshold is a partial match. A partial match uses up its ground-truth item, but it counts as neither a hit nor a no-match (`src/secreqgen/evaluation/metrics.py:183-209`).

From these counts the pipeline computes three values for each story-run:

- Precision: the matches divided by the matches plus the no-matches.
- Recall: the matches divided by the matches plus the ground-truth items that nothing used.
- F1: the harmonic mean of precision and recall.

The story value is the mean over the 10 runs of that story. The cell value is the mean over the 8 stories (analysis lock, section 10.2). {{n:may.n_cells_as_registered}} of the {{n:may.n_cells}} cells have exactly 8 stories and 10 runs, with the metrics of both arms in each story-run. In the cell of {{lit:mistral}} on Keycloak, [[NUMBER: generations in the May matrix that returned no requirement, expected 2: one baseline story-run (KC-US-001, run 5) and one RAG story-run (KC-US-003, run 5)]] generations returned no requirement. The pipeline scored each as an F1 of zero, and the story values keep these zeros.

### The results

Table 6.3.1 gives the mean per-story F1 of the zero-shot arm. Table 6.3.2 gives precision and recall for the same cells.

| Project | {{lit:qwen3}} | {{lit:qwen3.6}} | {{lit:gemma4}} | {{lit:mistral}} |
|---|---|---|---|---|
| Mastodon | {{n:may.qwen3.mastodon.zero_shot.f1_story_mean}} | {{n:may.qwen36.mastodon.zero_shot.f1_story_mean}} | {{n:may.gemma4.mastodon.zero_shot.f1_story_mean}} | {{n:may.mistral.mastodon.zero_shot.f1_story_mean}} |
| Keycloak | {{n:may.qwen3.keycloak.zero_shot.f1_story_mean}} | {{n:may.qwen36.keycloak.zero_shot.f1_story_mean}} | {{n:may.gemma4.keycloak.zero_shot.f1_story_mean}} | {{n:may.mistral.keycloak.zero_shot.f1_story_mean}} |
| Bitwarden | {{n:may.qwen3.bitwarden.zero_shot.f1_story_mean}} | {{n:may.qwen36.bitwarden.zero_shot.f1_story_mean}} | {{n:may.gemma4.bitwarden.zero_shot.f1_story_mean}} | {{n:may.mistral.bitwarden.zero_shot.f1_story_mean}} |
| GitLab | {{n:may.qwen3.gitlab.zero_shot.f1_story_mean}} | {{n:may.qwen36.gitlab.zero_shot.f1_story_mean}} | {{n:may.gemma4.gitlab.zero_shot.f1_story_mean}} | {{n:may.mistral.gitlab.zero_shot.f1_story_mean}} |
| Mattermost | {{n:may.qwen3.mattermost.zero_shot.f1_story_mean}} | {{n:may.qwen36.mattermost.zero_shot.f1_story_mean}} | {{n:may.gemma4.mattermost.zero_shot.f1_story_mean}} | {{n:may.mistral.mattermost.zero_shot.f1_story_mean}} |

: Mean per-story F1 of the zero-shot arm, for each project and model (May 2026, 8 stories, 10 runs for each story). An AI wrote the ground truth (3 to 4 items for each story), so F1 compares AI output with an AI-written answer key.

| Project | {{lit:qwen3}} | {{lit:qwen3.6}} | {{lit:gemma4}} | {{lit:mistral}} |
|---|---|---|---|---|
| Mastodon | {{n:may.qwen3.mastodon.zero_shot.precision_story_mean}} / {{n:may.qwen3.mastodon.zero_shot.recall_story_mean}} | {{n:may.qwen36.mastodon.zero_shot.precision_story_mean}} / {{n:may.qwen36.mastodon.zero_shot.recall_story_mean}} | {{n:may.gemma4.mastodon.zero_shot.precision_story_mean}} / {{n:may.gemma4.mastodon.zero_shot.recall_story_mean}} | {{n:may.mistral.mastodon.zero_shot.precision_story_mean}} / {{n:may.mistral.mastodon.zero_shot.recall_story_mean}} |
| Keycloak | {{n:may.qwen3.keycloak.zero_shot.precision_story_mean}} / {{n:may.qwen3.keycloak.zero_shot.recall_story_mean}} | {{n:may.qwen36.keycloak.zero_shot.precision_story_mean}} / {{n:may.qwen36.keycloak.zero_shot.recall_story_mean}} | {{n:may.gemma4.keycloak.zero_shot.precision_story_mean}} / {{n:may.gemma4.keycloak.zero_shot.recall_story_mean}} | {{n:may.mistral.keycloak.zero_shot.precision_story_mean}} / {{n:may.mistral.keycloak.zero_shot.recall_story_mean}} |
| Bitwarden | {{n:may.qwen3.bitwarden.zero_shot.precision_story_mean}} / {{n:may.qwen3.bitwarden.zero_shot.recall_story_mean}} | {{n:may.qwen36.bitwarden.zero_shot.precision_story_mean}} / {{n:may.qwen36.bitwarden.zero_shot.recall_story_mean}} | {{n:may.gemma4.bitwarden.zero_shot.precision_story_mean}} / {{n:may.gemma4.bitwarden.zero_shot.recall_story_mean}} | {{n:may.mistral.bitwarden.zero_shot.precision_story_mean}} / {{n:may.mistral.bitwarden.zero_shot.recall_story_mean}} |
| GitLab | {{n:may.qwen3.gitlab.zero_shot.precision_story_mean}} / {{n:may.qwen3.gitlab.zero_shot.recall_story_mean}} | {{n:may.qwen36.gitlab.zero_shot.precision_story_mean}} / {{n:may.qwen36.gitlab.zero_shot.recall_story_mean}} | {{n:may.gemma4.gitlab.zero_shot.precision_story_mean}} / {{n:may.gemma4.gitlab.zero_shot.recall_story_mean}} | {{n:may.mistral.gitlab.zero_shot.precision_story_mean}} / {{n:may.mistral.gitlab.zero_shot.recall_story_mean}} |
| Mattermost | {{n:may.qwen3.mattermost.zero_shot.precision_story_mean}} / {{n:may.qwen3.mattermost.zero_shot.recall_story_mean}} | {{n:may.qwen36.mattermost.zero_shot.precision_story_mean}} / {{n:may.qwen36.mattermost.zero_shot.recall_story_mean}} | {{n:may.gemma4.mattermost.zero_shot.precision_story_mean}} / {{n:may.gemma4.mattermost.zero_shot.recall_story_mean}} | {{n:may.mistral.mattermost.zero_shot.precision_story_mean}} / {{n:may.mistral.mattermost.zero_shot.recall_story_mean}} |

: Mean per-story precision / recall of the zero-shot arm, for each project and model (May 2026). An AI wrote the ground truth, so both values compare AI output with an AI-written answer key.

All values in Table 6.3.1 are low. The lowest cells are {{n:may.gemma4.gitlab.zero_shot.f1_story_mean}} ({{lit:gemma4}} on GitLab) and {{n:may.qwen36.mattermost.zero_shot.f1_story_mean}} ({{lit:qwen3.6}} on Mattermost). The highest cell is {{n:may.mistral.bitwarden.zero_shot.f1_story_mean}} ({{lit:mistral}} on Bitwarden). The mean per-story recall of the zero-shot arm ranged from {{n:may.ee1.zero_shot.recall_min}} to {{n:may.ee1.zero_shot.recall_max}} over the 20 cells.

Most story values are zero. In [[NUMBER: count of the 160 May zero-shot story values (40 stories by 4 models) with a mean F1 of exactly zero, expected 115]] of the 160 story values of this arm (40 stories, 4 models), no run of the story produced a match. So a cell mean comes from a few stories. The runs of a story are near repeats, so a match tends to recur in them. One such story can move a cell mean by several points.

Precision is lower than recall in each cell of Table 6.3.2 where the two are not zero. The matcher explains part of this. A story has only 3 or 4 ground-truth items. When a model writes more requirements than that, the extra requirements find no free item and count as no-matches. So more requirements give a lower precision by construction, even when each extra requirement is sound.

### What these numbers can and cannot show

An AI model wrote the ground truth of the 40 May stories, with 3 to 4 requirements for each story. So the May F1 score compares AI output with an AI-written answer key. With a match threshold of {{lit:0.85}}, F1 mostly measures phrasing: a correct requirement on PKCE (Proof Key for Code Exchange) scored a similarity of [[NUMBER: cosine similarity of the PKCE example in the audit report, section 2 (keycloak, qwen3, run 1, story 1)]] and counted as zero. That example comes from a baseline run in the audit report, and the two match thresholds stayed the same after the audit.

So Table 6.3.1 shows how close the wording of each model came to one AI-written answer key. It does not show whether a requirement is correct, useful or complete. Five sound requirements that miss the items of the key give an F1 of zero. The registered plan foresaw a calibration of the {{lit:0.85}} threshold, and that calibration was not done.

The values also cannot show what a model knows without help, because the prompt holds the system context and two worked examples. The five projects are popular open-source projects, so their documentation may have been in the training data of the models [@sallou2024breaking]. This training-data contamination is plausible, and this design cannot exclude it.

### The no-match rate

The pipeline field `hallucination_rate` (`src/secreqgen/evaluation/metrics.py:30` and `:209`) is the no-match rate (analysis lock, section 10.6): the share of generated requirements whose best similarity to the ground-truth items that are still free is below {{lit:0.70}}. It measures disagreement with a small answer key, not invention.

Three facts show this. First, the field divides the no-matches by all generated requirements, so it comes from the same counts as precision. Second, the matcher is greedy, so a requirement can be a no-match simply because the items of the key were already used. Third, no part of the pipeline checks a requirement against the documentation or the source code. A requirement can name a real setting correctly and still be a no-match. The registered plan listed a hallucination rate as a measure, and the delivered pipeline has no measure of invention. Section 6.6 describes the blinded review, the only check of correctness in this thesis.
