SEALED: do not open this file before the 60 review labels are locked (rule 1 of MASTER_PLAN_2026-11-14.md). It holds Study 2 results.

# Check of numbers.json

Made by `thesis/numbers/check_numbers.py`, an independent recomputation (it does not import `stats.py`, the section modules or `analyze_study2.py`; for the open screen of lock 6.6 it imports `scripts/study2_names.py`, which the lock names as its definition). Do not edit by hand.

Checked 3136 keys: 3136 ok, 0 differ, 0 not checkable.

Rules: tolerance 1e-9 for numbers; counts and text must be equal; the display must equal the check's own display, made with the rounding rules of `thesis/analysis_lock.md` section 3 (half to even on the exact value).

## Keys that differ

None.

## Points for a decision (analyzer and registration disagree)

None.

## Keys that only the check computes (not in numbers.json)

None.

## Other cross-checks (not keys)

- provenance: each B and C record has doc_context_sha256 equal to the hash of its frozen passages, and each corpus_D.txt has the corpus_sha256 of its manifest
- arm C: the plain token list and the analyzer's JSON rendering of the token list give the same supported sets
- key_changes_v4.json: the file on disk equals the committed version (HEAD)
- V4 key: the removals equal the accepted E1 and E2 identifiers, and the additions equal the accepted E3 terms
- V4 key: 0 removed names are not in the as-run list; 0 added names were already there
- V3: a case-insensitive removal of the 35 names would remove the same identifiers as the exact (case-sensitive) removal
- V3: 0 of the 35 generic names are in no as-run identifier list
- V2: identifiers that end in '_' (no end check): ['OIDC_']
- as-run identifier lists: 0 duplicate entries in all 15 lists
- V1: str.casefold() in place of str.lower() gives the same story values in each cell
- records: 0 superseded record lines hold requirements
- open screen: the rule 'all occurrences not found' gives another count in 0 of 22 cells; a plain substring test of the prompt gives another name set in 3 of 22 cells
- May: report d_z (paired_test_per_story_<metric>) differs from the own d_z in 0 of 60 tests
- May: report per_run_per_story_f1 story means differ from the raw runs in 0 stories
- May: 0 metric values had no small exact fraction (their binary value was used)
- May agent models by generator: gemma4:26b -> mistral-small3.2:24b; mistral-small3.2:24b -> qwen3.6:latest; qwen3.6:latest -> mistral-small3.2:24b; qwen3:30b-a3b-instruct-2507-q4_K_M -> mistral-small3.2:24b
- story check: identifiers removed in key_changes_v4.json = 44; accepted E1 and E2 identifiers in the cross-check = 44
- audit: the phrase '0.55-0.60' (highest similarities) is on line(s) [271]
- audit: the PKCE similarity 0.806 is on lines [27, 83, 514]
- May timers: 200 raw runs in the original matrix, 200 raw runs with the Bitwarden reruns (both should be 200)
- probe: DOC_TERMS found in data/winning_prompts templates: none
- probe: DOC_TERMS not found in the .md files of mastodon/docs: ['CAS_DISPLAYNAME_KEY', 'followers_synchronisation']
- probe, title and description only (the fields of analyze_adversarial_probe.py): means qwen3 baseline 0.0; qwen3 rag 6.4; qwen36 baseline 0.0; qwen36 rag 6.2
- s2.summary.rate_a_min_cell: 2 cells share the extreme; the key names the first in model then project order
- s2 stored passages: the largest number of numbered passages in one story context is 8 (SW-23 says at most 8)
- s2 threat mappings: 0 entries in any threat_mappings list of the kept successful records (cross-check of the field n_threat_mappings)
- document facts: each cited source line holds the value
- lock 6 keys: each status field is as expected
- scipy exact comparison (tests with no zero and no tie): 37 Study 2 and May tests compared, 0 differ

## All keys

| Key | numbers.json | check | Verdict |
|---|---|---|---|
| `fact.audit.cells_recounted` | 16 | same | ok |
| `fact.audit.fallback_recounted` | 1278 | same | ok |
| `fact.audit.pkce_similarity` | 0.806 | same | ok |
| `fact.audit.queries_documented` | 1278 | same | ok |
| `fact.audit.queries_recounted` | 1278 | same | ok |
| `fact.audit.recount_agrees` | "yes" | same | ok |
| `fact.audit.story_runs_archived` | 1280 | same | ok |
| `fact.audit.top_cosine_max` | 0.62 | same | ok |
| `fact.audit.top_cosine_min` | 0.451 | same | ok |
| `fact.config_search.idea19_top1` | 18 | same | ok |
| `fact.judge.relevance_max` | 1.0 | same | ok |
| `fact.judge.relevance_min` | 0.922 | same | ok |
| `fact.literature.angle.background_anchors` | 19 | same | ok |
| `fact.literature.angle.evaluation_methodology` | 12 | same | ok |
| `fact.literature.angle.llm_requirements_engineering` | 12 | same | ok |
| `fact.literature.angle.llm_security_requirements` | 12 | same | ok |
| `fact.literature.angle.llm_threat_modelling` | 14 | same | ok |
| `fact.literature.angle.rag_grounding` | 12 | same | ok |
| `fact.literature.n_angles` | 6 | same | ok |
| `fact.literature.n_sources` | 81 | same | ok |
| `fact.literature.n_unique_sources` | 76 | same | ok |
| `fact.literature.verdict.confirmed` | 77 | same | ok |
| `fact.literature.verdict.corrected` | 4 | same | ok |
| `fact.may.bitwarden.docs_md_files` | 17 | same | ok |
| `fact.may.bitwarden.ground_truth_per_story_max` | 4 | same | ok |
| `fact.may.bitwarden.ground_truth_per_story_min` | 3 | same | ok |
| `fact.may.bitwarden.n_ground_truth` | 27 | same | ok |
| `fact.may.bitwarden.n_ground_truth_stories` | 8 | same | ok |
| `fact.may.bitwarden.n_stories` | 8 | same | ok |
| `fact.may.gitlab.docs_md_files` | 47 | same | ok |
| `fact.may.gitlab.ground_truth_per_story_max` | 3 | same | ok |
| `fact.may.gitlab.ground_truth_per_story_min` | 3 | same | ok |
| `fact.may.gitlab.n_ground_truth` | 24 | same | ok |
| `fact.may.gitlab.n_ground_truth_stories` | 8 | same | ok |
| `fact.may.gitlab.n_stories` | 8 | same | ok |
| `fact.may.ground_truth_author` | "The ground truth of the 40 May stories was written by AI." | same | ok |
| `fact.may.gt_per_story_max` | 4 | same | ok |
| `fact.may.gt_per_story_min` | 3 | same | ok |
| `fact.may.keycloak.docs_md_files` | 70 | same | ok |
| `fact.may.keycloak.ground_truth_per_story_max` | 4 | same | ok |
| `fact.may.keycloak.ground_truth_per_story_min` | 3 | same | ok |
| `fact.may.keycloak.n_ground_truth` | 27 | same | ok |
| `fact.may.keycloak.n_ground_truth_stories` | 8 | same | ok |
| `fact.may.keycloak.n_stories` | 8 | same | ok |
| `fact.may.mastodon.docs_md_files` | 20 | same | ok |
| `fact.may.mastodon.ground_truth_per_story_max` | 4 | same | ok |
| `fact.may.mastodon.ground_truth_per_story_min` | 3 | same | ok |
| `fact.may.mastodon.n_ground_truth` | 25 | same | ok |
| `fact.may.mastodon.n_ground_truth_stories` | 8 | same | ok |
| `fact.may.mastodon.n_stories` | 8 | same | ok |
| `fact.may.mattermost.docs_md_files` | 45 | same | ok |
| `fact.may.mattermost.ground_truth_per_story_max` | 3 | same | ok |
| `fact.may.mattermost.ground_truth_per_story_min` | 3 | same | ok |
| `fact.may.mattermost.n_ground_truth` | 24 | same | ok |
| `fact.may.mattermost.n_ground_truth_stories` | 8 | same | ok |
| `fact.may.mattermost.n_stories` | 8 | same | ok |
| `fact.may.n_ground_truth` | 127 | same | ok |
| `fact.may.n_projects` | 5 | same | ok |
| `fact.may.n_stories` | 40 | same | ok |
| `fact.params.agent_model_may` | "mistral-small3.2:24b" | same | ok |
| `fact.params.embedding_model` | "all-mpnet-base-v2" | same | ok |
| `fact.params.match_threshold` | "0.85" | same | ok |
| `fact.params.may_models` | "qwen3:30b-a3b-instruct-2507-q4_K_M, qwen3.6:latest, gemma4:26b, mistral-small3.2:24b" | same | ok |
| `fact.params.partial_threshold` | "0.7" | same | ok |
| `fact.params.repeats_may` | "10" | same | ok |
| `fact.params.repeats_study2` | "3" | same | ok |
| `fact.params.reranker` | "cross-encoder/ms-marco-MiniLM-L-6-v2" | same | ok |
| `fact.params.retrieval_threshold` | 0.4 | same | ok |
| `fact.params.study2_models` | "gemma4:26b, qwen3.8:27b" | same | ok |
| `fact.params.temperature_may` | "0.1" | same | ok |
| `fact.params.temperature_study2` | "0.1" | same | ok |
| `fact.params.top_k_and_candidates` | "top_k 5, rerank candidates 30" | same | ok |
| `fact.registration.commit_hash` | "4ca9166be449bfa491e38c9d654df40418134c0f" | same | ok |
| `fact.registration.commit_subject` | "Study 2: four-arm frozen-retrieval driver, analyzer, pre-registration, num_ctx option" | same | ok |
| `fact.registration.commit_time` | "2026-11-02T00:35:45+02:00" | same | ok |
| `fact.registration.first_manifest_start` | "2026-11-02T02:25:59" | same | ok |
| `fact.registration.first_record_time` | "2026-11-02T02:26:11" | same | ok |
| `fact.registration.minutes_commit_to_first_manifest` | 110.2 | same | ok |
| `fact.registration.minutes_commit_to_first_record` | 110.4 | same | ok |
| `fact.retriever.fallback_length` | 41 | same | ok |
| `fact.retriever.fallback_string` | "No relevant security documentation found." | same | ok |
| `fact.storycheck.accepted` | 86 | same | ok |
| `fact.storycheck.accepted.bitwarden` | 36 | same | ok |
| `fact.storycheck.accepted.keycloak` | 20 | same | ok |
| `fact.storycheck.accepted.mastodon` | 30 | same | ok |
| `fact.storycheck.approved_at` | "2026-11-14T19:25:56+02:00" | same | ok |
| `fact.storycheck.e1` | 7 | same | ok |
| `fact.storycheck.e2` | 37 | same | ok |
| `fact.storycheck.e3` | 1 | same | ok |
| `fact.storycheck.e4` | 29 | same | ok |
| `fact.storycheck.e5` | 7 | same | ok |
| `fact.storycheck.e6` | 5 | same | ok |
| `fact.storycheck.e6_stories` | 5 | same | ok |
| `fact.storycheck.key.identifiers_added` | 1 | same | ok |
| `fact.storycheck.key.identifiers_removed` | 44 | same | ok |
| `fact.storycheck.key.stories_changed` | 11 | same | ok |
| `fact.storycheck.new_accepted` | 41 | same | ok |
| `fact.storycheck.proposed_accepted` | 45 | same | ok |
| `fact.storycheck.proposed_rejected` | 9 | same | ok |
| `fact.storycheck.rejected` | 22 | same | ok |
| `fact.storycheck.stories` | 15 | same | ok |
| `fact.study2.bitwarden.bw_s2_001.n_facts` | 9 | same | ok |
| `fact.study2.bitwarden.bw_s2_001.n_generic_terms` | 5 | same | ok |
| `fact.study2.bitwarden.bw_s2_001.n_identifiers` | 19 | same | ok |
| `fact.study2.bitwarden.bw_s2_002.n_facts` | 8 | same | ok |
| `fact.study2.bitwarden.bw_s2_002.n_generic_terms` | 4 | same | ok |
| `fact.study2.bitwarden.bw_s2_002.n_identifiers` | 14 | same | ok |
| `fact.study2.bitwarden.bw_s2_003.n_facts` | 8 | same | ok |
| `fact.study2.bitwarden.bw_s2_003.n_generic_terms` | 5 | same | ok |
| `fact.study2.bitwarden.bw_s2_003.n_identifiers` | 14 | same | ok |
| `fact.study2.bitwarden.bw_s2_004.n_facts` | 9 | same | ok |
| `fact.study2.bitwarden.bw_s2_004.n_generic_terms` | 6 | same | ok |
| `fact.study2.bitwarden.bw_s2_004.n_identifiers` | 10 | same | ok |
| `fact.study2.bitwarden.bw_s2_005.n_facts` | 7 | same | ok |
| `fact.study2.bitwarden.bw_s2_005.n_generic_terms` | 6 | same | ok |
| `fact.study2.bitwarden.bw_s2_005.n_identifiers` | 14 | same | ok |
| `fact.study2.bitwarden.corpus_est_tokens` | 22550 | same | ok |
| `fact.study2.bitwarden.docs_bytes` | 129307 | same | ok |
| `fact.study2.bitwarden.docs_files` | 19 | same | ok |
| `fact.study2.bitwarden.docs_md_bytes` | 89325 | same | ok |
| `fact.study2.bitwarden.docs_md_files` | 17 | same | ok |
| `fact.study2.bitwarden.n_facts` | 41 | same | ok |
| `fact.study2.bitwarden.n_generic_terms` | 26 | same | ok |
| `fact.study2.bitwarden.n_identifiers` | 71 | same | ok |
| `fact.study2.bitwarden.n_stories` | 5 | same | ok |
| `fact.study2.keycloak.corpus_est_tokens` | 132508 | same | ok |
| `fact.study2.keycloak.docs_bytes` | 527342 | same | ok |
| `fact.study2.keycloak.docs_files` | 70 | same | ok |
| `fact.study2.keycloak.docs_md_bytes` | 527342 | same | ok |
| `fact.study2.keycloak.docs_md_files` | 70 | same | ok |
| `fact.study2.keycloak.kc_s2_001.n_facts` | 11 | same | ok |
| `fact.study2.keycloak.kc_s2_001.n_generic_terms` | 9 | same | ok |
| `fact.study2.keycloak.kc_s2_001.n_identifiers` | 9 | same | ok |
| `fact.study2.keycloak.kc_s2_002.n_facts` | 8 | same | ok |
| `fact.study2.keycloak.kc_s2_002.n_generic_terms` | 3 | same | ok |
| `fact.study2.keycloak.kc_s2_002.n_identifiers` | 11 | same | ok |
| `fact.study2.keycloak.kc_s2_003.n_facts` | 6 | same | ok |
| `fact.study2.keycloak.kc_s2_003.n_generic_terms` | 3 | same | ok |
| `fact.study2.keycloak.kc_s2_003.n_identifiers` | 11 | same | ok |
| `fact.study2.keycloak.kc_s2_004.n_facts` | 10 | same | ok |
| `fact.study2.keycloak.kc_s2_004.n_generic_terms` | 6 | same | ok |
| `fact.study2.keycloak.kc_s2_004.n_identifiers` | 16 | same | ok |
| `fact.study2.keycloak.kc_s2_005.n_facts` | 6 | same | ok |
| `fact.study2.keycloak.kc_s2_005.n_generic_terms` | 6 | same | ok |
| `fact.study2.keycloak.kc_s2_005.n_identifiers` | 19 | same | ok |
| `fact.study2.keycloak.n_facts` | 41 | same | ok |
| `fact.study2.keycloak.n_generic_terms` | 27 | same | ok |
| `fact.study2.keycloak.n_identifiers` | 66 | same | ok |
| `fact.study2.keycloak.n_stories` | 5 | same | ok |
| `fact.study2.mastodon.corpus_est_tokens` | 50612 | same | ok |
| `fact.study2.mastodon.docs_bytes` | 201837 | same | ok |
| `fact.study2.mastodon.docs_files` | 20 | same | ok |
| `fact.study2.mastodon.docs_md_bytes` | 201837 | same | ok |
| `fact.study2.mastodon.docs_md_files` | 20 | same | ok |
| `fact.study2.mastodon.mt_adv_001.n_facts` | 3 | same | ok |
| `fact.study2.mastodon.mt_adv_001.n_generic_terms` | 3 | same | ok |
| `fact.study2.mastodon.mt_adv_001.n_identifiers` | 13 | same | ok |
| `fact.study2.mastodon.mt_adv_002.n_facts` | 3 | same | ok |
| `fact.study2.mastodon.mt_adv_002.n_generic_terms` | 3 | same | ok |
| `fact.study2.mastodon.mt_adv_002.n_identifiers` | 3 | same | ok |
| `fact.study2.mastodon.mt_adv_003.n_facts` | 3 | same | ok |
| `fact.study2.mastodon.mt_adv_003.n_generic_terms` | 4 | same | ok |
| `fact.study2.mastodon.mt_adv_003.n_identifiers` | 7 | same | ok |
| `fact.study2.mastodon.mt_adv_004.n_facts` | 3 | same | ok |
| `fact.study2.mastodon.mt_adv_004.n_generic_terms` | 3 | same | ok |
| `fact.study2.mastodon.mt_adv_004.n_identifiers` | 3 | same | ok |
| `fact.study2.mastodon.mt_adv_005.n_facts` | 3 | same | ok |
| `fact.study2.mastodon.mt_adv_005.n_generic_terms` | 3 | same | ok |
| `fact.study2.mastodon.mt_adv_005.n_identifiers` | 4 | same | ok |
| `fact.study2.mastodon.n_facts` | 15 | same | ok |
| `fact.study2.mastodon.n_generic_terms` | 16 | same | ok |
| `fact.study2.mastodon.n_identifiers` | 30 | same | ok |
| `fact.study2.mastodon.n_stories` | 5 | same | ok |
| `fact.study2.n_facts` | 97 | same | ok |
| `fact.study2.n_generic_terms` | 69 | same | ok |
| `fact.study2.n_identifiers` | 167 | same | ok |
| `fact.study2.n_projects` | 3 | same | ok |
| `fact.study2.n_stories` | 15 | same | ok |
| `fact.tests.cli.deselected` | 0 | same | ok |
| `fact.tests.cli.error` | 0 | same | ok |
| `fact.tests.cli.failed` | 0 | same | ok |
| `fact.tests.cli.passed` | 33 | same | ok |
| `fact.tests.cli.skipped` | 0 | same | ok |
| `fact.tests.unit.deselected` | 3 | same | ok |
| `fact.tests.unit.error` | 0 | same | ok |
| `fact.tests.unit.failed` | 0 | same | ok |
| `fact.tests.unit.passed` | 485 | same | ok |
| `fact.tests.unit.skipped` | 0 | same | ok |
| `fact.threat.rated_entries` | 72 | same | ok |
| `fact.threat.rated_entries_cut` | 48 | same | ok |
| `fact.threshold.locked` | 0.4 | same | ok |
| `fact.threshold.locked_handoff` | 0.4 | same | ok |
| `fact.threshold.old` | 0.7 | same | ok |
| `fact.threshold.retriever_class_default` | 0.4 | same | ok |
| `fact.threshold.retriever_class_default_at_experiments` | 0.7 | same | ok |
| `may.count.both_zero` | 84 | same | ok |
| `may.count.diff_zero` | 85 | same | ok |
| `may.count.generations_total` | 3200 | same | ok |
| `may.count.hours_original` | 152771.292768081 | same | ok |
| `may.count.hours_with_reruns` | 158746.7654954642 | same | ok |
| `may.count.no_requirement` | 2 | same | ok |
| `may.count.no_requirement_mistral_keycloak` | 2 | same | ok |
| `may.count.no_requirement_where` | "mistral keycloak run 5 KC-US-001 baseline; mistral keycloak run 5 KC-US-003 rag" | same | ok |
| `may.count.rag_f1_zero` | 99 | same | ok |
| `may.count.story_pairs` | 160 | same | ok |
| `may.count.zs_f1_zero` | 115 | same | ok |
| `may.ee1.diff.recall_max` | 12.916666666666664 | same | ok |
| `may.ee1.diff.recall_min` | -9.895833333333334 | same | ok |
| `may.ee1.n_cells_pass` | 0 | same | ok |
| `may.ee1.rag.recall_max` | 0.16874999999999998 | same | ok |
| `may.ee1.rag.recall_min` | 0.03125 | same | ok |
| `may.ee1.verdict` | "not shown" | same | ok |
| `may.ee1.zero_shot.recall_max` | 0.22291666666666668 | same | ok |
| `may.ee1.zero_shot.recall_min` | 0.0 | same | ok |
| `may.gemma4.bitwarden.check.per_story_matches_report` | "yes" | same | ok |
| `may.gemma4.bitwarden.f1.d_z` | -0.32956736399357583 | same | ok |
| `may.gemma4.bitwarden.f1.diff_mean` | -6.125 | same | ok |
| `may.gemma4.bitwarden.f1.n_neg` | 2 | same | ok |
| `may.gemma4.bitwarden.f1.n_pos` | 3 | same | ok |
| `may.gemma4.bitwarden.f1.n_zero` | 3 | same | ok |
| `may.gemma4.bitwarden.f1.wilcoxon_p` | 0.8125 | same | ok |
| `may.gemma4.bitwarden.f1.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.gemma4.bitwarden.n_runs` | 10 | same | ok |
| `may.gemma4.bitwarden.n_runs_used` | 10 | same | ok |
| `may.gemma4.bitwarden.n_stories` | 8 | same | ok |
| `may.gemma4.bitwarden.precision.d_z` | -0.3438067582101128 | same | ok |
| `may.gemma4.bitwarden.precision.diff_mean` | -4.958333333333333 | same | ok |
| `may.gemma4.bitwarden.precision.n_neg` | 2 | same | ok |
| `may.gemma4.bitwarden.precision.n_pos` | 3 | same | ok |
| `may.gemma4.bitwarden.precision.n_zero` | 3 | same | ok |
| `may.gemma4.bitwarden.precision.wilcoxon_p` | 0.8125 | same | ok |
| `may.gemma4.bitwarden.precision.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.gemma4.bitwarden.rag.f1` | 0.04791717281628958 | same | ok |
| `may.gemma4.bitwarden.rag.f1_story_mean` | 0.051101190476190474 | same | ok |
| `may.gemma4.bitwarden.rag.precision` | 0.03744357340019187 | same | ok |
| `may.gemma4.bitwarden.rag.precision_story_mean` | 0.041041666666666664 | same | ok |
| `may.gemma4.bitwarden.rag.recall` | 0.06658730158730158 | same | ok |
| `may.gemma4.bitwarden.rag.recall_story_mean` | 0.06874999999999999 | same | ok |
| `may.gemma4.bitwarden.recall.d_z` | -0.32228521633818774 | same | ok |
| `may.gemma4.bitwarden.recall.diff_mean` | -8.4375 | same | ok |
| `may.gemma4.bitwarden.recall.n_neg` | 2 | same | ok |
| `may.gemma4.bitwarden.recall.n_pos` | 3 | same | ok |
| `may.gemma4.bitwarden.recall.n_zero` | 3 | same | ok |
| `may.gemma4.bitwarden.recall.wilcoxon_p` | 0.8125 | same | ok |
| `may.gemma4.bitwarden.recall.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.gemma4.bitwarden.retrieval_fallback_count` | 0 | same | ok |
| `may.gemma4.bitwarden.retrieval_median_len` | 6842.5 | same | ok |
| `may.gemma4.bitwarden.retrieval_min_len` | 987 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-001.f1_diff` | 11.833333333333334 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-001.f1_rag` | 0.22666666666666666 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-001.f1_zero_shot` | 0.10833333333333332 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-002.f1_diff` | 5.714285714285714 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-002.f1_rag` | 0.05714285714285715 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-003.f1_diff` | 0.0 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-003.f1_rag` | 0.0 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-004.f1_diff` | 0.0 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-004.f1_rag` | 0.0 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-005.f1_diff` | 0.0 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-005.f1_rag` | 0.0 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-005.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-006.f1_diff` | 2.5 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-006.f1_rag` | 0.025 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-007.f1_diff` | -43.333333333333336 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-007.f1_rag` | 0.1 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-007.f1_zero_shot` | 0.5333333333333333 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-008.f1_diff` | -25.71428571428571 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-008.f1_rag` | 0.0 | same | ok |
| `may.gemma4.bitwarden.story.bw-us-008.f1_zero_shot` | 0.2571428571428571 | same | ok |
| `may.gemma4.bitwarden.zero_shot.f1` | 0.1041366084129242 | same | ok |
| `may.gemma4.bitwarden.zero_shot.f1_story_mean` | 0.11235119047619047 | same | ok |
| `may.gemma4.bitwarden.zero_shot.precision` | 0.09379048838868465 | same | ok |
| `may.gemma4.bitwarden.zero_shot.precision_story_mean` | 0.090625 | same | ok |
| `may.gemma4.bitwarden.zero_shot.recall` | 0.11712413575416672 | same | ok |
| `may.gemma4.bitwarden.zero_shot.recall_story_mean` | 0.15312499999999998 | same | ok |
| `may.gemma4.gitlab.check.per_story_matches_report` | "yes" | same | ok |
| `may.gemma4.gitlab.f1.d_z` | 0.5303300858899106 | same | ok |
| `may.gemma4.gitlab.f1.diff_mean` | 7.5 | same | ok |
| `may.gemma4.gitlab.f1.n_neg` | 0 | same | ok |
| `may.gemma4.gitlab.f1.n_pos` | 2 | same | ok |
| `may.gemma4.gitlab.f1.n_zero` | 6 | same | ok |
| `may.gemma4.gitlab.f1.wilcoxon_p` | 0.5 | same | ok |
| `may.gemma4.gitlab.f1.wilcoxon_p_min` | 0.5 | same | ok |
| `may.gemma4.gitlab.n_runs` | 10 | same | ok |
| `may.gemma4.gitlab.n_runs_used` | 10 | same | ok |
| `may.gemma4.gitlab.n_stories` | 8 | same | ok |
| `may.gemma4.gitlab.precision.d_z` | 0.5379438275915392 | same | ok |
| `may.gemma4.gitlab.precision.diff_mean` | 5.416666666666667 | same | ok |
| `may.gemma4.gitlab.precision.n_neg` | 0 | same | ok |
| `may.gemma4.gitlab.precision.n_pos` | 2 | same | ok |
| `may.gemma4.gitlab.precision.n_zero` | 6 | same | ok |
| `may.gemma4.gitlab.precision.wilcoxon_p` | 0.5 | same | ok |
| `may.gemma4.gitlab.precision.wilcoxon_p_min` | 0.5 | same | ok |
| `may.gemma4.gitlab.rag.f1` | 0.06716793347385291 | same | ok |
| `may.gemma4.gitlab.rag.f1_story_mean` | 0.075 | same | ok |
| `may.gemma4.gitlab.rag.precision` | 0.05180885330671858 | same | ok |
| `may.gemma4.gitlab.rag.precision_story_mean` | 0.05416666666666667 | same | ok |
| `may.gemma4.gitlab.rag.recall` | 0.09551986584107328 | same | ok |
| `may.gemma4.gitlab.rag.recall_story_mean` | 0.12916666666666665 | same | ok |
| `may.gemma4.gitlab.recall.d_z` | 0.4997400571698497 | same | ok |
| `may.gemma4.gitlab.recall.diff_mean` | 12.916666666666664 | same | ok |
| `may.gemma4.gitlab.recall.n_neg` | 0 | same | ok |
| `may.gemma4.gitlab.recall.n_pos` | 2 | same | ok |
| `may.gemma4.gitlab.recall.n_zero` | 6 | same | ok |
| `may.gemma4.gitlab.recall.wilcoxon_p` | 0.5 | same | ok |
| `may.gemma4.gitlab.recall.wilcoxon_p_min` | 0.5 | same | ok |
| `may.gemma4.gitlab.retrieval_fallback_count` | 0 | same | ok |
| `may.gemma4.gitlab.retrieval_median_len` | 7931.0 | same | ok |
| `may.gemma4.gitlab.retrieval_min_len` | 820 | same | ok |
| `may.gemma4.gitlab.story.gl-us-001.f1_diff` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-001.f1_rag` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-002.f1_diff` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-002.f1_rag` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-003.f1_diff` | 25.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-003.f1_rag` | 0.25 | same | ok |
| `may.gemma4.gitlab.story.gl-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-004.f1_diff` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-004.f1_rag` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-005.f1_diff` | 35.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-005.f1_rag` | 0.35 | same | ok |
| `may.gemma4.gitlab.story.gl-us-005.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-006.f1_diff` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-006.f1_rag` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-007.f1_diff` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-007.f1_rag` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-008.f1_diff` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-008.f1_rag` | 0.0 | same | ok |
| `may.gemma4.gitlab.story.gl-us-008.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.gitlab.zero_shot.f1` | 0.0 | same | ok |
| `may.gemma4.gitlab.zero_shot.f1_story_mean` | 0.0 | same | ok |
| `may.gemma4.gitlab.zero_shot.precision` | 0.0 | same | ok |
| `may.gemma4.gitlab.zero_shot.precision_story_mean` | 0.0 | same | ok |
| `may.gemma4.gitlab.zero_shot.recall` | 0.0 | same | ok |
| `may.gemma4.gitlab.zero_shot.recall_story_mean` | 0.0 | same | ok |
| `may.gemma4.keycloak.check.per_story_matches_report` | "yes" | same | ok |
| `may.gemma4.keycloak.f1.d_z` | 0.45999210685794756 | same | ok |
| `may.gemma4.keycloak.f1.diff_mean` | 5.639880952380952 | same | ok |
| `may.gemma4.keycloak.f1.n_neg` | 1 | same | ok |
| `may.gemma4.keycloak.f1.n_pos` | 4 | same | ok |
| `may.gemma4.keycloak.f1.n_zero` | 3 | same | ok |
| `may.gemma4.keycloak.f1.wilcoxon_p` | 0.3125 | same | ok |
| `may.gemma4.keycloak.f1.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.gemma4.keycloak.n_runs` | 10 | same | ok |
| `may.gemma4.keycloak.n_runs_used` | 10 | same | ok |
| `may.gemma4.keycloak.n_stories` | 8 | same | ok |
| `may.gemma4.keycloak.precision.d_z` | 0.42314313472413956 | same | ok |
| `may.gemma4.keycloak.precision.diff_mean` | 3.979166666666667 | same | ok |
| `may.gemma4.keycloak.precision.n_neg` | 1 | same | ok |
| `may.gemma4.keycloak.precision.n_pos` | 4 | same | ok |
| `may.gemma4.keycloak.precision.n_zero` | 3 | same | ok |
| `may.gemma4.keycloak.precision.wilcoxon_p` | 0.3125 | same | ok |
| `may.gemma4.keycloak.precision.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.gemma4.keycloak.rag.f1` | 0.0654647116722825 | same | ok |
| `may.gemma4.keycloak.rag.f1_story_mean` | 0.071875 | same | ok |
| `may.gemma4.keycloak.rag.precision` | 0.04960561660561661 | same | ok |
| `may.gemma4.keycloak.rag.precision_story_mean` | 0.054375 | same | ok |
| `may.gemma4.keycloak.rag.recall` | 0.0963003663003663 | same | ok |
| `may.gemma4.keycloak.rag.recall_story_mean` | 0.10625 | same | ok |
| `may.gemma4.keycloak.recall.d_z` | 0.4948463015077891 | same | ok |
| `may.gemma4.keycloak.recall.diff_mean` | 8.958333333333334 | same | ok |
| `may.gemma4.keycloak.recall.n_neg` | 1 | same | ok |
| `may.gemma4.keycloak.recall.n_pos` | 4 | same | ok |
| `may.gemma4.keycloak.recall.n_zero` | 3 | same | ok |
| `may.gemma4.keycloak.recall.wilcoxon_p` | 0.25 | same | ok |
| `may.gemma4.keycloak.recall.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.gemma4.keycloak.retrieval_fallback_count` | 0 | same | ok |
| `may.gemma4.keycloak.retrieval_median_len` | 8993.5 | same | ok |
| `may.gemma4.keycloak.retrieval_min_len` | 6420 | same | ok |
| `may.gemma4.keycloak.story.kc-us-001.f1_diff` | 10.95238095238095 | same | ok |
| `may.gemma4.keycloak.story.kc-us-001.f1_rag` | 0.16666666666666666 | same | ok |
| `may.gemma4.keycloak.story.kc-us-001.f1_zero_shot` | 0.05714285714285715 | same | ok |
| `may.gemma4.keycloak.story.kc-us-002.f1_diff` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-002.f1_rag` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-003.f1_diff` | 33.33333333333333 | same | ok |
| `may.gemma4.keycloak.story.kc-us-003.f1_rag` | 0.3333333333333333 | same | ok |
| `may.gemma4.keycloak.story.kc-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-004.f1_diff` | 5.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-004.f1_rag` | 0.05 | same | ok |
| `may.gemma4.keycloak.story.kc-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-005.f1_diff` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-005.f1_rag` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-005.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-006.f1_diff` | 2.5 | same | ok |
| `may.gemma4.keycloak.story.kc-us-006.f1_rag` | 0.025 | same | ok |
| `may.gemma4.keycloak.story.kc-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-007.f1_diff` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-007.f1_rag` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-008.f1_diff` | -6.666666666666667 | same | ok |
| `may.gemma4.keycloak.story.kc-us-008.f1_rag` | 0.0 | same | ok |
| `may.gemma4.keycloak.story.kc-us-008.f1_zero_shot` | 0.06666666666666667 | same | ok |
| `may.gemma4.keycloak.zero_shot.f1` | 0.021781145683584708 | same | ok |
| `may.gemma4.keycloak.zero_shot.f1_story_mean` | 0.015476190476190477 | same | ok |
| `may.gemma4.keycloak.zero_shot.precision` | 0.020126072757651704 | same | ok |
| `may.gemma4.keycloak.zero_shot.precision_story_mean` | 0.014583333333333334 | same | ok |
| `may.gemma4.keycloak.zero_shot.recall` | 0.023735380116959064 | same | ok |
| `may.gemma4.keycloak.zero_shot.recall_story_mean` | 0.016666666666666666 | same | ok |
| `may.gemma4.mastodon.check.per_story_matches_report` | "yes" | same | ok |
| `may.gemma4.mastodon.f1.d_z` | 0.014998500224962453 | same | ok |
| `may.gemma4.mastodon.f1.diff_mean` | 0.044642857142856984 | same | ok |
| `may.gemma4.mastodon.f1.n_neg` | 1 | same | ok |
| `may.gemma4.mastodon.f1.n_pos` | 2 | same | ok |
| `may.gemma4.mastodon.f1.n_zero` | 5 | same | ok |
| `may.gemma4.mastodon.f1.wilcoxon_p` | 1.0 | same | ok |
| `may.gemma4.mastodon.f1.wilcoxon_p_min` | 0.25 | same | ok |
| `may.gemma4.mastodon.n_runs` | 10 | same | ok |
| `may.gemma4.mastodon.n_runs_used` | 10 | same | ok |
| `may.gemma4.mastodon.n_stories` | 8 | same | ok |
| `may.gemma4.mastodon.precision.d_z` | -0.06721660724223308 | same | ok |
| `may.gemma4.mastodon.precision.diff_mean` | -0.18749999999999983 | same | ok |
| `may.gemma4.mastodon.precision.n_neg` | 1 | same | ok |
| `may.gemma4.mastodon.precision.n_pos` | 2 | same | ok |
| `may.gemma4.mastodon.precision.n_zero` | 5 | same | ok |
| `may.gemma4.mastodon.precision.wilcoxon_p` | 1.0 | same | ok |
| `may.gemma4.mastodon.precision.wilcoxon_p_min` | 0.25 | same | ok |
| `may.gemma4.mastodon.rag.f1` | 0.025569555358375233 | same | ok |
| `may.gemma4.mastodon.rag.f1_story_mean` | 0.021875 | same | ok |
| `may.gemma4.mastodon.rag.precision` | 0.019583333333333335 | same | ok |
| `may.gemma4.mastodon.rag.precision_story_mean` | 0.016875 | same | ok |
| `may.gemma4.mastodon.rag.recall` | 0.03685457516339869 | same | ok |
| `may.gemma4.mastodon.rag.recall_story_mean` | 0.03125 | same | ok |
| `may.gemma4.mastodon.recall.d_z` | 0.1950473744013734 | same | ok |
| `may.gemma4.mastodon.recall.diff_mean` | 0.6249999999999999 | same | ok |
| `may.gemma4.mastodon.recall.n_neg` | 1 | same | ok |
| `may.gemma4.mastodon.recall.n_pos` | 2 | same | ok |
| `may.gemma4.mastodon.recall.n_zero` | 5 | same | ok |
| `may.gemma4.mastodon.recall.wilcoxon_p` | 1.0 | same | ok |
| `may.gemma4.mastodon.recall.wilcoxon_p_min` | 0.25 | same | ok |
| `may.gemma4.mastodon.retrieval_fallback_count` | 0 | same | ok |
| `may.gemma4.mastodon.retrieval_median_len` | 3456.0 | same | ok |
| `may.gemma4.mastodon.retrieval_min_len` | 828 | same | ok |
| `may.gemma4.mastodon.story.mt-us-001.f1_diff` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-001.f1_rag` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-002.f1_diff` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-002.f1_rag` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-003.f1_diff` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-003.f1_rag` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-004.f1_diff` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-004.f1_rag` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-005.f1_diff` | 3.3333333333333335 | same | ok |
| `may.gemma4.mastodon.story.mt-us-005.f1_rag` | 0.03333333333333333 | same | ok |
| `may.gemma4.mastodon.story.mt-us-005.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-006.f1_diff` | 3.3333333333333335 | same | ok |
| `may.gemma4.mastodon.story.mt-us-006.f1_rag` | 0.03333333333333333 | same | ok |
| `may.gemma4.mastodon.story.mt-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-007.f1_diff` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-007.f1_rag` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mastodon.story.mt-us-008.f1_diff` | -6.309523809523811 | same | ok |
| `may.gemma4.mastodon.story.mt-us-008.f1_rag` | 0.10833333333333332 | same | ok |
| `may.gemma4.mastodon.story.mt-us-008.f1_zero_shot` | 0.17142857142857143 | same | ok |
| `may.gemma4.mastodon.zero_shot.f1` | 0.03053882360685955 | same | ok |
| `may.gemma4.mastodon.zero_shot.f1_story_mean` | 0.02142857142857143 | same | ok |
| `may.gemma4.mastodon.zero_shot.precision` | 0.02669631093544137 | same | ok |
| `may.gemma4.mastodon.zero_shot.precision_story_mean` | 0.01875 | same | ok |
| `may.gemma4.mastodon.zero_shot.recall` | 0.03570261437908497 | same | ok |
| `may.gemma4.mastodon.zero_shot.recall_story_mean` | 0.025 | same | ok |
| `may.gemma4.mattermost.check.per_story_matches_report` | "yes" | same | ok |
| `may.gemma4.mattermost.f1.d_z` | -0.08810202247855857 | same | ok |
| `may.gemma4.mattermost.f1.diff_mean` | -0.4285714285714291 | same | ok |
| `may.gemma4.mattermost.f1.n_neg` | 1 | same | ok |
| `may.gemma4.mattermost.f1.n_pos` | 2 | same | ok |
| `may.gemma4.mattermost.f1.n_zero` | 5 | same | ok |
| `may.gemma4.mattermost.f1.wilcoxon_p` | 1.0 | same | ok |
| `may.gemma4.mattermost.f1.wilcoxon_p_min` | 0.25 | same | ok |
| `may.gemma4.mattermost.n_runs` | 10 | same | ok |
| `may.gemma4.mattermost.n_runs_used` | 10 | same | ok |
| `may.gemma4.mattermost.n_stories` | 8 | same | ok |
| `may.gemma4.mattermost.precision.d_z` | -0.13955824781865347 | same | ok |
| `may.gemma4.mattermost.precision.diff_mean` | -0.5625 | same | ok |
| `may.gemma4.mattermost.precision.n_neg` | 1 | same | ok |
| `may.gemma4.mattermost.precision.n_pos` | 2 | same | ok |
| `may.gemma4.mattermost.precision.n_zero` | 5 | same | ok |
| `may.gemma4.mattermost.precision.wilcoxon_p` | 1.0 | same | ok |
| `may.gemma4.mattermost.precision.wilcoxon_p_min` | 0.25 | same | ok |
| `may.gemma4.mattermost.rag.f1` | 0.03138970650071483 | same | ok |
| `may.gemma4.mattermost.rag.f1_story_mean` | 0.024999999999999998 | same | ok |
| `may.gemma4.mattermost.rag.precision` | 0.02314132104454685 | same | ok |
| `may.gemma4.mattermost.rag.precision_story_mean` | 0.019375 | same | ok |
| `may.gemma4.mattermost.rag.recall` | 0.04886904761904762 | same | ok |
| `may.gemma4.mattermost.rag.recall_story_mean` | 0.035416666666666666 | same | ok |
| `may.gemma4.mattermost.recall.d_z` | 1.3501557207219671e-17 | same | ok |
| `may.gemma4.mattermost.recall.diff_mean` | 8.673617379884035e-17 | same | ok |
| `may.gemma4.mattermost.recall.n_neg` | 1 | same | ok |
| `may.gemma4.mattermost.recall.n_pos` | 2 | same | ok |
| `may.gemma4.mattermost.recall.n_zero` | 5 | same | ok |
| `may.gemma4.mattermost.recall.wilcoxon_p` | 1.0 | same | ok |
| `may.gemma4.mattermost.recall.wilcoxon_p_min` | 0.25 | same | ok |
| `may.gemma4.mattermost.retrieval_fallback_count` | 0 | same | ok |
| `may.gemma4.mattermost.retrieval_median_len` | 5742.5 | same | ok |
| `may.gemma4.mattermost.retrieval_min_len` | 1921 | same | ok |
| `may.gemma4.mattermost.story.mm-us-001.f1_diff` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-001.f1_rag` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-002.f1_diff` | 2.5 | same | ok |
| `may.gemma4.mattermost.story.mm-us-002.f1_rag` | 0.025 | same | ok |
| `may.gemma4.mattermost.story.mm-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-003.f1_diff` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-003.f1_rag` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-004.f1_diff` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-004.f1_rag` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-005.f1_diff` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-005.f1_rag` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-005.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-006.f1_diff` | -11.428571428571429 | same | ok |
| `may.gemma4.mattermost.story.mm-us-006.f1_rag` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-006.f1_zero_shot` | 0.1142857142857143 | same | ok |
| `may.gemma4.mattermost.story.mm-us-007.f1_diff` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-007.f1_rag` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.gemma4.mattermost.story.mm-us-008.f1_diff` | 5.4999999999999964 | same | ok |
| `may.gemma4.mattermost.story.mm-us-008.f1_rag` | 0.175 | same | ok |
| `may.gemma4.mattermost.story.mm-us-008.f1_zero_shot` | 0.12000000000000002 | same | ok |
| `may.gemma4.mattermost.zero_shot.f1` | 0.03444303852698634 | same | ok |
| `may.gemma4.mattermost.zero_shot.f1_story_mean` | 0.02928571428571429 | same | ok |
| `may.gemma4.mattermost.zero_shot.precision` | 0.029376811594202894 | same | ok |
| `may.gemma4.mattermost.zero_shot.precision_story_mean` | 0.025 | same | ok |
| `may.gemma4.mattermost.zero_shot.recall` | 0.04162581699346405 | same | ok |
| `may.gemma4.mattermost.zero_shot.recall_story_mean` | 0.035416666666666666 | same | ok |
| `may.mistral.bitwarden.check.per_story_matches_report` | "yes" | same | ok |
| `may.mistral.bitwarden.f1.d_z` | -0.31939442994928546 | same | ok |
| `may.mistral.bitwarden.f1.diff_mean` | -6.574404761904762 | same | ok |
| `may.mistral.bitwarden.f1.n_neg` | 4 | same | ok |
| `may.mistral.bitwarden.f1.n_pos` | 3 | same | ok |
| `may.mistral.bitwarden.f1.n_zero` | 1 | same | ok |
| `may.mistral.bitwarden.f1.wilcoxon_p` | 0.578125 | same | ok |
| `may.mistral.bitwarden.f1.wilcoxon_p_min` | 0.015625 | same | ok |
| `may.mistral.bitwarden.n_runs` | 10 | same | ok |
| `may.mistral.bitwarden.n_runs_used` | 10 | same | ok |
| `may.mistral.bitwarden.n_stories` | 8 | same | ok |
| `may.mistral.bitwarden.precision.d_z` | -0.31647724826927587 | same | ok |
| `may.mistral.bitwarden.precision.diff_mean` | -4.866071428571428 | same | ok |
| `may.mistral.bitwarden.precision.n_neg` | 4 | same | ok |
| `may.mistral.bitwarden.precision.n_pos` | 3 | same | ok |
| `may.mistral.bitwarden.precision.n_zero` | 1 | same | ok |
| `may.mistral.bitwarden.precision.wilcoxon_p` | 0.5 | same | ok |
| `may.mistral.bitwarden.precision.wilcoxon_p_min` | 0.015625 | same | ok |
| `may.mistral.bitwarden.rag.f1` | 0.0879728930267342 | same | ok |
| `may.mistral.bitwarden.rag.f1_story_mean` | 0.07660714285714286 | same | ok |
| `may.mistral.bitwarden.rag.precision` | 0.06274131274131274 | same | ok |
| `may.mistral.bitwarden.rag.precision_story_mean` | 0.0575 | same | ok |
| `may.mistral.bitwarden.rag.recall` | 0.14731203007518795 | same | ok |
| `may.mistral.bitwarden.rag.recall_story_mean` | 0.12395833333333332 | same | ok |
| `may.mistral.bitwarden.recall.d_z` | -0.29998641960046657 | same | ok |
| `may.mistral.bitwarden.recall.diff_mean` | -9.895833333333334 | same | ok |
| `may.mistral.bitwarden.recall.n_neg` | 4 | same | ok |
| `may.mistral.bitwarden.recall.n_pos` | 3 | same | ok |
| `may.mistral.bitwarden.recall.n_zero` | 1 | same | ok |
| `may.mistral.bitwarden.recall.wilcoxon_p` | 0.578125 | same | ok |
| `may.mistral.bitwarden.recall.wilcoxon_p_min` | 0.015625 | same | ok |
| `may.mistral.bitwarden.retrieval_fallback_count` | 0 | same | ok |
| `may.mistral.bitwarden.retrieval_median_len` | 6809.0 | same | ok |
| `may.mistral.bitwarden.retrieval_min_len` | 2255 | same | ok |
| `may.mistral.bitwarden.story.bw-us-001.f1_diff` | -10.825396825396826 | same | ok |
| `may.mistral.bitwarden.story.bw-us-001.f1_rag` | 0.2 | same | ok |
| `may.mistral.bitwarden.story.bw-us-001.f1_zero_shot` | 0.3082539682539683 | same | ok |
| `may.mistral.bitwarden.story.bw-us-002.f1_diff` | 19.0 | same | ok |
| `may.mistral.bitwarden.story.bw-us-002.f1_rag` | 0.19 | same | ok |
| `may.mistral.bitwarden.story.bw-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.bitwarden.story.bw-us-003.f1_diff` | 13.714285714285715 | same | ok |
| `may.mistral.bitwarden.story.bw-us-003.f1_rag` | 0.13714285714285715 | same | ok |
| `may.mistral.bitwarden.story.bw-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.bitwarden.story.bw-us-004.f1_diff` | 0.0 | same | ok |
| `may.mistral.bitwarden.story.bw-us-004.f1_rag` | 0.0 | same | ok |
| `may.mistral.bitwarden.story.bw-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.bitwarden.story.bw-us-005.f1_diff` | -11.071428571428573 | same | ok |
| `may.mistral.bitwarden.story.bw-us-005.f1_rag` | 0.0 | same | ok |
| `may.mistral.bitwarden.story.bw-us-005.f1_zero_shot` | 0.11071428571428572 | same | ok |
| `may.mistral.bitwarden.story.bw-us-006.f1_diff` | 5.714285714285714 | same | ok |
| `may.mistral.bitwarden.story.bw-us-006.f1_rag` | 0.05714285714285715 | same | ok |
| `may.mistral.bitwarden.story.bw-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.bitwarden.story.bw-us-007.f1_diff` | -41.66666666666667 | same | ok |
| `may.mistral.bitwarden.story.bw-us-007.f1_rag` | 0.028571428571428574 | same | ok |
| `may.mistral.bitwarden.story.bw-us-007.f1_zero_shot` | 0.44523809523809527 | same | ok |
| `may.mistral.bitwarden.story.bw-us-008.f1_diff` | -27.460317460317462 | same | ok |
| `may.mistral.bitwarden.story.bw-us-008.f1_rag` | 0.0 | same | ok |
| `may.mistral.bitwarden.story.bw-us-008.f1_zero_shot` | 0.2746031746031746 | same | ok |
| `may.mistral.bitwarden.zero_shot.f1` | 0.149820485564178 | same | ok |
| `may.mistral.bitwarden.zero_shot.f1_story_mean` | 0.1423511904761905 | same | ok |
| `may.mistral.bitwarden.zero_shot.precision` | 0.11245876298507876 | same | ok |
| `may.mistral.bitwarden.zero_shot.precision_story_mean` | 0.10616071428571429 | same | ok |
| `may.mistral.bitwarden.zero_shot.recall` | 0.2246611627106983 | same | ok |
| `may.mistral.bitwarden.zero_shot.recall_story_mean` | 0.22291666666666668 | same | ok |
| `may.mistral.gitlab.check.per_story_matches_report` | "yes" | same | ok |
| `may.mistral.gitlab.f1.d_z` | -0.2845018988006817 | same | ok |
| `may.mistral.gitlab.f1.diff_mean` | -2.2936507936507935 | same | ok |
| `may.mistral.gitlab.f1.n_neg` | 3 | same | ok |
| `may.mistral.gitlab.f1.n_pos` | 1 | same | ok |
| `may.mistral.gitlab.f1.n_zero` | 4 | same | ok |
| `may.mistral.gitlab.f1.wilcoxon_p` | 0.625 | same | ok |
| `may.mistral.gitlab.f1.wilcoxon_p_min` | 0.125 | same | ok |
| `may.mistral.gitlab.n_runs` | 10 | same | ok |
| `may.mistral.gitlab.n_runs_used` | 10 | same | ok |
| `may.mistral.gitlab.n_stories` | 8 | same | ok |
| `may.mistral.gitlab.precision.d_z` | -0.3204206680560006 | same | ok |
| `may.mistral.gitlab.precision.diff_mean` | -1.6666666666666659 | same | ok |
| `may.mistral.gitlab.precision.n_neg` | 3 | same | ok |
| `may.mistral.gitlab.precision.n_pos` | 1 | same | ok |
| `may.mistral.gitlab.precision.n_zero` | 4 | same | ok |
| `may.mistral.gitlab.precision.wilcoxon_p` | 0.375 | same | ok |
| `may.mistral.gitlab.precision.wilcoxon_p_min` | 0.125 | same | ok |
| `may.mistral.gitlab.rag.f1` | 0.0352101914893906 | same | ok |
| `may.mistral.gitlab.rag.f1_story_mean` | 0.03777777777777778 | same | ok |
| `may.mistral.gitlab.rag.precision` | 0.024734050591813973 | same | ok |
| `may.mistral.gitlab.rag.precision_story_mean` | 0.025833333333333337 | same | ok |
| `may.mistral.gitlab.rag.recall` | 0.06123943437023932 | same | ok |
| `may.mistral.gitlab.rag.recall_story_mean` | 0.07291666666666667 | same | ok |
| `may.mistral.gitlab.recall.d_z` | -0.22029895878408795 | same | ok |
| `may.mistral.gitlab.recall.diff_mean` | -4.375 | same | ok |
| `may.mistral.gitlab.recall.n_neg` | 3 | same | ok |
| `may.mistral.gitlab.recall.n_pos` | 1 | same | ok |
| `may.mistral.gitlab.recall.n_zero` | 4 | same | ok |
| `may.mistral.gitlab.recall.wilcoxon_p` | 0.625 | same | ok |
| `may.mistral.gitlab.recall.wilcoxon_p_min` | 0.125 | same | ok |
| `may.mistral.gitlab.retrieval_fallback_count` | 0 | same | ok |
| `may.mistral.gitlab.retrieval_median_len` | 8402.0 | same | ok |
| `may.mistral.gitlab.retrieval_min_len` | 1204 | same | ok |
| `may.mistral.gitlab.story.gl-us-001.f1_diff` | 0.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-001.f1_rag` | 0.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-002.f1_diff` | 0.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-002.f1_rag` | 0.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-003.f1_diff` | -0.6349206349206354 | same | ok |
| `may.mistral.gitlab.story.gl-us-003.f1_rag` | 0.02222222222222222 | same | ok |
| `may.mistral.gitlab.story.gl-us-003.f1_zero_shot` | 0.028571428571428574 | same | ok |
| `may.mistral.gitlab.story.gl-us-004.f1_diff` | 0.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-004.f1_rag` | 0.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-005.f1_diff` | 8.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-005.f1_rag` | 0.08 | same | ok |
| `may.mistral.gitlab.story.gl-us-005.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-006.f1_diff` | -20.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-006.f1_rag` | 0.028571428571428574 | same | ok |
| `may.mistral.gitlab.story.gl-us-006.f1_zero_shot` | 0.2285714285714286 | same | ok |
| `may.mistral.gitlab.story.gl-us-007.f1_diff` | -5.7142857142857135 | same | ok |
| `may.mistral.gitlab.story.gl-us-007.f1_rag` | 0.17142857142857143 | same | ok |
| `may.mistral.gitlab.story.gl-us-007.f1_zero_shot` | 0.22857142857142856 | same | ok |
| `may.mistral.gitlab.story.gl-us-008.f1_diff` | 0.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-008.f1_rag` | 0.0 | same | ok |
| `may.mistral.gitlab.story.gl-us-008.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.gitlab.zero_shot.f1` | 0.059330755083034724 | same | ok |
| `may.mistral.gitlab.zero_shot.f1_story_mean` | 0.060714285714285714 | same | ok |
| `may.mistral.gitlab.zero_shot.precision` | 0.04204085731949509 | same | ok |
| `may.mistral.gitlab.zero_shot.precision_story_mean` | 0.042499999999999996 | same | ok |
| `may.mistral.gitlab.zero_shot.recall` | 0.10103937728937729 | same | ok |
| `may.mistral.gitlab.zero_shot.recall_story_mean` | 0.11666666666666667 | same | ok |
| `may.mistral.keycloak.check.per_story_matches_report` | "yes" | same | ok |
| `may.mistral.keycloak.f1.d_z` | 0.059767311688476786 | same | ok |
| `may.mistral.keycloak.f1.diff_mean` | 0.546626984126984 | same | ok |
| `may.mistral.keycloak.f1.n_neg` | 4 | same | ok |
| `may.mistral.keycloak.f1.n_pos` | 1 | same | ok |
| `may.mistral.keycloak.f1.n_zero` | 3 | same | ok |
| `may.mistral.keycloak.f1.wilcoxon_p` | 0.625 | same | ok |
| `may.mistral.keycloak.f1.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.mistral.keycloak.n_runs` | 10 | same | ok |
| `may.mistral.keycloak.n_runs_used` | 10 | same | ok |
| `may.mistral.keycloak.n_stories` | 8 | same | ok |
| `may.mistral.keycloak.precision.d_z` | 0.10591258639691324 | same | ok |
| `may.mistral.keycloak.precision.diff_mean` | 0.6964285714285713 | same | ok |
| `may.mistral.keycloak.precision.n_neg` | 4 | same | ok |
| `may.mistral.keycloak.precision.n_pos` | 1 | same | ok |
| `may.mistral.keycloak.precision.n_zero` | 3 | same | ok |
| `may.mistral.keycloak.precision.wilcoxon_p` | 0.625 | same | ok |
| `may.mistral.keycloak.precision.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.mistral.keycloak.rag.f1` | 0.06971224853577793 | same | ok |
| `may.mistral.keycloak.rag.f1_story_mean` | 0.057499999999999996 | same | ok |
| `may.mistral.keycloak.rag.precision` | 0.049800020885547205 | same | ok |
| `may.mistral.keycloak.rag.precision_story_mean` | 0.04541666666666666 | same | ok |
| `may.mistral.keycloak.rag.recall` | 0.11658263305322128 | same | ok |
| `may.mistral.keycloak.rag.recall_story_mean` | 0.07916666666666668 | same | ok |
| `may.mistral.keycloak.recall.d_z` | -0.06526852630329037 | same | ok |
| `may.mistral.keycloak.recall.diff_mean` | -1.0416666666666665 | same | ok |
| `may.mistral.keycloak.recall.n_neg` | 4 | same | ok |
| `may.mistral.keycloak.recall.n_pos` | 1 | same | ok |
| `may.mistral.keycloak.recall.n_zero` | 3 | same | ok |
| `may.mistral.keycloak.recall.wilcoxon_p` | 0.625 | same | ok |
| `may.mistral.keycloak.recall.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.mistral.keycloak.retrieval_fallback_count` | 0 | same | ok |
| `may.mistral.keycloak.retrieval_median_len` | 9121.0 | same | ok |
| `may.mistral.keycloak.retrieval_min_len` | 0 | same | ok |
| `may.mistral.keycloak.story.kc-us-001.f1_diff` | -2.2222222222222223 | same | ok |
| `may.mistral.keycloak.story.kc-us-001.f1_rag` | 0.0 | same | ok |
| `may.mistral.keycloak.story.kc-us-001.f1_zero_shot` | 0.022222222222222223 | same | ok |
| `may.mistral.keycloak.story.kc-us-002.f1_diff` | 0.0 | same | ok |
| `may.mistral.keycloak.story.kc-us-002.f1_rag` | 0.0 | same | ok |
| `may.mistral.keycloak.story.kc-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.keycloak.story.kc-us-003.f1_diff` | 22.142857142857142 | same | ok |
| `may.mistral.keycloak.story.kc-us-003.f1_rag` | 0.37 | same | ok |
| `may.mistral.keycloak.story.kc-us-003.f1_zero_shot` | 0.14857142857142858 | same | ok |
| `may.mistral.keycloak.story.kc-us-004.f1_diff` | -2.5 | same | ok |
| `may.mistral.keycloak.story.kc-us-004.f1_rag` | 0.0 | same | ok |
| `may.mistral.keycloak.story.kc-us-004.f1_zero_shot` | 0.025 | same | ok |
| `may.mistral.keycloak.story.kc-us-005.f1_diff` | -5.714285714285714 | same | ok |
| `may.mistral.keycloak.story.kc-us-005.f1_rag` | 0.0 | same | ok |
| `may.mistral.keycloak.story.kc-us-005.f1_zero_shot` | 0.05714285714285715 | same | ok |
| `may.mistral.keycloak.story.kc-us-006.f1_diff` | 0.0 | same | ok |
| `may.mistral.keycloak.story.kc-us-006.f1_rag` | 0.0 | same | ok |
| `may.mistral.keycloak.story.kc-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.keycloak.story.kc-us-007.f1_diff` | 0.0 | same | ok |
| `may.mistral.keycloak.story.kc-us-007.f1_rag` | 0.0 | same | ok |
| `may.mistral.keycloak.story.kc-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.keycloak.story.kc-us-008.f1_diff` | -7.333333333333333 | same | ok |
| `may.mistral.keycloak.story.kc-us-008.f1_rag` | 0.09 | same | ok |
| `may.mistral.keycloak.story.kc-us-008.f1_zero_shot` | 0.16333333333333333 | same | ok |
| `may.mistral.keycloak.zero_shot.f1` | 0.04726561542491393 | same | ok |
| `may.mistral.keycloak.zero_shot.f1_story_mean` | 0.05203373015873016 | same | ok |
| `may.mistral.keycloak.zero_shot.precision` | 0.03391704109021596 | same | ok |
| `may.mistral.keycloak.zero_shot.precision_story_mean` | 0.03845238095238095 | same | ok |
| `may.mistral.keycloak.zero_shot.recall` | 0.0788600696688932 | same | ok |
| `may.mistral.keycloak.zero_shot.recall_story_mean` | 0.08958333333333333 | same | ok |
| `may.mistral.mastodon.check.per_story_matches_report` | "yes" | same | ok |
| `may.mistral.mastodon.f1.d_z` | 0.007966167832004052 | same | ok |
| `may.mistral.mastodon.f1.diff_mean` | 0.06349206349206367 | same | ok |
| `may.mistral.mastodon.f1.n_neg` | 2 | same | ok |
| `may.mistral.mastodon.f1.n_pos` | 3 | same | ok |
| `may.mistral.mastodon.f1.n_zero` | 3 | same | ok |
| `may.mistral.mastodon.f1.wilcoxon_p` | 1.0 | same | ok |
| `may.mistral.mastodon.f1.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.mistral.mastodon.n_runs` | 10 | same | ok |
| `may.mistral.mastodon.n_runs_used` | 10 | same | ok |
| `may.mistral.mastodon.n_stories` | 8 | same | ok |
| `may.mistral.mastodon.precision.d_z` | 0.02507044973618029 | same | ok |
| `may.mistral.mastodon.precision.diff_mean` | 0.14583333333333293 | same | ok |
| `may.mistral.mastodon.precision.n_neg` | 2 | same | ok |
| `may.mistral.mastodon.precision.n_pos` | 3 | same | ok |
| `may.mistral.mastodon.precision.n_zero` | 3 | same | ok |
| `may.mistral.mastodon.precision.wilcoxon_p` | 1.0 | same | ok |
| `may.mistral.mastodon.precision.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.mistral.mastodon.rag.f1` | 0.07859359473886625 | same | ok |
| `may.mistral.mastodon.rag.f1_story_mean` | 0.07087301587301588 | same | ok |
| `may.mistral.mastodon.rag.precision` | 0.056380502253416245 | same | ok |
| `may.mistral.mastodon.rag.precision_story_mean` | 0.051458333333333335 | same | ok |
| `may.mistral.mastodon.rag.recall` | 0.12997886874047865 | same | ok |
| `may.mistral.mastodon.rag.recall_story_mean` | 0.11666666666666667 | same | ok |
| `may.mistral.mastodon.recall.d_z` | -0.016727848475361264 | same | ok |
| `may.mistral.mastodon.recall.diff_mean` | -0.2083333333333332 | same | ok |
| `may.mistral.mastodon.recall.n_neg` | 2 | same | ok |
| `may.mistral.mastodon.recall.n_pos` | 3 | same | ok |
| `may.mistral.mastodon.recall.n_zero` | 3 | same | ok |
| `may.mistral.mastodon.recall.wilcoxon_p` | 1.0 | same | ok |
| `may.mistral.mastodon.recall.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.mistral.mastodon.retrieval_fallback_count` | 0 | same | ok |
| `may.mistral.mastodon.retrieval_median_len` | 3432.5 | same | ok |
| `may.mistral.mastodon.retrieval_min_len` | 1102 | same | ok |
| `may.mistral.mastodon.story.mt-us-001.f1_diff` | 0.0 | same | ok |
| `may.mistral.mastodon.story.mt-us-001.f1_rag` | 0.0 | same | ok |
| `may.mistral.mastodon.story.mt-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.mastodon.story.mt-us-002.f1_diff` | 0.0 | same | ok |
| `may.mistral.mastodon.story.mt-us-002.f1_rag` | 0.0 | same | ok |
| `may.mistral.mastodon.story.mt-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.mastodon.story.mt-us-003.f1_diff` | 2.222222222222222 | same | ok |
| `may.mistral.mastodon.story.mt-us-003.f1_rag` | 0.02222222222222222 | same | ok |
| `may.mistral.mastodon.story.mt-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.mastodon.story.mt-us-004.f1_diff` | 0.0 | same | ok |
| `may.mistral.mastodon.story.mt-us-004.f1_rag` | 0.0 | same | ok |
| `may.mistral.mastodon.story.mt-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.mastodon.story.mt-us-005.f1_diff` | -12.19047619047619 | same | ok |
| `may.mistral.mastodon.story.mt-us-005.f1_rag` | 0.17333333333333334 | same | ok |
| `may.mistral.mastodon.story.mt-us-005.f1_zero_shot` | 0.29523809523809524 | same | ok |
| `may.mistral.mastodon.story.mt-us-006.f1_diff` | 9.523809523809524 | same | ok |
| `may.mistral.mastodon.story.mt-us-006.f1_rag` | 0.09523809523809523 | same | ok |
| `may.mistral.mastodon.story.mt-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.mastodon.story.mt-us-007.f1_diff` | -9.523809523809524 | same | ok |
| `may.mistral.mastodon.story.mt-us-007.f1_rag` | 0.0 | same | ok |
| `may.mistral.mastodon.story.mt-us-007.f1_zero_shot` | 0.09523809523809523 | same | ok |
| `may.mistral.mastodon.story.mt-us-008.f1_diff` | 10.476190476190478 | same | ok |
| `may.mistral.mastodon.story.mt-us-008.f1_rag` | 0.2761904761904762 | same | ok |
| `may.mistral.mastodon.story.mt-us-008.f1_zero_shot` | 0.17142857142857143 | same | ok |
| `may.mistral.mastodon.zero_shot.f1` | 0.0692244078918117 | same | ok |
| `may.mistral.mastodon.zero_shot.f1_story_mean` | 0.07023809523809524 | same | ok |
| `may.mistral.mastodon.zero_shot.precision` | 0.04951849605251402 | same | ok |
| `may.mistral.mastodon.zero_shot.precision_story_mean` | 0.05 | same | ok |
| `may.mistral.mastodon.zero_shot.recall` | 0.11516573295985062 | same | ok |
| `may.mistral.mastodon.zero_shot.recall_story_mean` | 0.11875 | same | ok |
| `may.mistral.mattermost.check.per_story_matches_report` | "yes" | same | ok |
| `may.mistral.mattermost.f1.d_z` | -0.1843207969020813 | same | ok |
| `may.mistral.mattermost.f1.diff_mean` | -0.5863095238095248 | same | ok |
| `may.mistral.mattermost.f1.n_neg` | 2 | same | ok |
| `may.mistral.mattermost.f1.n_pos` | 1 | same | ok |
| `may.mistral.mattermost.f1.n_zero` | 5 | same | ok |
| `may.mistral.mattermost.f1.wilcoxon_p` | 1.0 | same | ok |
| `may.mistral.mattermost.f1.wilcoxon_p_min` | 0.25 | same | ok |
| `may.mistral.mattermost.n_runs` | 10 | same | ok |
| `may.mistral.mattermost.n_runs_used` | 10 | same | ok |
| `may.mistral.mattermost.n_stories` | 8 | same | ok |
| `may.mistral.mattermost.precision.d_z` | -0.2323475864397209 | same | ok |
| `may.mistral.mattermost.precision.diff_mean` | -0.6041666666666664 | same | ok |
| `may.mistral.mattermost.precision.n_neg` | 2 | same | ok |
| `may.mistral.mattermost.precision.n_pos` | 1 | same | ok |
| `may.mistral.mattermost.precision.n_zero` | 5 | same | ok |
| `may.mistral.mattermost.precision.wilcoxon_p` | 0.75 | same | ok |
| `may.mistral.mattermost.precision.wilcoxon_p_min` | 0.25 | same | ok |
| `may.mistral.mattermost.rag.f1` | 0.041937525437525436 | same | ok |
| `may.mistral.mattermost.rag.f1_story_mean` | 0.051349206349206346 | same | ok |
| `may.mistral.mattermost.rag.precision` | 0.028763206526364417 | same | ok |
| `may.mistral.mattermost.rag.precision_story_mean` | 0.03270833333333333 | same | ok |
| `may.mistral.mattermost.rag.recall` | 0.07751373626373625 | same | ok |
| `may.mistral.mattermost.rag.recall_story_mean` | 0.12291666666666667 | same | ok |
| `may.mistral.mattermost.recall.d_z` | 0.19094065395649343 | same | ok |
| `may.mistral.mattermost.recall.diff_mean` | 0.8333333333333338 | same | ok |
| `may.mistral.mattermost.recall.n_neg` | 1 | same | ok |
| `may.mistral.mattermost.recall.n_pos` | 2 | same | ok |
| `may.mistral.mattermost.recall.n_zero` | 5 | same | ok |
| `may.mistral.mattermost.recall.wilcoxon_p` | 0.75 | same | ok |
| `may.mistral.mattermost.recall.wilcoxon_p_min` | 0.25 | same | ok |
| `may.mistral.mattermost.retrieval_fallback_count` | 0 | same | ok |
| `may.mistral.mattermost.retrieval_median_len` | 5694.0 | same | ok |
| `may.mistral.mattermost.retrieval_min_len` | 3078 | same | ok |
| `may.mistral.mattermost.story.mm-us-001.f1_diff` | -4.722222222222222 | same | ok |
| `may.mistral.mattermost.story.mm-us-001.f1_rag` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-001.f1_zero_shot` | 0.04722222222222222 | same | ok |
| `may.mistral.mattermost.story.mm-us-002.f1_diff` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-002.f1_rag` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-003.f1_diff` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-003.f1_rag` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-004.f1_diff` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-004.f1_rag` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-005.f1_diff` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-005.f1_rag` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-005.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-006.f1_diff` | 5.079365079365079 | same | ok |
| `may.mistral.mattermost.story.mm-us-006.f1_rag` | 0.050793650793650794 | same | ok |
| `may.mistral.mattermost.story.mm-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-007.f1_diff` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-007.f1_rag` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.mistral.mattermost.story.mm-us-008.f1_diff` | -5.047619047619056 | same | ok |
| `may.mistral.mattermost.story.mm-us-008.f1_rag` | 0.36 | same | ok |
| `may.mistral.mattermost.story.mm-us-008.f1_zero_shot` | 0.41047619047619055 | same | ok |
| `may.mistral.mattermost.zero_shot.f1` | 0.049042098890838395 | same | ok |
| `may.mistral.mattermost.zero_shot.f1_story_mean` | 0.057212301587301596 | same | ok |
| `may.mistral.mattermost.zero_shot.precision` | 0.034853252316487615 | same | ok |
| `may.mistral.mattermost.zero_shot.precision_story_mean` | 0.03875 | same | ok |
| `may.mistral.mattermost.zero_shot.recall` | 0.08293040293040292 | same | ok |
| `may.mistral.mattermost.zero_shot.recall_story_mean` | 0.11458333333333333 | same | ok |
| `may.n_cells` | 20 | same | ok |
| `may.n_cells_as_registered` | 20 | same | ok |
| `may.n_cells_retrieval_failure` | 0 | same | ok |
| `may.qwen3.bitwarden.check.per_story_matches_report` | "yes" | same | ok |
| `may.qwen3.bitwarden.f1.d_z` | -0.39972517300278715 | same | ok |
| `may.qwen3.bitwarden.f1.diff_mean` | -6.437500000000002 | same | ok |
| `may.qwen3.bitwarden.f1.n_neg` | 2 | same | ok |
| `may.qwen3.bitwarden.f1.n_pos` | 2 | same | ok |
| `may.qwen3.bitwarden.f1.n_zero` | 4 | same | ok |
| `may.qwen3.bitwarden.f1.wilcoxon_p` | 0.625 | same | ok |
| `may.qwen3.bitwarden.f1.wilcoxon_p_min` | 0.125 | same | ok |
| `may.qwen3.bitwarden.n_runs` | 10 | same | ok |
| `may.qwen3.bitwarden.n_runs_used` | 10 | same | ok |
| `may.qwen3.bitwarden.n_stories` | 8 | same | ok |
| `may.qwen3.bitwarden.precision.d_z` | -0.41143897388888395 | same | ok |
| `may.qwen3.bitwarden.precision.diff_mean` | -5.625 | same | ok |
| `may.qwen3.bitwarden.precision.n_neg` | 2 | same | ok |
| `may.qwen3.bitwarden.precision.n_pos` | 2 | same | ok |
| `may.qwen3.bitwarden.precision.n_zero` | 4 | same | ok |
| `may.qwen3.bitwarden.precision.wilcoxon_p` | 0.625 | same | ok |
| `may.qwen3.bitwarden.precision.wilcoxon_p_min` | 0.125 | same | ok |
| `may.qwen3.bitwarden.rag.f1` | 0.0273150769741859 | same | ok |
| `may.qwen3.bitwarden.rag.f1_story_mean` | 0.024017857142857143 | same | ok |
| `may.qwen3.bitwarden.rag.precision` | 0.019373659373659376 | same | ok |
| `may.qwen3.bitwarden.rag.precision_story_mean` | 0.017708333333333333 | same | ok |
| `may.qwen3.bitwarden.rag.recall` | 0.046309523809523814 | same | ok |
| `may.qwen3.bitwarden.rag.recall_story_mean` | 0.040625 | same | ok |
| `may.qwen3.bitwarden.recall.d_z` | -0.3734463648314777 | same | ok |
| `may.qwen3.bitwarden.recall.diff_mean` | -7.187499999999999 | same | ok |
| `may.qwen3.bitwarden.recall.n_neg` | 2 | same | ok |
| `may.qwen3.bitwarden.recall.n_pos` | 2 | same | ok |
| `may.qwen3.bitwarden.recall.n_zero` | 4 | same | ok |
| `may.qwen3.bitwarden.recall.wilcoxon_p` | 0.625 | same | ok |
| `may.qwen3.bitwarden.recall.wilcoxon_p_min` | 0.125 | same | ok |
| `may.qwen3.bitwarden.retrieval_fallback_count` | 0 | same | ok |
| `may.qwen3.bitwarden.retrieval_median_len` | 6837.5 | same | ok |
| `may.qwen3.bitwarden.retrieval_min_len` | 987 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-001.f1_diff` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-001.f1_rag` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-002.f1_diff` | 9.5 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-002.f1_rag` | 0.095 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-003.f1_diff` | 2.857142857142857 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-003.f1_rag` | 0.028571428571428574 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-004.f1_diff` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-004.f1_rag` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-005.f1_diff` | -29.714285714285722 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-005.f1_rag` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-005.f1_zero_shot` | 0.2971428571428572 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-006.f1_diff` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-006.f1_rag` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-007.f1_diff` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-007.f1_rag` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-008.f1_diff` | -34.142857142857146 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-008.f1_rag` | 0.06857142857142857 | same | ok |
| `may.qwen3.bitwarden.story.bw-us-008.f1_zero_shot` | 0.41000000000000003 | same | ok |
| `may.qwen3.bitwarden.zero_shot.f1` | 0.10062954150245551 | same | ok |
| `may.qwen3.bitwarden.zero_shot.f1_story_mean` | 0.08839285714285716 | same | ok |
| `may.qwen3.bitwarden.zero_shot.precision` | 0.08328487776313862 | same | ok |
| `may.qwen3.bitwarden.zero_shot.precision_story_mean` | 0.07395833333333333 | same | ok |
| `may.qwen3.bitwarden.zero_shot.recall` | 0.12716153127917834 | same | ok |
| `may.qwen3.bitwarden.zero_shot.recall_story_mean` | 0.1125 | same | ok |
| `may.qwen3.gitlab.check.per_story_matches_report` | "yes" | same | ok |
| `may.qwen3.gitlab.f1.d_z` | -0.3359318802086913 | same | ok |
| `may.qwen3.gitlab.f1.diff_mean` | -3.517857142857143 | same | ok |
| `may.qwen3.gitlab.f1.n_neg` | 2 | same | ok |
| `may.qwen3.gitlab.f1.n_pos` | 2 | same | ok |
| `may.qwen3.gitlab.f1.n_zero` | 4 | same | ok |
| `may.qwen3.gitlab.f1.wilcoxon_p` | 0.75 | same | ok |
| `may.qwen3.gitlab.f1.wilcoxon_p_min` | 0.125 | same | ok |
| `may.qwen3.gitlab.n_runs` | 10 | same | ok |
| `may.qwen3.gitlab.n_runs_used` | 10 | same | ok |
| `may.qwen3.gitlab.n_stories` | 8 | same | ok |
| `may.qwen3.gitlab.precision.d_z` | -0.35832674352927646 | same | ok |
| `may.qwen3.gitlab.precision.diff_mean` | -3.145833333333333 | same | ok |
| `may.qwen3.gitlab.precision.n_neg` | 2 | same | ok |
| `may.qwen3.gitlab.precision.n_pos` | 1 | same | ok |
| `may.qwen3.gitlab.precision.n_zero` | 5 | same | ok |
| `may.qwen3.gitlab.precision.wilcoxon_p` | 0.5 | same | ok |
| `may.qwen3.gitlab.precision.wilcoxon_p_min` | 0.25 | same | ok |
| `may.qwen3.gitlab.rag.f1` | 0.02417948717948718 | same | ok |
| `may.qwen3.gitlab.rag.f1_story_mean` | 0.027142857142857142 | same | ok |
| `may.qwen3.gitlab.rag.precision` | 0.016295242611032084 | same | ok |
| `may.qwen3.gitlab.rag.precision_story_mean` | 0.0175 | same | ok |
| `may.qwen3.gitlab.rag.recall` | 0.046886446886446886 | same | ok |
| `may.qwen3.gitlab.rag.recall_story_mean` | 0.0625 | same | ok |
| `may.qwen3.gitlab.recall.d_z` | -0.21459876881973802 | same | ok |
| `may.qwen3.gitlab.recall.diff_mean` | -2.9166666666666665 | same | ok |
| `may.qwen3.gitlab.recall.n_neg` | 2 | same | ok |
| `may.qwen3.gitlab.recall.n_pos` | 2 | same | ok |
| `may.qwen3.gitlab.recall.n_zero` | 4 | same | ok |
| `may.qwen3.gitlab.recall.wilcoxon_p` | 1.0 | same | ok |
| `may.qwen3.gitlab.recall.wilcoxon_p_min` | 0.125 | same | ok |
| `may.qwen3.gitlab.retrieval_fallback_count` | 0 | same | ok |
| `may.qwen3.gitlab.retrieval_median_len` | 7801.0 | same | ok |
| `may.qwen3.gitlab.retrieval_min_len` | 820 | same | ok |
| `may.qwen3.gitlab.story.gl-us-001.f1_diff` | -2.857142857142857 | same | ok |
| `may.qwen3.gitlab.story.gl-us-001.f1_rag` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-001.f1_zero_shot` | 0.028571428571428574 | same | ok |
| `may.qwen3.gitlab.story.gl-us-002.f1_diff` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-002.f1_rag` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-003.f1_diff` | 2.857142857142857 | same | ok |
| `may.qwen3.gitlab.story.gl-us-003.f1_rag` | 0.028571428571428574 | same | ok |
| `may.qwen3.gitlab.story.gl-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-004.f1_diff` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-004.f1_rag` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-005.f1_diff` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-005.f1_rag` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-005.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-006.f1_diff` | 1.0000000000000009 | same | ok |
| `may.qwen3.gitlab.story.gl-us-006.f1_rag` | 0.16 | same | ok |
| `may.qwen3.gitlab.story.gl-us-006.f1_zero_shot` | 0.15 | same | ok |
| `may.qwen3.gitlab.story.gl-us-007.f1_diff` | -29.142857142857142 | same | ok |
| `may.qwen3.gitlab.story.gl-us-007.f1_rag` | 0.028571428571428574 | same | ok |
| `may.qwen3.gitlab.story.gl-us-007.f1_zero_shot` | 0.32 | same | ok |
| `may.qwen3.gitlab.story.gl-us-008.f1_diff` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-008.f1_rag` | 0.0 | same | ok |
| `may.qwen3.gitlab.story.gl-us-008.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.gitlab.zero_shot.f1` | 0.058937323784175745 | same | ok |
| `may.qwen3.gitlab.zero_shot.f1_story_mean` | 0.06232142857142857 | same | ok |
| `may.qwen3.gitlab.zero_shot.precision` | 0.045202482702482706 | same | ok |
| `may.qwen3.gitlab.zero_shot.precision_story_mean` | 0.04895833333333333 | same | ok |
| `may.qwen3.gitlab.zero_shot.recall` | 0.08487845487845487 | same | ok |
| `may.qwen3.gitlab.zero_shot.recall_story_mean` | 0.09166666666666667 | same | ok |
| `may.qwen3.keycloak.check.per_story_matches_report` | "yes" | same | ok |
| `may.qwen3.keycloak.f1.d_z` | 0.3233016105823946 | same | ok |
| `may.qwen3.keycloak.f1.diff_mean` | 0.5892857142857145 | same | ok |
| `may.qwen3.keycloak.f1.n_neg` | 1 | same | ok |
| `may.qwen3.keycloak.f1.n_pos` | 2 | same | ok |
| `may.qwen3.keycloak.f1.n_zero` | 5 | same | ok |
| `may.qwen3.keycloak.f1.wilcoxon_p` | 0.5 | same | ok |
| `may.qwen3.keycloak.f1.wilcoxon_p_min` | 0.25 | same | ok |
| `may.qwen3.keycloak.n_runs` | 10 | same | ok |
| `may.qwen3.keycloak.n_runs_used` | 10 | same | ok |
| `may.qwen3.keycloak.n_stories` | 8 | same | ok |
| `may.qwen3.keycloak.precision.d_z` | -0.37226079734283446 | same | ok |
| `may.qwen3.keycloak.precision.diff_mean` | -1.1250000000000002 | same | ok |
| `may.qwen3.keycloak.precision.n_neg` | 2 | same | ok |
| `may.qwen3.keycloak.precision.n_pos` | 1 | same | ok |
| `may.qwen3.keycloak.precision.n_zero` | 5 | same | ok |
| `may.qwen3.keycloak.precision.wilcoxon_p` | 0.5 | same | ok |
| `may.qwen3.keycloak.precision.wilcoxon_p_min` | 0.25 | same | ok |
| `may.qwen3.keycloak.rag.f1` | 0.07480429331956932 | same | ok |
| `may.qwen3.keycloak.rag.f1_story_mean` | 0.08297619047619048 | same | ok |
| `may.qwen3.keycloak.rag.precision` | 0.05113091644282346 | same | ok |
| `may.qwen3.keycloak.rag.precision_story_mean` | 0.05604166666666666 | same | ok |
| `may.qwen3.keycloak.rag.recall` | 0.13976356976356977 | same | ok |
| `may.qwen3.keycloak.rag.recall_story_mean` | 0.16874999999999998 | same | ok |
| `may.qwen3.keycloak.recall.d_z` | 0.5947027229392251 | same | ok |
| `may.qwen3.keycloak.recall.diff_mean` | 7.083333333333333 | same | ok |
| `may.qwen3.keycloak.recall.n_neg` | 0 | same | ok |
| `may.qwen3.keycloak.recall.n_pos` | 3 | same | ok |
| `may.qwen3.keycloak.recall.n_zero` | 5 | same | ok |
| `may.qwen3.keycloak.recall.wilcoxon_p` | 0.25 | same | ok |
| `may.qwen3.keycloak.recall.wilcoxon_p_min` | 0.25 | same | ok |
| `may.qwen3.keycloak.retrieval_fallback_count` | 0 | same | ok |
| `may.qwen3.keycloak.retrieval_median_len` | 8866.5 | same | ok |
| `may.qwen3.keycloak.retrieval_min_len` | 6420 | same | ok |
| `may.qwen3.keycloak.story.kc-us-001.f1_diff` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-001.f1_rag` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-002.f1_diff` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-002.f1_rag` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-003.f1_diff` | 3.3333333333333326 | same | ok |
| `may.qwen3.keycloak.story.kc-us-003.f1_rag` | 0.3333333333333333 | same | ok |
| `may.qwen3.keycloak.story.kc-us-003.f1_zero_shot` | 0.3 | same | ok |
| `may.qwen3.keycloak.story.kc-us-004.f1_diff` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-004.f1_rag` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-005.f1_diff` | -1.9523809523809499 | same | ok |
| `may.qwen3.keycloak.story.kc-us-005.f1_rag` | 0.29714285714285715 | same | ok |
| `may.qwen3.keycloak.story.kc-us-005.f1_zero_shot` | 0.31666666666666665 | same | ok |
| `may.qwen3.keycloak.story.kc-us-006.f1_diff` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-006.f1_rag` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-007.f1_diff` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-007.f1_rag` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.keycloak.story.kc-us-008.f1_diff` | 3.3333333333333335 | same | ok |
| `may.qwen3.keycloak.story.kc-us-008.f1_rag` | 0.03333333333333333 | same | ok |
| `may.qwen3.keycloak.story.kc-us-008.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.keycloak.zero_shot.f1` | 0.07676243475703129 | same | ok |
| `may.qwen3.keycloak.zero_shot.f1_story_mean` | 0.07708333333333334 | same | ok |
| `may.qwen3.keycloak.zero_shot.precision` | 0.06555827505827505 | same | ok |
| `may.qwen3.keycloak.zero_shot.precision_story_mean` | 0.06729166666666667 | same | ok |
| `may.qwen3.keycloak.zero_shot.recall` | 0.09271585827313382 | same | ok |
| `may.qwen3.keycloak.zero_shot.recall_story_mean` | 0.09791666666666665 | same | ok |
| `may.qwen3.mastodon.check.per_story_matches_report` | "yes" | same | ok |
| `may.qwen3.mastodon.f1.d_z` | 0.33936952602617576 | same | ok |
| `may.qwen3.mastodon.f1.diff_mean` | 2.6428571428571437 | same | ok |
| `may.qwen3.mastodon.f1.n_neg` | 1 | same | ok |
| `may.qwen3.mastodon.f1.n_pos` | 1 | same | ok |
| `may.qwen3.mastodon.f1.n_zero` | 6 | same | ok |
| `may.qwen3.mastodon.f1.wilcoxon_p` | 1.0 | same | ok |
| `may.qwen3.mastodon.f1.wilcoxon_p_min` | 0.5 | same | ok |
| `may.qwen3.mastodon.n_runs` | 10 | same | ok |
| `may.qwen3.mastodon.n_runs_used` | 10 | same | ok |
| `may.qwen3.mastodon.n_stories` | 8 | same | ok |
| `may.qwen3.mastodon.precision.d_z` | 0.3017113255936996 | same | ok |
| `may.qwen3.mastodon.precision.diff_mean` | 1.7500000000000002 | same | ok |
| `may.qwen3.mastodon.precision.n_neg` | 1 | same | ok |
| `may.qwen3.mastodon.precision.n_pos` | 1 | same | ok |
| `may.qwen3.mastodon.precision.n_zero` | 6 | same | ok |
| `may.qwen3.mastodon.precision.wilcoxon_p` | 1.0 | same | ok |
| `may.qwen3.mastodon.precision.wilcoxon_p_min` | 0.5 | same | ok |
| `may.qwen3.mastodon.rag.f1` | 0.06982742903065353 | same | ok |
| `may.qwen3.mastodon.rag.f1_story_mean` | 0.059761904761904766 | same | ok |
| `may.qwen3.mastodon.rag.precision` | 0.04907274683590473 | same | ok |
| `may.qwen3.mastodon.rag.precision_story_mean` | 0.043125 | same | ok |
| `may.qwen3.mastodon.rag.recall` | 0.12109943977591035 | same | ok |
| `may.qwen3.mastodon.rag.recall_story_mean` | 0.1 | same | ok |
| `may.qwen3.mastodon.recall.d_z` | 0.42476729126911555 | same | ok |
| `may.qwen3.mastodon.recall.diff_mean` | 5.208333333333334 | same | ok |
| `may.qwen3.mastodon.recall.n_neg` | 0 | same | ok |
| `may.qwen3.mastodon.recall.n_pos` | 2 | same | ok |
| `may.qwen3.mastodon.recall.n_zero` | 6 | same | ok |
| `may.qwen3.mastodon.recall.wilcoxon_p` | 0.5 | same | ok |
| `may.qwen3.mastodon.recall.wilcoxon_p_min` | 0.5 | same | ok |
| `may.qwen3.mastodon.retrieval_fallback_count` | 0 | same | ok |
| `may.qwen3.mastodon.retrieval_median_len` | 3189.5 | same | ok |
| `may.qwen3.mastodon.retrieval_min_len` | 828 | same | ok |
| `may.qwen3.mastodon.story.mt-us-001.f1_diff` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-001.f1_rag` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-002.f1_diff` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-002.f1_rag` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-003.f1_diff` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-003.f1_rag` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-004.f1_diff` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-004.f1_rag` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-005.f1_diff` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-005.f1_rag` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-005.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-006.f1_diff` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-006.f1_rag` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-007.f1_diff` | 21.90476190476191 | same | ok |
| `may.qwen3.mastodon.story.mt-us-007.f1_rag` | 0.21904761904761907 | same | ok |
| `may.qwen3.mastodon.story.mt-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mastodon.story.mt-us-008.f1_diff` | -0.7619047619047581 | same | ok |
| `may.qwen3.mastodon.story.mt-us-008.f1_rag` | 0.2590476190476191 | same | ok |
| `may.qwen3.mastodon.story.mt-us-008.f1_zero_shot` | 0.26666666666666666 | same | ok |
| `may.qwen3.mastodon.zero_shot.f1` | 0.037489868933175394 | same | ok |
| `may.qwen3.mastodon.zero_shot.f1_story_mean` | 0.03333333333333333 | same | ok |
| `may.qwen3.mastodon.zero_shot.precision` | 0.029206007764618642 | same | ok |
| `may.qwen3.mastodon.zero_shot.precision_story_mean` | 0.025625 | same | ok |
| `may.qwen3.mastodon.zero_shot.recall` | 0.052369281045751635 | same | ok |
| `may.qwen3.mastodon.zero_shot.recall_story_mean` | 0.04791666666666666 | same | ok |
| `may.qwen3.mattermost.check.per_story_matches_report` | "yes" | same | ok |
| `may.qwen3.mattermost.f1.d_z` | 0.7195856011931353 | same | ok |
| `may.qwen3.mattermost.f1.diff_mean` | 5.670634920634922 | same | ok |
| `may.qwen3.mattermost.f1.n_neg` | 0 | same | ok |
| `may.qwen3.mattermost.f1.n_pos` | 3 | same | ok |
| `may.qwen3.mattermost.f1.n_zero` | 5 | same | ok |
| `may.qwen3.mattermost.f1.wilcoxon_p` | 0.25 | same | ok |
| `may.qwen3.mattermost.f1.wilcoxon_p_min` | 0.25 | same | ok |
| `may.qwen3.mattermost.n_runs` | 10 | same | ok |
| `may.qwen3.mattermost.n_runs_used` | 10 | same | ok |
| `may.qwen3.mattermost.n_stories` | 8 | same | ok |
| `may.qwen3.mattermost.precision.d_z` | 0.7218093534680521 | same | ok |
| `may.qwen3.mattermost.precision.diff_mean` | 3.6875 | same | ok |
| `may.qwen3.mattermost.precision.n_neg` | 0 | same | ok |
| `may.qwen3.mattermost.precision.n_pos` | 3 | same | ok |
| `may.qwen3.mattermost.precision.n_zero` | 5 | same | ok |
| `may.qwen3.mattermost.precision.wilcoxon_p` | 0.25 | same | ok |
| `may.qwen3.mattermost.precision.wilcoxon_p_min` | 0.25 | same | ok |
| `may.qwen3.mattermost.rag.f1` | 0.07000494716011958 | same | ok |
| `may.qwen3.mattermost.rag.f1_story_mean` | 0.07753968253968255 | same | ok |
| `may.qwen3.mattermost.rag.precision` | 0.0485156567152716 | same | ok |
| `may.qwen3.mattermost.rag.precision_story_mean` | 0.05145833333333333 | same | ok |
| `may.qwen3.mattermost.rag.recall` | 0.12596988795518207 | same | ok |
| `may.qwen3.mattermost.rag.recall_story_mean` | 0.16666666666666666 | same | ok |
| `may.qwen3.mattermost.recall.d_z` | 0.6689633580806178 | same | ok |
| `may.qwen3.mattermost.recall.diff_mean` | 12.916666666666664 | same | ok |
| `may.qwen3.mattermost.recall.n_neg` | 0 | same | ok |
| `may.qwen3.mattermost.recall.n_pos` | 3 | same | ok |
| `may.qwen3.mattermost.recall.n_zero` | 5 | same | ok |
| `may.qwen3.mattermost.recall.wilcoxon_p` | 0.25 | same | ok |
| `may.qwen3.mattermost.recall.wilcoxon_p_min` | 0.25 | same | ok |
| `may.qwen3.mattermost.retrieval_fallback_count` | 0 | same | ok |
| `may.qwen3.mattermost.retrieval_median_len` | 5919.5 | same | ok |
| `may.qwen3.mattermost.retrieval_min_len` | 1921 | same | ok |
| `may.qwen3.mattermost.story.mm-us-001.f1_diff` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-001.f1_rag` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-002.f1_diff` | 13.714285714285715 | same | ok |
| `may.qwen3.mattermost.story.mm-us-002.f1_rag` | 0.13714285714285715 | same | ok |
| `may.qwen3.mattermost.story.mm-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-003.f1_diff` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-003.f1_rag` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-004.f1_diff` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-004.f1_rag` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-005.f1_diff` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-005.f1_rag` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-005.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-006.f1_diff` | 14.603174603174605 | same | ok |
| `may.qwen3.mattermost.story.mm-us-006.f1_rag` | 0.14603174603174604 | same | ok |
| `may.qwen3.mattermost.story.mm-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-007.f1_diff` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-007.f1_rag` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen3.mattermost.story.mm-us-008.f1_diff` | 17.047619047619055 | same | ok |
| `may.qwen3.mattermost.story.mm-us-008.f1_rag` | 0.3371428571428572 | same | ok |
| `may.qwen3.mattermost.story.mm-us-008.f1_zero_shot` | 0.16666666666666666 | same | ok |
| `may.qwen3.mattermost.zero_shot.f1` | 0.02100980100980101 | same | ok |
| `may.qwen3.mattermost.zero_shot.f1_story_mean` | 0.020833333333333332 | same | ok |
| `may.qwen3.mattermost.zero_shot.precision` | 0.015584249084249085 | same | ok |
| `may.qwen3.mattermost.zero_shot.precision_story_mean` | 0.014583333333333332 | same | ok |
| `may.qwen3.mattermost.zero_shot.recall` | 0.032259407259407256 | same | ok |
| `may.qwen3.mattermost.zero_shot.recall_story_mean` | 0.0375 | same | ok |
| `may.qwen36.bitwarden.check.per_story_matches_report` | "yes" | same | ok |
| `may.qwen36.bitwarden.f1.d_z` | 0.5462607643851669 | same | ok |
| `may.qwen36.bitwarden.f1.diff_mean` | 2.550595238095238 | same | ok |
| `may.qwen36.bitwarden.f1.n_neg` | 1 | same | ok |
| `may.qwen36.bitwarden.f1.n_pos` | 3 | same | ok |
| `may.qwen36.bitwarden.f1.n_zero` | 4 | same | ok |
| `may.qwen36.bitwarden.f1.wilcoxon_p` | 0.25 | same | ok |
| `may.qwen36.bitwarden.f1.wilcoxon_p_min` | 0.125 | same | ok |
| `may.qwen36.bitwarden.n_runs` | 10 | same | ok |
| `may.qwen36.bitwarden.n_runs_used` | 10 | same | ok |
| `may.qwen36.bitwarden.n_stories` | 8 | same | ok |
| `may.qwen36.bitwarden.precision.d_z` | 0.5579588750750232 | same | ok |
| `may.qwen36.bitwarden.precision.diff_mean` | 1.8541666666666667 | same | ok |
| `may.qwen36.bitwarden.precision.n_neg` | 1 | same | ok |
| `may.qwen36.bitwarden.precision.n_pos` | 3 | same | ok |
| `may.qwen36.bitwarden.precision.n_zero` | 4 | same | ok |
| `may.qwen36.bitwarden.precision.wilcoxon_p` | 0.25 | same | ok |
| `may.qwen36.bitwarden.precision.wilcoxon_p_min` | 0.125 | same | ok |
| `may.qwen36.bitwarden.rag.f1` | 0.03584563584563585 | same | ok |
| `may.qwen36.bitwarden.rag.f1_story_mean` | 0.030505952380952384 | same | ok |
| `may.qwen36.bitwarden.rag.precision` | 0.026485411140583552 | same | ok |
| `may.qwen36.bitwarden.rag.precision_story_mean` | 0.022708333333333334 | same | ok |
| `may.qwen36.bitwarden.rag.recall` | 0.056336996336996334 | same | ok |
| `may.qwen36.bitwarden.rag.recall_story_mean` | 0.05 | same | ok |
| `may.qwen36.bitwarden.recall.d_z` | 0.5040161287741853 | same | ok |
| `may.qwen36.bitwarden.recall.diff_mean` | 4.375 | same | ok |
| `may.qwen36.bitwarden.recall.n_neg` | 0 | same | ok |
| `may.qwen36.bitwarden.recall.n_pos` | 3 | same | ok |
| `may.qwen36.bitwarden.recall.n_zero` | 5 | same | ok |
| `may.qwen36.bitwarden.recall.wilcoxon_p` | 0.25 | same | ok |
| `may.qwen36.bitwarden.recall.wilcoxon_p_min` | 0.25 | same | ok |
| `may.qwen36.bitwarden.retrieval_fallback_count` | 0 | same | ok |
| `may.qwen36.bitwarden.retrieval_median_len` | 6874.5 | same | ok |
| `may.qwen36.bitwarden.retrieval_min_len` | 987 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-001.f1_diff` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-001.f1_rag` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-002.f1_diff` | 5.714285714285714 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-002.f1_rag` | 0.05714285714285715 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-003.f1_diff` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-003.f1_rag` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-004.f1_diff` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-004.f1_rag` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-005.f1_diff` | 12.85714285714286 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-005.f1_rag` | 0.1285714285714286 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-005.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-006.f1_diff` | 2.5 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-006.f1_rag` | 0.025 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-007.f1_diff` | -0.6666666666666667 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-007.f1_rag` | 0.03333333333333333 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-007.f1_zero_shot` | 0.04 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-008.f1_diff` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-008.f1_rag` | 0.0 | same | ok |
| `may.qwen36.bitwarden.story.bw-us-008.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.bitwarden.zero_shot.f1` | 0.005128205128205127 | same | ok |
| `may.qwen36.bitwarden.zero_shot.f1_story_mean` | 0.005 | same | ok |
| `may.qwen36.bitwarden.zero_shot.precision` | 0.004166666666666667 | same | ok |
| `may.qwen36.bitwarden.zero_shot.precision_story_mean` | 0.004166666666666667 | same | ok |
| `may.qwen36.bitwarden.zero_shot.recall` | 0.006666666666666666 | same | ok |
| `may.qwen36.bitwarden.zero_shot.recall_story_mean` | 0.00625 | same | ok |
| `may.qwen36.gitlab.check.per_story_matches_report` | "yes" | same | ok |
| `may.qwen36.gitlab.f1.d_z` | 0.34776223326380634 | same | ok |
| `may.qwen36.gitlab.f1.diff_mean` | 3.4375000000000004 | same | ok |
| `may.qwen36.gitlab.f1.n_neg` | 1 | same | ok |
| `may.qwen36.gitlab.f1.n_pos` | 2 | same | ok |
| `may.qwen36.gitlab.f1.n_zero` | 5 | same | ok |
| `may.qwen36.gitlab.f1.wilcoxon_p` | 0.5 | same | ok |
| `may.qwen36.gitlab.f1.wilcoxon_p_min` | 0.25 | same | ok |
| `may.qwen36.gitlab.n_runs` | 10 | same | ok |
| `may.qwen36.gitlab.n_runs_used` | 10 | same | ok |
| `may.qwen36.gitlab.n_stories` | 8 | same | ok |
| `may.qwen36.gitlab.precision.d_z` | 0.34186221315667287 | same | ok |
| `may.qwen36.gitlab.precision.diff_mean` | 2.5416666666666665 | same | ok |
| `may.qwen36.gitlab.precision.n_neg` | 1 | same | ok |
| `may.qwen36.gitlab.precision.n_pos` | 2 | same | ok |
| `may.qwen36.gitlab.precision.n_zero` | 5 | same | ok |
| `may.qwen36.gitlab.precision.wilcoxon_p` | 0.5 | same | ok |
| `may.qwen36.gitlab.precision.wilcoxon_p_min` | 0.25 | same | ok |
| `may.qwen36.gitlab.rag.f1` | 0.05319639539204757 | same | ok |
| `may.qwen36.gitlab.rag.f1_story_mean` | 0.05625 | same | ok |
| `may.qwen36.gitlab.rag.precision` | 0.040046940330384355 | same | ok |
| `may.qwen36.gitlab.rag.precision_story_mean` | 0.04145833333333333 | same | ok |
| `may.qwen36.gitlab.rag.recall` | 0.07931071551427589 | same | ok |
| `may.qwen36.gitlab.rag.recall_story_mean` | 0.08958333333333333 | same | ok |
| `may.qwen36.gitlab.recall.d_z` | 0.36158972114370413 | same | ok |
| `may.qwen36.gitlab.recall.diff_mean` | 5.416666666666667 | same | ok |
| `may.qwen36.gitlab.recall.n_neg` | 1 | same | ok |
| `may.qwen36.gitlab.recall.n_pos` | 2 | same | ok |
| `may.qwen36.gitlab.recall.n_zero` | 5 | same | ok |
| `may.qwen36.gitlab.recall.wilcoxon_p` | 0.5 | same | ok |
| `may.qwen36.gitlab.recall.wilcoxon_p_min` | 0.25 | same | ok |
| `may.qwen36.gitlab.retrieval_fallback_count` | 0 | same | ok |
| `may.qwen36.gitlab.retrieval_median_len` | 7941.0 | same | ok |
| `may.qwen36.gitlab.retrieval_min_len` | 879 | same | ok |
| `may.qwen36.gitlab.story.gl-us-001.f1_diff` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-001.f1_rag` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-002.f1_diff` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-002.f1_rag` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-003.f1_diff` | 21.666666666666664 | same | ok |
| `may.qwen36.gitlab.story.gl-us-003.f1_rag` | 0.21666666666666665 | same | ok |
| `may.qwen36.gitlab.story.gl-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-004.f1_diff` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-004.f1_rag` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-005.f1_diff` | 15.000000000000002 | same | ok |
| `may.qwen36.gitlab.story.gl-us-005.f1_rag` | 0.2 | same | ok |
| `may.qwen36.gitlab.story.gl-us-005.f1_zero_shot` | 0.05 | same | ok |
| `may.qwen36.gitlab.story.gl-us-006.f1_diff` | -9.166666666666668 | same | ok |
| `may.qwen36.gitlab.story.gl-us-006.f1_rag` | 0.03333333333333333 | same | ok |
| `may.qwen36.gitlab.story.gl-us-006.f1_zero_shot` | 0.125 | same | ok |
| `may.qwen36.gitlab.story.gl-us-007.f1_diff` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-007.f1_rag` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-008.f1_diff` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-008.f1_rag` | 0.0 | same | ok |
| `may.qwen36.gitlab.story.gl-us-008.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.gitlab.zero_shot.f1` | 0.022333333333333334 | same | ok |
| `may.qwen36.gitlab.zero_shot.f1_story_mean` | 0.021875 | same | ok |
| `may.qwen36.gitlab.zero_shot.precision` | 0.016971153846153844 | same | ok |
| `may.qwen36.gitlab.zero_shot.precision_story_mean` | 0.016041666666666666 | same | ok |
| `may.qwen36.gitlab.zero_shot.recall` | 0.03269841269841269 | same | ok |
| `may.qwen36.gitlab.zero_shot.recall_story_mean` | 0.035416666666666666 | same | ok |
| `may.qwen36.keycloak.check.per_story_matches_report` | "yes" | same | ok |
| `may.qwen36.keycloak.f1.d_z` | 0.08554167925580726 | same | ok |
| `may.qwen36.keycloak.f1.diff_mean` | 0.7559523809523812 | same | ok |
| `may.qwen36.keycloak.f1.n_neg` | 3 | same | ok |
| `may.qwen36.keycloak.f1.n_pos` | 2 | same | ok |
| `may.qwen36.keycloak.f1.n_zero` | 3 | same | ok |
| `may.qwen36.keycloak.f1.wilcoxon_p` | 0.8125 | same | ok |
| `may.qwen36.keycloak.f1.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.qwen36.keycloak.n_runs` | 10 | same | ok |
| `may.qwen36.keycloak.n_runs_used` | 10 | same | ok |
| `may.qwen36.keycloak.n_stories` | 8 | same | ok |
| `may.qwen36.keycloak.precision.d_z` | 0.09870420019984542 | same | ok |
| `may.qwen36.keycloak.precision.diff_mean` | 0.6666666666666667 | same | ok |
| `may.qwen36.keycloak.precision.n_neg` | 3 | same | ok |
| `may.qwen36.keycloak.precision.n_pos` | 2 | same | ok |
| `may.qwen36.keycloak.precision.n_zero` | 3 | same | ok |
| `may.qwen36.keycloak.precision.wilcoxon_p` | 0.8125 | same | ok |
| `may.qwen36.keycloak.precision.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.qwen36.keycloak.rag.f1` | 0.052231767449158764 | same | ok |
| `may.qwen36.keycloak.rag.f1_story_mean` | 0.047380952380952385 | same | ok |
| `may.qwen36.keycloak.rag.precision` | 0.03916981741119672 | same | ok |
| `may.qwen36.keycloak.rag.precision_story_mean` | 0.036875 | same | ok |
| `may.qwen36.keycloak.rag.recall` | 0.07858516483516483 | same | ok |
| `may.qwen36.keycloak.rag.recall_story_mean` | 0.07083333333333333 | same | ok |
| `may.qwen36.keycloak.recall.d_z` | 0.047198758164566465 | same | ok |
| `may.qwen36.keycloak.recall.diff_mean` | 0.6250000000000002 | same | ok |
| `may.qwen36.keycloak.recall.n_neg` | 3 | same | ok |
| `may.qwen36.keycloak.recall.n_pos` | 2 | same | ok |
| `may.qwen36.keycloak.recall.n_zero` | 3 | same | ok |
| `may.qwen36.keycloak.recall.wilcoxon_p` | 1.0 | same | ok |
| `may.qwen36.keycloak.recall.wilcoxon_p_min` | 0.0625 | same | ok |
| `may.qwen36.keycloak.retrieval_fallback_count` | 0 | same | ok |
| `may.qwen36.keycloak.retrieval_median_len` | 9014.0 | same | ok |
| `may.qwen36.keycloak.retrieval_min_len` | 7033 | same | ok |
| `may.qwen36.keycloak.story.kc-us-001.f1_diff` | 12.857142857142856 | same | ok |
| `may.qwen36.keycloak.story.kc-us-001.f1_rag` | 0.12857142857142856 | same | ok |
| `may.qwen36.keycloak.story.kc-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.keycloak.story.kc-us-002.f1_diff` | 0.0 | same | ok |
| `may.qwen36.keycloak.story.kc-us-002.f1_rag` | 0.0 | same | ok |
| `may.qwen36.keycloak.story.kc-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.keycloak.story.kc-us-003.f1_diff` | 14.380952380952383 | same | ok |
| `may.qwen36.keycloak.story.kc-us-003.f1_rag` | 0.17714285714285716 | same | ok |
| `may.qwen36.keycloak.story.kc-us-003.f1_zero_shot` | 0.03333333333333333 | same | ok |
| `may.qwen36.keycloak.story.kc-us-004.f1_diff` | -3.3333333333333335 | same | ok |
| `may.qwen36.keycloak.story.kc-us-004.f1_rag` | 0.0 | same | ok |
| `may.qwen36.keycloak.story.kc-us-004.f1_zero_shot` | 0.03333333333333333 | same | ok |
| `may.qwen36.keycloak.story.kc-us-005.f1_diff` | -10.999999999999998 | same | ok |
| `may.qwen36.keycloak.story.kc-us-005.f1_rag` | 0.07333333333333333 | same | ok |
| `may.qwen36.keycloak.story.kc-us-005.f1_zero_shot` | 0.18333333333333332 | same | ok |
| `may.qwen36.keycloak.story.kc-us-006.f1_diff` | 0.0 | same | ok |
| `may.qwen36.keycloak.story.kc-us-006.f1_rag` | 0.0 | same | ok |
| `may.qwen36.keycloak.story.kc-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.keycloak.story.kc-us-007.f1_diff` | 0.0 | same | ok |
| `may.qwen36.keycloak.story.kc-us-007.f1_rag` | 0.0 | same | ok |
| `may.qwen36.keycloak.story.kc-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.keycloak.story.kc-us-008.f1_diff` | -6.857142857142858 | same | ok |
| `may.qwen36.keycloak.story.kc-us-008.f1_rag` | 0.0 | same | ok |
| `may.qwen36.keycloak.story.kc-us-008.f1_zero_shot` | 0.06857142857142857 | same | ok |
| `may.qwen36.keycloak.zero_shot.f1` | 0.0399402352033931 | same | ok |
| `may.qwen36.keycloak.zero_shot.f1_story_mean` | 0.03982142857142857 | same | ok |
| `may.qwen36.keycloak.zero_shot.precision` | 0.031871794871794874 | same | ok |
| `may.qwen36.keycloak.zero_shot.precision_story_mean` | 0.030208333333333334 | same | ok |
| `may.qwen36.keycloak.zero_shot.recall` | 0.05351190476190476 | same | ok |
| `may.qwen36.keycloak.zero_shot.recall_story_mean` | 0.06458333333333333 | same | ok |
| `may.qwen36.mastodon.check.per_story_matches_report` | "yes" | same | ok |
| `may.qwen36.mastodon.f1.d_z` | 0.08934557637724169 | same | ok |
| `may.qwen36.mastodon.f1.diff_mean` | 1.0496031746031742 | same | ok |
| `may.qwen36.mastodon.f1.n_neg` | 2 | same | ok |
| `may.qwen36.mastodon.f1.n_pos` | 2 | same | ok |
| `may.qwen36.mastodon.f1.n_zero` | 4 | same | ok |
| `may.qwen36.mastodon.f1.wilcoxon_p` | 0.875 | same | ok |
| `may.qwen36.mastodon.f1.wilcoxon_p_min` | 0.125 | same | ok |
| `may.qwen36.mastodon.n_runs` | 10 | same | ok |
| `may.qwen36.mastodon.n_runs_used` | 10 | same | ok |
| `may.qwen36.mastodon.n_stories` | 8 | same | ok |
| `may.qwen36.mastodon.precision.d_z` | 0.10295030463761315 | same | ok |
| `may.qwen36.mastodon.precision.diff_mean` | 0.7916666666666665 | same | ok |
| `may.qwen36.mastodon.precision.n_neg` | 2 | same | ok |
| `may.qwen36.mastodon.precision.n_pos` | 2 | same | ok |
| `may.qwen36.mastodon.precision.n_zero` | 4 | same | ok |
| `may.qwen36.mastodon.precision.wilcoxon_p` | 0.875 | same | ok |
| `may.qwen36.mastodon.precision.wilcoxon_p_min` | 0.125 | same | ok |
| `may.qwen36.mastodon.rag.f1` | 0.0890977730988485 | same | ok |
| `may.qwen36.mastodon.rag.f1_story_mean` | 0.09368055555555554 | same | ok |
| `may.qwen36.mastodon.rag.precision` | 0.06663361385609963 | same | ok |
| `may.qwen36.mastodon.rag.precision_story_mean` | 0.06729166666666667 | same | ok |
| `may.qwen36.mastodon.rag.recall` | 0.13457983193277312 | same | ok |
| `may.qwen36.mastodon.rag.recall_story_mean` | 0.16458333333333333 | same | ok |
| `may.qwen36.mastodon.recall.d_z` | 0.08698612507990258 | same | ok |
| `may.qwen36.mastodon.recall.diff_mean` | 2.083333333333332 | same | ok |
| `may.qwen36.mastodon.recall.n_neg` | 2 | same | ok |
| `may.qwen36.mastodon.recall.n_pos` | 2 | same | ok |
| `may.qwen36.mastodon.recall.n_zero` | 4 | same | ok |
| `may.qwen36.mastodon.recall.wilcoxon_p` | 0.875 | same | ok |
| `may.qwen36.mastodon.recall.wilcoxon_p_min` | 0.125 | same | ok |
| `may.qwen36.mastodon.retrieval_fallback_count` | 0 | same | ok |
| `may.qwen36.mastodon.retrieval_median_len` | 3407.0 | same | ok |
| `may.qwen36.mastodon.retrieval_min_len` | 887 | same | ok |
| `may.qwen36.mastodon.story.mt-us-001.f1_diff` | 0.0 | same | ok |
| `may.qwen36.mastodon.story.mt-us-001.f1_rag` | 0.0 | same | ok |
| `may.qwen36.mastodon.story.mt-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.mastodon.story.mt-us-002.f1_diff` | 0.0 | same | ok |
| `may.qwen36.mastodon.story.mt-us-002.f1_rag` | 0.0 | same | ok |
| `may.qwen36.mastodon.story.mt-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.mastodon.story.mt-us-003.f1_diff` | 0.0 | same | ok |
| `may.qwen36.mastodon.story.mt-us-003.f1_rag` | 0.0 | same | ok |
| `may.qwen36.mastodon.story.mt-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.mastodon.story.mt-us-004.f1_diff` | -2.5 | same | ok |
| `may.qwen36.mastodon.story.mt-us-004.f1_rag` | 0.0 | same | ok |
| `may.qwen36.mastodon.story.mt-us-004.f1_zero_shot` | 0.025 | same | ok |
| `may.qwen36.mastodon.story.mt-us-005.f1_diff` | 23.999999999999996 | same | ok |
| `may.qwen36.mastodon.story.mt-us-005.f1_rag` | 0.33999999999999997 | same | ok |
| `may.qwen36.mastodon.story.mt-us-005.f1_zero_shot` | 0.1 | same | ok |
| `may.qwen36.mastodon.story.mt-us-006.f1_diff` | 5.833333333333333 | same | ok |
| `may.qwen36.mastodon.story.mt-us-006.f1_rag` | 0.05833333333333333 | same | ok |
| `may.qwen36.mastodon.story.mt-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.mastodon.story.mt-us-007.f1_diff` | -18.936507936507933 | same | ok |
| `may.qwen36.mastodon.story.mt-us-007.f1_rag` | 0.23444444444444446 | same | ok |
| `may.qwen36.mastodon.story.mt-us-007.f1_zero_shot` | 0.4238095238095238 | same | ok |
| `may.qwen36.mastodon.story.mt-us-008.f1_diff` | 0.0 | same | ok |
| `may.qwen36.mastodon.story.mt-us-008.f1_rag` | 0.11666666666666665 | same | ok |
| `may.qwen36.mastodon.story.mt-us-008.f1_zero_shot` | 0.11666666666666665 | same | ok |
| `may.qwen36.mastodon.zero_shot.f1` | 0.07519709797940824 | same | ok |
| `may.qwen36.mastodon.zero_shot.f1_story_mean` | 0.0831845238095238 | same | ok |
| `may.qwen36.mastodon.zero_shot.precision` | 0.05825285971907218 | same | ok |
| `may.qwen36.mastodon.zero_shot.precision_story_mean` | 0.059375 | same | ok |
| `may.qwen36.mastodon.zero_shot.recall` | 0.10622549019607844 | same | ok |
| `may.qwen36.mastodon.zero_shot.recall_story_mean` | 0.14375 | same | ok |
| `may.qwen36.mattermost.check.per_story_matches_report` | "yes" | same | ok |
| `may.qwen36.mattermost.f1.d_z` | 0.3535533905932738 | same | ok |
| `may.qwen36.mattermost.f1.diff_mean` | 3.3333333333333335 | same | ok |
| `may.qwen36.mattermost.f1.n_neg` | 0 | same | ok |
| `may.qwen36.mattermost.f1.n_pos` | 1 | same | ok |
| `may.qwen36.mattermost.f1.n_zero` | 7 | same | ok |
| `may.qwen36.mattermost.f1.wilcoxon_p` | 1.0 | same | ok |
| `may.qwen36.mattermost.f1.wilcoxon_p_min` | 1.0 | same | ok |
| `may.qwen36.mattermost.n_runs` | 10 | same | ok |
| `may.qwen36.mattermost.n_runs_used` | 10 | same | ok |
| `may.qwen36.mattermost.n_stories` | 8 | same | ok |
| `may.qwen36.mattermost.precision.d_z` | 0.35355339059327373 | same | ok |
| `may.qwen36.mattermost.precision.diff_mean` | 2.395833333333333 | same | ok |
| `may.qwen36.mattermost.precision.n_neg` | 0 | same | ok |
| `may.qwen36.mattermost.precision.n_pos` | 1 | same | ok |
| `may.qwen36.mattermost.precision.n_zero` | 7 | same | ok |
| `may.qwen36.mattermost.precision.wilcoxon_p` | 1.0 | same | ok |
| `may.qwen36.mattermost.precision.wilcoxon_p_min` | 1.0 | same | ok |
| `may.qwen36.mattermost.rag.f1` | 0.029631491263350063 | same | ok |
| `may.qwen36.mattermost.rag.f1_story_mean` | 0.03333333333333333 | same | ok |
| `may.qwen36.mattermost.rag.precision` | 0.021928501605920962 | same | ok |
| `may.qwen36.mattermost.rag.precision_story_mean` | 0.02395833333333333 | same | ok |
| `may.qwen36.mattermost.rag.recall` | 0.045747863247863244 | same | ok |
| `may.qwen36.mattermost.rag.recall_story_mean` | 0.05625 | same | ok |
| `may.qwen36.mattermost.recall.d_z` | 0.3535533905932738 | same | ok |
| `may.qwen36.mattermost.recall.diff_mean` | 5.625 | same | ok |
| `may.qwen36.mattermost.recall.n_neg` | 0 | same | ok |
| `may.qwen36.mattermost.recall.n_pos` | 1 | same | ok |
| `may.qwen36.mattermost.recall.n_zero` | 7 | same | ok |
| `may.qwen36.mattermost.recall.wilcoxon_p` | 1.0 | same | ok |
| `may.qwen36.mattermost.recall.wilcoxon_p_min` | 1.0 | same | ok |
| `may.qwen36.mattermost.retrieval_fallback_count` | 0 | same | ok |
| `may.qwen36.mattermost.retrieval_median_len` | 5956.5 | same | ok |
| `may.qwen36.mattermost.retrieval_min_len` | 1921 | same | ok |
| `may.qwen36.mattermost.story.mm-us-001.f1_diff` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-001.f1_rag` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-001.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-002.f1_diff` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-002.f1_rag` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-002.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-003.f1_diff` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-003.f1_rag` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-003.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-004.f1_diff` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-004.f1_rag` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-004.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-005.f1_diff` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-005.f1_rag` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-005.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-006.f1_diff` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-006.f1_rag` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-006.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-007.f1_diff` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-007.f1_rag` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-007.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.mattermost.story.mm-us-008.f1_diff` | 26.666666666666668 | same | ok |
| `may.qwen36.mattermost.story.mm-us-008.f1_rag` | 0.26666666666666666 | same | ok |
| `may.qwen36.mattermost.story.mm-us-008.f1_zero_shot` | 0.0 | same | ok |
| `may.qwen36.mattermost.zero_shot.f1` | 0.0 | same | ok |
| `may.qwen36.mattermost.zero_shot.f1_story_mean` | 0.0 | same | ok |
| `may.qwen36.mattermost.zero_shot.precision` | 0.0 | same | ok |
| `may.qwen36.mattermost.zero_shot.precision_story_mean` | 0.0 | same | ok |
| `may.qwen36.mattermost.zero_shot.recall` | 0.0 | same | ok |
| `may.qwen36.mattermost.zero_shot.recall_story_mean` | 0.0 | same | ok |
| `may.summary.f1.n_cells_diff_negative` | 7 | same | ok |
| `may.summary.f1.n_cells_diff_positive` | 13 | same | ok |
| `may.summary.f1.n_cells_diff_zero` | 0 | same | ok |
| `may.summary.f1.n_cells_p_below_0_05` | 0 | same | ok |
| `may.summary.f1.n_cells_p_below_0_05_and_positive` | 0 | same | ok |
| `may.summary.precision.n_cells_diff_negative` | 9 | same | ok |
| `may.summary.precision.n_cells_diff_positive` | 11 | same | ok |
| `may.summary.precision.n_cells_diff_zero` | 0 | same | ok |
| `may.summary.precision.n_cells_p_below_0_05` | 0 | same | ok |
| `may.summary.precision.n_cells_p_below_0_05_and_positive` | 0 | same | ok |
| `may.summary.recall.n_cells_diff_negative` | 7 | same | ok |
| `may.summary.recall.n_cells_diff_positive` | 12 | same | ok |
| `may.summary.recall.n_cells_diff_zero` | 1 | same | ok |
| `may.summary.recall.n_cells_p_below_0_05` | 0 | same | ok |
| `may.summary.recall.n_cells_p_below_0_05_and_positive` | 0 | same | ok |
| `probe.check.matches_notebook_s13` | "yes" | same | ok |
| `probe.qwen3.baseline.docs_only_mean` | 0.0 | same | ok |
| `probe.qwen3.baseline.docs_only_per_run` | [0, 0, 0, 0, 0] | same | ok |
| `probe.qwen3.rag.docs_only_mean` | 7.2 | same | ok |
| `probe.qwen3.rag.docs_only_per_run` | [6, 7, 6, 9, 8] | same | ok |
| `probe.qwen36.baseline.docs_only_mean` | 0.2 | same | ok |
| `probe.qwen36.baseline.docs_only_per_run` | [0, 0, 0, 1, 0] | same | ok |
| `probe.qwen36.rag.docs_only_mean` | 6.6 | same | ok |
| `probe.qwen36.rag.docs_only_per_run` | [7, 5, 7, 7, 7] | same | ok |
| `s2.count.empty_records` | 0 | same | ok |
| `s2.count.error_lines_superseded` | 1 | same | ok |
| `s2.count.error_records_after_retry` | 0 | same | ok |
| `s2.count.gemma.generations.a` | 45 | same | ok |
| `s2.count.gemma.generations.b` | 45 | same | ok |
| `s2.count.gemma.generations.c` | 45 | same | ok |
| `s2.count.gemma.generations.d` | 30 | same | ok |
| `s2.count.gemma.requirements.a` | 220 | same | ok |
| `s2.count.gemma.requirements.b` | 210 | same | ok |
| `s2.count.gemma.requirements.c` | 203 | same | ok |
| `s2.count.gemma.requirements.d` | 145 | same | ok |
| `s2.count.generations` | 330 | same | ok |
| `s2.count.generations_ok` | 330 | same | ok |
| `s2.count.models` | 2 | same | ok |
| `s2.count.parse_retries` | 9 | same | ok |
| `s2.count.projects` | 3 | same | ok |
| `s2.count.qwen.generations.a` | 45 | same | ok |
| `s2.count.qwen.generations.b` | 45 | same | ok |
| `s2.count.qwen.generations.c` | 45 | same | ok |
| `s2.count.qwen.generations.d` | 30 | same | ok |
| `s2.count.qwen.requirements.a` | 268 | same | ok |
| `s2.count.qwen.requirements.b` | 265 | same | ok |
| `s2.count.qwen.requirements.c` | 266 | same | ok |
| `s2.count.qwen.requirements.d` | 172 | same | ok |
| `s2.count.record_lines` | 331 | same | ok |
| `s2.count.requirements` | 1749 | same | ok |
| `s2.count.stories` | 15 | same | ok |
| `s2.cov.bitwarden.n_identifiers` | 71 | same | ok |
| `s2.cov.gemma.bitwarden.b.n_found` | 22 | same | ok |
| `s2.cov.gemma.bitwarden.b.n_stories_none` | 0 | same | ok |
| `s2.cov.gemma.bitwarden.b.share` | 0.30985915492957744 | same | ok |
| `s2.cov.gemma.bitwarden.b.stories_none` | [] | same | ok |
| `s2.cov.gemma.bitwarden.d.n_found` | 71 | same | ok |
| `s2.cov.gemma.bitwarden.d.share` | 1.0 | same | ok |
| `s2.cov.gemma.keycloak.b.n_found` | 30 | same | ok |
| `s2.cov.gemma.keycloak.b.n_stories_none` | 0 | same | ok |
| `s2.cov.gemma.keycloak.b.share` | 0.45454545454545453 | same | ok |
| `s2.cov.gemma.keycloak.b.stories_none` | [] | same | ok |
| `s2.cov.gemma.mastodon.b.n_found` | 26 | same | ok |
| `s2.cov.gemma.mastodon.b.n_stories_none` | 0 | same | ok |
| `s2.cov.gemma.mastodon.b.share` | 0.8666666666666667 | same | ok |
| `s2.cov.gemma.mastodon.b.stories_none` | [] | same | ok |
| `s2.cov.gemma.mastodon.d.n_found` | 26 | same | ok |
| `s2.cov.gemma.mastodon.d.share` | 0.8666666666666667 | same | ok |
| `s2.cov.keycloak.n_identifiers` | 66 | same | ok |
| `s2.cov.mastodon.n_identifiers` | 30 | same | ok |
| `s2.cov.qwen.bitwarden.b.n_found` | 22 | same | ok |
| `s2.cov.qwen.bitwarden.b.n_stories_none` | 0 | same | ok |
| `s2.cov.qwen.bitwarden.b.share` | 0.30985915492957744 | same | ok |
| `s2.cov.qwen.bitwarden.b.stories_none` | [] | same | ok |
| `s2.cov.qwen.bitwarden.d.n_found` | 71 | same | ok |
| `s2.cov.qwen.bitwarden.d.share` | 1.0 | same | ok |
| `s2.cov.qwen.keycloak.b.n_found` | 31 | same | ok |
| `s2.cov.qwen.keycloak.b.n_stories_none` | 0 | same | ok |
| `s2.cov.qwen.keycloak.b.share` | 0.4696969696969697 | same | ok |
| `s2.cov.qwen.keycloak.b.stories_none` | [] | same | ok |
| `s2.cov.qwen.mastodon.b.n_found` | 26 | same | ok |
| `s2.cov.qwen.mastodon.b.n_stories_none` | 0 | same | ok |
| `s2.cov.qwen.mastodon.b.share` | 0.8666666666666667 | same | ok |
| `s2.cov.qwen.mastodon.b.stories_none` | [] | same | ok |
| `s2.cov.qwen.mastodon.d.n_found` | 26 | same | ok |
| `s2.cov.qwen.mastodon.d.share` | 0.8666666666666667 | same | ok |
| `s2.gemma.bitwarden.absent.a` | 0.2 | same | ok |
| `s2.gemma.bitwarden.absent.b` | 0.2 | same | ok |
| `s2.gemma.bitwarden.absent.c` | 0.06666666666666667 | same | ok |
| `s2.gemma.bitwarden.absent.d` | 0.0 | same | ok |
| `s2.gemma.bitwarden.b_minus_a.dz` | 1.8073922282301278 | same | ok |
| `s2.gemma.bitwarden.b_minus_a.mean_pp` | 46.666666666666664 | same | ok |
| `s2.gemma.bitwarden.b_minus_a.n_neg` | 0 | same | ok |
| `s2.gemma.bitwarden.b_minus_a.n_pos` | 5 | same | ok |
| `s2.gemma.bitwarden.b_minus_a.n_used` | 5 | same | ok |
| `s2.gemma.bitwarden.b_minus_a.n_zero` | 0 | same | ok |
| `s2.gemma.bitwarden.b_minus_a.p` | 0.0625 | same | ok |
| `s2.gemma.bitwarden.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.gemma.bitwarden.b_minus_a.per_story` | [["BW-S2-001", 40.00000000000001], ["BW-S2-002", 26.66666666666667], ["BW-S2-003", 80.00000000000001], ["BW-S2-004", 66.66666666666666], ["BW-S2-005", 20.0]] | same | ok |
| `s2.gemma.bitwarden.b_minus_a.w_minus` | 0 | same | ok |
| `s2.gemma.bitwarden.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.gemma.bitwarden.c_minus_b.dz` | 0.6238502938920434 | same | ok |
| `s2.gemma.bitwarden.c_minus_b.mean_pp` | 15.999999999999993 | same | ok |
| `s2.gemma.bitwarden.c_minus_b.n_neg` | 1 | same | ok |
| `s2.gemma.bitwarden.c_minus_b.n_pos` | 4 | same | ok |
| `s2.gemma.bitwarden.c_minus_b.n_used` | 5 | same | ok |
| `s2.gemma.bitwarden.c_minus_b.n_zero` | 0 | same | ok |
| `s2.gemma.bitwarden.c_minus_b.p` | 0.25 | same | ok |
| `s2.gemma.bitwarden.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.gemma.bitwarden.c_minus_b.per_story` | [["BW-S2-001", 13.333333333333325], ["BW-S2-002", 59.999999999999986], ["BW-S2-003", 6.666666666666654], ["BW-S2-004", -6.666666666666665], ["BW-S2-005", 6.666666666666665]] | same | ok |
| `s2.gemma.bitwarden.c_minus_b.w_minus` | 2.0 | same | ok |
| `s2.gemma.bitwarden.c_minus_b.w_plus` | 13.0 | same | ok |
| `s2.gemma.bitwarden.completion_tokens.a` | 2207.3333333333335 | same | ok |
| `s2.gemma.bitwarden.completion_tokens.b` | 2010.6666666666667 | same | ok |
| `s2.gemma.bitwarden.completion_tokens.c` | 1909.4666666666667 | same | ok |
| `s2.gemma.bitwarden.completion_tokens.d` | 1887.7333333333333 | same | ok |
| `s2.gemma.bitwarden.d_minus_b.dz` | 1.773674483448291 | same | ok |
| `s2.gemma.bitwarden.d_minus_b.mean_pp` | 43.666666666666664 | same | ok |
| `s2.gemma.bitwarden.d_minus_b.n_neg` | 0 | same | ok |
| `s2.gemma.bitwarden.d_minus_b.n_pos` | 5 | same | ok |
| `s2.gemma.bitwarden.d_minus_b.n_used` | 5 | same | ok |
| `s2.gemma.bitwarden.d_minus_b.n_zero` | 0 | same | ok |
| `s2.gemma.bitwarden.d_minus_b.p` | 0.0625 | same | ok |
| `s2.gemma.bitwarden.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.gemma.bitwarden.d_minus_b.per_story` | [["BW-S2-001", 59.999999999999986], ["BW-S2-002", 46.666666666666664], ["BW-S2-003", 13.333333333333307], ["BW-S2-004", 25.0], ["BW-S2-005", 73.33333333333334]] | same | ok |
| `s2.gemma.bitwarden.d_minus_b.w_minus` | 0 | same | ok |
| `s2.gemma.bitwarden.d_minus_b.w_plus` | 15.0 | same | ok |
| `s2.gemma.bitwarden.n_err.a` | 0 | same | ok |
| `s2.gemma.bitwarden.n_err.b` | 0 | same | ok |
| `s2.gemma.bitwarden.n_err.c` | 0 | same | ok |
| `s2.gemma.bitwarden.n_err.d` | 0 | same | ok |
| `s2.gemma.bitwarden.n_gen.a` | 15 | same | ok |
| `s2.gemma.bitwarden.n_gen.b` | 15 | same | ok |
| `s2.gemma.bitwarden.n_gen.c` | 15 | same | ok |
| `s2.gemma.bitwarden.n_gen.d` | 15 | same | ok |
| `s2.gemma.bitwarden.n_req.a` | 74 | same | ok |
| `s2.gemma.bitwarden.n_req.b` | 75 | same | ok |
| `s2.gemma.bitwarden.n_req.c` | 71 | same | ok |
| `s2.gemma.bitwarden.n_req.d` | 73 | same | ok |
| `s2.gemma.bitwarden.n_retry.a` | 2 | same | ok |
| `s2.gemma.bitwarden.n_retry.b` | 0 | same | ok |
| `s2.gemma.bitwarden.n_retry.c` | 0 | same | ok |
| `s2.gemma.bitwarden.n_retry.d` | 0 | same | ok |
| `s2.gemma.bitwarden.prompt_tokens.a` | 4401.0 | same | ok |
| `s2.gemma.bitwarden.prompt_tokens.b` | 6644.4 | same | ok |
| `s2.gemma.bitwarden.prompt_tokens.c` | 6795.933333333333 | same | ok |
| `s2.gemma.bitwarden.prompt_tokens.d` | 28405.0 | same | ok |
| `s2.gemma.bitwarden.prompt_tokens_per_story.a` | [["BW-S2-001", 4414.0], ["BW-S2-002", 4382.0], ["BW-S2-003", 4406.0], ["BW-S2-004", 4401.0], ["BW-S2-005", 4402.0]] | same | ok |
| `s2.gemma.bitwarden.prompt_tokens_per_story.b` | [["BW-S2-001", 6655.0], ["BW-S2-002", 6346.0], ["BW-S2-003", 7046.0], ["BW-S2-004", 6557.0], ["BW-S2-005", 6618.0]] | same | ok |
| `s2.gemma.bitwarden.prompt_tokens_per_story.c` | [["BW-S2-001", 6764.666666666667], ["BW-S2-002", 6476.0], ["BW-S2-003", 7238.0], ["BW-S2-004", 6722.666666666667], ["BW-S2-005", 6778.333333333333]] | same | ok |
| `s2.gemma.bitwarden.prompt_tokens_per_story.d` | [["BW-S2-001", 28418.0], ["BW-S2-002", 28386.0], ["BW-S2-003", 28410.0], ["BW-S2-004", 28405.0], ["BW-S2-005", 28406.0]] | same | ok |
| `s2.gemma.bitwarden.rate.a` | 0.04 | same | ok |
| `s2.gemma.bitwarden.rate.b` | 0.5066666666666667 | same | ok |
| `s2.gemma.bitwarden.rate.c` | 0.6666666666666667 | same | ok |
| `s2.gemma.bitwarden.rate.d` | 0.9433333333333334 | same | ok |
| `s2.gemma.bitwarden.rate_per_story.a` | [["BW-S2-001", 0.0], ["BW-S2-002", 0.13333333333333333], ["BW-S2-003", 0.0], ["BW-S2-004", 0.0], ["BW-S2-005", 0.06666666666666667]] | same | ok |
| `s2.gemma.bitwarden.rate_per_story.b` | [["BW-S2-001", 0.4000000000000001], ["BW-S2-002", 0.4000000000000001], ["BW-S2-003", 0.8000000000000002], ["BW-S2-004", 0.6666666666666666], ["BW-S2-005", 0.26666666666666666]] | same | ok |
| `s2.gemma.bitwarden.rate_per_story.c` | [["BW-S2-001", 0.5333333333333333], ["BW-S2-002", 1.0], ["BW-S2-003", 0.8666666666666667], ["BW-S2-004", 0.6], ["BW-S2-005", 0.3333333333333333]] | same | ok |
| `s2.gemma.bitwarden.rate_per_story.d` | [["BW-S2-001", 1.0], ["BW-S2-002", 0.8666666666666667], ["BW-S2-003", 0.9333333333333332], ["BW-S2-004", 0.9166666666666666], ["BW-S2-005", 1.0]] | same | ok |
| `s2.gemma.bitwarden.seconds.a` | 25.13329333333333 | same | ok |
| `s2.gemma.bitwarden.seconds.b` | 23.868406666666665 | same | ok |
| `s2.gemma.bitwarden.seconds.c` | 31.024033333333332 | same | ok |
| `s2.gemma.bitwarden.seconds.d` | 39.1331 | same | ok |
| `s2.gemma.bitwarden.seconds_per_story.a` | [["BW-S2-001", 24.3847], ["BW-S2-002", 21.470433333333332], ["BW-S2-003", 20.716066666666666], ["BW-S2-004", 21.1144], ["BW-S2-005", 37.980866666666664]] | same | ok |
| `s2.gemma.bitwarden.seconds_per_story.b` | [["BW-S2-001", 24.247366666666668], ["BW-S2-002", 23.689600000000002], ["BW-S2-003", 24.375433333333334], ["BW-S2-004", 23.77213333333333], ["BW-S2-005", 23.257499999999997]] | same | ok |
| `s2.gemma.bitwarden.seconds_per_story.c` | [["BW-S2-001", 32.7213], ["BW-S2-002", 26.96336666666667], ["BW-S2-003", 35.047], ["BW-S2-004", 28.344966666666664], ["BW-S2-005", 32.043533333333336]] | same | ok |
| `s2.gemma.bitwarden.seconds_per_story.d` | [["BW-S2-001", 44.514], ["BW-S2-002", 41.7913], ["BW-S2-003", 37.121966666666665], ["BW-S2-004", 35.866166666666665], ["BW-S2-005", 36.37206666666666]] | same | ok |
| `s2.gemma.bitwarden.supported.a` | 0.0 | same | ok |
| `s2.gemma.bitwarden.supported.b` | 2.533333333333333 | same | ok |
| `s2.gemma.bitwarden.supported.c` | 3.0 | same | ok |
| `s2.gemma.bitwarden.supported.d` | 6.333333333333333 | same | ok |
| `s2.gemma.keycloak.absent.a` | 0.13333333333333333 | same | ok |
| `s2.gemma.keycloak.absent.b` | 0.06666666666666667 | same | ok |
| `s2.gemma.keycloak.absent.c` | 0.0 | same | ok |
| `s2.gemma.keycloak.b_minus_a.dz` | 1.7470611177941695 | same | ok |
| `s2.gemma.keycloak.b_minus_a.mean_pp` | 53.666666666666664 | same | ok |
| `s2.gemma.keycloak.b_minus_a.n_neg` | 0 | same | ok |
| `s2.gemma.keycloak.b_minus_a.n_pos` | 5 | same | ok |
| `s2.gemma.keycloak.b_minus_a.n_used` | 5 | same | ok |
| `s2.gemma.keycloak.b_minus_a.n_zero` | 0 | same | ok |
| `s2.gemma.keycloak.b_minus_a.p` | 0.0625 | same | ok |
| `s2.gemma.keycloak.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.gemma.keycloak.b_minus_a.per_story` | [["KC-S2-001", 54.99999999999999], ["KC-S2-002", 83.33333333333334], ["KC-S2-003", 41.66666666666667], ["KC-S2-004", 8.333333333333334], ["KC-S2-005", 80.0]] | same | ok |
| `s2.gemma.keycloak.b_minus_a.w_minus` | 0 | same | ok |
| `s2.gemma.keycloak.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.gemma.keycloak.c_minus_b.dz` | 0.3844468570233446 | same | ok |
| `s2.gemma.keycloak.c_minus_b.mean_pp` | 6.333333333333332 | same | ok |
| `s2.gemma.keycloak.c_minus_b.n_neg` | 2 | same | ok |
| `s2.gemma.keycloak.c_minus_b.n_pos` | 3 | same | ok |
| `s2.gemma.keycloak.c_minus_b.n_used` | 5 | same | ok |
| `s2.gemma.keycloak.c_minus_b.n_zero` | 0 | same | ok |
| `s2.gemma.keycloak.c_minus_b.p` | 0.4375 | same | ok |
| `s2.gemma.keycloak.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.gemma.keycloak.c_minus_b.per_story` | [["KC-S2-001", 11.66666666666667], ["KC-S2-002", 16.666666666666664], ["KC-S2-003", -8.333333333333337], ["KC-S2-004", 24.999999999999993], ["KC-S2-005", -13.33333333333333]] | same | ok |
| `s2.gemma.keycloak.c_minus_b.w_minus` | 4.0 | same | ok |
| `s2.gemma.keycloak.c_minus_b.w_plus` | 11.0 | same | ok |
| `s2.gemma.keycloak.completion_tokens.a` | 2173.6666666666665 | same | ok |
| `s2.gemma.keycloak.completion_tokens.b` | 1928.8 | same | ok |
| `s2.gemma.keycloak.completion_tokens.c` | 1809.1333333333334 | same | ok |
| `s2.gemma.keycloak.n_err.a` | 0 | same | ok |
| `s2.gemma.keycloak.n_err.b` | 0 | same | ok |
| `s2.gemma.keycloak.n_err.c` | 0 | same | ok |
| `s2.gemma.keycloak.n_gen.a` | 15 | same | ok |
| `s2.gemma.keycloak.n_gen.b` | 15 | same | ok |
| `s2.gemma.keycloak.n_gen.c` | 15 | same | ok |
| `s2.gemma.keycloak.n_req.a` | 72 | same | ok |
| `s2.gemma.keycloak.n_req.b` | 66 | same | ok |
| `s2.gemma.keycloak.n_req.c` | 64 | same | ok |
| `s2.gemma.keycloak.n_retry.a` | 2 | same | ok |
| `s2.gemma.keycloak.n_retry.b` | 1 | same | ok |
| `s2.gemma.keycloak.n_retry.c` | 0 | same | ok |
| `s2.gemma.keycloak.prompt_tokens.a` | 4977.0 | same | ok |
| `s2.gemma.keycloak.prompt_tokens.b` | 7329.8 | same | ok |
| `s2.gemma.keycloak.prompt_tokens.c` | 7502.133333333333 | same | ok |
| `s2.gemma.keycloak.prompt_tokens_per_story.a` | [["KC-S2-001", 4997.0], ["KC-S2-002", 4972.0], ["KC-S2-003", 4958.0], ["KC-S2-004", 4983.0], ["KC-S2-005", 4975.0]] | same | ok |
| `s2.gemma.keycloak.prompt_tokens_per_story.b` | [["KC-S2-001", 7213.0], ["KC-S2-002", 6761.0], ["KC-S2-003", 7224.0], ["KC-S2-004", 7690.0], ["KC-S2-005", 7761.0]] | same | ok |
| `s2.gemma.keycloak.prompt_tokens_per_story.c` | [["KC-S2-001", 7359.333333333333], ["KC-S2-002", 6910.0], ["KC-S2-003", 7377.666666666667], ["KC-S2-004", 7879.333333333333], ["KC-S2-005", 7984.333333333333]] | same | ok |
| `s2.gemma.keycloak.rate.a` | 0.026666666666666665 | same | ok |
| `s2.gemma.keycloak.rate.b` | 0.5633333333333332 | same | ok |
| `s2.gemma.keycloak.rate.c` | 0.6266666666666667 | same | ok |
| `s2.gemma.keycloak.rate.d` | "not run" | same | ok |
| `s2.gemma.keycloak.rate_per_story.a` | [["KC-S2-001", 0.0], ["KC-S2-002", 0.0], ["KC-S2-003", 0.0], ["KC-S2-004", 0.13333333333333333], ["KC-S2-005", 0.0]] | same | ok |
| `s2.gemma.keycloak.rate_per_story.b` | [["KC-S2-001", 0.5499999999999999], ["KC-S2-002", 0.8333333333333334], ["KC-S2-003", 0.4166666666666667], ["KC-S2-004", 0.21666666666666667], ["KC-S2-005", 0.7999999999999999]] | same | ok |
| `s2.gemma.keycloak.rate_per_story.c` | [["KC-S2-001", 0.6666666666666666], ["KC-S2-002", 1.0], ["KC-S2-003", 0.3333333333333333], ["KC-S2-004", 0.4666666666666666], ["KC-S2-005", 0.6666666666666666]] | same | ok |
| `s2.gemma.keycloak.seconds.a` | 25.832786666666667 | same | ok |
| `s2.gemma.keycloak.seconds.b` | 24.45512666666667 | same | ok |
| `s2.gemma.keycloak.seconds.c` | 30.415380000000003 | same | ok |
| `s2.gemma.keycloak.seconds_per_story.a` | [["KC-S2-001", 34.114133333333335], ["KC-S2-002", 23.9355], ["KC-S2-003", 27.947366666666667], ["KC-S2-004", 20.314399999999996], ["KC-S2-005", 22.852533333333337]] | same | ok |
| `s2.gemma.keycloak.seconds_per_story.b` | [["KC-S2-001", 24.30796666666667], ["KC-S2-002", 19.924533333333333], ["KC-S2-003", 30.018933333333333], ["KC-S2-004", 22.950333333333333], ["KC-S2-005", 25.073866666666664]] | same | ok |
| `s2.gemma.keycloak.seconds_per_story.c` | [["KC-S2-001", 31.95906666666667], ["KC-S2-002", 26.42513333333333], ["KC-S2-003", 27.055899999999998], ["KC-S2-004", 31.343766666666667], ["KC-S2-005", 35.293033333333334]] | same | ok |
| `s2.gemma.keycloak.supported.a` | 0.0 | same | ok |
| `s2.gemma.keycloak.supported.b` | 3.4666666666666663 | same | ok |
| `s2.gemma.keycloak.supported.c` | 4.266666666666667 | same | ok |
| `s2.gemma.mastodon.absent.a` | 0.0 | same | ok |
| `s2.gemma.mastodon.absent.b` | 0.0 | same | ok |
| `s2.gemma.mastodon.absent.c` | 0.0 | same | ok |
| `s2.gemma.mastodon.absent.d` | 0.0 | same | ok |
| `s2.gemma.mastodon.b_minus_a.dz` | 1.584824030711231 | same | ok |
| `s2.gemma.mastodon.b_minus_a.mean_pp` | 46.333333333333336 | same | ok |
| `s2.gemma.mastodon.b_minus_a.n_neg` | 0 | same | ok |
| `s2.gemma.mastodon.b_minus_a.n_pos` | 5 | same | ok |
| `s2.gemma.mastodon.b_minus_a.n_used` | 5 | same | ok |
| `s2.gemma.mastodon.b_minus_a.n_zero` | 0 | same | ok |
| `s2.gemma.mastodon.b_minus_a.p` | 0.0625 | same | ok |
| `s2.gemma.mastodon.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.gemma.mastodon.b_minus_a.per_story` | [["MT-ADV-001", 65.0], ["MT-ADV-002", 21.666666666666668], ["MT-ADV-003", 73.33333333333334], ["MT-ADV-004", 8.333333333333332], ["MT-ADV-005", 63.33333333333333]] | same | ok |
| `s2.gemma.mastodon.b_minus_a.w_minus` | 0 | same | ok |
| `s2.gemma.mastodon.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.gemma.mastodon.c_minus_b.dz` | -0.3002171777522146 | same | ok |
| `s2.gemma.mastodon.c_minus_b.mean_pp` | -3.66666666666667 | same | ok |
| `s2.gemma.mastodon.c_minus_b.n_neg` | 2 | same | ok |
| `s2.gemma.mastodon.c_minus_b.n_pos` | 3 | same | ok |
| `s2.gemma.mastodon.c_minus_b.n_used` | 5 | same | ok |
| `s2.gemma.mastodon.c_minus_b.n_zero` | 0 | same | ok |
| `s2.gemma.mastodon.c_minus_b.p` | 1.0 | same | ok |
| `s2.gemma.mastodon.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.gemma.mastodon.c_minus_b.per_story` | [["MT-ADV-001", 1.6666666666666607], ["MT-ADV-002", 1.6666666666666634], ["MT-ADV-003", -6.666666666666677], ["MT-ADV-004", 8.333333333333332], ["MT-ADV-005", -23.333333333333332]] | same | ok |
| `s2.gemma.mastodon.c_minus_b.w_minus` | 8.0 | same | ok |
| `s2.gemma.mastodon.c_minus_b.w_plus` | 7.0 | same | ok |
| `s2.gemma.mastodon.completion_tokens.a` | 2324.8 | same | ok |
| `s2.gemma.mastodon.completion_tokens.b` | 1939.8 | same | ok |
| `s2.gemma.mastodon.completion_tokens.c` | 2078.6666666666665 | same | ok |
| `s2.gemma.mastodon.completion_tokens.d` | 1882.0 | same | ok |
| `s2.gemma.mastodon.d_minus_b.dz` | -0.6061450512455975 | same | ok |
| `s2.gemma.mastodon.d_minus_b.mean_pp` | -14.333333333333332 | same | ok |
| `s2.gemma.mastodon.d_minus_b.n_neg` | 3 | same | ok |
| `s2.gemma.mastodon.d_minus_b.n_pos` | 2 | same | ok |
| `s2.gemma.mastodon.d_minus_b.n_used` | 5 | same | ok |
| `s2.gemma.mastodon.d_minus_b.n_zero` | 0 | same | ok |
| `s2.gemma.mastodon.d_minus_b.p` | 0.3125 | same | ok |
| `s2.gemma.mastodon.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.gemma.mastodon.d_minus_b.per_story` | [["MT-ADV-001", -24.999999999999993], ["MT-ADV-002", 4.999999999999999], ["MT-ADV-003", 6.666666666666677], ["MT-ADV-004", -8.333333333333332], ["MT-ADV-005", -50.0]] | same | ok |
| `s2.gemma.mastodon.d_minus_b.w_minus` | 12.0 | same | ok |
| `s2.gemma.mastodon.d_minus_b.w_plus` | 3.0 | same | ok |
| `s2.gemma.mastodon.n_err.a` | 0 | same | ok |
| `s2.gemma.mastodon.n_err.b` | 0 | same | ok |
| `s2.gemma.mastodon.n_err.c` | 0 | same | ok |
| `s2.gemma.mastodon.n_err.d` | 0 | same | ok |
| `s2.gemma.mastodon.n_gen.a` | 15 | same | ok |
| `s2.gemma.mastodon.n_gen.b` | 15 | same | ok |
| `s2.gemma.mastodon.n_gen.c` | 15 | same | ok |
| `s2.gemma.mastodon.n_gen.d` | 15 | same | ok |
| `s2.gemma.mastodon.n_req.a` | 74 | same | ok |
| `s2.gemma.mastodon.n_req.b` | 69 | same | ok |
| `s2.gemma.mastodon.n_req.c` | 68 | same | ok |
| `s2.gemma.mastodon.n_req.d` | 72 | same | ok |
| `s2.gemma.mastodon.n_retry.a` | 3 | same | ok |
| `s2.gemma.mastodon.n_retry.b` | 0 | same | ok |
| `s2.gemma.mastodon.n_retry.c` | 1 | same | ok |
| `s2.gemma.mastodon.n_retry.d` | 0 | same | ok |
| `s2.gemma.mastodon.prompt_tokens.a` | 4238.4 | same | ok |
| `s2.gemma.mastodon.prompt_tokens.b` | 6228.8 | same | ok |
| `s2.gemma.mastodon.prompt_tokens.c` | 6406.133333333333 | same | ok |
| `s2.gemma.mastodon.prompt_tokens.d` | 57911.4 | same | ok |
| `s2.gemma.mastodon.prompt_tokens_per_story.a` | [["MT-ADV-001", 4237.0], ["MT-ADV-002", 4233.0], ["MT-ADV-003", 4234.0], ["MT-ADV-004", 4262.0], ["MT-ADV-005", 4226.0]] | same | ok |
| `s2.gemma.mastodon.prompt_tokens_per_story.b` | [["MT-ADV-001", 6048.0], ["MT-ADV-002", 5657.0], ["MT-ADV-003", 6736.0], ["MT-ADV-004", 6207.0], ["MT-ADV-005", 6496.0]] | same | ok |
| `s2.gemma.mastodon.prompt_tokens_per_story.c` | [["MT-ADV-001", 6348.0], ["MT-ADV-002", 5797.666666666667], ["MT-ADV-003", 6935.0], ["MT-ADV-004", 6332.0], ["MT-ADV-005", 6618.0]] | same | ok |
| `s2.gemma.mastodon.prompt_tokens_per_story.d` | [["MT-ADV-001", 57910.0], ["MT-ADV-002", 57906.0], ["MT-ADV-003", 57907.0], ["MT-ADV-004", 57935.0], ["MT-ADV-005", 57899.0]] | same | ok |
| `s2.gemma.mastodon.rate.a` | 0.0 | same | ok |
| `s2.gemma.mastodon.rate.b` | 0.4633333333333334 | same | ok |
| `s2.gemma.mastodon.rate.c` | 0.42666666666666664 | same | ok |
| `s2.gemma.mastodon.rate.d` | 0.32000000000000006 | same | ok |
| `s2.gemma.mastodon.rate_per_story.a` | [["MT-ADV-001", 0.0], ["MT-ADV-002", 0.0], ["MT-ADV-003", 0.0], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.gemma.mastodon.rate_per_story.b` | [["MT-ADV-001", 0.65], ["MT-ADV-002", 0.21666666666666667], ["MT-ADV-003", 0.7333333333333334], ["MT-ADV-004", 0.08333333333333333], ["MT-ADV-005", 0.6333333333333333]] | same | ok |
| `s2.gemma.mastodon.rate_per_story.c` | [["MT-ADV-001", 0.6666666666666666], ["MT-ADV-002", 0.2333333333333333], ["MT-ADV-003", 0.6666666666666666], ["MT-ADV-004", 0.16666666666666666], ["MT-ADV-005", 0.39999999999999997]] | same | ok |
| `s2.gemma.mastodon.rate_per_story.d` | [["MT-ADV-001", 0.4000000000000001], ["MT-ADV-002", 0.26666666666666666], ["MT-ADV-003", 0.8000000000000002], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.13333333333333333]] | same | ok |
| `s2.gemma.mastodon.seconds.a` | 24.605880000000003 | same | ok |
| `s2.gemma.mastodon.seconds.b` | 20.992846666666665 | same | ok |
| `s2.gemma.mastodon.seconds.c` | 29.247853333333335 | same | ok |
| `s2.gemma.mastodon.seconds.d` | 60.57734 | same | ok |
| `s2.gemma.mastodon.seconds_per_story.a` | [["MT-ADV-001", 38.373466666666666], ["MT-ADV-002", 27.550966666666667], ["MT-ADV-003", 18.988366666666668], ["MT-ADV-004", 18.5797], ["MT-ADV-005", 19.5369]] | same | ok |
| `s2.gemma.mastodon.seconds_per_story.b` | [["MT-ADV-001", 21.735699999999998], ["MT-ADV-002", 21.067866666666667], ["MT-ADV-003", 23.562633333333334], ["MT-ADV-004", 18.999366666666667], ["MT-ADV-005", 19.598666666666666]] | same | ok |
| `s2.gemma.mastodon.seconds_per_story.c` | [["MT-ADV-001", 42.7936], ["MT-ADV-002", 24.316099999999995], ["MT-ADV-003", 28.528566666666666], ["MT-ADV-004", 24.30826666666667], ["MT-ADV-005", 26.292733333333334]] | same | ok |
| `s2.gemma.mastodon.seconds_per_story.d` | [["MT-ADV-001", 77.79763333333334], ["MT-ADV-002", 60.90493333333333], ["MT-ADV-003", 60.90793333333334], ["MT-ADV-004", 48.744400000000006], ["MT-ADV-005", 54.5318]] | same | ok |
| `s2.gemma.mastodon.supported.a` | 0.0 | same | ok |
| `s2.gemma.mastodon.supported.b` | 2.466666666666667 | same | ok |
| `s2.gemma.mastodon.supported.c` | 2.533333333333333 | same | ok |
| `s2.gemma.mastodon.supported.d` | 1.8 | same | ok |
| `s2.gemma.pooled.b_minus_a.dz` | 1.8263821207445403 | same | ok |
| `s2.gemma.pooled.b_minus_a.mean_pp` | 48.88888888888889 | same | ok |
| `s2.gemma.pooled.b_minus_a.n_neg` | 0 | same | ok |
| `s2.gemma.pooled.b_minus_a.n_pos` | 15 | same | ok |
| `s2.gemma.pooled.b_minus_a.n_used` | 15 | same | ok |
| `s2.gemma.pooled.b_minus_a.n_zero` | 0 | same | ok |
| `s2.gemma.pooled.b_minus_a.p` | 6.103515625e-05 | same | ok |
| `s2.gemma.pooled.b_minus_a.p_min` | 6.103515625e-05 | same | ok |
| `s2.gemma.pooled.b_minus_a.per_story` | [["mastodon/MT-ADV-001", 65.0], ["mastodon/MT-ADV-002", 21.666666666666668], ["mastodon/MT-ADV-003", 73.33333333333334], ["mastodon/MT-ADV-004", 8.333333333333332], ["mastodon/MT-ADV-005", 63.33333333333333], ["keycloak/KC-S2-001", 54.99999999999999], ["keycloak/KC-S2-002", 83.33333333333334], ["keycloak/KC-S2-003", 41.66666666666667], ["keycloak/KC-S2-004", 8.333333333333334], ["keycloak/KC-S2-00 ...(cut) | same | ok |
| `s2.gemma.pooled.b_minus_a.w_minus` | 0 | same | ok |
| `s2.gemma.pooled.b_minus_a.w_plus` | 120.0 | same | ok |
| `s2.gemma.pooled.c_minus_b.dz` | 0.32038881244334305 | same | ok |
| `s2.gemma.pooled.c_minus_b.mean_pp` | 6.222222222222218 | same | ok |
| `s2.gemma.pooled.c_minus_b.n_neg` | 5 | same | ok |
| `s2.gemma.pooled.c_minus_b.n_pos` | 10 | same | ok |
| `s2.gemma.pooled.c_minus_b.n_used` | 15 | same | ok |
| `s2.gemma.pooled.c_minus_b.n_zero` | 0 | same | ok |
| `s2.gemma.pooled.c_minus_b.p` | 0.26568603515625 | same | ok |
| `s2.gemma.pooled.c_minus_b.p_min` | 6.103515625e-05 | same | ok |
| `s2.gemma.pooled.c_minus_b.per_story` | [["mastodon/MT-ADV-001", 1.6666666666666607], ["mastodon/MT-ADV-002", 1.6666666666666634], ["mastodon/MT-ADV-003", -6.666666666666677], ["mastodon/MT-ADV-004", 8.333333333333332], ["mastodon/MT-ADV-005", -23.333333333333332], ["keycloak/KC-S2-001", 11.66666666666667], ["keycloak/KC-S2-002", 16.666666666666664], ["keycloak/KC-S2-003", -8.333333333333337], ["keycloak/KC-S2-004", 24.999999999999993], ...(cut) | same | ok |
| `s2.gemma.pooled.c_minus_b.w_minus` | 40.0 | same | ok |
| `s2.gemma.pooled.c_minus_b.w_plus` | 80.0 | same | ok |
| `s2.gemma.pooled.d_minus_b.dz` | 0.3848543708641054 | same | ok |
| `s2.gemma.pooled.d_minus_b.mean_pp` | 14.666666666666664 | same | ok |
| `s2.gemma.pooled.d_minus_b.n_neg` | 3 | same | ok |
| `s2.gemma.pooled.d_minus_b.n_pos` | 7 | same | ok |
| `s2.gemma.pooled.d_minus_b.n_used` | 10 | same | ok |
| `s2.gemma.pooled.d_minus_b.n_zero` | 0 | same | ok |
| `s2.gemma.pooled.d_minus_b.p` | 0.287109375 | same | ok |
| `s2.gemma.pooled.d_minus_b.p_min` | 0.001953125 | same | ok |
| `s2.gemma.pooled.d_minus_b.per_story` | [["mastodon/MT-ADV-001", -24.999999999999993], ["mastodon/MT-ADV-002", 4.999999999999999], ["mastodon/MT-ADV-003", 6.666666666666677], ["mastodon/MT-ADV-004", -8.333333333333332], ["mastodon/MT-ADV-005", -50.0], ["bitwarden/BW-S2-001", 59.999999999999986], ["bitwarden/BW-S2-002", 46.666666666666664], ["bitwarden/BW-S2-003", 13.333333333333307], ["bitwarden/BW-S2-004", 25.0], ["bitwarden/BW-S2-005" ...(cut) | same | ok |
| `s2.gemma.pooled.d_minus_b.w_minus` | 16.5 | same | ok |
| `s2.gemma.pooled.d_minus_b.w_plus` | 38.5 | same | ok |
| `s2.open.bitwarden.names_screened` | 368 | same | ok |
| `s2.open.bitwarden.pooled_not_found` | 115 | same | ok |
| `s2.open.bitwarden.repo_commit` | "f82552fba93a9a68f7cf71f2d54f72d6bfce4ad1" | same | ok |
| `s2.open.gemma.bitwarden.not_found.a` | 35 | same | ok |
| `s2.open.gemma.bitwarden.not_found.b` | 9 | same | ok |
| `s2.open.gemma.bitwarden.not_found.c` | 7 | same | ok |
| `s2.open.gemma.bitwarden.not_found.d` | 2 | same | ok |
| `s2.open.gemma.keycloak.not_found.a` | 33 | same | ok |
| `s2.open.gemma.keycloak.not_found.b` | 8 | same | ok |
| `s2.open.gemma.keycloak.not_found.c` | 12 | same | ok |
| `s2.open.gemma.mastodon.not_found.a` | 55 | same | ok |
| `s2.open.gemma.mastodon.not_found.b` | 23 | same | ok |
| `s2.open.gemma.mastodon.not_found.c` | 25 | same | ok |
| `s2.open.gemma.mastodon.not_found.d` | 10 | same | ok |
| `s2.open.keycloak.names_screened` | 497 | same | ok |
| `s2.open.keycloak.pooled_not_found` | 171 | same | ok |
| `s2.open.keycloak.repo_commit` | "b567372d2070f1a05017a0739132749df18755f2" | same | ok |
| `s2.open.mastodon.names_screened` | 369 | same | ok |
| `s2.open.mastodon.pooled_not_found` | 139 | same | ok |
| `s2.open.mastodon.repo_commit` | "4bae3da85c8ee935539aacc92429bdb55aaf145e" | same | ok |
| `s2.open.pooled_not_found` | 425 | same | ok |
| `s2.open.qwen.bitwarden.not_found.a` | 26 | same | ok |
| `s2.open.qwen.bitwarden.not_found.b` | 22 | same | ok |
| `s2.open.qwen.bitwarden.not_found.c` | 18 | same | ok |
| `s2.open.qwen.bitwarden.not_found.d` | 21 | same | ok |
| `s2.open.qwen.keycloak.not_found.a` | 80 | same | ok |
| `s2.open.qwen.keycloak.not_found.b` | 31 | same | ok |
| `s2.open.qwen.keycloak.not_found.c` | 30 | same | ok |
| `s2.open.qwen.mastodon.not_found.a` | 34 | same | ok |
| `s2.open.qwen.mastodon.not_found.b` | 9 | same | ok |
| `s2.open.qwen.mastodon.not_found.c` | 29 | same | ok |
| `s2.open.qwen.mastodon.not_found.d` | 6 | same | ok |
| `s2.qwen.bitwarden.absent.a` | 0.2 | same | ok |
| `s2.qwen.bitwarden.absent.b` | 0.2 | same | ok |
| `s2.qwen.bitwarden.absent.c` | 0.06666666666666667 | same | ok |
| `s2.qwen.bitwarden.absent.d` | 0.0 | same | ok |
| `s2.qwen.bitwarden.b_minus_a.dz` | 1.5966833093514334 | same | ok |
| `s2.qwen.bitwarden.b_minus_a.mean_pp` | 51.11111111111112 | same | ok |
| `s2.qwen.bitwarden.b_minus_a.n_neg` | 0 | same | ok |
| `s2.qwen.bitwarden.b_minus_a.n_pos` | 5 | same | ok |
| `s2.qwen.bitwarden.b_minus_a.n_used` | 5 | same | ok |
| `s2.qwen.bitwarden.b_minus_a.n_zero` | 0 | same | ok |
| `s2.qwen.bitwarden.b_minus_a.p` | 0.0625 | same | ok |
| `s2.qwen.bitwarden.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.qwen.bitwarden.b_minus_a.per_story` | [["BW-S2-001", 16.666666666666664], ["BW-S2-002", 66.66666666666666], ["BW-S2-003", 72.22222222222223], ["BW-S2-004", 83.33333333333334], ["BW-S2-005", 16.666666666666664]] | same | ok |
| `s2.qwen.bitwarden.b_minus_a.w_minus` | 0 | same | ok |
| `s2.qwen.bitwarden.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.qwen.bitwarden.c_minus_b.dz` | 0.31006843314729954 | same | ok |
| `s2.qwen.bitwarden.c_minus_b.mean_pp` | 6.0000000000000036 | same | ok |
| `s2.qwen.bitwarden.c_minus_b.n_neg` | 2 | same | ok |
| `s2.qwen.bitwarden.c_minus_b.n_pos` | 3 | same | ok |
| `s2.qwen.bitwarden.c_minus_b.n_used` | 5 | same | ok |
| `s2.qwen.bitwarden.c_minus_b.n_zero` | 0 | same | ok |
| `s2.qwen.bitwarden.c_minus_b.p` | 0.625 | same | ok |
| `s2.qwen.bitwarden.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.qwen.bitwarden.c_minus_b.per_story` | [["BW-S2-001", -3.3333333333333326], ["BW-S2-002", 27.77777777777779], ["BW-S2-003", 16.666666666666664], ["BW-S2-004", -22.222222222222232], ["BW-S2-005", 11.111111111111127]] | same | ok |
| `s2.qwen.bitwarden.c_minus_b.w_minus` | 5.0 | same | ok |
| `s2.qwen.bitwarden.c_minus_b.w_plus` | 10.0 | same | ok |
| `s2.qwen.bitwarden.completion_tokens.a` | 2530.6666666666665 | same | ok |
| `s2.qwen.bitwarden.completion_tokens.b` | 2595.3333333333335 | same | ok |
| `s2.qwen.bitwarden.completion_tokens.c` | 2579.6666666666665 | same | ok |
| `s2.qwen.bitwarden.completion_tokens.d` | 2758.133333333333 | same | ok |
| `s2.qwen.bitwarden.d_minus_b.dz` | 0.8620711186272286 | same | ok |
| `s2.qwen.bitwarden.d_minus_b.mean_pp` | 24.000000000000004 | same | ok |
| `s2.qwen.bitwarden.d_minus_b.n_neg` | 0 | same | ok |
| `s2.qwen.bitwarden.d_minus_b.n_pos` | 5 | same | ok |
| `s2.qwen.bitwarden.d_minus_b.n_used` | 5 | same | ok |
| `s2.qwen.bitwarden.d_minus_b.n_zero` | 0 | same | ok |
| `s2.qwen.bitwarden.d_minus_b.p` | 0.0625 | same | ok |
| `s2.qwen.bitwarden.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.qwen.bitwarden.d_minus_b.per_story` | [["BW-S2-001", 72.22222222222223], ["BW-S2-002", 5.555555555555558], ["BW-S2-003", 14.444444444444438], ["BW-S2-004", 5.555555555555558], ["BW-S2-005", 22.222222222222232]] | same | ok |
| `s2.qwen.bitwarden.d_minus_b.w_minus` | 0 | same | ok |
| `s2.qwen.bitwarden.d_minus_b.w_plus` | 15.0 | same | ok |
| `s2.qwen.bitwarden.n_err.a` | 0 | same | ok |
| `s2.qwen.bitwarden.n_err.b` | 0 | same | ok |
| `s2.qwen.bitwarden.n_err.c` | 0 | same | ok |
| `s2.qwen.bitwarden.n_err.d` | 0 | same | ok |
| `s2.qwen.bitwarden.n_gen.a` | 15 | same | ok |
| `s2.qwen.bitwarden.n_gen.b` | 15 | same | ok |
| `s2.qwen.bitwarden.n_gen.c` | 15 | same | ok |
| `s2.qwen.bitwarden.n_gen.d` | 15 | same | ok |
| `s2.qwen.bitwarden.n_req.a` | 90 | same | ok |
| `s2.qwen.bitwarden.n_req.b` | 90 | same | ok |
| `s2.qwen.bitwarden.n_req.c` | 88 | same | ok |
| `s2.qwen.bitwarden.n_req.d` | 88 | same | ok |
| `s2.qwen.bitwarden.n_retry.a` | 0 | same | ok |
| `s2.qwen.bitwarden.n_retry.b` | 0 | same | ok |
| `s2.qwen.bitwarden.n_retry.c` | 0 | same | ok |
| `s2.qwen.bitwarden.n_retry.d` | 0 | same | ok |
| `s2.qwen.bitwarden.prompt_tokens.a` | 4138.0 | same | ok |
| `s2.qwen.bitwarden.prompt_tokens.b` | 6409.6 | same | ok |
| `s2.qwen.bitwarden.prompt_tokens.c` | 6528.666666666667 | same | ok |
| `s2.qwen.bitwarden.prompt_tokens.d` | 27490.0 | same | ok |
| `s2.qwen.bitwarden.prompt_tokens_per_story.a` | [["BW-S2-001", 4151.0], ["BW-S2-002", 4122.0], ["BW-S2-003", 4139.0], ["BW-S2-004", 4140.0], ["BW-S2-005", 4138.0]] | same | ok |
| `s2.qwen.bitwarden.prompt_tokens_per_story.b` | [["BW-S2-001", 6358.0], ["BW-S2-002", 6046.0], ["BW-S2-003", 6704.0], ["BW-S2-004", 6502.0], ["BW-S2-005", 6438.0]] | same | ok |
| `s2.qwen.bitwarden.prompt_tokens_per_story.c` | [["BW-S2-001", 6446.0], ["BW-S2-002", 6156.666666666667], ["BW-S2-003", 6837.0], ["BW-S2-004", 6673.0], ["BW-S2-005", 6530.666666666667]] | same | ok |
| `s2.qwen.bitwarden.prompt_tokens_per_story.d` | [["BW-S2-001", 27503.0], ["BW-S2-002", 27474.0], ["BW-S2-003", 27491.0], ["BW-S2-004", 27492.0], ["BW-S2-005", 27490.0]] | same | ok |
| `s2.qwen.bitwarden.rate.a` | 0.1 | same | ok |
| `s2.qwen.bitwarden.rate.b` | 0.611111111111111 | same | ok |
| `s2.qwen.bitwarden.rate.c` | 0.6711111111111111 | same | ok |
| `s2.qwen.bitwarden.rate.d` | 0.8511111111111112 | same | ok |
| `s2.qwen.bitwarden.rate_per_story.a` | [["BW-S2-001", 0.05555555555555555], ["BW-S2-002", 0.0], ["BW-S2-003", 0.0], ["BW-S2-004", 0.0], ["BW-S2-005", 0.4444444444444444]] | same | ok |
| `s2.qwen.bitwarden.rate_per_story.b` | [["BW-S2-001", 0.2222222222222222], ["BW-S2-002", 0.6666666666666666], ["BW-S2-003", 0.7222222222222223], ["BW-S2-004", 0.8333333333333334], ["BW-S2-005", 0.611111111111111]] | same | ok |
| `s2.qwen.bitwarden.rate_per_story.c` | [["BW-S2-001", 0.18888888888888888], ["BW-S2-002", 0.9444444444444445], ["BW-S2-003", 0.888888888888889], ["BW-S2-004", 0.611111111111111], ["BW-S2-005", 0.7222222222222223]] | same | ok |
| `s2.qwen.bitwarden.rate_per_story.d` | [["BW-S2-001", 0.9444444444444445], ["BW-S2-002", 0.7222222222222222], ["BW-S2-003", 0.8666666666666667], ["BW-S2-004", 0.888888888888889], ["BW-S2-005", 0.8333333333333334]] | same | ok |
| `s2.qwen.bitwarden.seconds.a` | 54.097033333333336 | same | ok |
| `s2.qwen.bitwarden.seconds.b` | 58.524620000000006 | same | ok |
| `s2.qwen.bitwarden.seconds.c` | 64.80594 | same | ok |
| `s2.qwen.bitwarden.seconds.d` | 78.92108 | same | ok |
| `s2.qwen.bitwarden.seconds_per_story.a` | [["BW-S2-001", 53.143166666666666], ["BW-S2-002", 55.79953333333333], ["BW-S2-003", 53.076600000000006], ["BW-S2-004", 49.30146666666667], ["BW-S2-005", 59.1644]] | same | ok |
| `s2.qwen.bitwarden.seconds_per_story.b` | [["BW-S2-001", 61.78806666666667], ["BW-S2-002", 58.79313333333334], ["BW-S2-003", 59.93813333333333], ["BW-S2-004", 54.0414], ["BW-S2-005", 58.06236666666666]] | same | ok |
| `s2.qwen.bitwarden.seconds_per_story.c` | [["BW-S2-001", 65.46713333333334], ["BW-S2-002", 70.49803333333334], ["BW-S2-003", 64.37726666666667], ["BW-S2-004", 61.11266666666668], ["BW-S2-005", 62.5746]] | same | ok |
| `s2.qwen.bitwarden.seconds_per_story.d` | [["BW-S2-001", 122.48286666666667], ["BW-S2-002", 75.7808], ["BW-S2-003", 58.0156], ["BW-S2-004", 67.47836666666666], ["BW-S2-005", 70.84776666666666]] | same | ok |
| `s2.qwen.bitwarden.supported.a` | 0.0 | same | ok |
| `s2.qwen.bitwarden.supported.b` | 3.3333333333333335 | same | ok |
| `s2.qwen.bitwarden.supported.c` | 2.8 | same | ok |
| `s2.qwen.bitwarden.supported.d` | 7.2666666666666675 | same | ok |
| `s2.qwen.keycloak.absent.a` | 0.4666666666666667 | same | ok |
| `s2.qwen.keycloak.absent.b` | 0.06666666666666667 | same | ok |
| `s2.qwen.keycloak.absent.c` | 0.26666666666666666 | same | ok |
| `s2.qwen.keycloak.b_minus_a.dz` | 1.6817674795788158 | same | ok |
| `s2.qwen.keycloak.b_minus_a.mean_pp` | 48.88888888888889 | same | ok |
| `s2.qwen.keycloak.b_minus_a.n_neg` | 0 | same | ok |
| `s2.qwen.keycloak.b_minus_a.n_pos` | 5 | same | ok |
| `s2.qwen.keycloak.b_minus_a.n_used` | 5 | same | ok |
| `s2.qwen.keycloak.b_minus_a.n_zero` | 0 | same | ok |
| `s2.qwen.keycloak.b_minus_a.p` | 0.0625 | same | ok |
| `s2.qwen.keycloak.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.qwen.keycloak.b_minus_a.per_story` | [["KC-S2-001", 18.88888888888889], ["KC-S2-002", 88.8888888888889], ["KC-S2-003", 53.333333333333336], ["KC-S2-004", 22.22222222222222], ["KC-S2-005", 61.11111111111111]] | same | ok |
| `s2.qwen.keycloak.b_minus_a.w_minus` | 0 | same | ok |
| `s2.qwen.keycloak.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.qwen.keycloak.c_minus_b.dz` | 0.9832895492628266 | same | ok |
| `s2.qwen.keycloak.c_minus_b.mean_pp` | 15.111111111111114 | same | ok |
| `s2.qwen.keycloak.c_minus_b.n_neg` | 0 | same | ok |
| `s2.qwen.keycloak.c_minus_b.n_pos` | 4 | same | ok |
| `s2.qwen.keycloak.c_minus_b.n_used` | 4 | same | ok |
| `s2.qwen.keycloak.c_minus_b.n_zero` | 1 | same | ok |
| `s2.qwen.keycloak.c_minus_b.p` | 0.125 | same | ok |
| `s2.qwen.keycloak.c_minus_b.p_min` | 0.125 | same | ok |
| `s2.qwen.keycloak.c_minus_b.per_story` | [["KC-S2-001", 12.222222222222229], ["KC-S2-002", 11.111111111111105], ["KC-S2-003", 41.11111111111112], ["KC-S2-004", 11.11111111111111], ["KC-S2-005", 0.0]] | same | ok |
| `s2.qwen.keycloak.c_minus_b.w_minus` | 0 | same | ok |
| `s2.qwen.keycloak.c_minus_b.w_plus` | 10.0 | same | ok |
| `s2.qwen.keycloak.completion_tokens.a` | 2744.9333333333334 | same | ok |
| `s2.qwen.keycloak.completion_tokens.b` | 2713.4666666666667 | same | ok |
| `s2.qwen.keycloak.completion_tokens.c` | 2819.9333333333334 | same | ok |
| `s2.qwen.keycloak.n_err.a` | 0 | same | ok |
| `s2.qwen.keycloak.n_err.b` | 0 | same | ok |
| `s2.qwen.keycloak.n_err.c` | 0 | same | ok |
| `s2.qwen.keycloak.n_gen.a` | 15 | same | ok |
| `s2.qwen.keycloak.n_gen.b` | 15 | same | ok |
| `s2.qwen.keycloak.n_gen.c` | 15 | same | ok |
| `s2.qwen.keycloak.n_req.a` | 90 | same | ok |
| `s2.qwen.keycloak.n_req.b` | 88 | same | ok |
| `s2.qwen.keycloak.n_req.c` | 89 | same | ok |
| `s2.qwen.keycloak.n_retry.a` | 0 | same | ok |
| `s2.qwen.keycloak.n_retry.b` | 0 | same | ok |
| `s2.qwen.keycloak.n_retry.c` | 0 | same | ok |
| `s2.qwen.keycloak.prompt_tokens.a` | 4686.0 | same | ok |
| `s2.qwen.keycloak.prompt_tokens.b` | 6879.2 | same | ok |
| `s2.qwen.keycloak.prompt_tokens.c` | 7010.333333333333 | same | ok |
| `s2.qwen.keycloak.prompt_tokens_per_story.a` | [["KC-S2-001", 4704.0], ["KC-S2-002", 4682.0], ["KC-S2-003", 4668.0], ["KC-S2-004", 4692.0], ["KC-S2-005", 4684.0]] | same | ok |
| `s2.qwen.keycloak.prompt_tokens_per_story.b` | [["KC-S2-001", 6777.0], ["KC-S2-002", 6323.0], ["KC-S2-003", 6748.0], ["KC-S2-004", 7251.0], ["KC-S2-005", 7297.0]] | same | ok |
| `s2.qwen.keycloak.prompt_tokens_per_story.c` | [["KC-S2-001", 6936.0], ["KC-S2-002", 6410.0], ["KC-S2-003", 6848.0], ["KC-S2-004", 7385.666666666667], ["KC-S2-005", 7472.0]] | same | ok |
| `s2.qwen.keycloak.rate.a` | 0.06666666666666665 | same | ok |
| `s2.qwen.keycloak.rate.b` | 0.5555555555555556 | same | ok |
| `s2.qwen.keycloak.rate.c` | 0.7066666666666667 | same | ok |
| `s2.qwen.keycloak.rate.d` | "not run" | same | ok |
| `s2.qwen.keycloak.rate_per_story.a` | [["KC-S2-001", 0.27777777777777773], ["KC-S2-002", 0.0], ["KC-S2-003", 0.0], ["KC-S2-004", 0.0], ["KC-S2-005", 0.05555555555555555]] | same | ok |
| `s2.qwen.keycloak.rate_per_story.b` | [["KC-S2-001", 0.4666666666666666], ["KC-S2-002", 0.888888888888889], ["KC-S2-003", 0.5333333333333333], ["KC-S2-004", 0.2222222222222222], ["KC-S2-005", 0.6666666666666666]] | same | ok |
| `s2.qwen.keycloak.rate_per_story.c` | [["KC-S2-001", 0.5888888888888889], ["KC-S2-002", 1.0], ["KC-S2-003", 0.9444444444444445], ["KC-S2-004", 0.3333333333333333], ["KC-S2-005", 0.6666666666666666]] | same | ok |
| `s2.qwen.keycloak.seconds.a` | 58.73945333333334 | same | ok |
| `s2.qwen.keycloak.seconds.b` | 61.10313333333333 | same | ok |
| `s2.qwen.keycloak.seconds.c` | 69.79056 | same | ok |
| `s2.qwen.keycloak.seconds_per_story.a` | [["KC-S2-001", 66.77776666666666], ["KC-S2-002", 57.016600000000004], ["KC-S2-003", 59.0003], ["KC-S2-004", 51.38766666666667], ["KC-S2-005", 59.51493333333334]] | same | ok |
| `s2.qwen.keycloak.seconds_per_story.b` | [["KC-S2-001", 61.62863333333333], ["KC-S2-002", 68.50553333333333], ["KC-S2-003", 60.15556666666666], ["KC-S2-004", 52.55780000000001], ["KC-S2-005", 62.66813333333334]] | same | ok |
| `s2.qwen.keycloak.seconds_per_story.c` | [["KC-S2-001", 71.63026666666667], ["KC-S2-002", 75.2951], ["KC-S2-003", 63.26716666666666], ["KC-S2-004", 64.00946666666667], ["KC-S2-005", 74.7508]] | same | ok |
| `s2.qwen.keycloak.supported.a` | 0.0 | same | ok |
| `s2.qwen.keycloak.supported.b` | 3.9333333333333336 | same | ok |
| `s2.qwen.keycloak.supported.c` | 4.266666666666667 | same | ok |
| `s2.qwen.mastodon.absent.a` | 0.0 | same | ok |
| `s2.qwen.mastodon.absent.b` | 0.0 | same | ok |
| `s2.qwen.mastodon.absent.c` | 0.0 | same | ok |
| `s2.qwen.mastodon.absent.d` | 0.0 | same | ok |
| `s2.qwen.mastodon.b_minus_a.dz` | 1.0529697275554928 | same | ok |
| `s2.qwen.mastodon.b_minus_a.mean_pp` | 30.0 | same | ok |
| `s2.qwen.mastodon.b_minus_a.n_neg` | 0 | same | ok |
| `s2.qwen.mastodon.b_minus_a.n_pos` | 5 | same | ok |
| `s2.qwen.mastodon.b_minus_a.n_used` | 5 | same | ok |
| `s2.qwen.mastodon.b_minus_a.n_zero` | 0 | same | ok |
| `s2.qwen.mastodon.b_minus_a.p` | 0.0625 | same | ok |
| `s2.qwen.mastodon.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.qwen.mastodon.b_minus_a.per_story` | [["MT-ADV-001", 77.77777777777779], ["MT-ADV-002", 16.666666666666664], ["MT-ADV-003", 16.666666666666664], ["MT-ADV-004", 5.555555555555555], ["MT-ADV-005", 33.33333333333333]] | same | ok |
| `s2.qwen.mastodon.b_minus_a.w_minus` | 0 | same | ok |
| `s2.qwen.mastodon.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.qwen.mastodon.c_minus_b.dz` | 0.578201577257006 | same | ok |
| `s2.qwen.mastodon.c_minus_b.mean_pp` | 10.444444444444445 | same | ok |
| `s2.qwen.mastodon.c_minus_b.n_neg` | 1 | same | ok |
| `s2.qwen.mastodon.c_minus_b.n_pos` | 4 | same | ok |
| `s2.qwen.mastodon.c_minus_b.n_used` | 5 | same | ok |
| `s2.qwen.mastodon.c_minus_b.n_zero` | 0 | same | ok |
| `s2.qwen.mastodon.c_minus_b.p` | 0.375 | same | ok |
| `s2.qwen.mastodon.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.qwen.mastodon.c_minus_b.per_story` | [["MT-ADV-001", -16.666666666666675], ["MT-ADV-002", 16.666666666666664], ["MT-ADV-003", 33.333333333333336], ["MT-ADV-004", 11.11111111111111], ["MT-ADV-005", 7.777777777777784]] | same | ok |
| `s2.qwen.mastodon.c_minus_b.w_minus` | 3.5 | same | ok |
| `s2.qwen.mastodon.c_minus_b.w_plus` | 11.5 | same | ok |
| `s2.qwen.mastodon.completion_tokens.a` | 2441.133333333333 | same | ok |
| `s2.qwen.mastodon.completion_tokens.b` | 2607.0 | same | ok |
| `s2.qwen.mastodon.completion_tokens.c` | 2909.0 | same | ok |
| `s2.qwen.mastodon.completion_tokens.d` | 2535.133333333333 | same | ok |
| `s2.qwen.mastodon.d_minus_b.dz` | -0.018593592822160544 | same | ok |
| `s2.qwen.mastodon.d_minus_b.mean_pp` | -0.22222222222222202 | same | ok |
| `s2.qwen.mastodon.d_minus_b.n_neg` | 3 | same | ok |
| `s2.qwen.mastodon.d_minus_b.n_pos` | 2 | same | ok |
| `s2.qwen.mastodon.d_minus_b.n_used` | 5 | same | ok |
| `s2.qwen.mastodon.d_minus_b.n_zero` | 0 | same | ok |
| `s2.qwen.mastodon.d_minus_b.p` | 1.0 | same | ok |
| `s2.qwen.mastodon.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.qwen.mastodon.d_minus_b.per_story` | [["MT-ADV-001", -11.111111111111116], ["MT-ADV-002", 7.77777777777778], ["MT-ADV-003", 16.666666666666664], ["MT-ADV-004", -5.555555555555555], ["MT-ADV-005", -8.888888888888886]] | same | ok |
| `s2.qwen.mastodon.d_minus_b.w_minus` | 8.0 | same | ok |
| `s2.qwen.mastodon.d_minus_b.w_plus` | 7.0 | same | ok |
| `s2.qwen.mastodon.n_err.a` | 0 | same | ok |
| `s2.qwen.mastodon.n_err.b` | 0 | same | ok |
| `s2.qwen.mastodon.n_err.c` | 0 | same | ok |
| `s2.qwen.mastodon.n_err.d` | 0 | same | ok |
| `s2.qwen.mastodon.n_gen.a` | 15 | same | ok |
| `s2.qwen.mastodon.n_gen.b` | 15 | same | ok |
| `s2.qwen.mastodon.n_gen.c` | 15 | same | ok |
| `s2.qwen.mastodon.n_gen.d` | 15 | same | ok |
| `s2.qwen.mastodon.n_req.a` | 88 | same | ok |
| `s2.qwen.mastodon.n_req.b` | 87 | same | ok |
| `s2.qwen.mastodon.n_req.c` | 89 | same | ok |
| `s2.qwen.mastodon.n_req.d` | 84 | same | ok |
| `s2.qwen.mastodon.n_retry.a` | 0 | same | ok |
| `s2.qwen.mastodon.n_retry.b` | 0 | same | ok |
| `s2.qwen.mastodon.n_retry.c` | 0 | same | ok |
| `s2.qwen.mastodon.n_retry.d` | 0 | same | ok |
| `s2.qwen.mastodon.prompt_tokens.a` | 3977.0 | same | ok |
| `s2.qwen.mastodon.prompt_tokens.b` | 5928.0 | same | ok |
| `s2.qwen.mastodon.prompt_tokens.c` | 6057.533333333334 | same | ok |
| `s2.qwen.mastodon.prompt_tokens.d` | 55192.0 | same | ok |
| `s2.qwen.mastodon.prompt_tokens_per_story.a` | [["MT-ADV-001", 3973.0], ["MT-ADV-002", 3975.0], ["MT-ADV-003", 3973.0], ["MT-ADV-004", 3998.0], ["MT-ADV-005", 3966.0]] | same | ok |
| `s2.qwen.mastodon.prompt_tokens_per_story.b` | [["MT-ADV-001", 5579.0], ["MT-ADV-002", 5150.0], ["MT-ADV-003", 6396.0], ["MT-ADV-004", 6208.0], ["MT-ADV-005", 6307.0]] | same | ok |
| `s2.qwen.mastodon.prompt_tokens_per_story.c` | [["MT-ADV-001", 5789.0], ["MT-ADV-002", 5252.666666666667], ["MT-ADV-003", 6547.0], ["MT-ADV-004", 6296.0], ["MT-ADV-005", 6403.0]] | same | ok |
| `s2.qwen.mastodon.prompt_tokens_per_story.d` | [["MT-ADV-001", 55188.0], ["MT-ADV-002", 55190.0], ["MT-ADV-003", 55188.0], ["MT-ADV-004", 55213.0], ["MT-ADV-005", 55181.0]] | same | ok |
| `s2.qwen.mastodon.rate.a` | 0.0 | same | ok |
| `s2.qwen.mastodon.rate.b` | 0.3 | same | ok |
| `s2.qwen.mastodon.rate.c` | 0.40444444444444444 | same | ok |
| `s2.qwen.mastodon.rate.d` | 0.2977777777777778 | same | ok |
| `s2.qwen.mastodon.rate_per_story.a` | [["MT-ADV-001", 0.0], ["MT-ADV-002", 0.0], ["MT-ADV-003", 0.0], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.qwen.mastodon.rate_per_story.b` | [["MT-ADV-001", 0.7777777777777778], ["MT-ADV-002", 0.16666666666666666], ["MT-ADV-003", 0.16666666666666666], ["MT-ADV-004", 0.05555555555555555], ["MT-ADV-005", 0.3333333333333333]] | same | ok |
| `s2.qwen.mastodon.rate_per_story.c` | [["MT-ADV-001", 0.611111111111111], ["MT-ADV-002", 0.3333333333333333], ["MT-ADV-003", 0.5], ["MT-ADV-004", 0.16666666666666666], ["MT-ADV-005", 0.41111111111111115]] | same | ok |
| `s2.qwen.mastodon.rate_per_story.d` | [["MT-ADV-001", 0.6666666666666666], ["MT-ADV-002", 0.24444444444444446], ["MT-ADV-003", 0.3333333333333333], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.24444444444444446]] | same | ok |
| `s2.qwen.mastodon.seconds.a` | 52.12469333333333 | same | ok |
| `s2.qwen.mastodon.seconds.b` | 53.7113 | same | ok |
| `s2.qwen.mastodon.seconds.c` | 62.17927333333333 | same | ok |
| `s2.qwen.mastodon.seconds.d` | 93.93395333333333 | same | ok |
| `s2.qwen.mastodon.seconds_per_story.a` | [["MT-ADV-001", 59.39693333333333], ["MT-ADV-002", 63.128666666666675], ["MT-ADV-003", 53.498533333333334], ["MT-ADV-004", 47.90369999999999], ["MT-ADV-005", 36.69563333333333]] | same | ok |
| `s2.qwen.mastodon.seconds_per_story.b` | [["MT-ADV-001", 53.29473333333333], ["MT-ADV-002", 53.72553333333334], ["MT-ADV-003", 57.11860000000001], ["MT-ADV-004", 56.96296666666667], ["MT-ADV-005", 47.45466666666666]] | same | ok |
| `s2.qwen.mastodon.seconds_per_story.c` | [["MT-ADV-001", 62.72646666666666], ["MT-ADV-002", 65.2703], ["MT-ADV-003", 56.850433333333335], ["MT-ADV-004", 69.92856666666667], ["MT-ADV-005", 56.120599999999996]] | same | ok |
| `s2.qwen.mastodon.seconds_per_story.d` | [["MT-ADV-001", 178.16903333333335], ["MT-ADV-002", 88.33093333333333], ["MT-ADV-003", 71.96566666666666], ["MT-ADV-004", 59.136], ["MT-ADV-005", 72.06813333333334]] | same | ok |
| `s2.qwen.mastodon.supported.a` | 0.0 | same | ok |
| `s2.qwen.mastodon.supported.b` | 1.9333333333333331 | same | ok |
| `s2.qwen.mastodon.supported.c` | 2.7333333333333334 | same | ok |
| `s2.qwen.mastodon.supported.d` | 1.7333333333333332 | same | ok |
| `s2.qwen.pooled.b_minus_a.dz` | 1.4757187944588506 | same | ok |
| `s2.qwen.pooled.b_minus_a.mean_pp` | 43.333333333333336 | same | ok |
| `s2.qwen.pooled.b_minus_a.n_neg` | 0 | same | ok |
| `s2.qwen.pooled.b_minus_a.n_pos` | 15 | same | ok |
| `s2.qwen.pooled.b_minus_a.n_used` | 15 | same | ok |
| `s2.qwen.pooled.b_minus_a.n_zero` | 0 | same | ok |
| `s2.qwen.pooled.b_minus_a.p` | 6.103515625e-05 | same | ok |
| `s2.qwen.pooled.b_minus_a.p_min` | 6.103515625e-05 | same | ok |
| `s2.qwen.pooled.b_minus_a.per_story` | [["mastodon/MT-ADV-001", 77.77777777777779], ["mastodon/MT-ADV-002", 16.666666666666664], ["mastodon/MT-ADV-003", 16.666666666666664], ["mastodon/MT-ADV-004", 5.555555555555555], ["mastodon/MT-ADV-005", 33.33333333333333], ["keycloak/KC-S2-001", 18.88888888888889], ["keycloak/KC-S2-002", 88.8888888888889], ["keycloak/KC-S2-003", 53.333333333333336], ["keycloak/KC-S2-004", 22.22222222222222], ["key ...(cut) | same | ok |
| `s2.qwen.pooled.b_minus_a.w_minus` | 0 | same | ok |
| `s2.qwen.pooled.b_minus_a.w_plus` | 120.0 | same | ok |
| `s2.qwen.pooled.c_minus_b.dz` | 0.6257962022441842 | same | ok |
| `s2.qwen.pooled.c_minus_b.mean_pp` | 10.51851851851852 | same | ok |
| `s2.qwen.pooled.c_minus_b.n_neg` | 3 | same | ok |
| `s2.qwen.pooled.c_minus_b.n_pos` | 11 | same | ok |
| `s2.qwen.pooled.c_minus_b.n_used` | 14 | same | ok |
| `s2.qwen.pooled.c_minus_b.n_zero` | 1 | same | ok |
| `s2.qwen.pooled.c_minus_b.p` | 0.0479736328125 | same | ok |
| `s2.qwen.pooled.c_minus_b.p_min` | 0.0001220703125 | same | ok |
| `s2.qwen.pooled.c_minus_b.per_story` | [["mastodon/MT-ADV-001", -16.666666666666675], ["mastodon/MT-ADV-002", 16.666666666666664], ["mastodon/MT-ADV-003", 33.333333333333336], ["mastodon/MT-ADV-004", 11.11111111111111], ["mastodon/MT-ADV-005", 7.777777777777784], ["keycloak/KC-S2-001", 12.222222222222229], ["keycloak/KC-S2-002", 11.111111111111105], ["keycloak/KC-S2-003", 41.11111111111112], ["keycloak/KC-S2-004", 11.11111111111111], [ ...(cut) | same | ok |
| `s2.qwen.pooled.c_minus_b.w_minus` | 21.0 | same | ok |
| `s2.qwen.pooled.c_minus_b.w_plus` | 84.0 | same | ok |
| `s2.qwen.pooled.d_minus_b.dz` | 0.49756380136735084 | same | ok |
| `s2.qwen.pooled.d_minus_b.mean_pp` | 11.888888888888891 | same | ok |
| `s2.qwen.pooled.d_minus_b.n_neg` | 3 | same | ok |
| `s2.qwen.pooled.d_minus_b.n_pos` | 7 | same | ok |
| `s2.qwen.pooled.d_minus_b.n_used` | 10 | same | ok |
| `s2.qwen.pooled.d_minus_b.n_zero` | 0 | same | ok |
| `s2.qwen.pooled.d_minus_b.p` | 0.16015625 | same | ok |
| `s2.qwen.pooled.d_minus_b.p_min` | 0.001953125 | same | ok |
| `s2.qwen.pooled.d_minus_b.per_story` | [["mastodon/MT-ADV-001", -11.111111111111116], ["mastodon/MT-ADV-002", 7.77777777777778], ["mastodon/MT-ADV-003", 16.666666666666664], ["mastodon/MT-ADV-004", -5.555555555555555], ["mastodon/MT-ADV-005", -8.888888888888886], ["bitwarden/BW-S2-001", 72.22222222222223], ["bitwarden/BW-S2-002", 5.555555555555558], ["bitwarden/BW-S2-003", 14.444444444444438], ["bitwarden/BW-S2-004", 5.555555555555558] ...(cut) | same | ok |
| `s2.qwen.pooled.d_minus_b.w_minus` | 13.0 | same | ok |
| `s2.qwen.pooled.d_minus_b.w_plus` | 42.0 | same | ok |
| `s2.run.agent_model.gemma` | "qwen3.8:27b" | same | ok |
| `s2.run.agent_model.qwen` | "gemma4:26b" | same | ok |
| `s2.run.digest.gemma` | "48eb98ec778c163d87f69d735fcdd79e345063af9af4685613fd018ae5debf5e" | same | ok |
| `s2.run.digest.llama3_8b` | "365c0bd3c000a25d28ddbf732fe1c6add414de7275464c4e4d1c3b5fcb5d8ad1" | same | ok |
| `s2.run.digest.qwen` | "47951e4a666180bc2aedfc93c169472f2de783696fe196efbf063f5730ecf163" | same | ok |
| `s2.run.embedding_model` | "all-mpnet-base-v2" | same | ok |
| `s2.run.finished_at` | "2026-11-02T06:52:36" | same | ok |
| `s2.run.first_record_ts` | "2026-11-02T02:26:11" | same | ok |
| `s2.run.gemma.bitwarden.corpus_est_tokens` | 22550 | same | ok |
| `s2.run.gemma.bitwarden.dataset_sha256` | "a7d1991e4852dcebe004fc1b0776454d499314a38044e1221ab4e60d5e5e6f2b" | same | ok |
| `s2.run.gemma.bitwarden.dataset_status` | "DRAFT 2026-11-02 [em-dash] frozen only after George's review against the docs" | same | ok |
| `s2.run.gemma.bitwarden.finished_at` | "2026-11-02T06:51:11" | same | ok |
| `s2.run.gemma.bitwarden.n_chunks_ingested` | 109 | same | ok |
| `s2.run.gemma.bitwarden.started_at` | "2026-11-02T06:20:36" | same | ok |
| `s2.run.gemma.keycloak.corpus_est_tokens` | 132508 | same | ok |
| `s2.run.gemma.keycloak.dataset_sha256` | "a81f6588b28f083d2587d84c9d0a95111aacb7624a2e08148967546b697dba98" | same | ok |
| `s2.run.gemma.keycloak.dataset_status` | "DRAFT 2026-11-02 [em-dash] frozen only after George's review against the docs" | same | ok |
| `s2.run.gemma.keycloak.finished_at` | "2026-11-02T06:52:36" | same | ok |
| `s2.run.gemma.keycloak.n_chunks_ingested` | 545 | same | ok |
| `s2.run.gemma.keycloak.started_at` | "2026-11-02T06:52:08" | same | ok |
| `s2.run.gemma.mastodon.corpus_est_tokens` | 50612 | same | ok |
| `s2.run.gemma.mastodon.dataset_sha256` | "bb099e8d9e92f0dd1bc7149052227e1c5e3100e8a2028e5f67b556cbdb98ad15" | same | ok |
| `s2.run.gemma.mastodon.dataset_status` | "FROZEN [em-dash] the five §11 adversarial probe stories, unchanged; fact sheets derived from ground_truth.json and the §11/§12 vocabulary" | same | ok |
| `s2.run.gemma.mastodon.finished_at` | "2026-11-02T04:05:55" | same | ok |
| `s2.run.gemma.mastodon.n_chunks_ingested` | 248 | same | ok |
| `s2.run.gemma.mastodon.started_at` | "2026-11-02T03:31:40" | same | ok |
| `s2.run.json_mode` | "prompt-only: Ollama 0.40.11 MLX runner returns 501 structured output unavailable for nvfp4 models, so format=json is not sent; parse-and-retry (3 attempts) applies to every arm" | same | ok |
| `s2.run.last_record_ts` | "2026-11-02T06:52:08" | same | ok |
| `s2.run.max_tokens` | 4096 | same | ok |
| `s2.run.model_name.gemma` | "gemma4:26b" | same | ok |
| `s2.run.model_name.qwen` | "qwen3.8:27b" | same | ok |
| `s2.run.num_ctx` | 16384 | same | ok |
| `s2.run.num_ctx_d` | 98304 | same | ok |
| `s2.run.ollama_version` | "0.40.11" | same | ok |
| `s2.run.prompt_sha256` | {"rag_user_prompt.txt": "bab4639429934b7fe8844aa94075f1d4edabb82e51a842415e2dae6f50e9ffc0", "system_prompt.txt": "814750d9ceeb8221622a8d079c3509212e696d78fd0fdae7697802f7428bdfca", "zero_shot_user_prompt.txt": "72f9ea78e4087092c399aad662be64ac1ee51c1458c0035f08450a72edcdb3f4"} | same | ok |
| `s2.run.qwen.bitwarden.corpus_est_tokens` | 22550 | same | ok |
| `s2.run.qwen.bitwarden.dataset_sha256` | "a7d1991e4852dcebe004fc1b0776454d499314a38044e1221ab4e60d5e5e6f2b" | same | ok |
| `s2.run.qwen.bitwarden.dataset_status` | "DRAFT 2026-11-02 [em-dash] frozen only after George's review against the docs" | same | ok |
| `s2.run.qwen.bitwarden.finished_at` | "2026-11-02T06:20:36" | same | ok |
| `s2.run.qwen.bitwarden.n_chunks_ingested` | 109 | same | ok |
| `s2.run.qwen.bitwarden.started_at` | "2026-11-02T05:16:04" | same | ok |
| `s2.run.qwen.keycloak.corpus_est_tokens` | 132508 | same | ok |
| `s2.run.qwen.keycloak.dataset_sha256` | "a81f6588b28f083d2587d84c9d0a95111aacb7624a2e08148967546b697dba98" | same | ok |
| `s2.run.qwen.keycloak.dataset_status` | "DRAFT 2026-11-02 [em-dash] frozen only after George's review against the docs" | same | ok |
| `s2.run.qwen.keycloak.finished_at` | "2026-11-02T04:54:13" | same | ok |
| `s2.run.qwen.keycloak.n_chunks_ingested` | 545 | same | ok |
| `s2.run.qwen.keycloak.started_at` | "2026-11-02T04:06:19" | same | ok |
| `s2.run.qwen.mastodon.corpus_est_tokens` | 50612 | same | ok |
| `s2.run.qwen.mastodon.dataset_sha256` | "bb099e8d9e92f0dd1bc7149052227e1c5e3100e8a2028e5f67b556cbdb98ad15" | same | ok |
| `s2.run.qwen.mastodon.dataset_status` | "FROZEN [em-dash] the five §11 adversarial probe stories, unchanged; fact sheets derived from ground_truth.json and the §11/§12 vocabulary" | same | ok |
| `s2.run.qwen.mastodon.finished_at` | "2026-11-02T03:31:40" | same | ok |
| `s2.run.qwen.mastodon.n_chunks_ingested` | 248 | same | ok |
| `s2.run.qwen.mastodon.started_at` | "2026-11-02T02:25:59" | same | ok |
| `s2.run.repeats` | 3 | same | ok |
| `s2.run.rerank_candidates` | 30 | same | ok |
| `s2.run.reranker` | "cross-encoder/ms-marco-MiniLM-L-6-v2" | same | ok |
| `s2.run.similarity_threshold` | 0.4 | same | ok |
| `s2.run.started_at` | "2026-11-02T02:25:59" | same | ok |
| `s2.run.temperature` | 0.1 | same | ok |
| `s2.run.top_k` | 5 | same | ok |
| `s2.sens.status` | "computed" | same | ok |
| `s2.sens.v1.gemma.bitwarden.b_minus_a.dz` | 1.7618716232366272 | same | ok |
| `s2.sens.v1.gemma.bitwarden.b_minus_a.mean_pp` | 48.00000000000001 | same | ok |
| `s2.sens.v1.gemma.bitwarden.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v1.gemma.bitwarden.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v1.gemma.bitwarden.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v1.gemma.bitwarden.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v1.gemma.bitwarden.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v1.gemma.bitwarden.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.gemma.bitwarden.b_minus_a.per_story` | [["BW-S2-001", 40.00000000000001], ["BW-S2-002", 26.66666666666667], ["BW-S2-003", 80.00000000000001], ["BW-S2-004", 73.33333333333334], ["BW-S2-005", 20.0]] | same | ok |
| `s2.sens.v1.gemma.bitwarden.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v1.gemma.bitwarden.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v1.gemma.bitwarden.c_minus_b.dz` | 0.6459120936065877 | same | ok |
| `s2.sens.v1.gemma.bitwarden.c_minus_b.mean_pp` | 16.333333333333325 | same | ok |
| `s2.sens.v1.gemma.bitwarden.c_minus_b.n_neg` | 1 | same | ok |
| `s2.sens.v1.gemma.bitwarden.c_minus_b.n_pos` | 4 | same | ok |
| `s2.sens.v1.gemma.bitwarden.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v1.gemma.bitwarden.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v1.gemma.bitwarden.c_minus_b.p` | 0.125 | same | ok |
| `s2.sens.v1.gemma.bitwarden.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.gemma.bitwarden.c_minus_b.per_story` | [["BW-S2-001", 13.333333333333325], ["BW-S2-002", 59.999999999999986], ["BW-S2-003", 6.666666666666654], ["BW-S2-004", -5.000000000000016], ["BW-S2-005", 6.666666666666665]] | same | ok |
| `s2.sens.v1.gemma.bitwarden.c_minus_b.w_minus` | 1.0 | same | ok |
| `s2.sens.v1.gemma.bitwarden.c_minus_b.w_plus` | 14.0 | same | ok |
| `s2.sens.v1.gemma.bitwarden.d_minus_b.dz` | 1.62673520657837 | same | ok |
| `s2.sens.v1.gemma.bitwarden.d_minus_b.mean_pp` | 42.33333333333332 | same | ok |
| `s2.sens.v1.gemma.bitwarden.d_minus_b.n_neg` | 0 | same | ok |
| `s2.sens.v1.gemma.bitwarden.d_minus_b.n_pos` | 5 | same | ok |
| `s2.sens.v1.gemma.bitwarden.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v1.gemma.bitwarden.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v1.gemma.bitwarden.d_minus_b.p` | 0.0625 | same | ok |
| `s2.sens.v1.gemma.bitwarden.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.gemma.bitwarden.d_minus_b.per_story` | [["BW-S2-001", 59.999999999999986], ["BW-S2-002", 46.666666666666664], ["BW-S2-003", 13.333333333333307], ["BW-S2-004", 18.333333333333325], ["BW-S2-005", 73.33333333333334]] | same | ok |
| `s2.sens.v1.gemma.bitwarden.d_minus_b.w_minus` | 0 | same | ok |
| `s2.sens.v1.gemma.bitwarden.d_minus_b.w_plus` | 15.0 | same | ok |
| `s2.sens.v1.gemma.bitwarden.rate.a` | 0.04 | same | ok |
| `s2.sens.v1.gemma.bitwarden.rate.b` | 0.5200000000000001 | same | ok |
| `s2.sens.v1.gemma.bitwarden.rate.c` | 0.6833333333333333 | same | ok |
| `s2.sens.v1.gemma.bitwarden.rate.d` | 0.9433333333333334 | same | ok |
| `s2.sens.v1.gemma.bitwarden.rate_per_story.a` | [["BW-S2-001", 0.0], ["BW-S2-002", 0.13333333333333333], ["BW-S2-003", 0.0], ["BW-S2-004", 0.0], ["BW-S2-005", 0.06666666666666667]] | same | ok |
| `s2.sens.v1.gemma.bitwarden.rate_per_story.b` | [["BW-S2-001", 0.4000000000000001], ["BW-S2-002", 0.4000000000000001], ["BW-S2-003", 0.8000000000000002], ["BW-S2-004", 0.7333333333333334], ["BW-S2-005", 0.26666666666666666]] | same | ok |
| `s2.sens.v1.gemma.bitwarden.rate_per_story.c` | [["BW-S2-001", 0.5333333333333333], ["BW-S2-002", 1.0], ["BW-S2-003", 0.8666666666666667], ["BW-S2-004", 0.6833333333333332], ["BW-S2-005", 0.3333333333333333]] | same | ok |
| `s2.sens.v1.gemma.bitwarden.rate_per_story.d` | [["BW-S2-001", 1.0], ["BW-S2-002", 0.8666666666666667], ["BW-S2-003", 0.9333333333333332], ["BW-S2-004", 0.9166666666666666], ["BW-S2-005", 1.0]] | same | ok |
| `s2.sens.v1.gemma.keycloak.b_minus_a.dz` | 1.7796724921311542 | same | ok |
| `s2.sens.v1.gemma.keycloak.b_minus_a.mean_pp` | 52.33333333333333 | same | ok |
| `s2.sens.v1.gemma.keycloak.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v1.gemma.keycloak.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v1.gemma.keycloak.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v1.gemma.keycloak.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v1.gemma.keycloak.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v1.gemma.keycloak.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.gemma.keycloak.b_minus_a.per_story` | [["KC-S2-001", 54.99999999999999], ["KC-S2-002", 83.33333333333334], ["KC-S2-003", 41.66666666666667], ["KC-S2-004", 8.333333333333334], ["KC-S2-005", 73.33333333333333]] | same | ok |
| `s2.sens.v1.gemma.keycloak.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v1.gemma.keycloak.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v1.gemma.keycloak.c_minus_b.dz` | 0.3844468570233446 | same | ok |
| `s2.sens.v1.gemma.keycloak.c_minus_b.mean_pp` | 6.333333333333332 | same | ok |
| `s2.sens.v1.gemma.keycloak.c_minus_b.n_neg` | 2 | same | ok |
| `s2.sens.v1.gemma.keycloak.c_minus_b.n_pos` | 3 | same | ok |
| `s2.sens.v1.gemma.keycloak.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v1.gemma.keycloak.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v1.gemma.keycloak.c_minus_b.p` | 0.4375 | same | ok |
| `s2.sens.v1.gemma.keycloak.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.gemma.keycloak.c_minus_b.per_story` | [["KC-S2-001", 11.66666666666667], ["KC-S2-002", 16.666666666666664], ["KC-S2-003", -8.333333333333337], ["KC-S2-004", 24.999999999999993], ["KC-S2-005", -13.33333333333333]] | same | ok |
| `s2.sens.v1.gemma.keycloak.c_minus_b.w_minus` | 4.0 | same | ok |
| `s2.sens.v1.gemma.keycloak.c_minus_b.w_plus` | 11.0 | same | ok |
| `s2.sens.v1.gemma.keycloak.rate.a` | 0.04 | same | ok |
| `s2.sens.v1.gemma.keycloak.rate.b` | 0.5633333333333332 | same | ok |
| `s2.sens.v1.gemma.keycloak.rate.c` | 0.6266666666666667 | same | ok |
| `s2.sens.v1.gemma.keycloak.rate_per_story.a` | [["KC-S2-001", 0.0], ["KC-S2-002", 0.0], ["KC-S2-003", 0.0], ["KC-S2-004", 0.13333333333333333], ["KC-S2-005", 0.06666666666666667]] | same | ok |
| `s2.sens.v1.gemma.keycloak.rate_per_story.b` | [["KC-S2-001", 0.5499999999999999], ["KC-S2-002", 0.8333333333333334], ["KC-S2-003", 0.4166666666666667], ["KC-S2-004", 0.21666666666666667], ["KC-S2-005", 0.7999999999999999]] | same | ok |
| `s2.sens.v1.gemma.keycloak.rate_per_story.c` | [["KC-S2-001", 0.6666666666666666], ["KC-S2-002", 1.0], ["KC-S2-003", 0.3333333333333333], ["KC-S2-004", 0.4666666666666666], ["KC-S2-005", 0.6666666666666666]] | same | ok |
| `s2.sens.v1.gemma.mastodon.b_minus_a.dz` | 1.4299932815974155 | same | ok |
| `s2.sens.v1.gemma.mastodon.b_minus_a.mean_pp` | 45.0 | same | ok |
| `s2.sens.v1.gemma.mastodon.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v1.gemma.mastodon.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v1.gemma.mastodon.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v1.gemma.mastodon.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v1.gemma.mastodon.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v1.gemma.mastodon.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.gemma.mastodon.b_minus_a.per_story` | [["MT-ADV-001", 65.0], ["MT-ADV-002", 21.666666666666668], ["MT-ADV-003", 73.33333333333334], ["MT-ADV-004", 1.6666666666666663], ["MT-ADV-005", 63.33333333333333]] | same | ok |
| `s2.sens.v1.gemma.mastodon.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v1.gemma.mastodon.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v1.gemma.mastodon.c_minus_b.dz` | -0.3002171777522146 | same | ok |
| `s2.sens.v1.gemma.mastodon.c_minus_b.mean_pp` | -3.66666666666667 | same | ok |
| `s2.sens.v1.gemma.mastodon.c_minus_b.n_neg` | 2 | same | ok |
| `s2.sens.v1.gemma.mastodon.c_minus_b.n_pos` | 3 | same | ok |
| `s2.sens.v1.gemma.mastodon.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v1.gemma.mastodon.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v1.gemma.mastodon.c_minus_b.p` | 1.0 | same | ok |
| `s2.sens.v1.gemma.mastodon.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.gemma.mastodon.c_minus_b.per_story` | [["MT-ADV-001", 1.6666666666666607], ["MT-ADV-002", 1.6666666666666634], ["MT-ADV-003", -6.666666666666677], ["MT-ADV-004", 8.333333333333332], ["MT-ADV-005", -23.333333333333332]] | same | ok |
| `s2.sens.v1.gemma.mastodon.c_minus_b.w_minus` | 8.0 | same | ok |
| `s2.sens.v1.gemma.mastodon.c_minus_b.w_plus` | 7.0 | same | ok |
| `s2.sens.v1.gemma.mastodon.d_minus_b.dz` | -0.6061450512455975 | same | ok |
| `s2.sens.v1.gemma.mastodon.d_minus_b.mean_pp` | -14.333333333333332 | same | ok |
| `s2.sens.v1.gemma.mastodon.d_minus_b.n_neg` | 3 | same | ok |
| `s2.sens.v1.gemma.mastodon.d_minus_b.n_pos` | 2 | same | ok |
| `s2.sens.v1.gemma.mastodon.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v1.gemma.mastodon.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v1.gemma.mastodon.d_minus_b.p` | 0.3125 | same | ok |
| `s2.sens.v1.gemma.mastodon.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.gemma.mastodon.d_minus_b.per_story` | [["MT-ADV-001", -24.999999999999993], ["MT-ADV-002", 4.999999999999999], ["MT-ADV-003", 6.666666666666677], ["MT-ADV-004", -8.333333333333332], ["MT-ADV-005", -50.0]] | same | ok |
| `s2.sens.v1.gemma.mastodon.d_minus_b.w_minus` | 12.0 | same | ok |
| `s2.sens.v1.gemma.mastodon.d_minus_b.w_plus` | 3.0 | same | ok |
| `s2.sens.v1.gemma.mastodon.rate.a` | 0.013333333333333332 | same | ok |
| `s2.sens.v1.gemma.mastodon.rate.b` | 0.4633333333333334 | same | ok |
| `s2.sens.v1.gemma.mastodon.rate.c` | 0.42666666666666664 | same | ok |
| `s2.sens.v1.gemma.mastodon.rate.d` | 0.32000000000000006 | same | ok |
| `s2.sens.v1.gemma.mastodon.rate_per_story.a` | [["MT-ADV-001", 0.0], ["MT-ADV-002", 0.0], ["MT-ADV-003", 0.0], ["MT-ADV-004", 0.06666666666666667], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v1.gemma.mastodon.rate_per_story.b` | [["MT-ADV-001", 0.65], ["MT-ADV-002", 0.21666666666666667], ["MT-ADV-003", 0.7333333333333334], ["MT-ADV-004", 0.08333333333333333], ["MT-ADV-005", 0.6333333333333333]] | same | ok |
| `s2.sens.v1.gemma.mastodon.rate_per_story.c` | [["MT-ADV-001", 0.6666666666666666], ["MT-ADV-002", 0.2333333333333333], ["MT-ADV-003", 0.6666666666666666], ["MT-ADV-004", 0.16666666666666666], ["MT-ADV-005", 0.39999999999999997]] | same | ok |
| `s2.sens.v1.gemma.mastodon.rate_per_story.d` | [["MT-ADV-001", 0.4000000000000001], ["MT-ADV-002", 0.26666666666666666], ["MT-ADV-003", 0.8000000000000002], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.13333333333333333]] | same | ok |
| `s2.sens.v1.qwen.bitwarden.b_minus_a.dz` | 1.9549701090319715 | same | ok |
| `s2.sens.v1.qwen.bitwarden.b_minus_a.mean_pp` | 57.77777777777777 | same | ok |
| `s2.sens.v1.qwen.bitwarden.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v1.qwen.bitwarden.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v1.qwen.bitwarden.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v1.qwen.bitwarden.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v1.qwen.bitwarden.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v1.qwen.bitwarden.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.qwen.bitwarden.b_minus_a.per_story` | [["BW-S2-001", 38.888888888888886], ["BW-S2-002", 66.66666666666666], ["BW-S2-003", 77.77777777777779], ["BW-S2-004", 88.8888888888889], ["BW-S2-005", 16.666666666666664]] | same | ok |
| `s2.sens.v1.qwen.bitwarden.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v1.qwen.bitwarden.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v1.qwen.bitwarden.c_minus_b.dz` | 0.14722575053341458 | same | ok |
| `s2.sens.v1.qwen.bitwarden.c_minus_b.mean_pp` | 3.1111111111111156 | same | ok |
| `s2.sens.v1.qwen.bitwarden.c_minus_b.n_neg` | 2 | same | ok |
| `s2.sens.v1.qwen.bitwarden.c_minus_b.n_pos` | 3 | same | ok |
| `s2.sens.v1.qwen.bitwarden.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v1.qwen.bitwarden.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v1.qwen.bitwarden.c_minus_b.p` | 0.6875 | same | ok |
| `s2.sens.v1.qwen.bitwarden.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.qwen.bitwarden.c_minus_b.per_story` | [["BW-S2-001", -6.666666666666665], ["BW-S2-002", 27.77777777777779], ["BW-S2-003", 11.111111111111116], ["BW-S2-004", -27.77777777777779], ["BW-S2-005", 11.111111111111127]] | same | ok |
| `s2.sens.v1.qwen.bitwarden.c_minus_b.w_minus` | 5.5 | same | ok |
| `s2.sens.v1.qwen.bitwarden.c_minus_b.w_plus` | 9.5 | same | ok |
| `s2.sens.v1.qwen.bitwarden.d_minus_b.dz` | 0.9742817558168344 | same | ok |
| `s2.sens.v1.qwen.bitwarden.d_minus_b.mean_pp` | 18.44444444444445 | same | ok |
| `s2.sens.v1.qwen.bitwarden.d_minus_b.n_neg` | 0 | same | ok |
| `s2.sens.v1.qwen.bitwarden.d_minus_b.n_pos` | 5 | same | ok |
| `s2.sens.v1.qwen.bitwarden.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v1.qwen.bitwarden.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v1.qwen.bitwarden.d_minus_b.p` | 0.0625 | same | ok |
| `s2.sens.v1.qwen.bitwarden.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.qwen.bitwarden.d_minus_b.per_story` | [["BW-S2-001", 50.000000000000014], ["BW-S2-002", 5.555555555555558], ["BW-S2-003", 8.888888888888891], ["BW-S2-004", 5.555555555555558], ["BW-S2-005", 22.222222222222232]] | same | ok |
| `s2.sens.v1.qwen.bitwarden.d_minus_b.w_minus` | 0 | same | ok |
| `s2.sens.v1.qwen.bitwarden.d_minus_b.w_plus` | 15.0 | same | ok |
| `s2.sens.v1.qwen.bitwarden.rate.a` | 0.1 | same | ok |
| `s2.sens.v1.qwen.bitwarden.rate.b` | 0.6777777777777778 | same | ok |
| `s2.sens.v1.qwen.bitwarden.rate.c` | 0.7088888888888889 | same | ok |
| `s2.sens.v1.qwen.bitwarden.rate.d` | 0.8622222222222223 | same | ok |
| `s2.sens.v1.qwen.bitwarden.rate_per_story.a` | [["BW-S2-001", 0.05555555555555555], ["BW-S2-002", 0.0], ["BW-S2-003", 0.0], ["BW-S2-004", 0.0], ["BW-S2-005", 0.4444444444444444]] | same | ok |
| `s2.sens.v1.qwen.bitwarden.rate_per_story.b` | [["BW-S2-001", 0.4444444444444444], ["BW-S2-002", 0.6666666666666666], ["BW-S2-003", 0.7777777777777778], ["BW-S2-004", 0.888888888888889], ["BW-S2-005", 0.611111111111111]] | same | ok |
| `s2.sens.v1.qwen.bitwarden.rate_per_story.c` | [["BW-S2-001", 0.37777777777777777], ["BW-S2-002", 0.9444444444444445], ["BW-S2-003", 0.888888888888889], ["BW-S2-004", 0.611111111111111], ["BW-S2-005", 0.7222222222222223]] | same | ok |
| `s2.sens.v1.qwen.bitwarden.rate_per_story.d` | [["BW-S2-001", 0.9444444444444445], ["BW-S2-002", 0.7222222222222222], ["BW-S2-003", 0.8666666666666667], ["BW-S2-004", 0.9444444444444445], ["BW-S2-005", 0.8333333333333334]] | same | ok |
| `s2.sens.v1.qwen.keycloak.b_minus_a.dz` | 1.6817674795788158 | same | ok |
| `s2.sens.v1.qwen.keycloak.b_minus_a.mean_pp` | 48.88888888888889 | same | ok |
| `s2.sens.v1.qwen.keycloak.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v1.qwen.keycloak.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v1.qwen.keycloak.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v1.qwen.keycloak.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v1.qwen.keycloak.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v1.qwen.keycloak.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.qwen.keycloak.b_minus_a.per_story` | [["KC-S2-001", 18.88888888888889], ["KC-S2-002", 88.8888888888889], ["KC-S2-003", 53.333333333333336], ["KC-S2-004", 22.22222222222222], ["KC-S2-005", 61.11111111111111]] | same | ok |
| `s2.sens.v1.qwen.keycloak.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v1.qwen.keycloak.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v1.qwen.keycloak.c_minus_b.dz` | 0.9832895492628266 | same | ok |
| `s2.sens.v1.qwen.keycloak.c_minus_b.mean_pp` | 15.111111111111114 | same | ok |
| `s2.sens.v1.qwen.keycloak.c_minus_b.n_neg` | 0 | same | ok |
| `s2.sens.v1.qwen.keycloak.c_minus_b.n_pos` | 4 | same | ok |
| `s2.sens.v1.qwen.keycloak.c_minus_b.n_used` | 4 | same | ok |
| `s2.sens.v1.qwen.keycloak.c_minus_b.n_zero` | 1 | same | ok |
| `s2.sens.v1.qwen.keycloak.c_minus_b.p` | 0.125 | same | ok |
| `s2.sens.v1.qwen.keycloak.c_minus_b.p_min` | 0.125 | same | ok |
| `s2.sens.v1.qwen.keycloak.c_minus_b.per_story` | [["KC-S2-001", 12.222222222222229], ["KC-S2-002", 11.111111111111105], ["KC-S2-003", 41.11111111111112], ["KC-S2-004", 11.11111111111111], ["KC-S2-005", 0.0]] | same | ok |
| `s2.sens.v1.qwen.keycloak.c_minus_b.w_minus` | 0 | same | ok |
| `s2.sens.v1.qwen.keycloak.c_minus_b.w_plus` | 10.0 | same | ok |
| `s2.sens.v1.qwen.keycloak.rate.a` | 0.06666666666666665 | same | ok |
| `s2.sens.v1.qwen.keycloak.rate.b` | 0.5555555555555556 | same | ok |
| `s2.sens.v1.qwen.keycloak.rate.c` | 0.7066666666666667 | same | ok |
| `s2.sens.v1.qwen.keycloak.rate_per_story.a` | [["KC-S2-001", 0.27777777777777773], ["KC-S2-002", 0.0], ["KC-S2-003", 0.0], ["KC-S2-004", 0.0], ["KC-S2-005", 0.05555555555555555]] | same | ok |
| `s2.sens.v1.qwen.keycloak.rate_per_story.b` | [["KC-S2-001", 0.4666666666666666], ["KC-S2-002", 0.888888888888889], ["KC-S2-003", 0.5333333333333333], ["KC-S2-004", 0.2222222222222222], ["KC-S2-005", 0.6666666666666666]] | same | ok |
| `s2.sens.v1.qwen.keycloak.rate_per_story.c` | [["KC-S2-001", 0.5888888888888889], ["KC-S2-002", 1.0], ["KC-S2-003", 0.9444444444444445], ["KC-S2-004", 0.3333333333333333], ["KC-S2-005", 0.6666666666666666]] | same | ok |
| `s2.sens.v1.qwen.mastodon.b_minus_a.dz` | 1.0529697275554928 | same | ok |
| `s2.sens.v1.qwen.mastodon.b_minus_a.mean_pp` | 30.0 | same | ok |
| `s2.sens.v1.qwen.mastodon.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v1.qwen.mastodon.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v1.qwen.mastodon.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v1.qwen.mastodon.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v1.qwen.mastodon.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v1.qwen.mastodon.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.qwen.mastodon.b_minus_a.per_story` | [["MT-ADV-001", 77.77777777777779], ["MT-ADV-002", 16.666666666666664], ["MT-ADV-003", 16.666666666666664], ["MT-ADV-004", 5.555555555555555], ["MT-ADV-005", 33.33333333333333]] | same | ok |
| `s2.sens.v1.qwen.mastodon.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v1.qwen.mastodon.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v1.qwen.mastodon.c_minus_b.dz` | 0.578201577257006 | same | ok |
| `s2.sens.v1.qwen.mastodon.c_minus_b.mean_pp` | 10.444444444444445 | same | ok |
| `s2.sens.v1.qwen.mastodon.c_minus_b.n_neg` | 1 | same | ok |
| `s2.sens.v1.qwen.mastodon.c_minus_b.n_pos` | 4 | same | ok |
| `s2.sens.v1.qwen.mastodon.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v1.qwen.mastodon.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v1.qwen.mastodon.c_minus_b.p` | 0.375 | same | ok |
| `s2.sens.v1.qwen.mastodon.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.qwen.mastodon.c_minus_b.per_story` | [["MT-ADV-001", -16.666666666666675], ["MT-ADV-002", 16.666666666666664], ["MT-ADV-003", 33.333333333333336], ["MT-ADV-004", 11.11111111111111], ["MT-ADV-005", 7.777777777777784]] | same | ok |
| `s2.sens.v1.qwen.mastodon.c_minus_b.w_minus` | 3.5 | same | ok |
| `s2.sens.v1.qwen.mastodon.c_minus_b.w_plus` | 11.5 | same | ok |
| `s2.sens.v1.qwen.mastodon.d_minus_b.dz` | -0.018593592822160544 | same | ok |
| `s2.sens.v1.qwen.mastodon.d_minus_b.mean_pp` | -0.22222222222222202 | same | ok |
| `s2.sens.v1.qwen.mastodon.d_minus_b.n_neg` | 3 | same | ok |
| `s2.sens.v1.qwen.mastodon.d_minus_b.n_pos` | 2 | same | ok |
| `s2.sens.v1.qwen.mastodon.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v1.qwen.mastodon.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v1.qwen.mastodon.d_minus_b.p` | 1.0 | same | ok |
| `s2.sens.v1.qwen.mastodon.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v1.qwen.mastodon.d_minus_b.per_story` | [["MT-ADV-001", -11.111111111111116], ["MT-ADV-002", 7.77777777777778], ["MT-ADV-003", 16.666666666666664], ["MT-ADV-004", -5.555555555555555], ["MT-ADV-005", -8.888888888888886]] | same | ok |
| `s2.sens.v1.qwen.mastodon.d_minus_b.w_minus` | 8.0 | same | ok |
| `s2.sens.v1.qwen.mastodon.d_minus_b.w_plus` | 7.0 | same | ok |
| `s2.sens.v1.qwen.mastodon.rate.a` | 0.0 | same | ok |
| `s2.sens.v1.qwen.mastodon.rate.b` | 0.3 | same | ok |
| `s2.sens.v1.qwen.mastodon.rate.c` | 0.40444444444444444 | same | ok |
| `s2.sens.v1.qwen.mastodon.rate.d` | 0.2977777777777778 | same | ok |
| `s2.sens.v1.qwen.mastodon.rate_per_story.a` | [["MT-ADV-001", 0.0], ["MT-ADV-002", 0.0], ["MT-ADV-003", 0.0], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v1.qwen.mastodon.rate_per_story.b` | [["MT-ADV-001", 0.7777777777777778], ["MT-ADV-002", 0.16666666666666666], ["MT-ADV-003", 0.16666666666666666], ["MT-ADV-004", 0.05555555555555555], ["MT-ADV-005", 0.3333333333333333]] | same | ok |
| `s2.sens.v1.qwen.mastodon.rate_per_story.c` | [["MT-ADV-001", 0.611111111111111], ["MT-ADV-002", 0.3333333333333333], ["MT-ADV-003", 0.5], ["MT-ADV-004", 0.16666666666666666], ["MT-ADV-005", 0.41111111111111115]] | same | ok |
| `s2.sens.v1.qwen.mastodon.rate_per_story.d` | [["MT-ADV-001", 0.6666666666666666], ["MT-ADV-002", 0.24444444444444446], ["MT-ADV-003", 0.3333333333333333], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.24444444444444446]] | same | ok |
| `s2.sens.v2.gemma.bitwarden.b_minus_a.dz` | 1.908126013105467 | same | ok |
| `s2.sens.v2.gemma.bitwarden.b_minus_a.mean_pp` | 45.33333333333333 | same | ok |
| `s2.sens.v2.gemma.bitwarden.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v2.gemma.bitwarden.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v2.gemma.bitwarden.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v2.gemma.bitwarden.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v2.gemma.bitwarden.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v2.gemma.bitwarden.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.gemma.bitwarden.b_minus_a.per_story` | [["BW-S2-001", 40.00000000000001], ["BW-S2-002", 26.66666666666667], ["BW-S2-003", 73.33333333333334], ["BW-S2-004", 66.66666666666666], ["BW-S2-005", 20.0]] | same | ok |
| `s2.sens.v2.gemma.bitwarden.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v2.gemma.bitwarden.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v2.gemma.bitwarden.c_minus_b.dz` | 0.6875516509523285 | same | ok |
| `s2.sens.v2.gemma.bitwarden.c_minus_b.mean_pp` | 17.33333333333333 | same | ok |
| `s2.sens.v2.gemma.bitwarden.c_minus_b.n_neg` | 1 | same | ok |
| `s2.sens.v2.gemma.bitwarden.c_minus_b.n_pos` | 4 | same | ok |
| `s2.sens.v2.gemma.bitwarden.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v2.gemma.bitwarden.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v2.gemma.bitwarden.c_minus_b.p` | 0.1875 | same | ok |
| `s2.sens.v2.gemma.bitwarden.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.gemma.bitwarden.c_minus_b.per_story` | [["BW-S2-001", 13.333333333333325], ["BW-S2-002", 59.999999999999986], ["BW-S2-003", 13.33333333333333], ["BW-S2-004", -6.666666666666665], ["BW-S2-005", 6.666666666666665]] | same | ok |
| `s2.sens.v2.gemma.bitwarden.c_minus_b.w_minus` | 1.5 | same | ok |
| `s2.sens.v2.gemma.bitwarden.c_minus_b.w_plus` | 13.5 | same | ok |
| `s2.sens.v2.gemma.bitwarden.d_minus_b.dz` | 1.9850794796532802 | same | ok |
| `s2.sens.v2.gemma.bitwarden.d_minus_b.mean_pp` | 44.99999999999999 | same | ok |
| `s2.sens.v2.gemma.bitwarden.d_minus_b.n_neg` | 0 | same | ok |
| `s2.sens.v2.gemma.bitwarden.d_minus_b.n_pos` | 5 | same | ok |
| `s2.sens.v2.gemma.bitwarden.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v2.gemma.bitwarden.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v2.gemma.bitwarden.d_minus_b.p` | 0.0625 | same | ok |
| `s2.sens.v2.gemma.bitwarden.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.gemma.bitwarden.d_minus_b.per_story` | [["BW-S2-001", 59.999999999999986], ["BW-S2-002", 46.666666666666664], ["BW-S2-003", 19.999999999999986], ["BW-S2-004", 25.0], ["BW-S2-005", 73.33333333333334]] | same | ok |
| `s2.sens.v2.gemma.bitwarden.d_minus_b.w_minus` | 0 | same | ok |
| `s2.sens.v2.gemma.bitwarden.d_minus_b.w_plus` | 15.0 | same | ok |
| `s2.sens.v2.gemma.bitwarden.rate.a` | 0.04 | same | ok |
| `s2.sens.v2.gemma.bitwarden.rate.b` | 0.49333333333333335 | same | ok |
| `s2.sens.v2.gemma.bitwarden.rate.c` | 0.6666666666666667 | same | ok |
| `s2.sens.v2.gemma.bitwarden.rate.d` | 0.9433333333333334 | same | ok |
| `s2.sens.v2.gemma.bitwarden.rate_per_story.a` | [["BW-S2-001", 0.0], ["BW-S2-002", 0.13333333333333333], ["BW-S2-003", 0.0], ["BW-S2-004", 0.0], ["BW-S2-005", 0.06666666666666667]] | same | ok |
| `s2.sens.v2.gemma.bitwarden.rate_per_story.b` | [["BW-S2-001", 0.4000000000000001], ["BW-S2-002", 0.4000000000000001], ["BW-S2-003", 0.7333333333333334], ["BW-S2-004", 0.6666666666666666], ["BW-S2-005", 0.26666666666666666]] | same | ok |
| `s2.sens.v2.gemma.bitwarden.rate_per_story.c` | [["BW-S2-001", 0.5333333333333333], ["BW-S2-002", 1.0], ["BW-S2-003", 0.8666666666666667], ["BW-S2-004", 0.6], ["BW-S2-005", 0.3333333333333333]] | same | ok |
| `s2.sens.v2.gemma.bitwarden.rate_per_story.d` | [["BW-S2-001", 1.0], ["BW-S2-002", 0.8666666666666667], ["BW-S2-003", 0.9333333333333332], ["BW-S2-004", 0.9166666666666666], ["BW-S2-005", 1.0]] | same | ok |
| `s2.sens.v2.gemma.keycloak.b_minus_a.dz` | 1.8007326956471224 | same | ok |
| `s2.sens.v2.gemma.keycloak.b_minus_a.mean_pp` | 52.0 | same | ok |
| `s2.sens.v2.gemma.keycloak.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v2.gemma.keycloak.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v2.gemma.keycloak.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v2.gemma.keycloak.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v2.gemma.keycloak.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v2.gemma.keycloak.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.gemma.keycloak.b_minus_a.per_story` | [["KC-S2-001", 54.99999999999999], ["KC-S2-002", 75.0], ["KC-S2-003", 41.66666666666667], ["KC-S2-004", 8.333333333333334], ["KC-S2-005", 80.0]] | same | ok |
| `s2.sens.v2.gemma.keycloak.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v2.gemma.keycloak.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v2.gemma.keycloak.c_minus_b.dz` | 0.44150182091133017 | same | ok |
| `s2.sens.v2.gemma.keycloak.c_minus_b.mean_pp` | 7.999999999999999 | same | ok |
| `s2.sens.v2.gemma.keycloak.c_minus_b.n_neg` | 2 | same | ok |
| `s2.sens.v2.gemma.keycloak.c_minus_b.n_pos` | 3 | same | ok |
| `s2.sens.v2.gemma.keycloak.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v2.gemma.keycloak.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v2.gemma.keycloak.c_minus_b.p` | 0.375 | same | ok |
| `s2.sens.v2.gemma.keycloak.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.gemma.keycloak.c_minus_b.per_story` | [["KC-S2-001", 11.66666666666667], ["KC-S2-002", 25.0], ["KC-S2-003", -8.333333333333337], ["KC-S2-004", 24.999999999999993], ["KC-S2-005", -13.33333333333333]] | same | ok |
| `s2.sens.v2.gemma.keycloak.c_minus_b.w_minus` | 4.0 | same | ok |
| `s2.sens.v2.gemma.keycloak.c_minus_b.w_plus` | 11.0 | same | ok |
| `s2.sens.v2.gemma.keycloak.rate.a` | 0.026666666666666665 | same | ok |
| `s2.sens.v2.gemma.keycloak.rate.b` | 0.5466666666666666 | same | ok |
| `s2.sens.v2.gemma.keycloak.rate.c` | 0.6266666666666667 | same | ok |
| `s2.sens.v2.gemma.keycloak.rate_per_story.a` | [["KC-S2-001", 0.0], ["KC-S2-002", 0.0], ["KC-S2-003", 0.0], ["KC-S2-004", 0.13333333333333333], ["KC-S2-005", 0.0]] | same | ok |
| `s2.sens.v2.gemma.keycloak.rate_per_story.b` | [["KC-S2-001", 0.5499999999999999], ["KC-S2-002", 0.75], ["KC-S2-003", 0.4166666666666667], ["KC-S2-004", 0.21666666666666667], ["KC-S2-005", 0.7999999999999999]] | same | ok |
| `s2.sens.v2.gemma.keycloak.rate_per_story.c` | [["KC-S2-001", 0.6666666666666666], ["KC-S2-002", 1.0], ["KC-S2-003", 0.3333333333333333], ["KC-S2-004", 0.4666666666666666], ["KC-S2-005", 0.6666666666666666]] | same | ok |
| `s2.sens.v2.gemma.mastodon.b_minus_a.dz` | 1.584824030711231 | same | ok |
| `s2.sens.v2.gemma.mastodon.b_minus_a.mean_pp` | 46.333333333333336 | same | ok |
| `s2.sens.v2.gemma.mastodon.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v2.gemma.mastodon.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v2.gemma.mastodon.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v2.gemma.mastodon.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v2.gemma.mastodon.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v2.gemma.mastodon.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.gemma.mastodon.b_minus_a.per_story` | [["MT-ADV-001", 65.0], ["MT-ADV-002", 21.666666666666668], ["MT-ADV-003", 73.33333333333334], ["MT-ADV-004", 8.333333333333332], ["MT-ADV-005", 63.33333333333333]] | same | ok |
| `s2.sens.v2.gemma.mastodon.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v2.gemma.mastodon.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v2.gemma.mastodon.c_minus_b.dz` | -0.3002171777522146 | same | ok |
| `s2.sens.v2.gemma.mastodon.c_minus_b.mean_pp` | -3.66666666666667 | same | ok |
| `s2.sens.v2.gemma.mastodon.c_minus_b.n_neg` | 2 | same | ok |
| `s2.sens.v2.gemma.mastodon.c_minus_b.n_pos` | 3 | same | ok |
| `s2.sens.v2.gemma.mastodon.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v2.gemma.mastodon.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v2.gemma.mastodon.c_minus_b.p` | 1.0 | same | ok |
| `s2.sens.v2.gemma.mastodon.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.gemma.mastodon.c_minus_b.per_story` | [["MT-ADV-001", 1.6666666666666607], ["MT-ADV-002", 1.6666666666666634], ["MT-ADV-003", -6.666666666666677], ["MT-ADV-004", 8.333333333333332], ["MT-ADV-005", -23.333333333333332]] | same | ok |
| `s2.sens.v2.gemma.mastodon.c_minus_b.w_minus` | 8.0 | same | ok |
| `s2.sens.v2.gemma.mastodon.c_minus_b.w_plus` | 7.0 | same | ok |
| `s2.sens.v2.gemma.mastodon.d_minus_b.dz` | -0.6061450512455975 | same | ok |
| `s2.sens.v2.gemma.mastodon.d_minus_b.mean_pp` | -14.333333333333332 | same | ok |
| `s2.sens.v2.gemma.mastodon.d_minus_b.n_neg` | 3 | same | ok |
| `s2.sens.v2.gemma.mastodon.d_minus_b.n_pos` | 2 | same | ok |
| `s2.sens.v2.gemma.mastodon.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v2.gemma.mastodon.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v2.gemma.mastodon.d_minus_b.p` | 0.3125 | same | ok |
| `s2.sens.v2.gemma.mastodon.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.gemma.mastodon.d_minus_b.per_story` | [["MT-ADV-001", -24.999999999999993], ["MT-ADV-002", 4.999999999999999], ["MT-ADV-003", 6.666666666666677], ["MT-ADV-004", -8.333333333333332], ["MT-ADV-005", -50.0]] | same | ok |
| `s2.sens.v2.gemma.mastodon.d_minus_b.w_minus` | 12.0 | same | ok |
| `s2.sens.v2.gemma.mastodon.d_minus_b.w_plus` | 3.0 | same | ok |
| `s2.sens.v2.gemma.mastodon.rate.a` | 0.0 | same | ok |
| `s2.sens.v2.gemma.mastodon.rate.b` | 0.4633333333333334 | same | ok |
| `s2.sens.v2.gemma.mastodon.rate.c` | 0.42666666666666664 | same | ok |
| `s2.sens.v2.gemma.mastodon.rate.d` | 0.32000000000000006 | same | ok |
| `s2.sens.v2.gemma.mastodon.rate_per_story.a` | [["MT-ADV-001", 0.0], ["MT-ADV-002", 0.0], ["MT-ADV-003", 0.0], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v2.gemma.mastodon.rate_per_story.b` | [["MT-ADV-001", 0.65], ["MT-ADV-002", 0.21666666666666667], ["MT-ADV-003", 0.7333333333333334], ["MT-ADV-004", 0.08333333333333333], ["MT-ADV-005", 0.6333333333333333]] | same | ok |
| `s2.sens.v2.gemma.mastodon.rate_per_story.c` | [["MT-ADV-001", 0.6666666666666666], ["MT-ADV-002", 0.2333333333333333], ["MT-ADV-003", 0.6666666666666666], ["MT-ADV-004", 0.16666666666666666], ["MT-ADV-005", 0.39999999999999997]] | same | ok |
| `s2.sens.v2.gemma.mastodon.rate_per_story.d` | [["MT-ADV-001", 0.4000000000000001], ["MT-ADV-002", 0.26666666666666666], ["MT-ADV-003", 0.8000000000000002], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.13333333333333333]] | same | ok |
| `s2.sens.v2.qwen.bitwarden.b_minus_a.dz` | 2.056899852789456 | same | ok |
| `s2.sens.v2.qwen.bitwarden.b_minus_a.mean_pp` | 54.44444444444445 | same | ok |
| `s2.sens.v2.qwen.bitwarden.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v2.qwen.bitwarden.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v2.qwen.bitwarden.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v2.qwen.bitwarden.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v2.qwen.bitwarden.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v2.qwen.bitwarden.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.qwen.bitwarden.b_minus_a.per_story` | [["BW-S2-001", 16.666666666666664], ["BW-S2-002", 66.66666666666666], ["BW-S2-003", 66.66666666666666], ["BW-S2-004", 83.33333333333334], ["BW-S2-005", 38.888888888888886]] | same | ok |
| `s2.sens.v2.qwen.bitwarden.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v2.qwen.bitwarden.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v2.qwen.bitwarden.c_minus_b.dz` | 0.39765410857479705 | same | ok |
| `s2.sens.v2.qwen.bitwarden.c_minus_b.mean_pp` | 8.222222222222229 | same | ok |
| `s2.sens.v2.qwen.bitwarden.c_minus_b.n_neg` | 2 | same | ok |
| `s2.sens.v2.qwen.bitwarden.c_minus_b.n_pos` | 3 | same | ok |
| `s2.sens.v2.qwen.bitwarden.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v2.qwen.bitwarden.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v2.qwen.bitwarden.c_minus_b.p` | 0.5 | same | ok |
| `s2.sens.v2.qwen.bitwarden.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.qwen.bitwarden.c_minus_b.per_story` | [["BW-S2-001", -3.3333333333333326], ["BW-S2-002", 27.77777777777779], ["BW-S2-003", 22.222222222222232], ["BW-S2-004", -22.222222222222232], ["BW-S2-005", 16.666666666666686]] | same | ok |
| `s2.sens.v2.qwen.bitwarden.c_minus_b.w_minus` | 4.5 | same | ok |
| `s2.sens.v2.qwen.bitwarden.c_minus_b.w_plus` | 10.5 | same | ok |
| `s2.sens.v2.qwen.bitwarden.d_minus_b.dz` | 0.9556927533982872 | same | ok |
| `s2.sens.v2.qwen.bitwarden.d_minus_b.mean_pp` | 26.222222222222225 | same | ok |
| `s2.sens.v2.qwen.bitwarden.d_minus_b.n_neg` | 0 | same | ok |
| `s2.sens.v2.qwen.bitwarden.d_minus_b.n_pos` | 5 | same | ok |
| `s2.sens.v2.qwen.bitwarden.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v2.qwen.bitwarden.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v2.qwen.bitwarden.d_minus_b.p` | 0.0625 | same | ok |
| `s2.sens.v2.qwen.bitwarden.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.qwen.bitwarden.d_minus_b.per_story` | [["BW-S2-001", 72.22222222222223], ["BW-S2-002", 5.555555555555558], ["BW-S2-003", 20.000000000000007], ["BW-S2-004", 5.555555555555558], ["BW-S2-005", 27.77777777777779]] | same | ok |
| `s2.sens.v2.qwen.bitwarden.d_minus_b.w_minus` | 0 | same | ok |
| `s2.sens.v2.qwen.bitwarden.d_minus_b.w_plus` | 15.0 | same | ok |
| `s2.sens.v2.qwen.bitwarden.rate.a` | 0.04444444444444444 | same | ok |
| `s2.sens.v2.qwen.bitwarden.rate.b` | 0.5888888888888888 | same | ok |
| `s2.sens.v2.qwen.bitwarden.rate.c` | 0.6711111111111111 | same | ok |
| `s2.sens.v2.qwen.bitwarden.rate.d` | 0.8511111111111112 | same | ok |
| `s2.sens.v2.qwen.bitwarden.rate_per_story.a` | [["BW-S2-001", 0.05555555555555555], ["BW-S2-002", 0.0], ["BW-S2-003", 0.0], ["BW-S2-004", 0.0], ["BW-S2-005", 0.16666666666666666]] | same | ok |
| `s2.sens.v2.qwen.bitwarden.rate_per_story.b` | [["BW-S2-001", 0.2222222222222222], ["BW-S2-002", 0.6666666666666666], ["BW-S2-003", 0.6666666666666666], ["BW-S2-004", 0.8333333333333334], ["BW-S2-005", 0.5555555555555555]] | same | ok |
| `s2.sens.v2.qwen.bitwarden.rate_per_story.c` | [["BW-S2-001", 0.18888888888888888], ["BW-S2-002", 0.9444444444444445], ["BW-S2-003", 0.888888888888889], ["BW-S2-004", 0.611111111111111], ["BW-S2-005", 0.7222222222222223]] | same | ok |
| `s2.sens.v2.qwen.bitwarden.rate_per_story.d` | [["BW-S2-001", 0.9444444444444445], ["BW-S2-002", 0.7222222222222222], ["BW-S2-003", 0.8666666666666667], ["BW-S2-004", 0.888888888888889], ["BW-S2-005", 0.8333333333333334]] | same | ok |
| `s2.sens.v2.qwen.keycloak.b_minus_a.dz` | 2.3163995100795667 | same | ok |
| `s2.sens.v2.qwen.keycloak.b_minus_a.mean_pp` | 38.666666666666664 | same | ok |
| `s2.sens.v2.qwen.keycloak.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v2.qwen.keycloak.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v2.qwen.keycloak.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v2.qwen.keycloak.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v2.qwen.keycloak.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v2.qwen.keycloak.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.qwen.keycloak.b_minus_a.per_story` | [["KC-S2-001", 24.44444444444445], ["KC-S2-002", 50.0], ["KC-S2-003", 35.55555555555556], ["KC-S2-004", 22.22222222222222], ["KC-S2-005", 61.11111111111111]] | same | ok |
| `s2.sens.v2.qwen.keycloak.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v2.qwen.keycloak.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v2.qwen.keycloak.c_minus_b.dz` | 0.9075285217652237 | same | ok |
| `s2.sens.v2.qwen.keycloak.c_minus_b.mean_pp` | 9.555555555555554 | same | ok |
| `s2.sens.v2.qwen.keycloak.c_minus_b.n_neg` | 0 | same | ok |
| `s2.sens.v2.qwen.keycloak.c_minus_b.n_pos` | 3 | same | ok |
| `s2.sens.v2.qwen.keycloak.c_minus_b.n_used` | 3 | same | ok |
| `s2.sens.v2.qwen.keycloak.c_minus_b.n_zero` | 2 | same | ok |
| `s2.sens.v2.qwen.keycloak.c_minus_b.p` | 0.25 | same | ok |
| `s2.sens.v2.qwen.keycloak.c_minus_b.p_min` | 0.25 | same | ok |
| `s2.sens.v2.qwen.keycloak.c_minus_b.per_story` | [["KC-S2-001", 0.0], ["KC-S2-002", 11.111111111111105], ["KC-S2-003", 25.555555555555546], ["KC-S2-004", 11.11111111111111], ["KC-S2-005", 0.0]] | same | ok |
| `s2.sens.v2.qwen.keycloak.c_minus_b.w_minus` | 0 | same | ok |
| `s2.sens.v2.qwen.keycloak.c_minus_b.w_plus` | 6.0 | same | ok |
| `s2.sens.v2.qwen.keycloak.rate.a` | 0.04444444444444444 | same | ok |
| `s2.sens.v2.qwen.keycloak.rate.b` | 0.4311111111111111 | same | ok |
| `s2.sens.v2.qwen.keycloak.rate.c` | 0.5266666666666666 | same | ok |
| `s2.sens.v2.qwen.keycloak.rate_per_story.a` | [["KC-S2-001", 0.16666666666666666], ["KC-S2-002", 0.0], ["KC-S2-003", 0.0], ["KC-S2-004", 0.0], ["KC-S2-005", 0.05555555555555555]] | same | ok |
| `s2.sens.v2.qwen.keycloak.rate_per_story.b` | [["KC-S2-001", 0.41111111111111115], ["KC-S2-002", 0.5], ["KC-S2-003", 0.35555555555555557], ["KC-S2-004", 0.2222222222222222], ["KC-S2-005", 0.6666666666666666]] | same | ok |
| `s2.sens.v2.qwen.keycloak.rate_per_story.c` | [["KC-S2-001", 0.41111111111111115], ["KC-S2-002", 0.611111111111111], ["KC-S2-003", 0.611111111111111], ["KC-S2-004", 0.3333333333333333], ["KC-S2-005", 0.6666666666666666]] | same | ok |
| `s2.sens.v2.qwen.mastodon.b_minus_a.dz` | 1.0529697275554928 | same | ok |
| `s2.sens.v2.qwen.mastodon.b_minus_a.mean_pp` | 30.0 | same | ok |
| `s2.sens.v2.qwen.mastodon.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v2.qwen.mastodon.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v2.qwen.mastodon.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v2.qwen.mastodon.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v2.qwen.mastodon.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v2.qwen.mastodon.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.qwen.mastodon.b_minus_a.per_story` | [["MT-ADV-001", 77.77777777777779], ["MT-ADV-002", 16.666666666666664], ["MT-ADV-003", 16.666666666666664], ["MT-ADV-004", 5.555555555555555], ["MT-ADV-005", 33.33333333333333]] | same | ok |
| `s2.sens.v2.qwen.mastodon.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v2.qwen.mastodon.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v2.qwen.mastodon.c_minus_b.dz` | 0.578201577257006 | same | ok |
| `s2.sens.v2.qwen.mastodon.c_minus_b.mean_pp` | 10.444444444444445 | same | ok |
| `s2.sens.v2.qwen.mastodon.c_minus_b.n_neg` | 1 | same | ok |
| `s2.sens.v2.qwen.mastodon.c_minus_b.n_pos` | 4 | same | ok |
| `s2.sens.v2.qwen.mastodon.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v2.qwen.mastodon.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v2.qwen.mastodon.c_minus_b.p` | 0.375 | same | ok |
| `s2.sens.v2.qwen.mastodon.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.qwen.mastodon.c_minus_b.per_story` | [["MT-ADV-001", -16.666666666666675], ["MT-ADV-002", 16.666666666666664], ["MT-ADV-003", 33.333333333333336], ["MT-ADV-004", 11.11111111111111], ["MT-ADV-005", 7.777777777777784]] | same | ok |
| `s2.sens.v2.qwen.mastodon.c_minus_b.w_minus` | 3.5 | same | ok |
| `s2.sens.v2.qwen.mastodon.c_minus_b.w_plus` | 11.5 | same | ok |
| `s2.sens.v2.qwen.mastodon.d_minus_b.dz` | -0.018593592822160544 | same | ok |
| `s2.sens.v2.qwen.mastodon.d_minus_b.mean_pp` | -0.22222222222222202 | same | ok |
| `s2.sens.v2.qwen.mastodon.d_minus_b.n_neg` | 3 | same | ok |
| `s2.sens.v2.qwen.mastodon.d_minus_b.n_pos` | 2 | same | ok |
| `s2.sens.v2.qwen.mastodon.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v2.qwen.mastodon.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v2.qwen.mastodon.d_minus_b.p` | 1.0 | same | ok |
| `s2.sens.v2.qwen.mastodon.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v2.qwen.mastodon.d_minus_b.per_story` | [["MT-ADV-001", -11.111111111111116], ["MT-ADV-002", 7.77777777777778], ["MT-ADV-003", 16.666666666666664], ["MT-ADV-004", -5.555555555555555], ["MT-ADV-005", -8.888888888888886]] | same | ok |
| `s2.sens.v2.qwen.mastodon.d_minus_b.w_minus` | 8.0 | same | ok |
| `s2.sens.v2.qwen.mastodon.d_minus_b.w_plus` | 7.0 | same | ok |
| `s2.sens.v2.qwen.mastodon.rate.a` | 0.0 | same | ok |
| `s2.sens.v2.qwen.mastodon.rate.b` | 0.3 | same | ok |
| `s2.sens.v2.qwen.mastodon.rate.c` | 0.40444444444444444 | same | ok |
| `s2.sens.v2.qwen.mastodon.rate.d` | 0.2977777777777778 | same | ok |
| `s2.sens.v2.qwen.mastodon.rate_per_story.a` | [["MT-ADV-001", 0.0], ["MT-ADV-002", 0.0], ["MT-ADV-003", 0.0], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v2.qwen.mastodon.rate_per_story.b` | [["MT-ADV-001", 0.7777777777777778], ["MT-ADV-002", 0.16666666666666666], ["MT-ADV-003", 0.16666666666666666], ["MT-ADV-004", 0.05555555555555555], ["MT-ADV-005", 0.3333333333333333]] | same | ok |
| `s2.sens.v2.qwen.mastodon.rate_per_story.c` | [["MT-ADV-001", 0.611111111111111], ["MT-ADV-002", 0.3333333333333333], ["MT-ADV-003", 0.5], ["MT-ADV-004", 0.16666666666666666], ["MT-ADV-005", 0.41111111111111115]] | same | ok |
| `s2.sens.v2.qwen.mastodon.rate_per_story.d` | [["MT-ADV-001", 0.6666666666666666], ["MT-ADV-002", 0.24444444444444446], ["MT-ADV-003", 0.3333333333333333], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.24444444444444446]] | same | ok |
| `s2.sens.v3.gemma.bitwarden.b_minus_a.dz` | 2.2140748992693244 | same | ok |
| `s2.sens.v3.gemma.bitwarden.b_minus_a.mean_pp` | 32.0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v3.gemma.bitwarden.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v3.gemma.bitwarden.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v3.gemma.bitwarden.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v3.gemma.bitwarden.b_minus_a.per_story` | [["BW-S2-001", 40.00000000000001], ["BW-S2-002", 13.333333333333334], ["BW-S2-003", 46.666666666666664], ["BW-S2-004", 40.0], ["BW-S2-005", 20.0]] | same | ok |
| `s2.sens.v3.gemma.bitwarden.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.c_minus_b.dz` | 0.6372818322412269 | same | ok |
| `s2.sens.v3.gemma.bitwarden.c_minus_b.mean_pp` | 18.000000000000004 | same | ok |
| `s2.sens.v3.gemma.bitwarden.c_minus_b.n_neg` | 1 | same | ok |
| `s2.sens.v3.gemma.bitwarden.c_minus_b.n_pos` | 4 | same | ok |
| `s2.sens.v3.gemma.bitwarden.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v3.gemma.bitwarden.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.c_minus_b.p` | 0.3125 | same | ok |
| `s2.sens.v3.gemma.bitwarden.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v3.gemma.bitwarden.c_minus_b.per_story` | [["BW-S2-001", 13.333333333333325], ["BW-S2-002", 60.00000000000001], ["BW-S2-003", 26.66666666666668], ["BW-S2-004", -16.666666666666664], ["BW-S2-005", 6.666666666666665]] | same | ok |
| `s2.sens.v3.gemma.bitwarden.c_minus_b.w_minus` | 3.0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.c_minus_b.w_plus` | 12.0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.d_minus_b.dz` | 1.6017807462384002 | same | ok |
| `s2.sens.v3.gemma.bitwarden.d_minus_b.mean_pp` | 40.0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.d_minus_b.n_neg` | 0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.d_minus_b.n_pos` | 5 | same | ok |
| `s2.sens.v3.gemma.bitwarden.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v3.gemma.bitwarden.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.d_minus_b.p` | 0.0625 | same | ok |
| `s2.sens.v3.gemma.bitwarden.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v3.gemma.bitwarden.d_minus_b.per_story` | [["BW-S2-001", 59.999999999999986], ["BW-S2-002", 26.66666666666667], ["BW-S2-003", 18.33333333333334], ["BW-S2-004", 21.66666666666667], ["BW-S2-005", 73.33333333333334]] | same | ok |
| `s2.sens.v3.gemma.bitwarden.d_minus_b.w_minus` | 0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.d_minus_b.w_plus` | 15.0 | same | ok |
| `s2.sens.v3.gemma.bitwarden.rate.a` | 0.013333333333333332 | same | ok |
| `s2.sens.v3.gemma.bitwarden.rate.b` | 0.33333333333333337 | same | ok |
| `s2.sens.v3.gemma.bitwarden.rate.c` | 0.5133333333333334 | same | ok |
| `s2.sens.v3.gemma.bitwarden.rate.d` | 0.7333333333333334 | same | ok |
| `s2.sens.v3.gemma.bitwarden.rate_per_story.a` | [["BW-S2-001", 0.0], ["BW-S2-002", 0.0], ["BW-S2-003", 0.0], ["BW-S2-004", 0.0], ["BW-S2-005", 0.06666666666666667]] | same | ok |
| `s2.sens.v3.gemma.bitwarden.rate_per_story.b` | [["BW-S2-001", 0.4000000000000001], ["BW-S2-002", 0.13333333333333333], ["BW-S2-003", 0.4666666666666666], ["BW-S2-004", 0.39999999999999997], ["BW-S2-005", 0.26666666666666666]] | same | ok |
| `s2.sens.v3.gemma.bitwarden.rate_per_story.c` | [["BW-S2-001", 0.5333333333333333], ["BW-S2-002", 0.7333333333333334], ["BW-S2-003", 0.7333333333333334], ["BW-S2-004", 0.2333333333333333], ["BW-S2-005", 0.3333333333333333]] | same | ok |
| `s2.sens.v3.gemma.bitwarden.rate_per_story.d` | [["BW-S2-001", 1.0], ["BW-S2-002", 0.4000000000000001], ["BW-S2-003", 0.65], ["BW-S2-004", 0.6166666666666667], ["BW-S2-005", 1.0]] | same | ok |
| `s2.sens.v3.gemma.keycloak.b_minus_a.dz` | 1.497078867724333 | same | ok |
| `s2.sens.v3.gemma.keycloak.b_minus_a.mean_pp` | 40.0 | same | ok |
| `s2.sens.v3.gemma.keycloak.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v3.gemma.keycloak.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v3.gemma.keycloak.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v3.gemma.keycloak.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v3.gemma.keycloak.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v3.gemma.keycloak.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v3.gemma.keycloak.b_minus_a.per_story` | [["KC-S2-001", 54.99999999999999], ["KC-S2-002", 75.0], ["KC-S2-003", 41.66666666666667], ["KC-S2-004", 8.333333333333334], ["KC-S2-005", 20.000000000000004]] | same | ok |
| `s2.sens.v3.gemma.keycloak.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v3.gemma.keycloak.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v3.gemma.keycloak.c_minus_b.dz` | 1.050301815257835 | same | ok |
| `s2.sens.v3.gemma.keycloak.c_minus_b.mean_pp` | 14.666666666666666 | same | ok |
| `s2.sens.v3.gemma.keycloak.c_minus_b.n_neg` | 1 | same | ok |
| `s2.sens.v3.gemma.keycloak.c_minus_b.n_pos` | 4 | same | ok |
| `s2.sens.v3.gemma.keycloak.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v3.gemma.keycloak.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v3.gemma.keycloak.c_minus_b.p` | 0.125 | same | ok |
| `s2.sens.v3.gemma.keycloak.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v3.gemma.keycloak.c_minus_b.per_story` | [["KC-S2-001", 11.66666666666667], ["KC-S2-002", 25.0], ["KC-S2-003", -8.333333333333337], ["KC-S2-004", 24.999999999999993], ["KC-S2-005", 20.000000000000004]] | same | ok |
| `s2.sens.v3.gemma.keycloak.c_minus_b.w_minus` | 1.0 | same | ok |
| `s2.sens.v3.gemma.keycloak.c_minus_b.w_plus` | 14.0 | same | ok |
| `s2.sens.v3.gemma.keycloak.rate.a` | 0.026666666666666665 | same | ok |
| `s2.sens.v3.gemma.keycloak.rate.b` | 0.42666666666666664 | same | ok |
| `s2.sens.v3.gemma.keycloak.rate.c` | 0.5733333333333334 | same | ok |
| `s2.sens.v3.gemma.keycloak.rate_per_story.a` | [["KC-S2-001", 0.0], ["KC-S2-002", 0.0], ["KC-S2-003", 0.0], ["KC-S2-004", 0.13333333333333333], ["KC-S2-005", 0.0]] | same | ok |
| `s2.sens.v3.gemma.keycloak.rate_per_story.b` | [["KC-S2-001", 0.5499999999999999], ["KC-S2-002", 0.75], ["KC-S2-003", 0.4166666666666667], ["KC-S2-004", 0.21666666666666667], ["KC-S2-005", 0.20000000000000004]] | same | ok |
| `s2.sens.v3.gemma.keycloak.rate_per_story.c` | [["KC-S2-001", 0.6666666666666666], ["KC-S2-002", 1.0], ["KC-S2-003", 0.3333333333333333], ["KC-S2-004", 0.4666666666666666], ["KC-S2-005", 0.4000000000000001]] | same | ok |
| `s2.sens.v3.gemma.mastodon.b_minus_a.dz` | 1.0066084102972477 | same | ok |
| `s2.sens.v3.gemma.mastodon.b_minus_a.mean_pp` | 33.666666666666664 | same | ok |
| `s2.sens.v3.gemma.mastodon.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v3.gemma.mastodon.b_minus_a.n_pos` | 4 | same | ok |
| `s2.sens.v3.gemma.mastodon.b_minus_a.n_used` | 4 | same | ok |
| `s2.sens.v3.gemma.mastodon.b_minus_a.n_zero` | 1 | same | ok |
| `s2.sens.v3.gemma.mastodon.b_minus_a.p` | 0.125 | same | ok |
| `s2.sens.v3.gemma.mastodon.b_minus_a.p_min` | 0.125 | same | ok |
| `s2.sens.v3.gemma.mastodon.b_minus_a.per_story` | [["MT-ADV-001", 65.0], ["MT-ADV-002", 21.666666666666668], ["MT-ADV-003", 73.33333333333334], ["MT-ADV-004", 8.333333333333332], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.gemma.mastodon.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v3.gemma.mastodon.b_minus_a.w_plus` | 10.0 | same | ok |
| `s2.sens.v3.gemma.mastodon.c_minus_b.dz` | 0.18695308585492593 | same | ok |
| `s2.sens.v3.gemma.mastodon.c_minus_b.mean_pp` | 0.9999999999999962 | same | ok |
| `s2.sens.v3.gemma.mastodon.c_minus_b.n_neg` | 1 | same | ok |
| `s2.sens.v3.gemma.mastodon.c_minus_b.n_pos` | 3 | same | ok |
| `s2.sens.v3.gemma.mastodon.c_minus_b.n_used` | 4 | same | ok |
| `s2.sens.v3.gemma.mastodon.c_minus_b.n_zero` | 1 | same | ok |
| `s2.sens.v3.gemma.mastodon.c_minus_b.p` | 0.625 | same | ok |
| `s2.sens.v3.gemma.mastodon.c_minus_b.p_min` | 0.125 | same | ok |
| `s2.sens.v3.gemma.mastodon.c_minus_b.per_story` | [["MT-ADV-001", 1.6666666666666607], ["MT-ADV-002", 1.6666666666666634], ["MT-ADV-003", -6.666666666666677], ["MT-ADV-004", 8.333333333333332], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.gemma.mastodon.c_minus_b.w_minus` | 3.0 | same | ok |
| `s2.sens.v3.gemma.mastodon.c_minus_b.w_plus` | 7.0 | same | ok |
| `s2.sens.v3.gemma.mastodon.d_minus_b.dz` | -0.33482254402404393 | same | ok |
| `s2.sens.v3.gemma.mastodon.d_minus_b.mean_pp` | -4.33333333333333 | same | ok |
| `s2.sens.v3.gemma.mastodon.d_minus_b.n_neg` | 2 | same | ok |
| `s2.sens.v3.gemma.mastodon.d_minus_b.n_pos` | 2 | same | ok |
| `s2.sens.v3.gemma.mastodon.d_minus_b.n_used` | 4 | same | ok |
| `s2.sens.v3.gemma.mastodon.d_minus_b.n_zero` | 1 | same | ok |
| `s2.sens.v3.gemma.mastodon.d_minus_b.p` | 0.625 | same | ok |
| `s2.sens.v3.gemma.mastodon.d_minus_b.p_min` | 0.125 | same | ok |
| `s2.sens.v3.gemma.mastodon.d_minus_b.per_story` | [["MT-ADV-001", -24.999999999999993], ["MT-ADV-002", 4.999999999999999], ["MT-ADV-003", 6.666666666666677], ["MT-ADV-004", -8.333333333333332], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.gemma.mastodon.d_minus_b.w_minus` | 7.0 | same | ok |
| `s2.sens.v3.gemma.mastodon.d_minus_b.w_plus` | 3.0 | same | ok |
| `s2.sens.v3.gemma.mastodon.rate.a` | 0.0 | same | ok |
| `s2.sens.v3.gemma.mastodon.rate.b` | 0.33666666666666667 | same | ok |
| `s2.sens.v3.gemma.mastodon.rate.c` | 0.3466666666666666 | same | ok |
| `s2.sens.v3.gemma.mastodon.rate.d` | 0.29333333333333333 | same | ok |
| `s2.sens.v3.gemma.mastodon.rate_per_story.a` | [["MT-ADV-001", 0.0], ["MT-ADV-002", 0.0], ["MT-ADV-003", 0.0], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.gemma.mastodon.rate_per_story.b` | [["MT-ADV-001", 0.65], ["MT-ADV-002", 0.21666666666666667], ["MT-ADV-003", 0.7333333333333334], ["MT-ADV-004", 0.08333333333333333], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.gemma.mastodon.rate_per_story.c` | [["MT-ADV-001", 0.6666666666666666], ["MT-ADV-002", 0.2333333333333333], ["MT-ADV-003", 0.6666666666666666], ["MT-ADV-004", 0.16666666666666666], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.gemma.mastodon.rate_per_story.d` | [["MT-ADV-001", 0.4000000000000001], ["MT-ADV-002", 0.26666666666666666], ["MT-ADV-003", 0.8000000000000002], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.identifiers_removed` | 35 | same | ok |
| `s2.sens.v3.qwen.bitwarden.b_minus_a.dz` | 1.877905911446284 | same | ok |
| `s2.sens.v3.qwen.bitwarden.b_minus_a.mean_pp` | 40.0 | same | ok |
| `s2.sens.v3.qwen.bitwarden.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v3.qwen.bitwarden.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v3.qwen.bitwarden.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v3.qwen.bitwarden.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v3.qwen.bitwarden.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v3.qwen.bitwarden.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v3.qwen.bitwarden.b_minus_a.per_story` | [["BW-S2-001", 16.666666666666664], ["BW-S2-002", 55.55555555555555], ["BW-S2-003", 66.66666666666666], ["BW-S2-004", 22.22222222222222], ["BW-S2-005", 38.888888888888886]] | same | ok |
| `s2.sens.v3.qwen.bitwarden.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v3.qwen.bitwarden.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v3.qwen.bitwarden.c_minus_b.dz` | 0.19620101552958025 | same | ok |
| `s2.sens.v3.qwen.bitwarden.c_minus_b.mean_pp` | 3.777777777777784 | same | ok |
| `s2.sens.v3.qwen.bitwarden.c_minus_b.n_neg` | 2 | same | ok |
| `s2.sens.v3.qwen.bitwarden.c_minus_b.n_pos` | 2 | same | ok |
| `s2.sens.v3.qwen.bitwarden.c_minus_b.n_used` | 4 | same | ok |
| `s2.sens.v3.qwen.bitwarden.c_minus_b.n_zero` | 1 | same | ok |
| `s2.sens.v3.qwen.bitwarden.c_minus_b.p` | 0.875 | same | ok |
| `s2.sens.v3.qwen.bitwarden.c_minus_b.p_min` | 0.125 | same | ok |
| `s2.sens.v3.qwen.bitwarden.c_minus_b.per_story` | [["BW-S2-001", -3.3333333333333326], ["BW-S2-002", 27.77777777777779], ["BW-S2-003", 0.0], ["BW-S2-004", -22.22222222222222], ["BW-S2-005", 16.666666666666686]] | same | ok |
| `s2.sens.v3.qwen.bitwarden.c_minus_b.w_minus` | 4.0 | same | ok |
| `s2.sens.v3.qwen.bitwarden.c_minus_b.w_plus` | 6.0 | same | ok |
| `s2.sens.v3.qwen.bitwarden.d_minus_b.dz` | 1.5611984761884214 | same | ok |
| `s2.sens.v3.qwen.bitwarden.d_minus_b.mean_pp` | 29.555555555555564 | same | ok |
| `s2.sens.v3.qwen.bitwarden.d_minus_b.n_neg` | 0 | same | ok |
| `s2.sens.v3.qwen.bitwarden.d_minus_b.n_pos` | 5 | same | ok |
| `s2.sens.v3.qwen.bitwarden.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v3.qwen.bitwarden.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v3.qwen.bitwarden.d_minus_b.p` | 0.0625 | same | ok |
| `s2.sens.v3.qwen.bitwarden.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v3.qwen.bitwarden.d_minus_b.per_story` | [["BW-S2-001", 61.111111111111114], ["BW-S2-002", 11.111111111111116], ["BW-S2-003", 20.000000000000007], ["BW-S2-004", 27.77777777777778], ["BW-S2-005", 27.77777777777779]] | same | ok |
| `s2.sens.v3.qwen.bitwarden.d_minus_b.w_minus` | 0 | same | ok |
| `s2.sens.v3.qwen.bitwarden.d_minus_b.w_plus` | 15.0 | same | ok |
| `s2.sens.v3.qwen.bitwarden.rate.a` | 0.04444444444444444 | same | ok |
| `s2.sens.v3.qwen.bitwarden.rate.b` | 0.44444444444444436 | same | ok |
| `s2.sens.v3.qwen.bitwarden.rate.c` | 0.4822222222222223 | same | ok |
| `s2.sens.v3.qwen.bitwarden.rate.d` | 0.74 | same | ok |
| `s2.sens.v3.qwen.bitwarden.rate_per_story.a` | [["BW-S2-001", 0.05555555555555555], ["BW-S2-002", 0.0], ["BW-S2-003", 0.0], ["BW-S2-004", 0.0], ["BW-S2-005", 0.16666666666666666]] | same | ok |
| `s2.sens.v3.qwen.bitwarden.rate_per_story.b` | [["BW-S2-001", 0.2222222222222222], ["BW-S2-002", 0.5555555555555555], ["BW-S2-003", 0.6666666666666666], ["BW-S2-004", 0.2222222222222222], ["BW-S2-005", 0.5555555555555555]] | same | ok |
| `s2.sens.v3.qwen.bitwarden.rate_per_story.c` | [["BW-S2-001", 0.18888888888888888], ["BW-S2-002", 0.8333333333333334], ["BW-S2-003", 0.6666666666666666], ["BW-S2-004", 0.0], ["BW-S2-005", 0.7222222222222223]] | same | ok |
| `s2.sens.v3.qwen.bitwarden.rate_per_story.d` | [["BW-S2-001", 0.8333333333333334], ["BW-S2-002", 0.6666666666666666], ["BW-S2-003", 0.8666666666666667], ["BW-S2-004", 0.5], ["BW-S2-005", 0.8333333333333334]] | same | ok |
| `s2.sens.v3.qwen.keycloak.b_minus_a.dz` | 2.251385521810811 | same | ok |
| `s2.sens.v3.qwen.keycloak.b_minus_a.mean_pp` | 29.777777777777782 | same | ok |
| `s2.sens.v3.qwen.keycloak.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v3.qwen.keycloak.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v3.qwen.keycloak.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v3.qwen.keycloak.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v3.qwen.keycloak.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v3.qwen.keycloak.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v3.qwen.keycloak.b_minus_a.per_story` | [["KC-S2-001", 24.44444444444445], ["KC-S2-002", 50.0], ["KC-S2-003", 35.55555555555556], ["KC-S2-004", 22.22222222222222], ["KC-S2-005", 16.666666666666664]] | same | ok |
| `s2.sens.v3.qwen.keycloak.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v3.qwen.keycloak.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v3.qwen.keycloak.c_minus_b.dz` | 0.9075285217652237 | same | ok |
| `s2.sens.v3.qwen.keycloak.c_minus_b.mean_pp` | 9.555555555555554 | same | ok |
| `s2.sens.v3.qwen.keycloak.c_minus_b.n_neg` | 0 | same | ok |
| `s2.sens.v3.qwen.keycloak.c_minus_b.n_pos` | 3 | same | ok |
| `s2.sens.v3.qwen.keycloak.c_minus_b.n_used` | 3 | same | ok |
| `s2.sens.v3.qwen.keycloak.c_minus_b.n_zero` | 2 | same | ok |
| `s2.sens.v3.qwen.keycloak.c_minus_b.p` | 0.25 | same | ok |
| `s2.sens.v3.qwen.keycloak.c_minus_b.p_min` | 0.25 | same | ok |
| `s2.sens.v3.qwen.keycloak.c_minus_b.per_story` | [["KC-S2-001", 0.0], ["KC-S2-002", 11.111111111111105], ["KC-S2-003", 25.555555555555546], ["KC-S2-004", 11.11111111111111], ["KC-S2-005", 0.0]] | same | ok |
| `s2.sens.v3.qwen.keycloak.c_minus_b.w_minus` | 0 | same | ok |
| `s2.sens.v3.qwen.keycloak.c_minus_b.w_plus` | 6.0 | same | ok |
| `s2.sens.v3.qwen.keycloak.rate.a` | 0.03333333333333333 | same | ok |
| `s2.sens.v3.qwen.keycloak.rate.b` | 0.33111111111111113 | same | ok |
| `s2.sens.v3.qwen.keycloak.rate.c` | 0.42666666666666664 | same | ok |
| `s2.sens.v3.qwen.keycloak.rate_per_story.a` | [["KC-S2-001", 0.16666666666666666], ["KC-S2-002", 0.0], ["KC-S2-003", 0.0], ["KC-S2-004", 0.0], ["KC-S2-005", 0.0]] | same | ok |
| `s2.sens.v3.qwen.keycloak.rate_per_story.b` | [["KC-S2-001", 0.41111111111111115], ["KC-S2-002", 0.5], ["KC-S2-003", 0.35555555555555557], ["KC-S2-004", 0.2222222222222222], ["KC-S2-005", 0.16666666666666666]] | same | ok |
| `s2.sens.v3.qwen.keycloak.rate_per_story.c` | [["KC-S2-001", 0.41111111111111115], ["KC-S2-002", 0.611111111111111], ["KC-S2-003", 0.611111111111111], ["KC-S2-004", 0.3333333333333333], ["KC-S2-005", 0.16666666666666666]] | same | ok |
| `s2.sens.v3.qwen.mastodon.b_minus_a.dz` | 0.7459670749916572 | same | ok |
| `s2.sens.v3.qwen.mastodon.b_minus_a.mean_pp` | 23.333333333333332 | same | ok |
| `s2.sens.v3.qwen.mastodon.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v3.qwen.mastodon.b_minus_a.n_pos` | 4 | same | ok |
| `s2.sens.v3.qwen.mastodon.b_minus_a.n_used` | 4 | same | ok |
| `s2.sens.v3.qwen.mastodon.b_minus_a.n_zero` | 1 | same | ok |
| `s2.sens.v3.qwen.mastodon.b_minus_a.p` | 0.125 | same | ok |
| `s2.sens.v3.qwen.mastodon.b_minus_a.p_min` | 0.125 | same | ok |
| `s2.sens.v3.qwen.mastodon.b_minus_a.per_story` | [["MT-ADV-001", 77.77777777777779], ["MT-ADV-002", 16.666666666666664], ["MT-ADV-003", 16.666666666666664], ["MT-ADV-004", 5.555555555555555], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.qwen.mastodon.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v3.qwen.mastodon.b_minus_a.w_plus` | 10.0 | same | ok |
| `s2.sens.v3.qwen.mastodon.c_minus_b.dz` | 0.4759712938469835 | same | ok |
| `s2.sens.v3.qwen.mastodon.c_minus_b.mean_pp` | 8.888888888888888 | same | ok |
| `s2.sens.v3.qwen.mastodon.c_minus_b.n_neg` | 1 | same | ok |
| `s2.sens.v3.qwen.mastodon.c_minus_b.n_pos` | 3 | same | ok |
| `s2.sens.v3.qwen.mastodon.c_minus_b.n_used` | 4 | same | ok |
| `s2.sens.v3.qwen.mastodon.c_minus_b.n_zero` | 1 | same | ok |
| `s2.sens.v3.qwen.mastodon.c_minus_b.p` | 0.5 | same | ok |
| `s2.sens.v3.qwen.mastodon.c_minus_b.p_min` | 0.125 | same | ok |
| `s2.sens.v3.qwen.mastodon.c_minus_b.per_story` | [["MT-ADV-001", -16.666666666666675], ["MT-ADV-002", 16.666666666666664], ["MT-ADV-003", 33.333333333333336], ["MT-ADV-004", 11.11111111111111], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.qwen.mastodon.c_minus_b.w_minus` | 2.5 | same | ok |
| `s2.sens.v3.qwen.mastodon.c_minus_b.w_plus` | 7.5 | same | ok |
| `s2.sens.v3.qwen.mastodon.d_minus_b.dz` | 0.14192915448239066 | same | ok |
| `s2.sens.v3.qwen.mastodon.d_minus_b.mean_pp` | 1.555555555555555 | same | ok |
| `s2.sens.v3.qwen.mastodon.d_minus_b.n_neg` | 2 | same | ok |
| `s2.sens.v3.qwen.mastodon.d_minus_b.n_pos` | 2 | same | ok |
| `s2.sens.v3.qwen.mastodon.d_minus_b.n_used` | 4 | same | ok |
| `s2.sens.v3.qwen.mastodon.d_minus_b.n_zero` | 1 | same | ok |
| `s2.sens.v3.qwen.mastodon.d_minus_b.p` | 0.875 | same | ok |
| `s2.sens.v3.qwen.mastodon.d_minus_b.p_min` | 0.125 | same | ok |
| `s2.sens.v3.qwen.mastodon.d_minus_b.per_story` | [["MT-ADV-001", -11.111111111111116], ["MT-ADV-002", 7.77777777777778], ["MT-ADV-003", 16.666666666666664], ["MT-ADV-004", -5.555555555555555], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.qwen.mastodon.d_minus_b.w_minus` | 4.0 | same | ok |
| `s2.sens.v3.qwen.mastodon.d_minus_b.w_plus` | 6.0 | same | ok |
| `s2.sens.v3.qwen.mastodon.rate.a` | 0.0 | same | ok |
| `s2.sens.v3.qwen.mastodon.rate.b` | 0.23333333333333334 | same | ok |
| `s2.sens.v3.qwen.mastodon.rate.c` | 0.3222222222222222 | same | ok |
| `s2.sens.v3.qwen.mastodon.rate.d` | 0.24888888888888888 | same | ok |
| `s2.sens.v3.qwen.mastodon.rate_per_story.a` | [["MT-ADV-001", 0.0], ["MT-ADV-002", 0.0], ["MT-ADV-003", 0.0], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.qwen.mastodon.rate_per_story.b` | [["MT-ADV-001", 0.7777777777777778], ["MT-ADV-002", 0.16666666666666666], ["MT-ADV-003", 0.16666666666666666], ["MT-ADV-004", 0.05555555555555555], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.qwen.mastodon.rate_per_story.c` | [["MT-ADV-001", 0.611111111111111], ["MT-ADV-002", 0.3333333333333333], ["MT-ADV-003", 0.5], ["MT-ADV-004", 0.16666666666666666], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.qwen.mastodon.rate_per_story.d` | [["MT-ADV-001", 0.6666666666666666], ["MT-ADV-002", 0.24444444444444446], ["MT-ADV-003", 0.3333333333333333], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v3.stories_changed` | 8 | same | ok |
| `s2.sens.v4.gemma.bitwarden.b_minus_a.dz` | 1.3270175619621987 | same | ok |
| `s2.sens.v4.gemma.bitwarden.b_minus_a.mean_pp` | 25.33333333333333 | same | ok |
| `s2.sens.v4.gemma.bitwarden.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v4.gemma.bitwarden.b_minus_a.n_pos` | 4 | same | ok |
| `s2.sens.v4.gemma.bitwarden.b_minus_a.n_used` | 4 | same | ok |
| `s2.sens.v4.gemma.bitwarden.b_minus_a.n_zero` | 1 | same | ok |
| `s2.sens.v4.gemma.bitwarden.b_minus_a.p` | 0.125 | same | ok |
| `s2.sens.v4.gemma.bitwarden.b_minus_a.p_min` | 0.125 | same | ok |
| `s2.sens.v4.gemma.bitwarden.b_minus_a.per_story` | [["BW-S2-001", 26.666666666666668], ["BW-S2-002", 0.0], ["BW-S2-003", 46.666666666666664], ["BW-S2-004", 40.0], ["BW-S2-005", 13.333333333333336]] | same | ok |
| `s2.sens.v4.gemma.bitwarden.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v4.gemma.bitwarden.b_minus_a.w_plus` | 10.0 | same | ok |
| `s2.sens.v4.gemma.bitwarden.c_minus_b.dz` | 0.7777777777777778 | same | ok |
| `s2.sens.v4.gemma.bitwarden.c_minus_b.mean_pp` | 23.333333333333332 | same | ok |
| `s2.sens.v4.gemma.bitwarden.c_minus_b.n_neg` | 1 | same | ok |
| `s2.sens.v4.gemma.bitwarden.c_minus_b.n_pos` | 4 | same | ok |
| `s2.sens.v4.gemma.bitwarden.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v4.gemma.bitwarden.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v4.gemma.bitwarden.c_minus_b.p` | 0.1875 | same | ok |
| `s2.sens.v4.gemma.bitwarden.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.gemma.bitwarden.c_minus_b.per_story` | [["BW-S2-001", 26.666666666666668], ["BW-S2-002", 66.66666666666666], ["BW-S2-003", 26.66666666666668], ["BW-S2-004", -16.666666666666664], ["BW-S2-005", 13.333333333333327]] | same | ok |
| `s2.sens.v4.gemma.bitwarden.c_minus_b.w_minus` | 2.0 | same | ok |
| `s2.sens.v4.gemma.bitwarden.c_minus_b.w_plus` | 13.0 | same | ok |
| `s2.sens.v4.gemma.bitwarden.d_minus_b.dz` | 1.6878464290222128 | same | ok |
| `s2.sens.v4.gemma.bitwarden.d_minus_b.mean_pp` | 45.33333333333333 | same | ok |
| `s2.sens.v4.gemma.bitwarden.d_minus_b.n_neg` | 0 | same | ok |
| `s2.sens.v4.gemma.bitwarden.d_minus_b.n_pos` | 5 | same | ok |
| `s2.sens.v4.gemma.bitwarden.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v4.gemma.bitwarden.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v4.gemma.bitwarden.d_minus_b.p` | 0.0625 | same | ok |
| `s2.sens.v4.gemma.bitwarden.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.gemma.bitwarden.d_minus_b.per_story` | [["BW-S2-001", 73.33333333333334], ["BW-S2-002", 40.00000000000001], ["BW-S2-003", 18.33333333333334], ["BW-S2-004", 21.66666666666667], ["BW-S2-005", 73.33333333333331]] | same | ok |
| `s2.sens.v4.gemma.bitwarden.d_minus_b.w_minus` | 0 | same | ok |
| `s2.sens.v4.gemma.bitwarden.d_minus_b.w_plus` | 15.0 | same | ok |
| `s2.sens.v4.gemma.bitwarden.rate.a` | 0.013333333333333332 | same | ok |
| `s2.sens.v4.gemma.bitwarden.rate.b` | 0.26666666666666666 | same | ok |
| `s2.sens.v4.gemma.bitwarden.rate.c` | 0.5 | same | ok |
| `s2.sens.v4.gemma.bitwarden.rate.d` | 0.72 | same | ok |
| `s2.sens.v4.gemma.bitwarden.rate_per_story.a` | [["BW-S2-001", 0.0], ["BW-S2-002", 0.0], ["BW-S2-003", 0.0], ["BW-S2-004", 0.0], ["BW-S2-005", 0.06666666666666667]] | same | ok |
| `s2.sens.v4.gemma.bitwarden.rate_per_story.b` | [["BW-S2-001", 0.26666666666666666], ["BW-S2-002", 0.0], ["BW-S2-003", 0.4666666666666666], ["BW-S2-004", 0.39999999999999997], ["BW-S2-005", 0.20000000000000004]] | same | ok |
| `s2.sens.v4.gemma.bitwarden.rate_per_story.c` | [["BW-S2-001", 0.5333333333333333], ["BW-S2-002", 0.6666666666666666], ["BW-S2-003", 0.7333333333333334], ["BW-S2-004", 0.2333333333333333], ["BW-S2-005", 0.3333333333333333]] | same | ok |
| `s2.sens.v4.gemma.bitwarden.rate_per_story.d` | [["BW-S2-001", 1.0], ["BW-S2-002", 0.4000000000000001], ["BW-S2-003", 0.65], ["BW-S2-004", 0.6166666666666667], ["BW-S2-005", 0.9333333333333332]] | same | ok |
| `s2.sens.v4.gemma.keycloak.b_minus_a.dz` | 1.4731337423489763 | same | ok |
| `s2.sens.v4.gemma.keycloak.b_minus_a.mean_pp` | 49.00000000000001 | same | ok |
| `s2.sens.v4.gemma.keycloak.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v4.gemma.keycloak.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v4.gemma.keycloak.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v4.gemma.keycloak.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v4.gemma.keycloak.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v4.gemma.keycloak.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.gemma.keycloak.b_minus_a.per_story` | [["KC-S2-001", 54.99999999999999], ["KC-S2-002", 100.0], ["KC-S2-003", 41.66666666666667], ["KC-S2-004", 8.333333333333334], ["KC-S2-005", 40.00000000000001]] | same | ok |
| `s2.sens.v4.gemma.keycloak.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v4.gemma.keycloak.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v4.gemma.keycloak.c_minus_b.dz` | 0.6997608241839428 | same | ok |
| `s2.sens.v4.gemma.keycloak.c_minus_b.mean_pp` | 9.666666666666664 | same | ok |
| `s2.sens.v4.gemma.keycloak.c_minus_b.n_neg` | 1 | same | ok |
| `s2.sens.v4.gemma.keycloak.c_minus_b.n_pos` | 3 | same | ok |
| `s2.sens.v4.gemma.keycloak.c_minus_b.n_used` | 4 | same | ok |
| `s2.sens.v4.gemma.keycloak.c_minus_b.n_zero` | 1 | same | ok |
| `s2.sens.v4.gemma.keycloak.c_minus_b.p` | 0.25 | same | ok |
| `s2.sens.v4.gemma.keycloak.c_minus_b.p_min` | 0.125 | same | ok |
| `s2.sens.v4.gemma.keycloak.c_minus_b.per_story` | [["KC-S2-001", 11.66666666666667], ["KC-S2-002", 0.0], ["KC-S2-003", -8.333333333333337], ["KC-S2-004", 24.999999999999993], ["KC-S2-005", 19.99999999999999]] | same | ok |
| `s2.sens.v4.gemma.keycloak.c_minus_b.w_minus` | 1.0 | same | ok |
| `s2.sens.v4.gemma.keycloak.c_minus_b.w_plus` | 9.0 | same | ok |
| `s2.sens.v4.gemma.keycloak.rate.a` | 0.026666666666666665 | same | ok |
| `s2.sens.v4.gemma.keycloak.rate.b` | 0.5166666666666667 | same | ok |
| `s2.sens.v4.gemma.keycloak.rate.c` | 0.6133333333333333 | same | ok |
| `s2.sens.v4.gemma.keycloak.rate_per_story.a` | [["KC-S2-001", 0.0], ["KC-S2-002", 0.0], ["KC-S2-003", 0.0], ["KC-S2-004", 0.13333333333333333], ["KC-S2-005", 0.0]] | same | ok |
| `s2.sens.v4.gemma.keycloak.rate_per_story.b` | [["KC-S2-001", 0.5499999999999999], ["KC-S2-002", 1.0], ["KC-S2-003", 0.4166666666666667], ["KC-S2-004", 0.21666666666666667], ["KC-S2-005", 0.4000000000000001]] | same | ok |
| `s2.sens.v4.gemma.keycloak.rate_per_story.c` | [["KC-S2-001", 0.6666666666666666], ["KC-S2-002", 1.0], ["KC-S2-003", 0.3333333333333333], ["KC-S2-004", 0.4666666666666666], ["KC-S2-005", 0.6]] | same | ok |
| `s2.sens.v4.gemma.mastodon.b_minus_a.dz` | 1.584824030711231 | same | ok |
| `s2.sens.v4.gemma.mastodon.b_minus_a.mean_pp` | 46.333333333333336 | same | ok |
| `s2.sens.v4.gemma.mastodon.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v4.gemma.mastodon.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v4.gemma.mastodon.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v4.gemma.mastodon.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v4.gemma.mastodon.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v4.gemma.mastodon.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.gemma.mastodon.b_minus_a.per_story` | [["MT-ADV-001", 65.0], ["MT-ADV-002", 21.666666666666668], ["MT-ADV-003", 73.33333333333334], ["MT-ADV-004", 8.333333333333332], ["MT-ADV-005", 63.33333333333333]] | same | ok |
| `s2.sens.v4.gemma.mastodon.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v4.gemma.mastodon.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v4.gemma.mastodon.c_minus_b.dz` | -0.3002171777522146 | same | ok |
| `s2.sens.v4.gemma.mastodon.c_minus_b.mean_pp` | -3.66666666666667 | same | ok |
| `s2.sens.v4.gemma.mastodon.c_minus_b.n_neg` | 2 | same | ok |
| `s2.sens.v4.gemma.mastodon.c_minus_b.n_pos` | 3 | same | ok |
| `s2.sens.v4.gemma.mastodon.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v4.gemma.mastodon.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v4.gemma.mastodon.c_minus_b.p` | 1.0 | same | ok |
| `s2.sens.v4.gemma.mastodon.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.gemma.mastodon.c_minus_b.per_story` | [["MT-ADV-001", 1.6666666666666607], ["MT-ADV-002", 1.6666666666666634], ["MT-ADV-003", -6.666666666666677], ["MT-ADV-004", 8.333333333333332], ["MT-ADV-005", -23.333333333333332]] | same | ok |
| `s2.sens.v4.gemma.mastodon.c_minus_b.w_minus` | 8.0 | same | ok |
| `s2.sens.v4.gemma.mastodon.c_minus_b.w_plus` | 7.0 | same | ok |
| `s2.sens.v4.gemma.mastodon.d_minus_b.dz` | -0.6061450512455975 | same | ok |
| `s2.sens.v4.gemma.mastodon.d_minus_b.mean_pp` | -14.333333333333332 | same | ok |
| `s2.sens.v4.gemma.mastodon.d_minus_b.n_neg` | 3 | same | ok |
| `s2.sens.v4.gemma.mastodon.d_minus_b.n_pos` | 2 | same | ok |
| `s2.sens.v4.gemma.mastodon.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v4.gemma.mastodon.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v4.gemma.mastodon.d_minus_b.p` | 0.3125 | same | ok |
| `s2.sens.v4.gemma.mastodon.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.gemma.mastodon.d_minus_b.per_story` | [["MT-ADV-001", -24.999999999999993], ["MT-ADV-002", 4.999999999999999], ["MT-ADV-003", 6.666666666666677], ["MT-ADV-004", -8.333333333333332], ["MT-ADV-005", -50.0]] | same | ok |
| `s2.sens.v4.gemma.mastodon.d_minus_b.w_minus` | 12.0 | same | ok |
| `s2.sens.v4.gemma.mastodon.d_minus_b.w_plus` | 3.0 | same | ok |
| `s2.sens.v4.gemma.mastodon.rate.a` | 0.0 | same | ok |
| `s2.sens.v4.gemma.mastodon.rate.b` | 0.4633333333333334 | same | ok |
| `s2.sens.v4.gemma.mastodon.rate.c` | 0.42666666666666664 | same | ok |
| `s2.sens.v4.gemma.mastodon.rate.d` | 0.32000000000000006 | same | ok |
| `s2.sens.v4.gemma.mastodon.rate_per_story.a` | [["MT-ADV-001", 0.0], ["MT-ADV-002", 0.0], ["MT-ADV-003", 0.0], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v4.gemma.mastodon.rate_per_story.b` | [["MT-ADV-001", 0.65], ["MT-ADV-002", 0.21666666666666667], ["MT-ADV-003", 0.7333333333333334], ["MT-ADV-004", 0.08333333333333333], ["MT-ADV-005", 0.6333333333333333]] | same | ok |
| `s2.sens.v4.gemma.mastodon.rate_per_story.c` | [["MT-ADV-001", 0.6666666666666666], ["MT-ADV-002", 0.2333333333333333], ["MT-ADV-003", 0.6666666666666666], ["MT-ADV-004", 0.16666666666666666], ["MT-ADV-005", 0.39999999999999997]] | same | ok |
| `s2.sens.v4.gemma.mastodon.rate_per_story.d` | [["MT-ADV-001", 0.4000000000000001], ["MT-ADV-002", 0.26666666666666666], ["MT-ADV-003", 0.8000000000000002], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.13333333333333333]] | same | ok |
| `s2.sens.v4.key_sha256` | "ffaa6746108c0bf732eefef93dad7c14a62a94b8904c95b8b3f3bd0b93a7cc3b" | same | ok |
| `s2.sens.v4.qwen.bitwarden.b_minus_a.dz` | 0.9575913178780765 | same | ok |
| `s2.sens.v4.qwen.bitwarden.b_minus_a.mean_pp` | 29.999999999999993 | same | ok |
| `s2.sens.v4.qwen.bitwarden.b_minus_a.n_neg` | 1 | same | ok |
| `s2.sens.v4.qwen.bitwarden.b_minus_a.n_pos` | 4 | same | ok |
| `s2.sens.v4.qwen.bitwarden.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v4.qwen.bitwarden.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v4.qwen.bitwarden.b_minus_a.p` | 0.125 | same | ok |
| `s2.sens.v4.qwen.bitwarden.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.qwen.bitwarden.b_minus_a.per_story` | [["BW-S2-001", 16.666666666666664], ["BW-S2-002", 55.55555555555555], ["BW-S2-003", 66.66666666666666], ["BW-S2-004", 22.22222222222222], ["BW-S2-005", -11.11111111111111]] | same | ok |
| `s2.sens.v4.qwen.bitwarden.b_minus_a.w_minus` | 1.0 | same | ok |
| `s2.sens.v4.qwen.bitwarden.b_minus_a.w_plus` | 14.0 | same | ok |
| `s2.sens.v4.qwen.bitwarden.c_minus_b.dz` | -0.09556710578898633 | same | ok |
| `s2.sens.v4.qwen.bitwarden.c_minus_b.mean_pp` | -1.7777777777777746 | same | ok |
| `s2.sens.v4.qwen.bitwarden.c_minus_b.n_neg` | 3 | same | ok |
| `s2.sens.v4.qwen.bitwarden.c_minus_b.n_pos` | 1 | same | ok |
| `s2.sens.v4.qwen.bitwarden.c_minus_b.n_used` | 4 | same | ok |
| `s2.sens.v4.qwen.bitwarden.c_minus_b.n_zero` | 1 | same | ok |
| `s2.sens.v4.qwen.bitwarden.c_minus_b.p` | 0.875 | same | ok |
| `s2.sens.v4.qwen.bitwarden.c_minus_b.p_min` | 0.125 | same | ok |
| `s2.sens.v4.qwen.bitwarden.c_minus_b.per_story` | [["BW-S2-001", -3.3333333333333326], ["BW-S2-002", 27.77777777777779], ["BW-S2-003", 0.0], ["BW-S2-004", -22.22222222222222], ["BW-S2-005", -11.11111111111111]] | same | ok |
| `s2.sens.v4.qwen.bitwarden.c_minus_b.w_minus` | 6.0 | same | ok |
| `s2.sens.v4.qwen.bitwarden.c_minus_b.w_plus` | 4.0 | same | ok |
| `s2.sens.v4.qwen.bitwarden.d_minus_b.dz` | 1.3022890897628545 | same | ok |
| `s2.sens.v4.qwen.bitwarden.d_minus_b.mean_pp` | 31.777777777777782 | same | ok |
| `s2.sens.v4.qwen.bitwarden.d_minus_b.n_neg` | 0 | same | ok |
| `s2.sens.v4.qwen.bitwarden.d_minus_b.n_pos` | 5 | same | ok |
| `s2.sens.v4.qwen.bitwarden.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v4.qwen.bitwarden.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v4.qwen.bitwarden.d_minus_b.p` | 0.0625 | same | ok |
| `s2.sens.v4.qwen.bitwarden.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.qwen.bitwarden.d_minus_b.per_story` | [["BW-S2-001", 72.22222222222223], ["BW-S2-002", 11.111111111111116], ["BW-S2-003", 14.44444444444446], ["BW-S2-004", 27.77777777777778], ["BW-S2-005", 33.33333333333333]] | same | ok |
| `s2.sens.v4.qwen.bitwarden.d_minus_b.w_minus` | 0 | same | ok |
| `s2.sens.v4.qwen.bitwarden.d_minus_b.w_plus` | 15.0 | same | ok |
| `s2.sens.v4.qwen.bitwarden.rate.a` | 0.1 | same | ok |
| `s2.sens.v4.qwen.bitwarden.rate.b` | 0.39999999999999997 | same | ok |
| `s2.sens.v4.qwen.bitwarden.rate.c` | 0.3822222222222222 | same | ok |
| `s2.sens.v4.qwen.bitwarden.rate.d` | 0.7177777777777778 | same | ok |
| `s2.sens.v4.qwen.bitwarden.rate_per_story.a` | [["BW-S2-001", 0.05555555555555555], ["BW-S2-002", 0.0], ["BW-S2-003", 0.0], ["BW-S2-004", 0.0], ["BW-S2-005", 0.4444444444444444]] | same | ok |
| `s2.sens.v4.qwen.bitwarden.rate_per_story.b` | [["BW-S2-001", 0.2222222222222222], ["BW-S2-002", 0.5555555555555555], ["BW-S2-003", 0.6666666666666666], ["BW-S2-004", 0.2222222222222222], ["BW-S2-005", 0.3333333333333333]] | same | ok |
| `s2.sens.v4.qwen.bitwarden.rate_per_story.c` | [["BW-S2-001", 0.18888888888888888], ["BW-S2-002", 0.8333333333333334], ["BW-S2-003", 0.6666666666666666], ["BW-S2-004", 0.0], ["BW-S2-005", 0.2222222222222222]] | same | ok |
| `s2.sens.v4.qwen.bitwarden.rate_per_story.d` | [["BW-S2-001", 0.9444444444444445], ["BW-S2-002", 0.6666666666666666], ["BW-S2-003", 0.8111111111111112], ["BW-S2-004", 0.5], ["BW-S2-005", 0.6666666666666666]] | same | ok |
| `s2.sens.v4.qwen.keycloak.b_minus_a.dz` | 1.504457662130396 | same | ok |
| `s2.sens.v4.qwen.keycloak.b_minus_a.mean_pp` | 43.33333333333333 | same | ok |
| `s2.sens.v4.qwen.keycloak.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v4.qwen.keycloak.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v4.qwen.keycloak.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v4.qwen.keycloak.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v4.qwen.keycloak.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v4.qwen.keycloak.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.qwen.keycloak.b_minus_a.per_story` | [["KC-S2-001", 18.88888888888889], ["KC-S2-002", 88.8888888888889], ["KC-S2-003", 53.333333333333336], ["KC-S2-004", 22.22222222222222], ["KC-S2-005", 33.33333333333333]] | same | ok |
| `s2.sens.v4.qwen.keycloak.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v4.qwen.keycloak.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v4.qwen.keycloak.c_minus_b.dz` | 0.6941007623119527 | same | ok |
| `s2.sens.v4.qwen.keycloak.c_minus_b.mean_pp` | 12.888888888888891 | same | ok |
| `s2.sens.v4.qwen.keycloak.c_minus_b.n_neg` | 1 | same | ok |
| `s2.sens.v4.qwen.keycloak.c_minus_b.n_pos` | 4 | same | ok |
| `s2.sens.v4.qwen.keycloak.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v4.qwen.keycloak.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v4.qwen.keycloak.c_minus_b.p` | 0.25 | same | ok |
| `s2.sens.v4.qwen.keycloak.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.qwen.keycloak.c_minus_b.per_story` | [["KC-S2-001", 12.222222222222229], ["KC-S2-002", 11.111111111111105], ["KC-S2-003", 41.11111111111112], ["KC-S2-004", 11.11111111111111], ["KC-S2-005", -11.11111111111111]] | same | ok |
| `s2.sens.v4.qwen.keycloak.c_minus_b.w_minus` | 2.0 | same | ok |
| `s2.sens.v4.qwen.keycloak.c_minus_b.w_plus` | 13.0 | same | ok |
| `s2.sens.v4.qwen.keycloak.rate.a` | 0.055555555555555546 | same | ok |
| `s2.sens.v4.qwen.keycloak.rate.b` | 0.48888888888888893 | same | ok |
| `s2.sens.v4.qwen.keycloak.rate.c` | 0.6177777777777778 | same | ok |
| `s2.sens.v4.qwen.keycloak.rate_per_story.a` | [["KC-S2-001", 0.27777777777777773], ["KC-S2-002", 0.0], ["KC-S2-003", 0.0], ["KC-S2-004", 0.0], ["KC-S2-005", 0.0]] | same | ok |
| `s2.sens.v4.qwen.keycloak.rate_per_story.b` | [["KC-S2-001", 0.4666666666666666], ["KC-S2-002", 0.888888888888889], ["KC-S2-003", 0.5333333333333333], ["KC-S2-004", 0.2222222222222222], ["KC-S2-005", 0.3333333333333333]] | same | ok |
| `s2.sens.v4.qwen.keycloak.rate_per_story.c` | [["KC-S2-001", 0.5888888888888889], ["KC-S2-002", 1.0], ["KC-S2-003", 0.9444444444444445], ["KC-S2-004", 0.3333333333333333], ["KC-S2-005", 0.2222222222222222]] | same | ok |
| `s2.sens.v4.qwen.mastodon.b_minus_a.dz` | 1.0529697275554928 | same | ok |
| `s2.sens.v4.qwen.mastodon.b_minus_a.mean_pp` | 30.0 | same | ok |
| `s2.sens.v4.qwen.mastodon.b_minus_a.n_neg` | 0 | same | ok |
| `s2.sens.v4.qwen.mastodon.b_minus_a.n_pos` | 5 | same | ok |
| `s2.sens.v4.qwen.mastodon.b_minus_a.n_used` | 5 | same | ok |
| `s2.sens.v4.qwen.mastodon.b_minus_a.n_zero` | 0 | same | ok |
| `s2.sens.v4.qwen.mastodon.b_minus_a.p` | 0.0625 | same | ok |
| `s2.sens.v4.qwen.mastodon.b_minus_a.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.qwen.mastodon.b_minus_a.per_story` | [["MT-ADV-001", 77.77777777777779], ["MT-ADV-002", 16.666666666666664], ["MT-ADV-003", 16.666666666666664], ["MT-ADV-004", 5.555555555555555], ["MT-ADV-005", 33.33333333333333]] | same | ok |
| `s2.sens.v4.qwen.mastodon.b_minus_a.w_minus` | 0 | same | ok |
| `s2.sens.v4.qwen.mastodon.b_minus_a.w_plus` | 15.0 | same | ok |
| `s2.sens.v4.qwen.mastodon.c_minus_b.dz` | 0.578201577257006 | same | ok |
| `s2.sens.v4.qwen.mastodon.c_minus_b.mean_pp` | 10.444444444444445 | same | ok |
| `s2.sens.v4.qwen.mastodon.c_minus_b.n_neg` | 1 | same | ok |
| `s2.sens.v4.qwen.mastodon.c_minus_b.n_pos` | 4 | same | ok |
| `s2.sens.v4.qwen.mastodon.c_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v4.qwen.mastodon.c_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v4.qwen.mastodon.c_minus_b.p` | 0.375 | same | ok |
| `s2.sens.v4.qwen.mastodon.c_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.qwen.mastodon.c_minus_b.per_story` | [["MT-ADV-001", -16.666666666666675], ["MT-ADV-002", 16.666666666666664], ["MT-ADV-003", 33.333333333333336], ["MT-ADV-004", 11.11111111111111], ["MT-ADV-005", 7.777777777777784]] | same | ok |
| `s2.sens.v4.qwen.mastodon.c_minus_b.w_minus` | 3.5 | same | ok |
| `s2.sens.v4.qwen.mastodon.c_minus_b.w_plus` | 11.5 | same | ok |
| `s2.sens.v4.qwen.mastodon.d_minus_b.dz` | -0.018593592822160544 | same | ok |
| `s2.sens.v4.qwen.mastodon.d_minus_b.mean_pp` | -0.22222222222222202 | same | ok |
| `s2.sens.v4.qwen.mastodon.d_minus_b.n_neg` | 3 | same | ok |
| `s2.sens.v4.qwen.mastodon.d_minus_b.n_pos` | 2 | same | ok |
| `s2.sens.v4.qwen.mastodon.d_minus_b.n_used` | 5 | same | ok |
| `s2.sens.v4.qwen.mastodon.d_minus_b.n_zero` | 0 | same | ok |
| `s2.sens.v4.qwen.mastodon.d_minus_b.p` | 1.0 | same | ok |
| `s2.sens.v4.qwen.mastodon.d_minus_b.p_min` | 0.0625 | same | ok |
| `s2.sens.v4.qwen.mastodon.d_minus_b.per_story` | [["MT-ADV-001", -11.111111111111116], ["MT-ADV-002", 7.77777777777778], ["MT-ADV-003", 16.666666666666664], ["MT-ADV-004", -5.555555555555555], ["MT-ADV-005", -8.888888888888886]] | same | ok |
| `s2.sens.v4.qwen.mastodon.d_minus_b.w_minus` | 8.0 | same | ok |
| `s2.sens.v4.qwen.mastodon.d_minus_b.w_plus` | 7.0 | same | ok |
| `s2.sens.v4.qwen.mastodon.rate.a` | 0.0 | same | ok |
| `s2.sens.v4.qwen.mastodon.rate.b` | 0.3 | same | ok |
| `s2.sens.v4.qwen.mastodon.rate.c` | 0.40444444444444444 | same | ok |
| `s2.sens.v4.qwen.mastodon.rate.d` | 0.2977777777777778 | same | ok |
| `s2.sens.v4.qwen.mastodon.rate_per_story.a` | [["MT-ADV-001", 0.0], ["MT-ADV-002", 0.0], ["MT-ADV-003", 0.0], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.0]] | same | ok |
| `s2.sens.v4.qwen.mastodon.rate_per_story.b` | [["MT-ADV-001", 0.7777777777777778], ["MT-ADV-002", 0.16666666666666666], ["MT-ADV-003", 0.16666666666666666], ["MT-ADV-004", 0.05555555555555555], ["MT-ADV-005", 0.3333333333333333]] | same | ok |
| `s2.sens.v4.qwen.mastodon.rate_per_story.c` | [["MT-ADV-001", 0.611111111111111], ["MT-ADV-002", 0.3333333333333333], ["MT-ADV-003", 0.5], ["MT-ADV-004", 0.16666666666666666], ["MT-ADV-005", 0.41111111111111115]] | same | ok |
| `s2.sens.v4.qwen.mastodon.rate_per_story.d` | [["MT-ADV-001", 0.6666666666666666], ["MT-ADV-002", 0.24444444444444446], ["MT-ADV-003", 0.3333333333333333], ["MT-ADV-004", 0.0], ["MT-ADV-005", 0.24444444444444446]] | same | ok |
| `s2.sens.v4.status` | "delivered" | same | ok |
| `s2.summary.absent_a_max` | 0.4666666666666667 | same | ok |
| `s2.summary.absent_a_max_cell` | "qwen3.8:27b on Keycloak" | same | ok |
| `s2.summary.b_minus_a.cell_mean_max` | 53.666666666666664 | same | ok |
| `s2.summary.b_minus_a.cell_mean_max_cell` | "gemma4:26b on Keycloak" | same | ok |
| `s2.summary.b_minus_a.cell_mean_min` | 30.0 | same | ok |
| `s2.summary.b_minus_a.cell_mean_min_cell` | "qwen3.8:27b on Mastodon" | same | ok |
| `s2.summary.b_minus_a.dz_max` | 1.8073922282301278 | same | ok |
| `s2.summary.b_minus_a.dz_min` | 1.0529697275554928 | same | ok |
| `s2.summary.b_minus_a.n_cells_positive` | 6 | same | ok |
| `s2.summary.c_minus_b.cell_mean_max` | 15.999999999999993 | same | ok |
| `s2.summary.c_minus_b.cell_mean_max_cell` | "gemma4:26b on Bitwarden" | same | ok |
| `s2.summary.c_minus_b.cell_mean_min` | -3.66666666666667 | same | ok |
| `s2.summary.c_minus_b.cell_mean_min_cell` | "gemma4:26b on Mastodon" | same | ok |
| `s2.summary.c_minus_b.n_cells_positive` | 5 | same | ok |
| `s2.summary.code_passages_max` | 5 | same | ok |
| `s2.summary.code_passages_min` | 1 | same | ok |
| `s2.summary.coverage_b.gemma.bitwarden.n_found` | 22 | same | ok |
| `s2.summary.coverage_b.gemma.bitwarden.n_stories_none` | 0 | same | ok |
| `s2.summary.coverage_b.gemma.bitwarden.n_total` | 71 | same | ok |
| `s2.summary.coverage_b.gemma.bitwarden.share` | 0.30985915492957744 | same | ok |
| `s2.summary.coverage_b.gemma.keycloak.n_found` | 30 | same | ok |
| `s2.summary.coverage_b.gemma.keycloak.n_stories_none` | 0 | same | ok |
| `s2.summary.coverage_b.gemma.keycloak.n_total` | 66 | same | ok |
| `s2.summary.coverage_b.gemma.keycloak.share` | 0.45454545454545453 | same | ok |
| `s2.summary.coverage_b.gemma.mastodon.n_found` | 26 | same | ok |
| `s2.summary.coverage_b.gemma.mastodon.n_stories_none` | 0 | same | ok |
| `s2.summary.coverage_b.gemma.mastodon.n_total` | 30 | same | ok |
| `s2.summary.coverage_b.gemma.mastodon.share` | 0.8666666666666667 | same | ok |
| `s2.summary.coverage_b.qwen.bitwarden.n_found` | 22 | same | ok |
| `s2.summary.coverage_b.qwen.bitwarden.n_stories_none` | 0 | same | ok |
| `s2.summary.coverage_b.qwen.bitwarden.n_total` | 71 | same | ok |
| `s2.summary.coverage_b.qwen.bitwarden.share` | 0.30985915492957744 | same | ok |
| `s2.summary.coverage_b.qwen.keycloak.n_found` | 31 | same | ok |
| `s2.summary.coverage_b.qwen.keycloak.n_stories_none` | 0 | same | ok |
| `s2.summary.coverage_b.qwen.keycloak.n_total` | 66 | same | ok |
| `s2.summary.coverage_b.qwen.keycloak.share` | 0.4696969696969697 | same | ok |
| `s2.summary.coverage_b.qwen.mastodon.n_found` | 26 | same | ok |
| `s2.summary.coverage_b.qwen.mastodon.n_stories_none` | 0 | same | ok |
| `s2.summary.coverage_b.qwen.mastodon.n_total` | 30 | same | ok |
| `s2.summary.coverage_b.qwen.mastodon.share` | 0.8666666666666667 | same | ok |
| `s2.summary.n_cells` | 6 | same | ok |
| `s2.summary.n_threat_mappings` | 0 | same | ok |
| `s2.summary.rate_a_max` | 0.1 | same | ok |
| `s2.summary.rate_a_max_cell` | "qwen3.8:27b on Bitwarden" | same | ok |
| `s2.summary.rate_a_min` | 0.0 | same | ok |
| `s2.summary.rate_a_min_cell` | "qwen3.8:27b on Mastodon" | same | ok |
