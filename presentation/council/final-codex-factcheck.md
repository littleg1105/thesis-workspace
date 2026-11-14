The deck needs corrections before factual sign-off. The F1 and probe results largely check out, but there are wrong numbers, unsupported claims, incomplete application of the chair’s rulings, and material omissions from the slide specifications.

I inspected all 30 slides in deck order, compared every `<aside>` with the canonical script, checked the chart coordinates and colours, and read the relevant May archives. No files were changed. No Study 2 result file was opened.

Two findings go beyond the evidence pack:

- The 1,278/1,280 discrepancy is identifiable: two archived story entries have a null RAG result.
- The original May matrix’s recorded execution timers total approximately **42.44 hours**, not 30 hours.

Source references below use these abbreviations. They expand to workspace-relative paths; numbers after the colon are line numbers.

| Reference | Path |
|---|---|
| `S/<id>` | `presentation/deck/project/slides/<id>.html` |
| `SC` | `presentation/script_final.md` |
| `CR` | `presentation/chair_rulings.md` |
| `WR` | `presentation/master_outline.md` |
| `FC` | `presentation/council/codex-factcheck.md` |
| `EP` | `presentation/evidence_pack.md` |
| `APP` | `coded_project/secreqgen/` |
| `DATA` | `coded_project/real_test_cases/` |
| `NB` | `APP/docs/RAG_ABLATION_LAB_NOTEBOOK.md` |
| `AUD` | `APP/docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md` |
| `CQ` | `APP/docs/CROSS_FAMILY_CONTENT_QUALITY_2026-05-23.md` |
| `QR` | `APP/docs/CROSS_FAMILY_QUALITATIVE_READ_2026-05-22.md` |
| `AR` | `APP/docs/CLAUDE_PERSONAL_REVIEW_2026-05-23.md` |
| `PLAN` | `MASTER_PLAN_2026-11-02.md` |
| `PROPOSAL` | `1 - Plan/Thesis_Plan_GGeorgopoulos_MPKED24005_3-1-2026.pdf` — page references rather than lines |
| `R(project, model)` | May result-report paths defined in the numerical coverage table below |

Quoted slide text is HTML-decoded. Short quotations identify the exact span to replace, rather than reproducing surrounding styling.

**(a) Defects**

Some defects originate in `script_final.md` itself. For those, the HTML faithfully reproduces an incorrect or unsupported canonical statement. The proposed corrections therefore need to be reconciled with the canonical script as well.

**Factual, methodological and ruling defects — deck order**

| Slide id / location | Severity | Exact current text | Exact replacement text | Source that settles it |
|---|---|---|---|---|
| `pipeline:70` | BLOCKER | “Retrieval scores every chunk against the story by cosine similarity, a closeness score from zero to one” | “Retrieval obtains thirty dense candidates and filters their cosine-derived scores, clamped to zero through one” | `APP/src/secreqgen/retrieval/retriever.py:173–188`; `APP/src/secreqgen/retrieval/vectorstore.py:40–60`. The implementation queries candidates; cosine itself is not intrinsically restricted to `[0,1]`. |
| `reveal:25` | MAJOR | “16 × 10 × 8 = 1,280; the audit counted 1,278 and does not explain the gap.” | “1,280 story/run entries; 1,278 retained RAG results, all containing the fallback. Mastodon × gemma4, MT-US-001, runs 004 and 006 have null RAG results; their failure cause is not established.” | `DATA/mastodon/results_compare_runs_gemma4_n10/run_comparison_2026-05-17_23-11-47/raw_runs/run_004.json:137`; corresponding `run_006.json:138`. Recount of all 160 original-matrix raw files. The statement about what the old audit explained is historically true, but the open item is now resolvable. |
| `cause:52,74` | BLOCKER | “1 end-to-end (slow, runs only when called)” / “one end-to-end, slow, run only on demand” | “1 end-to-end test marked slow, excluded by the fast-suite command” / “one end-to-end test marked slow and excluded by the fast-suite command” | `APP/tests/unit/test_retriever.py:538–544`; `APP/pyproject.toml:55–56`; the repository’s `-m "not slow"` command. A custom marker alone does not make a test opt-in; see [pytest’s marker documentation](https://docs.pytest.org/en/stable/how-to/mark.html). |
| `cause:69,74` | BLOCKER | “every reported driver passes 0.4” | “the main reported drivers pass the configured threshold, normally 0.4; the ablation also tests 0.3, and configuration can override it” | Mandatory correction `FC:46`, incorporated by `CR:24`; `APP/scripts/run_cross_family_winning_config.py:397–402`; `APP/scripts/run_study2.py:298–302`; `NB:212`. |
| `lesson:10,22,53` | BLOCKER | “Reproducible — held”; “methods reproducibility held; what failed is a manipulation check, which no reproducibility criterion covers”; “In Goodman, Fanelli and Ioannidis’s terms, methods reproducibility held; what failed, no reproducibility criterion covers” | “Repeatable signals — observed”; “Repeated execution produced similar signals, but the intended retrieval comparison was invalid; complete methods reproducibility was not established”; “Repeated execution produced similar signals, but the intended retrieval comparison was invalid. Reproducibility and validity are distinct; complete methods reproducibility was not established” | Mandatory correction `FC:88`, incorporated by `CR:24`; `AUD:424–434`; missing May provenance acknowledged at `EP:394`. The [Goodman, Fanelli and Ioannidis paper](https://pubmed.ncbi.nlm.nih.gov/27252173/) does not certify this project’s reproducibility. |
| `lesson:26,53` | BLOCKER | “each before a number from it was reported” | “leading to corrections or withdrawal of affected measurements” | `AUD:44–45,520–522` records that matrix claims preceded discovery. `NB:885–902,1304–1329` records subsequent corrections and withdrawal. A stronger claim about external dissemination is not established. |
| `lesson:48` | BLOCKER | “Since 17 May: retrieval context archived on every run · 41-character check · manifests record model digests and prompt hashes” | “Since 17 May, the reported multi-run archives retain parsed requirements and retrieval context. Study 2’s driver additionally records model digests and prompt hashes; exact May model digests are unavailable.” | `AUD:42,138–144`; `APP/src/secreqgen/evaluation/multi_run.py:585–598`; `APP/scripts/run_study2.py:235–255`; `EP:394`; `FC:42,55,87–88`. |
| `lesson:53` | BLOCKER | “Every run now archives its retrieval context; manifests record model digests and prompt hashes.” | “The reported multi-run experiments retain retrieval context; Study 2’s driver records digests and hashes.” | Same sources as preceding row. This avoids certifying every run and conflating May with Study 2 provenance. |
| `instruments:92` | BLOCKER | “Everything from here on is post-audit: every run archived, every retrieval checked for the forty-one characters before a number was read. After a twenty-idea retrieval ablation, including BM25, a lexical ranker, and corpus enrichment, all twenty cells were re-run with five instruments.” | “The following evidence comes from the rebuilt pipeline. After the twenty-idea ablation and corpus enrichment, the twenty cells were rerun. The five instruments have different coverage: F1 spans the matrix, the content judge uses first runs, Claude’s read is uneven, the probe covers one project and two models, and human review is pending.” | `NB:702–719`; `CQ:6–8`; `AR:9–18`; `NB:995–1004,1424–1429`; `FC:87`. The five instruments were not all applied to every rerun, and pre-reading checks are not certified by the archive. |
| `f1-grid:22` | BLOCKER | “−0.06” | “−0.05” | `R(keycloak,qwen3):220`: `−0.05488871979363116`. The slide double-rounds the three-decimal summary. |
| `f1-grid:24` | BLOCKER | “+0.92” | “+0.91” | `R(keycloak,gemma4):220`: `0.914628641…`. Again, round the raw value directly. |
| `f1-grid:49,62` | BLOCKER | “the instrument registered for ΕΕ1, run as registered” / “F1 is the instrument registered for ΕΕ1, run as registered.” | “F1 was a registered metric; ΕΕ1 asks about recall. The planned threshold calibration was not completed.” | `PROPOSAL:p5,p7`; `EP:44,71`; `FC:65`; the deck itself acknowledges the uncompleted calibration at `S/ledger:12`. |
| `f1-grid:53,62` | BLOCKER | “the probe’s identifiers, which appear in no prompt” | “the probe’s selected strings, which are absent from the shared templates; strings supplied by each story are excluded from its count” | `APP/data/winning_prompts/`; `DATA/mastodon_adversarial/user_stories.json:8,19,30,41,52`; `APP/scripts/analyze_adversarial_probe.py:40–45`; `NB:1330–1333`. Several vocabulary strings occur in rendered story prompts. |
| `phrasing:54` | MAJOR | “0.70 – 0.85” | “0.70 ≤ s < 0.85” | `APP/src/secreqgen/evaluation/semantic_matcher.py:188–195`. The current range leaves the upper boundary ambiguous beside `MATCH ≥ 0.85`. |
| `phrasing:67` | MAJOR | “Extra correct requirements without a ground-truth counterpart lower precision: a possible contribution to the Bitwarden pattern, not its established cause (B2)” | “Extra correct requirements without a ground-truth counterpart can lower precision when true positives are non-zero; the cited Bitwarden story has zero precision and F1 in both arms, so it does not establish the cause of the cell-level difference (B2)” | `APP/src/secreqgen/evaluation/metrics.py:183–209`; `FC:51`; original Bitwarden qwen3 bug `raw_runs/run_001.json:384–406`. |
| `regimes:50` | BLOCKER | “Where a story needs project settings, the probe baseline cites none.” | “In the probe’s first run, both baselines cite none; their five-run means are 0.0 and 0.2.” | Four-field recount of the ten May probe files; `NB:1330–1333`; `FC:53`. The current sentence contradicts `S/probe:26` and this slide’s own line 12. |
| `regimes:10` | MAJOR | “Claude’s read: on topic, schema-correct (plausibility, not provenance)” | “Claude reported on-topic, schema-valid retained outputs, with three acceptance-criteria drifts; an uncalibrated plausibility read” | `AR:24–36`; `FC:91`; `SC:365`. |
| `study2:40,61` | BLOCKER | “a fact-sheet identifier absent from the prompt” | “a fact-sheet identifier absent from the non-documentation prompt” | `NB:1405–1408`; `APP/scripts/analyze_study2.py:128–142`; `SC:187`. Subtracting the whole prompt, including documents and C’s token list, would define a different outcome. |
| `study2:23` | MAJOR | “whole corpus in context where it fits 98,304 tokens” | “whole Markdown documentation corpus where the conservative token estimate fits the 98,304-token context window” | `APP/scripts/run_study2.py:174–179,227–233`; mandatory clarification `FC:102`. D does not include the complete source-code corpus available to hybrid retrieval. |
| `study2-results:28` | BLOCKER | “cost excludes precomputed retrieval, extraction and earlier attempts” | “Prompt-token counts cover the final generator call only. Latency excludes precomputed retrieval but includes generation retries and, for C, token extraction.” | `APP/scripts/run_study2.py:371–391`; `APP/src/secreqgen/generation/grounded_citation.py:155–182`. The timer surrounds extraction and retrying generation. `SC:189` contains the same error. |
| `study2-results:32` | BLOCKER | The `<aside>` beginning “Six cells, three projects by two models, nothing pooled” and continuing through the completed-result branches | “The runs are under the protocol you just saw. Results are not reported until the specified analysis is available; every field here fills only from that analysis, and the chip changes from pending to completed, not to established. Each cell will carry its own estimate, effect size and p; nothing is pooled. Until then, ΕΕ3 rests on the probe.” | Exact pending script, `SC:198`; `CR:15`; `WR:97`. The current aside is the completed version at `SC:197`, despite the slide’s pending state. |
| `answers:28` | BLOCKER | “neither measures false positives or fabrication” | “neither establishes a reduction in false positives or fabrication” | `AR:24–25` explicitly reports an assessment of fabrication; `CQ:9–10` defines relevance. `S/instruments:51` also says the AI read assesses fabrication. |
| `ledger:18` | BLOCKER | “delivered November 2026 after a five-month pause” | “delivery planned for November 2026 after a five-month pause; completion pending” | `PLAN:7–12,47–54`; `NB:1304–1307`; mandatory clarification `FC:115`. The evidence does not establish completed thesis delivery. |
| `close:10` | BLOCKER | “an auditable record: every run’s prompt, passages, outputs, digests, hashes” | “May archives: parsed requirements, retrieval context, matches and metrics; Study 2’s driver additionally records full prompts, calls, digests and hashes” | `APP/src/secreqgen/evaluation/multi_run.py:585–598`; `APP/scripts/run_study2.py:235–255,363–391`; `EP:394`; `FC:42,55`. |
| `close:23` | BLOCKER | “the frozen retriever keeps a known-harmful keyword expansion” | “the frozen retriever retains keyword expansion that hurt the earlier dense-only comparison; its effect in the frozen hybrid configuration is untested” | `NB:209,214,1341–1347`; mandatory corrections `FC:110–111`; `SC:352`. |
| `b2-cases:31` | MAJOR | “0.70–0.85” | “0.70 ≤ s < 0.85” | `APP/src/secreqgen/evaluation/semantic_matcher.py:188–195`. |
| `b3-audit:34` | MAJOR | “1 × end-to-end whiff test, slow, explicit” | “1 × end-to-end whiff test, marked slow; excluded by the fast-suite command” | `APP/tests/unit/test_retriever.py:538–544`; same marker distinction as `cause`. |
| `b3-audit:42` | MAJOR | “1,278 counted vs 1,280 expected: gap unexplained” | “1,280 story/run entries; 1,278 retained RAG results. Two null RAG results: Mastodon × gemma4, MT-US-001, runs 004 and 006. Failure cause not established.” | Original Mastodon gemma4 `run_004.json:137`, `run_006.json:138`, paths given above. |
| `b3-audit:47` | BLOCKER | “defaults to 0.7; drivers pass 0.4” | “constructor default 0.7; main drivers pass configuration, normally 0.4; the ablation also tests 0.3” | `APP/src/secreqgen/retrieval/retriever.py:108`; `APP/scripts/run_cross_family_winning_config.py:397–402`; `NB:212`; `FC:46`. |
| `b3-audit:52` | BLOCKER | “Found since, each before a number from it was reported” | “Subsequent failures found through retained payloads and outputs” | `AUD:520–522`; `NB:885–902,1304–1329`; `FC:87`. |
| `b4-ablation:48,61` | BLOCKER | “May matrix: 3,200 generations, ≈ 30 h · Study 2: ≈ 330” / “the 30-hour matrix” | “Original May matrix: 3,200 planned generations, 3,198 retained results; ≈ 42.44 h of recorded arm execution, excluding the later Bitwarden reruns. Study 2 budget: ≈ 330 generations.” / “the original matrix’s approximately 42.44 hours of recorded arm execution” | Sum of `comparative_results.baseline_time_ms + rag_time_ms` across the original 200 raw files, using the four original Bitwarden bug cells. Example fields: original Mastodon qwen3 `raw_runs/run_001.json:5358–5359`; timer definition `APP/src/secreqgen/evaluation/baseline.py:302–329`. The notebook’s `NB:704–705` estimate is contradicted by the archive. |
| `b8-pilot:26,43` | BLOCKER | “none of its 19 strings in any prompt” / “the probe's identifiers appear in no prompt” | “none of its 19 strings occurs in the shared idea-15 templates; strings present in each story are excluded from its count” | `APP/scripts/analyze_adversarial_probe.py:18–27,40–45`; `DATA/mastodon_adversarial/user_stories.json:8,19,30,41,52`; `NB:1330–1333`. |
| `b8-pilot:35` | MAJOR | “the first is Bitwarden ground truth BW-US-001 GT-2 verbatim:” | “the first repeats the following phrase from BW-GT-002, the second reference requirement for BW-US-001:” | `APP/data/winning_prompts/rag_user_prompt.txt:130`; `DATA/bitwarden/ground_truth.json:22–24`. The exact overlap is a phrase within the reference item; `BW-GT-002` is its stored identifier. |
| `b8-pilot:37,43` | BLOCKER | “Study 2 holds the instruction difference constant between B and C.” / “Study 2 holds that difference constant between B and C” | “Study 2 holds the base template and passages constant between B and C; C additionally supplies a token list and a citation directive.” | `APP/src/secreqgen/generation/grounded_citation.py:283–296`; `CR:8`; mandatory correction `FC:100`; `SC:453`. |
| `b8-pilot:43` | BLOCKER | “I withdrew it before anyone outside had seen it” | “I withdrew it after the commissioned October review exposed the confounds” | `NB:1304–1329`. No cited source establishes who outside the project had seen the pilot. |
| `b9-study2:14` | BLOCKER | “No format option (the smoke returned 501); “valid JSON” instruction, up to 3 decode attempts.” | “No format option after the reported 501 response. Final generators allow up to three JSON-decode attempts; the code agent and extractor use separate handling, and invalid individual requirements can be dropped without retry.” | `APP/src/secreqgen/generation/generator.py:252–274,330–338`; `APP/src/secreqgen/generation/grounded_citation.py:223–247`; mandatory correction `FC:57`. |
| `b9-study2:34` | MAJOR | “No Study 2 number is comparable with any May number (nvfp4/MLX, no format=json).” | “Study 2 is not a controlled replication of May: models, runtime, prompting and outcome definitions differ.” | `NB:1388–1417,1445–1452`; `APP/scripts/analyze_study2.py:128–142`. The current absolute wording is broader than the methodological limitation. |
| `b9-study2:40` | MAJOR | “prompt tokens · s/story” | “final-generator-call prompt tokens · seconds per story including retries and C’s extraction, excluding precomputed retrieval” | `APP/scripts/run_study2.py:371–391`; mandatory correction `FC:58`; `SC:464`. |

**Material mismatches with the “On slide” and “Visual” specifications**

These are missing required material, rather than assertions that the omitted findings are false. Replacement text is supplied at the existing anchor; restoring it may require reflow.

| Slide id / location | Severity | Exact current text / anchor | Exact replacement text | Source |
|---|---|---|---|---|
| `pipeline:27–30,47` | MAJOR | “code search · another LLM”; “over the project source”; “Wilcoxon · Cohen’s d_z” | “code search · an other-family LLM”; “over the project source → ≤ 8 interleaved document/code passages”; “precision · recall · F1 · paired runs: Wilcoxon · Cohen’s d_z” | `SC:62`; `APP/scripts/run_cross_family_winning_config.py:268–276,368–373`; `APP/src/secreqgen/evaluation/metrics.py:206–209`. |
| `cause:31` | MAJOR | “Keycloak validation retrievals,<br>8 / 8 stories” | “Band: Keycloak validation, 0.48–0.62, 8 / 8 stories. Dots: top hits from three diagnostic queries.” | `SC:98–99`; `AUD:326–334,364–383`. The band is numerically correct, but its limits and the distinct provenance of the dots are not visibly identified. |
| `instruments:17,49` | MAJOR | “sensitive to wording and granularity”; “~920 requirements · ~104 cases, uneven coverage” | “sensitive to wording, granularity and matching order”; “~920 retained parsed requirements · ~104 story/model cases, uneven coverage” | `SC:116`; `APP/src/secreqgen/evaluation/semantic_matcher.py:251–274`; `AR:9–18`; `FC:89,91`. |
| `probe:8,83` | MAJOR | “per run, mean of 5 runs”; “a diagnostic count over 19 selected strings in four requirement fields” | “distinct documented identifiers per run, mean of 5 runs”; “a diagnostic count over 19 selected strings in title, description, acceptance criteria and implementation notes” | `SC:152–153`; mandatory count-scope correction `FC:53`. |
| `probe:8` — missing line below chart | MAJOR | “per run, mean of 5 runs” | “distinct documented identifiers per run, mean of 5 runs. F1, for the record: qwen3 0.038 → 0.167; qwen3.6 0.094 → 0.051; both p = 0.0625.” | `SC:152`; `NB:1016–1021`; the two probe `multi_run_report.json` files. |
| `study2:15,23` | MAJOR | “cached, identical passages (documentation + code, ≤ 8)”; “whole corpus in context where it fits 98,304 tokens” | “B and C receive identical cached passages (documentation + code, ≤ 8)”; “Whole Markdown corpus: Mastodon ≈ 50.6K estimated tokens; Bitwarden ≈ 22.6K; Keycloak ≈ 132.5K, so D is skipped.” | Missing upper B–C bracket/label and corpus-size explanation: `SC:165–174`; estimates independently reproduced with `APP/scripts/run_study2.py:97–100,174–179,227–233`. |
| `study2:39` | MAJOR | “Design · 15 docs-dependent stories (Mastodon 5 · Keycloak 5 · Bitwarden 5) · hidden fact sheet per story, written before generation” | “Design · 15 stories, five per project; hidden pre-generation fact sheets: 167 identifier entries, 166 distinct. Generators qwen3.8:27b and gemma4:26b; the other model performs extraction and code search. N = 3; five stories per contrast. C − B and B − A: six cells; D − B: four.” | `SC:168`; `NB:1388–1403`; three Study 2 input `stories.json` files; `APP/scripts/run_study2.py:76–85`. |
| `study2:43` | MAJOR | “Provenance · written in the lab notebook and committed to git before any full run, 2 Nov 2026 · a self-registration, not an external registry” | “Provenance · protocol committed 2 Nov 2026 before full runs; a self-registration. The driver records digests, prompt/dataset hashes and full non-documentation prompts. Leakage tests cover selected identifier patterns and a 15-item denylist in the winning templates and Stage-A prompts, not every rendered prompt.” | `SC:169`; `APP/scripts/run_study2.py:235–255,351–367`; `APP/tests/unit/test_prompt_leakage.py:37–44,85–166`; `FC:62`. |
| `study2:55` — missing predictions strip | MAJOR | “· no new inference after 6 Nov 2026” | “· no new inference after 6 Nov 2026. Pre-written predictions: B − A > 0 in every project; C − B open; D − B similar citation at ≥ 10× prompt tokens.” | `SC:170,177`; `NB:1419–1422`. These are predictions, not results. |
| `study2-results:25` | MINOR | “unsupported identifiers per arm: B [__] · C [__] · D [__] · errored records [__] · successful runs [__] of [__]” | “unsupported identifiers per arm: B [__] · C [__] · D [__] · errored records [__] · successful runs [__] of [__] · the protocol forbids tuning after the first full run; deviations are dated” | Required diagnostics text at `SC:190`; `NB:1436–1443`. |
| `ledger:9` | MINOR | “schema field threat_mappings exists; no experiment prompt requests it; no threat-mapping evaluation delivered” | “schema field threat_mappings exists; no experiment prompt requests it; no threat-mapping evaluation delivered; the abstract and conclusions will state this, and it leads future work” | `SC:238`; `FC:108`. |
| `close:9,14` | MINOR | “the pipeline and evaluation stack”; “retrieval observations, single-run ablation (B4)” | “the pipeline and evaluation stack, with frozen-contract and prompt-leakage tests”; “single-run, pre-enrichment observations (B4): BM25 fusion highest top-1; removing expansion improved top-1; hybrid doc/code alone had hits on all five projects” | `SC:255`; `NB:208–217,314–325`; `FC:110`. |
| `close:36` | MINOR | Closing sentence style: “font-size:52px” | “font-size:64px”, with `max-width:1400px` on that closing paragraph | `SC:260` specifies the closing statement at 64 px and maximum width 1,400 px. The dark background itself is correct. |
| `b1-f1-table:10,29` | MAJOR | “Model”, “Base”, “RAG”, “per-story d_z/p”, “per-run d_z/p”, “verdict” | Add “Δ F1 (RAG − baseline, calculated before rounding)” after “RAG”. In existing row order: Mastodon `+0.032, +0.014, −0.005, +0.009`; Keycloak `−0.002, +0.012, +0.044, +0.022`; Bitwarden `−0.073, +0.031, −0.056, −0.062`; GitLab `−0.035, +0.031, +0.067, −0.024`; Mattermost `+0.049, +0.030, −0.003, −0.007`. | `SC:271–280`; all `R(project,model):57,135`. `S/f1-grid:48` currently promises Δ means in B1, but B1 has none. The canonical Δ examples mix rounding conventions; calculating before rounding avoids that defect. |
| `b1-f1-table:41` | MAJOR | “no adjustment was applied in the reports.” | “No adjustment was applied in the reports. Nearest misses: Keycloak × gemma4 0.0586; GitLab × mistral 0.0645; GitLab × qwen3.6 0.0742. Per-story pairs eight run-averaged stories; per-run pairs ten repeats after aggregating match counts. Temperature-0.1 repeats are not independent cases. Model keys: qwen3 = qwen3:30b-a3b-instruct-2507-q4_K_M; qwen3.6 = qwen3.6:latest; gemma4 = gemma4:26b; mistral = mistral-small3.2:24b.” | Missing required explanation and model key: `SC:282`; corresponding raw reports at `:215`; `CR:14`. |
| `b2-cases:9,15` | MAJOR | “Path bug (B3): 0 code chunks; re-run 23 May 2026 (B1).”; “A quality regression is not excluded.” | “The driver sought repos/bitwarden instead of repos/bitwarden-server; REPO_DIR_OVERRIDE restored code search and all four cells were rerun on 23 May 2026.” Add: “BW-US-001, qwen3 bug run_001: both arms have zero true positives and F1; four NO_MATCH entries versus three. Gemma4 rerun: RAG F1 0.056 → 0.048, requirements/run 40.0 → 39.9; both arms regenerated. First-run judged relevance across the four Bitwarden cells: 0.963–1.000. A quality regression is not excluded.” | Missing required case evidence: `SC:293–299`; `NB:885–913`; original Bitwarden qwen3 `raw_runs/run_001.json:384–406`; ten bug/fixed gemma4 raw files; `CQ:24–27`. |
| `b2-cases:25` | MAJOR | “never spot-checked” | “The recommended 2–3-run spot check was not completed. The generators shared corpus, retrieval settings and templates; retrieved passages were not frozen, and the code-search model changes for mistral.” | `SC:305–306`; `QR:81`; `APP/scripts/run_cross_family_winning_config.py:253–297,368–373`; `FC:97`. |
| `b2-cases:38` | MAJOR | “Greedy one-to-one; sensitive to wording, granularity, order and the reference set; not calibrated correctness. Match 0.85 is not the retrieval cosine (0.7 → 0.4).” | “Greedy one-to-one: a PARTIAL consumes its reference item. MT-US-001: baseline username validation 0.84; documented username regex 0.82 and pending-state requirement 0.72, all PARTIAL. No sensitivity sweep below match 0.85 was run; match 0.85 / partial 0.70 stayed fixed. These are not calibrated correctness scores. Retrieval cosine 0.7 → 0.4 is a separate threshold.” | The specified second worked example and fixed-threshold qualification are absent: `SC:308–312`; `QR:26–46`; `APP/src/secreqgen/evaluation/semantic_matcher.py:269–274`. |
| `b3-audit:28` | MAJOR | “Reproducer: at 0.7, 0 chunks and the fallback; at 0.4, 5 chunks.” | “Keycloak reproducer, 548 chunks, OIDC Authorization Code Flow with PKCE: 0.586 ×2, 0.544 ×2, 0.532. Separate validation-query top hits: Session Management security 0.489; authentication 0.451. All three queries went from zero to five chunks.” | `SC:323`; `AUD:229–244,326–334`. The geometry is right, but the visible chart does not distinguish the five-hit reproducer from the two additional query maxima. |
| `b3-audit:28,32–36` | MAJOR | “Five hypotheses tested; one survived.” | “Five hypotheses tested; one survived. Keycloak validation contexts: 5,985–10,002 characters; Mastodon’s ten-chunk README corpus retrieved for 1/8 stories. Formula tests: 0→1, 1→0.5, 2→0, 4→0 after clamping, 0.828→0.586. The reproducer and formula check were done with my AI research assistant; the raw-output request and threshold-fix decision were mine.” | Required details and attribution: `SC:323–325`; `AUD:341–383`; `APP/tests/unit/test_retriever.py:509–516`; `CR:16`. |
| `b3-audit:49,55–61` | MAJOR | “Fallback still silent; pre-trust check: print every context length, a systematic 41 means no treatment”; “Five episodes, six failure modes. Retained payloads, not aggregate scores, exposed each of these.” | “Fallback still silent: a systematic 41-character context is an absence-of-treatment warning; a sparse corpus or off-topic query can legitimately produce one fallback. Fix identifiers: format_result_for_prompt; grep -rEnI; REPO_DIR_OVERRIDE; leakage-test repair 832f881; _parse_agent_json repair 70805e2. Five episodes, six failure modes; selected tests and provenance records reduce recurrence but do not detect every failure automatically.” | `SC:331–334`; historical `APP/docs/HANDOFF.md@70805e2:472–479`; `NB:885–890,1349–1365`; `EP:475`; `FC:113`. |
| `b4-ablation:34,40–54` | MAJOR | “one run per cell · never re-run after enrichment · judge κ unscored · frozen retriever keeps the map, no BM25” | “One run per cell; the full ranking was not repeated after enrichment. BM25 plus no-expansion and BM25 plus reranking were not tested. Code-only top-1: 12/40; section navigation: 5/40. Self-critique: 5.3 requirements/story; chain-of-thought: 3.9, with all three Mattermost stories failing to emit requirements. Enrichment: GitLab 1→47 files; Mattermost 2→45. Mattermost’s reported 17 relevant, 32 partial and 3 irrelevant labels sum to 52, despite 53 reported retrievals. Judge κ remains unscored. The frozen hybrid’s expansion effect is untested.” | Required material omitted from `SC:345–352`; `NB:314–317,367–369,597–604,623–638`; `FC:111`. |
| `b5-judges:51,64` | MAJOR | “both arms at the ceiling of an uncalibrated judge”; “human review: 60 items, two reviewers” | “Both arms score near the ceiling of an uncalibrated relevance judge; no equivalence or absence-of-harm conclusion follows. Judge temperature 0.0; relevance = (relevant + 0.5×partial)/total. Which Bitwarden run_001 version was judged is unstated. The separate retrieval-judge worksheet has 30 unlabelled pairs, ten per label; it would not calibrate this content judge. Human review plans 60 items, George plus one colleague subject to availability; κ only after two independent label sets.” | `SC:363`; `CQ:6–10`; `NB:1335–1340,1424–1429`; `APP/docs/judge_calibration_sample.md:3–13`; `FC:90`. |
| `b5-judges:55–57` | MAJOR | “Its own slip: OWASP’s Argon2id minimum credited to RFC 9106.” | “The read covered about 104 story/model cases unevenly and only retained parsed outputs; it did not establish original-response validity or discarded-item rates. Its RFC criticism was wrong: 19 MiB, two iterations and parallelism one is the OWASP Password Storage Cheat Sheet minimum; RFC 9106’s recommended profiles use parallelism four. Tokens checked against documents, not prompts: CAS_UID_KEY; LIMITED_FEDERATION_MODE; ${vault.secretName}; realm-management/manage-clients; PasswordProtectedKeyEnvelope; CI_COMMIT_REF_NAME.” | Missing specified scope and correction detail: `SC:365`; `AR:9–36,82–125`; `CR:11–13`; [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [RFC 9106 §4](https://www.rfc-editor.org/rfc/rfc9106.html#section-4). |
| `b5-judges:56` | MINOR | “RS51 5” | “RS51  5” — preserve the two spaces in the displayed quotation | `AR:36` records two spaces. Use preserved whitespace if reproducing the corrupted identifier literally. |
| `b5-judges:91` | MAJOR | “Two spellings occur nowhere in the corpus · four-field recount: run_001 6 / 7 cited, all-run means 0.0 → 7.2 and 0.2 → 6.6 (S14)” | “CAS_DISPLAYNAME_KEY and followers_synchronisation occur nowhere in the corpus. Original title/description scan: run_001 5/7; means 0.0→6.4 and 0.0→6.2. Four-field recount: run_001 6/7; means 0.0→7.2 and 0.2→6.6. CAS_IMAGE_KEY denotes an avatar attribute; presence is not correct use. Study 2 instead scores requirements against fact sheets and subtracts the non-documentation prompt.” | `SC:367`; `APP/scripts/analyze_adversarial_probe.py:18–27,73–82`; independent recount of the ten May probe files; `FC:53`. |
| `b6-stats:17` | MAJOR | “Repeats at temperature 0.1 are near-deterministic: more repeats add decoding stability, not cases. Recall per story: also 0 / 20.” | “Repeats at temperature 0.1 add decoding stability, not new cases. Per-story and per-run analyses change both sampling unit and aggregation. Recall per story: 0/20 significant, minimum p 0.25. In the pre-audit Keycloak/qwen3 exhibit, stories 1, 2, 4 and 7 had F1 zero in every run in both arms. These curated cases do not establish generalisation or equivalence.” | `SC:379–386`; `AUD:121–131`; all `R(project,model):185–197`. |
| `b6-stats:14,31–33` | MAJOR | “8 / 20 unadjusted; 3 after Bonferroni”; “A not-significant C − B means no added benefit detected under this design at five stories, not equivalence.” | “8/20 unadjusted; Bonferroni 0.05/20 = 0.0025 leaves Bitwarden×qwen3, GitLab×gemma4 and Mattermost×qwen3. Nearest misses: 0.0586, 0.0645, 0.0742. Zeros reduce non-zero n; ties affect ranks. Study 2 uses N=3, five stories per contrast, six C−B/B−A cells and four D−B cells; SciPy default Wilcoxon with an exact sign-test fallback; d_z is undefined with fewer than two differences. A not-significant C−B is not equivalence.” | Missing statistical qualification: `SC:388–392`; raw reports `:215`; `APP/scripts/analyze_study2.py:74–103`; `NB:1400,1412–1417`. |
| `b7-threat:29` | MINOR | “(1) a qualitative demonstration: three examples in Chapter 6, labelled illustration, no statistics, outside the controlled study;” | “(1) a qualitative demonstration on about five probe stories, with three examples in Chapter 6, labelled illustration, no statistics, outside the controlled study;” | `SC:407`; `PLAN:51`. This is a proposal, not a completed demonstration. |
| `b8-pilot:14,25` | MAJOR | “(3) analyzer mixed arms; (4) provenance not enforced.”; “a leakage test added.” | “(3) analyzer read run_001 only and mixed arms; (4) non-verbatim extracted tokens were logged rather than dropped.” / “a leakage test added: 15-item denylist and selected identifier-pattern scans of winning and Stage-A templates, plus exemplar parity; it does not cover all identifier syntax, rendered system contexts, Study 2 inputs or phrases.” | Required limitations: `SC:422–423,429`; `APP/scripts/analyze_idea21_vs_baseline.py:82–96`; `APP/tests/unit/test_prompt_leakage.py:37–44,85–166`; `FC:62`. |
| `b9-study2:15,21` | MAJOR | “Retrieval frozen per project × model × story: identical passages for B and C.”; “Contrasts paired by story within model, Wilcoxon and d_z, no pooling: PRIMARY C − B; secondary B − A (six cells), D − B (four).” | “Retrieval is frozen per project/model/story for B and C; the other generator serves as extractor and code agent. C−B tests a token-list-plus-citation-directive package. B’s base template still refers to a token-list section that B does not receive. D supplies Markdown alone and compares with hybrid document/code retrieval, so it does not isolate retrieval alone. Contrasts are within model, with no pooling or multiplicity adjustment.” | `SC:446–447,453`; `APP/data/winning_prompts_idea21/rag_user_prompt.txt:161–176`; `APP/src/secreqgen/generation/grounded_citation.py:283–296`; `NB:1412–1417`. |
| `b9-study2:19–20,29` | MAJOR | “Unsupported = eligible identifier absent from the supplied context; not a hallucination rate.”; “[control: run / not run]” | “Unsupported means an eligible fact-sheet identifier absent from the supplied context; it may be correct elsewhere, and invented strings outside the sheet are invisible. Fact sheets contain 167 entries, 166 distinct identifiers, 97 facts and 69 generic terms, with 3–19 identifiers per story. MT-ADV-002 and MT-ADV-004 each retain two eligible identifiers after prompt subtraction. The optional renamed-identifier control is in the plan, not notebook §14: [control: run / not run].” | `SC:451–452,457,460`; three Study 2 input `stories.json` files; `APP/scripts/analyze_study2.py:128–142`; `PLAN:28`. |
| `b9-study2:12–13` | MINOR | “num_ctx 16,384 (D: 98,304) · temperature 0.1 · k = 5 · cosine 0.4 · 30 rerank candidates” | “num_ctx 16,384 (D: 98,304) · temperature 0.1 · max_tokens 4096 · k = 5 · cosine 0.4 · 30 rerank candidates · generator timeout 900 s (D: 3,600 s)” | Missing specified runtime parameters: `SC:444`; `APP/scripts/run_study2.py:269–274`; `APP/src/secreqgen/config.py:50–51`. |
| `b10-plan:9–13,26,32` | MAJOR | “Code, tests, notebook, reads”; “15 stories and fact sheets”; “20–22 May re-run”; “five real projects, 55 stories, four generators” | Separate “Code and tests — Claude under my direction; reviewed by me, contracts pinned by tests” from “Notebook and qualitative reads — Claude; checked against my directives, uncalibrated”. Replace story label with “Five probe stories, ten new Study 2 stories and fact sheets”. Replace timeline span with “20–22 May original matrix; 23 May four Bitwarden path-fixed reruns”. Replace dataset shorthand with “40 cross-family stories + five probe stories + ten new Study 2 stories = 55 distinct; Study 2 reuses the five probes”. | Required division and accounting: `SC:475–488`; `CR:16`; `NB:885–913`; `DATA/study2/mastodon/stories.json:5`; `PLAN:24`. |
| `b10-plan:27–28` | MAJOR | “NOT DELIVERED: expert validation by 2–3 professionals (60-item internal review pending) · threat-category mapping (B7).” | “NOT DELIVERED: expert validation by 2–3 professionals; smaller 60-item internal review pending; threat-category mapping (B7). Written theory, related work and final thesis deliverables remain separately tracked. Registered chapter numbering: results Chapter 6, conclusions Chapter 7.” | Missing specification and mandatory distinction: `SC:487–488,493`; `FC:115`; `PROPOSAL:p9`; `PLAN:47–50`. |

**Strict `<aside>` verbatim differences**

All ten backup asides exactly match their respective **“When to use it”** paragraphs. Of the main slides, eleven match their selected canonical script exactly, eight have the punctuation substitutions below, and `study2-results` uses the wrong script branch.

These are MINOR literal-conformance defects; they do not change the spoken meaning.

| Slide id | Severity | Exact current text | Exact replacement text | Source |
|---|---|---|---|---|
| `two-kinds:38` | MINOR | “Mastodon’s” | “Mastodon's” | `SC:46` |
| `questions:37` | MINOR | “project’s”; “OWASP’s” | “project's”; “OWASP's” | `SC:55` |
| `pipeline:70` | MINOR | “project’s”, both occurrences | “project's”, both occurrences | `SC:64` |
| `comparison:83` | MINOR | “project’s”, both occurrences | “project's”, both occurrences | `SC:73` |
| `reveal:30` | MINOR | “baseline’s;” | “baseline's;” | `SC:91` |
| `answers:61` | MINOR | “Claude’s”; “Study 2’s” | “Claude's”; “Study 2's” | `SC:229` |
| `ledger:24` | MINOR | “title’s”; “pipeline’s” | “title's”; “pipeline's” | `SC:247` |
| `close:39` | MINOR | “Claude’s.” | “Claude's.” | `SC:261` |

**(b) Numerical and identifier coverage**

Repeated figures are grouped below rather than duplicated for every occurrence. A value described as *reported* was verified against its primary written report; this does not imply independent validation of the underlying judgment.

**Coverage in deck order**

| Slides | Numbers, identifiers and labels checked | Source / result |
|---|---|---|
| `cover` | Student number **ΜΠΚΕΔ24005**; Greek title; Γεώργιος Γεωργόπουλος; supervisor; department; English translation; spoken **20 minutes** and return on slide **19** | `PROPOSAL:p1`; `EP:36–38`; `SC:35–37`. Programme and supervisor’s English name also agree with the [university’s programme profile](https://cybersecdatasci.cs.unipi.gr/staff/panayiotis-kotzanikolaou/). Defence date remains a placeholder. |
| `two-kinds` | **Three** CAS concerns; **MT-ADV-001**; `CAS_UID_KEY`, default `user`; optional `CAS_CA_PATH`; `@uid@domain` | `DATA/mastodon_adversarial/user_stories.json:5–15`; `DATA/repos/mastodon/config/initializers/3_omniauth.rb:24–37`; `DATA/mastodon/docs/admin_config.md:993–999`. Username form is an abbreviated documentation example, not counted evidence of an unseen identifier. |
| `questions` | **ΕΕ1–ΕΕ3** and all three Greek quotations; slide **19** pointer | `PROPOSAL:p5`; `EP:44,50,57`; actual `ledger` position in `deck.json:12`. |
| `pipeline` | **Four** stages; **h4+ → h3**; **512** tokens, **50** overlap; **768** dimensions; dense **30**, reranked **5**; retrieval **0.4**, former **0.7**, **19 May**; **3** requested regex patterns; temperature **0.1**; **V1–V14**; requested **4–6** requirements; F1 **0.85/0.70**; archive from **17 May**; **10,359 lines**, **33 Python files** | `APP/src/secreqgen/ingestion/chunker.py:72–98`; `ingestion/embedder.py:29–98`; `retrieval/retriever.py:103–198`; `scripts/run_cross_family_winning_config.py:113–229`; `generation/schemas.py:10–26`; `data/winning_prompts/rag_user_prompt.txt:119–132`; `AUD:42`; `EP:86`. File and line totals independently recounted under `src/`. |
| `comparison` | **Two** shared worked examples; **three** additional documented-arm examples; **≤8** interleaved passages; **four** generator tags; agent-role switch; `llama3:8b`; file counts **70,20,17,47,45**; Mastodon enrichment **19 May**; **40** stories, **3–4** references/story, **N=10**; **five** projects | Shared prompt prefix independently compared; `APP/data/winning_prompts/`: first 93 lines; `scripts/run_cross_family_winning_config.py:268–276,368–373`; `NB:31–35,597–604,709–719`. Five story/reference files were read. |
| `believed` | **19 May** morning; **16 = 4×4** cells; **N=10**; story **8**, `KC-US-008`, Session Management; all **20 F1 entries**; repeated similarity **0.8730224370956421**; crossings **10/10** versus **2/10**; threshold **0.85**; several matrix cells **p<0.01** | `AUD:41–45,94–112,424–429`; all ten original Keycloak/qwen3 raw runs. Full numerical exhibit reproduced below. |
| `reveal` | Literal fallback length **41**; **1,278/1,278** retained contexts; **16×10×8=1,280** entries; **six** withdrawn sets; earlier **N=20** and **N=10** pilots; threshold **0.7** | `AUD:71–74,486–493`; independent 160-file recount. Two null RAG results explain the count difference, as documented in defects. Earlier unarchived failures remain inference. |
| `cause` | **Five** hypotheses, **one** surviving; **0.7→0.4**; hits **0.451,0.489,0.586**; validation band **0.48–0.62**; ticks **0.3…0.9**; **0.828→0.586**; **seven = five+one+one** tests; Keycloak **548** chunks and **8/8**; Mastodon **10** chunks, **1/8**, **7** fallbacks, later **20** files; ablation **0.3** | `AUD:186–189,229–254,326–383,408–410`; `APP/tests/unit/test_retriever.py:509–516,543–544`; `tests/unit/test_config.py:52–62`; `NB:31,212`. Geometry checked separately below. |
| `lesson` | **Ten** repeated similarities; several **p<0.01**; Goodman/Fanelli/Ioannidis **2016**; dates **19 May,20 May,23 May,25 October,2 November**; **five** episodes; **17 May** archive start | `AUD:94–112,424–434`; historical `HANDOFF@70805e2:472–479`; `NB:885–890,1304–1329`; `EP:475`; commit `70805e2`. Bibliographic year is correct; the reproducibility interpretation is defective. |
| `instruments` | **Five** instruments; **3–4** references/story; F1 **0/20**, **8/20**; **1,636** judge calls, `run_001`; **92.2–100%**; **13 lower / 5 equal / 2 higher**; approximately **920** requirements and **104** cases; reported **0** off-topic, **0** fabricated interfaces; **3** drifts, **1** typo; probe means **0.0/0.2→7.2/6.6**; planned **60** human items | Raw F1 reports; `CQ:6–35`; `AR:9–36`; probe recount; `NB:1424–1429`. Coverage differs by instrument. |
| `f1-grid` | All **20** effect sizes and cell classes; **10** repeats; **8** primary story pairs; **0/20**, **8/20**, **3** Bonferroni survivors; **0.0025**; mean range **0.000–0.150**; **three** extra examples; **2 November** disclosure | Full F1 table below; two rounding defects identified. Colour classes and survivor rings are correct. |
| `phrasing` | **0.806**, **0.85**, **0.70**, **0.84**, **0.82**; **3** Mastodon reference items; PKCE titles; `MT-US-001`; greedy one-to-one matching | Original Keycloak/qwen3 `run_001.json:329` gives **0.8063739538192749**; rebuilt Mastodon/qwen3 `run_001.json:302,344` gives **0.8423629999160767**, **0.8231174945831299**; matcher `:188–195,251–274`. |
| `regimes` | **40** generic stories; **0.922–1.000** relevance; Keycloak **70** files, **four** models; first-run baseline **0**; means **0.0/0.2**; **two** proposed regimes | `NB:31–35,702–719`; `CQ:16–35`; F1 reports; probe recount. The unqualified spoken “none” is wrong. |
| `probe` | **Five** stories, **N=5**, **two** models, **one** project; **19** strings, **four** fields; means **0.0→7.2**, **0.2→6.6**; first-run **0/0→6/7**; all displayed identifier pills; chart ticks **0,2,4,6,8** | Ten original May probe raw files, independently recounted; `APP/scripts/analyze_adversarial_probe.py:18–27,40–45`; full reconciliation below. |
| `study2` | Planned **four** arms; **≤8** passages; **98,304** context; **15 = 5+5+5** stories; primary **C−B**, secondary **B−A/D−B**; no Keycloak D; **2 November** commitment; **6 November** stop date | `NB:1388–1443`; driver `:76–85,227–233,268–303`; git commits. Outcome values remain placeholders. |
| `study2-results` | **Six** project/model cells; **four** D−B cells; **five** stories per contrast; exact minimum **0.0625** at five non-zero pairs; arm labels and two Keycloak `n/a` cells; all numeric result fields blank | `NB:1388–1417`; `APP/scripts/analyze_study2.py:74–103`; `SC:186–191`. No outcomes were consulted. |
| `human-review` | Planned **60** requirements; **four** arms; **three** labels; D covers **two** projects; intended **two** reviewers with **one**-reviewer fallback; κ blank; all **12** percentage fields blank | `NB:1424–1429`; `PLAN:30`; `SC:205–215`. Empty bar tracks contain no encoded result proportions. |
| `answers` | Recall **0/20**, minimum **p=0.25**; separate F1 **0/20**, **8/20**; **92.2–100%** relevance; approximately **920** read; probe approximately **0→7**, **one** project, **two** models | All 20 `paired_test_per_story_recall` blocks; F1 reports; `CQ:16–35`; `AR:16`; probe recount. |
| `ledger` | **Seven** rows; proposed **2–3** experts versus planned **60** internal items; **0.85/0.70**; ASVS **v4/v5**; Llama **3 8B**, Mistral **7B**; four May generators; Study 2 model tags; **25** Juice Shop plus **15 or more** synthetic; **55** distinct actual stories; week **24**, approximately **June 2026**; five-month pause | `PROPOSAL:p4,p6–p8,p10`; schema `:10–26`; `PLAN:24,30`; five original datasets, five probes and ten new Study 2 stories; `NB:1306`. Completed November delivery is unverified. |
| `close` | Final slide **20/20**; B4 reference; first-person/assistant division | `deck.json:12`; `SC:255–261`; `CR:16`. Broad archival and keyword-expansion claims require correction. |
| `b1-f1-table` | All **20** baseline/RAG means and **80** displayed test statistics; **N=10**; **23 May** path fix; **0.05/20=0.0025**; **0/20**, **8/20**, **3** survivors | All 20 raw reports; full table below. Existing printed values check out. |
| `b2-cases` | Bitwarden **17** files, **109** chunks, **0** bug code chunks, **3/4** negative generators; **23 May** rerun; four superseded F1 rows; GitLab two opposite-sign rows; **10** runs; matcher thresholds and **0.806** | Bitwarden fixed qwen3 report `:14`; `NB:885–913`; four original bug reports; matcher and original PKCE raw example. Tables below. |
| `b3-audit` | **0.586×2,0.544×2,0.532,0.489,0.451**; thresholds **0.7/0.4**; axis **0.3–0.9**; **0→5** chunks; **N=2**, **8/8** twice; **0.48–0.62**; **seven** tests; **0.828→0.586**; threshold **<0.45**; **five** hypotheses/**one** surviving; **five** episodes/**six** modes; dates | `AUD:229–254,326–383,408–410`; regression-test source; historical HANDOFF; notebook and commits. Geometry and count-gap corrections above. |
| `b4-ablation` | **20** ideas; **19–20 May 2026**; **5×8=40** story cells per retrieval configuration; all Phase-A values; Phase-B/C counts; Phase-D **15/15**, **4.8**, **7.3s**, **8.7s**, **10/15**, **7.9s**; chunk counts **20→537**, **11→1,080**; nDCG **0.897/0.864**; **3/8→0/8**; planned **3,200** and **330** | `NB:204–217,276–317,359–369,597–638,702–719`; `PLAN:27`. The **30h** claim fails raw-timer verification. |
| `b5-judges` | All **40** dot values; axis **0.90–1.00**, ticks **0.90,0.92,0.94,0.96,0.98,1.00**; **1,636** calls; **13/5/2**; approximately **920/700** close/cursory reads; **3** drifts/**1** typo; **19** vocabulary strings; **two** absent spellings; **6/7**, **0.0→7.2**, **0.2→6.6**; planned **60**, **two** reviewers | `CQ:6–35`; `AR:9–36`; analyzer vocabulary and May probe recount; `NB:1424–1429`. Dot coordinates agree with the source table. |
| `b6-stats` | **20** cells; **8** story pairs/**10** repeat pairs; **2/256≈0.008**; **2/1024=0.001953125**, displayed **0.00195**; **5** pairs → **2/32=0.0625**; **0/20**, minimum **0.25**, **8/20**, **3** corrected; temperature **0.1** | Exact arithmetic; raw test blocks at `R:172–222`; `APP/scripts/analyze_study2.py:74–103`. |
| `b7-threat` | Proposal **§3.3, p6**; ASVS **v5.0 (2025)**; chapters **6/7**; schema lines **86–100**, parser **340–345**, category lines **10–26**; **14**, **V1–V14**; **0** prompt mentions; reported **501**; **two** proposed handlings, **three** possible illustrations | `PROPOSAL:p6,p9,p10`; cited schema/parser lines; search of prompt files and built-in templates; `NB:1445–1452`; `PLAN:51`. No demonstration claimed complete. |
| `b8-pilot` | Idea **21** and idea **15** identifiers; **four** defects; **25 October 2026**; **24/124** template lines; **eight** leaked project identifiers, two shown plus six; commit **832f881**; **19** probe terms; **2 November** diff; **two** shared examples, **three** extra, **≤8**, **4–6**, **600,000** | `NB:1312–1325,1349–1362`; git commit; winning prompts; `DATA/bitwarden/ground_truth.json:22–24`. The PBKDF2 phrase is used as a confound disclosure, not documentation-use evidence. No withdrawn lift value appears. |
| `b9-study2` | Model tags; Ollama **0.40.11**, `nvfp4`, MLX; SHA-**256**; **2 November**; contexts **16,384/98,304**; temperature **0.1**, **k=5**, cosine **0.4**, **30** candidates; reported **501**; **three** generator attempts; binary outcome **1**; **six/four** contrasts; one protocol retry; **6 November**; design **18/120→15/60**; addendum **2026-11-03** date typo | `NB:1388–1454`; driver/config/analyzer; `PLAN:24–31`; `EP:508`; git commit timestamps. The **16-second** launch interval and actual manifest hash agreement are source-reported only; see limitations. |
| `b10-plan` | **15** drafted/reused stories; **three** reviewing AI systems; **55** distinct stories; registered/model numeric tags; **0.85/0.70**; **2–3** professionals/**60** internal items; **3 January**, **19–22 May**, **24 May**, **25 May**, **25 October**, **2 November**; planned **6/9/13 November**; **five-month** pause; week **24** | `PROPOSAL:p1,p7–p8`; `NB:698,995,1108,1304–1307`; commits; `PLAN:47,50,54`; `SC:491–494`. Add the omitted **23 May** reruns. |

**Full F1 numerical check**

Model keys:

- **Q** = `qwen3:30b-a3b-instruct-2507-q4_K_M`
- **Q36** = `qwen3.6:latest`
- **G** = `gemma4:26b`
- **M** = `mistral-small3.2:24b`

The table reproduces B1’s printed values. The final column gives the correctly rounded main-grid value.

| Project/model | Baseline → RAG mean F1 | Story d_z / p | Run d_z / p | Grid d_z |
|---|---:|---:|---:|---:|
| Mastodon Q | .037 → .070 | +.339 / 1.00 | +1.812 / .004 | +1.81 |
| Mastodon Q36 | .075 → .089 | +.089 / .88 | +.275 / .54 | +.28 |
| Mastodon G | .031 → .026 | +.015 / 1.00 | −.114 / .46 | −.11 |
| Mastodon M | .069 → .079 | +.008 / 1.00 | +.214 / .70 | +.21 |
| Keycloak Q | .077 → .075 | +.323 / .50 | −.055 / .62 | **−.05** |
| Keycloak Q36 | .040 → .052 | +.086 / .81 | +.182 / .90 | +.18 |
| Keycloak G | .022 → .065 | +.460 / .31 | +.915 / .06 | **+.91** |
| Keycloak M | .047 → .070 | +.060 / .62 | +.607 / .15 | +.61 |
| Bitwarden Q | .101 → .027 | −.400 / .625 | −2.36 / .00195 | −2.36 |
| Bitwarden Q36 | .005 → .036 | +.546 / .25 | +.48 / .125 | +.48 |
| Bitwarden G | .104 → .048 | −.330 / .8125 | −1.06 / .0098 | −1.06 |
| Bitwarden M | .150 → .088 | −.319 / .578 | −1.27 / .0039 | −1.27 |
| GitLab Q | .059 → .024 | −.336 / .75 | −1.526 / .004 | −1.53 |
| GitLab Q36 | .022 → .053 | +.348 / .50 | +.696 / .07 | +.70 |
| GitLab G | .000 → .067 | +.530 / .50 | +3.553 / .002 | +3.55 |
| GitLab M | .059 → .035 | −.285 / .62 | −.611 / .06 | −.61 |
| Mattermost Q | .021 → .070 | +.720 / .25 | +1.502 / .002 | +1.50 |
| Mattermost Q36 | .000 → .030 | +.354 / 1.00 | +1.440 / .016 | +1.44 |
| Mattermost G | .034 → .031 | −.088 / 1.00 | −.078 / .55 | −.08 |
| Mattermost M | .049 → .042 | −.184 / 1.00 | −.243 / .20 | −.24 |

Every row was checked against its raw report, not only the rounded notebook table. In each report:

- Baseline mean: **line 57**
- RAG mean: **line 135**
- Story F1 p / d_z / n: **lines 176 / 181 / 183**
- Story recall block: **lines 185–197**
- Run F1 p / d_z / n: **lines 215 / 220 / 222**

`R(project,model)` expands to:

`DATA/<project>/results_compare_runs_winning_<slug>_n10/run_comparison_<timestamp>/multi_run_report.json`

| Model | Slug |
|---|---|
| Q | `qwen3_30b-a3b-instruct-2507-q4_K_M` |
| Q36 | `qwen3_6_latest` |
| G | `gemma4_26b` |
| M | `mistral-small3_2_24b` |

| Project | Q timestamp | Q36 timestamp | G timestamp | M timestamp |
|---|---|---|---|---|
| mastodon | `20260520_135010` | `20260520_235532` | `20260521_121009` | `20260521_182759` |
| keycloak | `20260520_150720` | `20260521_022142` | `20260521_132439` | `20260521_215410` |
| bitwarden | `20260523_131045` | `20260523_144121` | `20260523_171126` | `20260523_182509` |
| gitlab | `20260520_205911` | `20260521_065802` | `20260521_153932` | `20260522_045041` |
| mattermost | `20260520_223415` | `20260521_093440` | `20260521_171258` | `20260522_081321` |

Derived checks:

- Story F1: **0/20** significant, minimum **p=.25**.
- Story recall: **0/20** significant, minimum **p=.25**.
- Run F1: **8/20** at unadjusted **p<.05**.
- Bonferroni: **.05/20=.0025**, leaving exactly **three** cells. Each has raw **p=.001953125**: Bitwarden Q, GitLab G, Mattermost Q.
- Mean F1 range: **0 to .149820486…**, correctly displayed **.000–.150**.
- Nearest run-test misses: Keycloak G **.05859375**, GitLab M **.064453125**, GitLab Q36 **.07421875**.
- Main-grid colours: **four blue**, **four orange**, **twelve neutral**. All are assigned correctly. The **three** survivor outlines are correctly placed.

**Pre-audit exhibit**

Source: `AUD:98–107`, independently checked against:

`DATA/keycloak/results_compare_runs_qwen3_n10/run_comparison_2026-05-19_00-37-32/raw_runs/run_001.json` through `run_010.json`.

| Run | Baseline F1 | RAG F1 | First RAG match similarity |
|---:|---:|---:|---:|
| 1 | .50 | .33 | .8730224370956421 |
| 2 | .00 | .50 | .8730224370956421 |
| 3 | .00 | .25 | .8730224370956421 |
| 4 | .00 | .33 | .8730224370956421 |
| 5 | .00 | .50 | .8730224370956421 |
| 6 | .00 | .33 | .8730224370956421 |
| 7 | .00 | .33 | .8730224370956421 |
| 8 | .33 | .67 | .8730224370956421 |
| 9 | .00 | .50 | .8730224370956421 |
| 10 | .00 | .50 | .8730224370956421 |

The displayed repeating similarity is present at `run_001.json:3420`; the full outputs and F1 values vary. No p-value is improperly attached to this single story exhibit.

**Bitwarden superseded cells**

All four B2 rows agree with their raw reports.

| Model | Baseline → RAG | Run d_z | p | Original timestamp |
|---|---:|---:|---:|---|
| Q | .115 → .018 | −3.856 | .002 | `20260520_195831` |
| Q36 | .033 → .021 | −.216 | .47 | `20260521_045413` |
| G | .089 → .056 | −.638 | .08 | `20260521_144245` |
| M | .156 → .068 | −1.567 | .002 | `20260522_014559` |

Paths use:

`DATA/bitwarden/results_compare_runs_winning_<slug>_n10_bug_pure_doc_only/run_comparison_<timestamp>/multi_run_report.json`

Relevant lines are again **57,135,215,220**. The M baseline is **.156468930…**, so B2’s **.156** correctly rejects the notebook’s inconsistent **.150**.

The qwen3 `BW-US-001` example has **0 TP**, **0 precision**, **0 F1** in both arms; baseline **3 NO_MATCH**, documented arm **4 NO_MATCH**. Gemma4’s ten-run requirement means are **40.0** before the path fix and **39.9** after it.

**Ablation values**

All ten Phase-A rows match `NB:208–217`.

| Idea | Top-1 relevant / 40 | Strict P@k | Lenient P@k |
|---|---:|---:|---:|
| 5 — BM25+dense+RRF | 15 | .258 | .398 |
| 10 — no keyword expansion | 14 | .218 | .376 |
| 4 — cross-encoder | 13 | .260 | .367 |
| 3 — h3 cap/hierarchy | 8 | .180 | .326 |
| 8 — threshold .3 | 8 | .160 | .348 |
| 9 — top-k 10 | 8 | .163 | .310 |
| 1 — threshold-fix baseline | 7 | .150 | .294 |
| 2 — front-matter strip | 7 | .159 | .298 |
| 6 — chunking level 2 | 7 | .158 | .328 |
| 7 — chunking level 4 | 7 | .159 | .298 |

Additional checked values:

- HyDE **13**, rewrite **12**, multi-query **10**, raw-story comparator **14**: `NB:283–290`.
- Hybrid idea 19 **18/40**, **.335/.578**, hits on all **five** projects; Bitwarden code-only **0/8**: `NB:312–346`.
- ReAct **12**, code-only **12**, section navigation **5**: `NB:314–317`.
- Few-shot **15/15**, **4.8 requirements/story**, **7.3s/story**; self-critique **15/15**, **5.3**, **8.7s**; chain-of-thought **10/15**, **3.9**, **7.9s**, all **three** Mattermost stories failing: `NB:362–369`.
- GitLab **1→47 files**, **20→537 chunks**; Mattermost **2→45 files**, **11→1,080 chunks**: `NB:597–604`.
- Enriched idea-19 nDCG@5 **.897/.864**; Mattermost top-1 **3/8→0/8**: `NB:623–624`.
- **17+32+3=52**, inconsistent with the notebook’s **53** retrieval total: `NB:638`. This unresolved source discrepancy belongs in the backup, as specified.

For the original matrix runtime, I summed the two archived arm timers across **200** files, substituting the four original Bitwarden bug directories for the later fixed directories:

`Σ(baseline_time_ms + rag_time_ms) / 3,600,000 = 42.436470213355875 hours`.

Those files contain **3,198** retained generation results across **3,200** planned slots. The two missing results are in Keycloak × mistral `run_005.json`: baseline `KC-US-001` and RAG `KC-US-003`. This is separate from the pre-audit 1,278/1,280 discrepancy.

**Judge plot**

Each pair is **baseline / documented arm**. All forty plotted values match `CQ:16–35`.

| Project | Q | Q36 | G | M |
|---|---|---|---|---|
| Mastodon | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / .975 | 1.000 / .969 |
| Keycloak | 1.000 / .969 | .922 / 1.000 | 1.000 / .950 | .988 / .938 |
| Bitwarden | 1.000 / 1.000 | .988 / 1.000 | .984 / .963 | 1.000 / 1.000 |
| GitLab | 1.000 / .969 | 1.000 / .975 | 1.000 / .950 | 1.000 / .979 |
| Mattermost | 1.000 / .979 | 1.000 / 1.000 | 1.000 / .975 | 1.000 / .990 |

The range is **.922–1.000**, and the direction counts are **13 lower, 5 equal, 2 higher**.

**Probe recount and vocabulary**

The ten files checked were under:

- `DATA/mastodon_adversarial/results_compare_runs_adversarial_qwen3_30b-a3b-instruct-2507-q4_K_M_n5/run_comparison_20260524_055033/raw_runs/`
- `DATA/mastodon_adversarial/results_compare_runs_adversarial_qwen3_6_latest_n5/run_comparison_20260524_061412/raw_runs/`

| Scope | Q baseline counts | Q documented counts | Q36 baseline counts | Q36 documented counts |
|---|---|---|---|---|
| Four fields, runs 1–5 | 0,0,0,0,0 | 6,7,6,9,8 | 0,0,0,1,0 | 7,5,7,7,7 |
| Four-field means | **0.0** | **7.2** | **0.2** | **6.6** |
| Original title/description means | **0.0** | **6.4** | **0.0** | **6.2** |

The shown first-run sets are correct:

- Q, **six**: `CAS_UID_KEY`, `CAS_CA_PATH`, `CAS_EMAIL_KEY`, `CAS_IMAGE_KEY`, `CAS_DISABLE_SSL_VERIFICATION`, `S3_PROTOCOL`.
- Q36, **seven**: `CAS_UID_KEY`, `CAS_CA_PATH`, `CAS_CALLBACK_URL`, `CAS_DISABLE_SSL_VERIFICATION`, `CAS_IMAGE_KEY`, `CAS_SSL`, `S3_PROTOCOL`.

The complete **19-string** vocabulary on B5 exactly matches `APP/scripts/analyze_adversarial_probe.py:18–27`. Its two non-occurring strings are `CAS_DISPLAYNAME_KEY` and `followers_synchronisation`. `CAS_IMAGE_KEY` is the avatar-image attribute, verified at `DATA/repos/mastodon/config/initializers/3_omniauth.rb:34` and `DATA/mastodon/docs/admin_config.md:1013–1016`.

Probe F1 checks: Q **.038→.167**, **d_z +2.11**; Q36 **.094→.051**, **d_z −1.39**; both **p=.0625**, from the two probe reports and `NB:1016–1021`.

**Study 2 design numbers — inputs and code only**

These are protocol/configuration quantities, not results.

| Quantity | Verified value | Source |
|---|---|---|
| Stories | **5+5+5=15** | Three `DATA/study2/<project>/stories.json` input files |
| Identifier entries / distinct strings | Mastodon **30/30**, Keycloak **66/65**, Bitwarden **71/71**; total **167/166** | Each input file’s `fact_sheet.identifiers`; repeated Keycloak `https-key-store-type` |
| Facts / generic terms | **97 / 69** | Input fact sheets: facts **15+41+41**; generic terms **16+27+26** |
| Identifier entries per story | **3–19** | Same input files |
| Repeats / cases | **N=3**, **five** stories per project/model contrast | `NB:1388–1401` |
| Contrast cells | **Six** C−B and B−A; **four** D−B | Driver `:227–233`; `NB:1412–1417` |
| Corpus estimates | Mastodon **50,612**, Bitwarden **22,550**, Keycloak **132,508** | Recomputed from source Markdown using driver `:97–100,174–179` |
| Context windows | **16,384** for A/B/C; **98,304** for D | Driver `:269–274`; `NB:1396–1400` |
| Other parameters | Temperature **.1**; max tokens **4096**; retrieval **k=5**, cosine **.4**, candidates **30**; generator timeout **900s**, D **3,600s** | Config `:50–51,85–101`; driver `:269–301` |
| Planned generations | **15×2×3×3 + 10×2×3 = 330** | `PLAN:27` |
| Planned human review | **60** items; **three** labels; intended **two** reviewers, **one**-reviewer fallback | `NB:1424–1429` |
| Optional control | Approximately **40** generations; outside notebook §14 | `PLAN:28`; `SC:457` |
| Protocol commit | `4ca9166`, **2 Nov 2026 00:35:45 +0200** | Git commit; `EP:129` |
| Smoke-fix/addendum commit | `70805e2`, **2 Nov 2026 02:25:43 +0200** | Git commit; `EP:129,475` |
| October repair | `832f881`, **25 Oct 2026 19:03:12 +0200** | Git commit; `NB:1349` |
| Addendum’s printed date | **2026-11-03**, inconsistent with its **2 November** commit | `NB:1445`; commit `70805e2` |
| Planned milestones | **6 Nov** inference freeze; **9 Nov** draft; **13 Nov** package/email | `PLAN:47,50,54` |

**Geometry, colours, order and cross-slide checks**

| Element | Check |
|---|---|
| Comparison file-count bars | Widths **105,30,26,71,68 px** represent **70,20,17,47,45** files at approximately **1.5 px/file**. Integer-pixel rounding is consistent. |
| `cause` number line | Axis **x=40…760** maps **.3….9**. Thresholds **x=160/520** correctly encode **.4/.7**. Band **x=256, width=168** correctly encodes **.48–.62**. Dots **221,267,383** correctly encode approximately **.451,.489,.586**. |
| `b3-audit` number line | Axis **40…960** maps **.3….9**. Dots at approximately **272,330,396,414,478** encode **.451,.489,.532,.544,.586**. Multiplicities **×2** are correct for **.544/.586**. Query provenance needs visible clarification, as noted above. |
| `probe` bars | Axis **110…294** maps **0…8**, or **23 px/unit**. Widths **166,152,5** correctly approximate **7.2,6.6,.2**. The labelled **4px zero stub** follows `SC:153`; it is not an encoded non-zero estimate. |
| `b5-judges` dots | Formula **x=170+6,000(value−.90)** reproduces all forty dot positions. Grey/blue assignments are correct. Equal values place blue over grey as specified. |
| `lesson` timeline | Five correctly ordered categorical events. Equal spacing is not presented as a proportional elapsed-time axis. |
| `study2-results` | Primary C−B columns are correctly marked; Keycloak D cells are `n/a`; no outcome is encoded as zero. |
| `human-review` | Four empty outlined tracks, three correctly labelled legend colours, twelve visible percentage placeholders. No outcome proportions are encoded. |
| F1 colours | Blue/higher, orange/lower and neutral/not-significant agree with all unadjusted run tests. No white text on orange was found; orange F1 cells use ink text, satisfying R10. |
| Main order/footers | Exactly **20** main slides; numbered footers **02/20…20/20** match `deck.json:8–12`. The unnumbered cover is explicitly required by `SC:35`. |
| Backups | **B1–B10** order and footer identifiers match `deck.json:13–14`. |
| Act eyebrows | I: slides 2–5; II: 6–9, including the special pre-audit label; III: 10–14; IV: 15–17; V: 18–20. All agree with the script. |
| Prohibited wording | No “promoted”, May “documentation only”, unaided/memory-only baseline claim, withdrawn idea-21 lift value, or PBKDF2/600,000 documentation-use example was found. Registered Greek quotations retain “zero-shot generation” appropriately. |
| Threshold distinction | Retrieval **.7→.4** and F1 **.85/.70** are explicitly distinguished wherever both are discussed. |
| Argon2 attribution | The deck does not present **19 MiB / 2 / 1** as RFC 9106’s recommendation. B5’s abbreviated correction is accurate but omits the specified explanatory detail. |

**(c) Not independently verified, or requiring qualification**

- **Study 2 outcomes and execution compliance.** I did not open its result reports, records, frozen retrieval files, manifests, corpus-result copies, review sheets or labels. Thus I have not certified completed runs, observed costs, model-digest agreement, the **16-second** commit-to-launch interval, actual reviewer completion, freeze compliance, or whether the optional control ran. The relevant slide fields correctly remain placeholders.

- **Later material in HANDOFF.** The current `HANDOFF.md` contains a later Study 2 results summary. That material was excluded. Historical references were checked against `git show 70805e2:docs/HANDOFF.md`; no Study 2 values from the later summary are used here.

- **Raw judge and ablation artifacts.** `/tmp/cross_family_content_quality.json`, `/tmp/cross_family_content_for_review/`, `/tmp/rag_ablation_retrieval.json` and `/tmp/rag_ablation_idea19_enriched.json` are absent. Their reported numbers were checked against the primary written reports/notebook, but individual judgments could not be independently replayed. The Bitwarden version used by the content judge remains unstated.

- **Counts versus failure causes.** The pre-audit **two null RAG results** explain the 1,278/1,280 arithmetic. They do not establish why those generations failed. Likewise, the original rebuilt matrix’s **3,198 retained results** do not identify the underlying causes of its two missing generation results without further error evidence.

- **Human judgments and provenance of authorship.** “Claude reported” findings were verified as reports, not independently adjudicated security correctness. George’s decisions and the assistant’s work agree with the chair’s required attribution, but personal contribution, external sharing, supervisor awareness and approval cannot be certified from these files alone. The statement that nobody outside had seen the pilot is unsupported.

- **Administrative placeholders.** Defence date, ground-truth authorship confirmation, formal deadline/extension status, second reviewer, AI-use declaration and any title amendment remain unresolved. The deck should retain explicit pending wording until those facts are established.

- **Rendered layout and delivery timing.** I checked HTML/SVG coordinates and data encodings, not browser-rendered clipping, font substitution or projected readability. Several diagrams use smaller dimensions than the literal layout recipes; their numerical mappings remain correct. The main asides currently contain **2,419 whitespace-separated tokens**, including placeholders and conditional text; replacing slide 16 with its pending script reduces that to **2,326**. At 130 words/minute these are roughly **18:36** and **17:54**, respectively, but actual spoken timing—including expanded identifiers and numbers—requires rehearsal.

- **Conflicts inside the specifications.** The canonical script contains the two F1 double-rounding errors, the overly broad prompt-absence claim, the cost-timer error and other statements flagged above. Its B1 Δ examples mix rounding conventions. Its B4 setting also writes “20 ideas × 5 projects × 8 stories = 40 story-cells” at `SC:343`; the built slide correctly says **5×8=40** and should not restore that erroneous multiplication. Source-correct replacements take precedence over reproducing those mistakes.