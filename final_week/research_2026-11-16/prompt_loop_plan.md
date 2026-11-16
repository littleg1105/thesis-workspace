# The prompt loop: plan of 16 November 2026

*The author's order (14:29): "I think we need to be more intelligent about the change. find 10 not working examples. keep tweaking the prompt (taking care not to overfit) until we have the best possible result". This page says how the AI session does that. Each result of the loop is exploratory.*

## 1. The 10 examples and the 5 stories that stay apart

Source: the check of Study 2b (the final call of the judges on 24 requirements with documents for each story). Rule of the split: inside each product, the stories are sorted by their share of wrong or unsupported requirements (U). For Bitwarden and Mastodon, the second and the fourth story stay apart. For Keycloak, the third story stays apart. The other 10 are the development examples.

| Development story | Product | U of 24 | The typical error |
|---|---|---|---|
| KC-S2-002 Bootstrap and recover the admin account | Keycloak | 18 | Raw template text used as a command (`kc.bootstrapadmin`) |
| KC-S2-003 Keep the LDAP bind password out of the configuration | Keycloak | 15 | Raw template syntax used as the real field syntax |
| KC-S2-005 Operate Keycloak in FIPS mode | Keycloak | 12 | A source-code constant (`FIPS_MODE`) used as the setting |
| MT-ADV-002 Limited federation mode | Mastodon | 12 | A real setting used for a different feature |
| BW-S2-001 Second-factor login and remembered devices | Bitwarden | 8 | A real class given a role that it does not have |
| KC-S2-001 Keycloak behind a reverse proxy | Keycloak | 8 | An internal property name used as the operator option |
| BW-S2-002 Server-side authorization checks | Bitwarden | 7 | A test-only name used as a product part |
| MT-ADV-003 S3 object storage with a CDN host | Mastodon | 4 | A wrong statement about what a setting does |
| BW-S2-005 Rotate an organization API key | Bitwarden | 3 | An endpoint path in a wrong form |
| MT-ADV-004 Safe OIDC account re-attachment | Mastodon | 2 | A default value that the documentation does not give |

The 5 stories that stay apart (hold-out): BW-S2-003 (3 of 24), BW-S2-004 (8), KC-S2-004 (14), MT-ADV-001 (2), MT-ADV-005 (9). Together: development U 37 of 100, hold-out U 30 of 100.

## 2. The loop

1. Baseline: the old prompt (version `v0_old`) runs on the 10 development stories, both hosted models, 3 runs each.
2. Two Sonnet judges give S, G or U to a blind sample of each version (the versions mixed, with neutral ids).
3. One Opus agent reads the wrong requirements with their prompt and proposes one general change. The main session decides.
4. The new version runs together with the best version so far, on the same 10 stories, and the judges label both again.
5. The new version becomes "the best" only if its score is higher: the share S (specific and supported) minus the share U (wrong or unsupported), as the mean of both models. The share S alone must not fall.
6. The loop stops after two rounds in a row with no gain, or after 8 rounds, or at 5 dollars on OpenRouter.

"The prompt" means all the text that the model receives: the orders, the examples, and the form of the passage block. The search that selects the passages does not change in this loop.

## 3. The guards against overfitting

1. A version can hold only general rules. A script refuses a version that holds a product name, a name from an answer key, or a story id.
2. The 5 hold-out stories are not run and not read during the loop. The runner refuses them without a special option, and it records each use.
3. At the end, the old prompt and the best prompt run one time on the 5 hold-out stories. There the full chain of judges works: Sonnet, Opus, and Fable with the final call. If the gain is not there, the loop fitted the 10 examples only.
4. The proof for the thesis stays the final test on new stories that no run has used.
5. Each round changes one thing, and the page of the round says what and why. So a reader can follow each step.

## 4. Records

Each round is a folder below `coded_project/real_test_cases/tuning/`. Each prompt version is a folder below `coded_project/secreqgen/scripts/tuning_lib/prompt_versions/`, with one sentence that says what changed.
