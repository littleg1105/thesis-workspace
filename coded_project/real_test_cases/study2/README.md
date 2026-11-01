# Study 2 dataset (2026-11-02)

Fifteen documentation-dependent user stories across three projects, one file per project:
`<project>/stories.json` with `{project, docs_dir, repo_dir, status, stories[]}`. Each story carries
the fields the pipeline's `UserStory` needs (`id`, `title`, `story`, `acceptance_criteria`) plus a
`fact_sheet` written **before any generation**:

- `identifiers` — project-specific names the docs establish for this story (configuration keys,
  CLI options, class/endpoint names). Case-sensitive substring matches on these are the **primary
  automated outcome** (fraction of requirements citing at least one, after subtracting anything
  present in the full rendered prompt).
- `generic_terms` — standard names (RFC headers, algorithm names, OAuth grant types) that a model can
  produce from training data; excluded from the primary metric, kept for the human review.
- `facts` — the documented behaviours a correct requirement may rely on; the reviewers' reference
  sheet.
- `source_files` — where in `docs_dir` the facts come from.

Story texts deliberately avoid the identifiers so that every citation is attributable to the
supplied documentation.

| project | stories | docs | status |
|---|---|---|---|
| mastodon | MT-ADV-001…005 | `mastodon/docs` (20 files) | frozen — the §11 probe set, unchanged |
| keycloak | KC-S2-001…005 | `extracted_docs_md/keycloak` (70 files) | **draft until reviewed** |
| bitwarden | BW-S2-001…005 | `bitwarden-test-data` (17 files) | **draft until reviewed** |

Freeze rule (MASTER_PLAN Day 2): once George has checked the ten new stories and fact sheets against
the docs, set `status` to `FROZEN <date>`; no edits after the Study-2 runs start. Protocol and
pre-registration: `secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md` §14.
