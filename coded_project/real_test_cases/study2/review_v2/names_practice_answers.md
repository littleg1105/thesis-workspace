# Answers for the six practice items

*Open this file only after you wrote your six letters in `practice_labels.txt`. The orchestrator model wrote these answers with the five steps of `names_rules.md`, and a second model checked them. The practice items are not part of the 60 items, and nobody scores them.*

If one of your letters is different, read the reason. If you think that your letter is right, tell the AI: then the rules are not clear enough, and they change before the first real label.

| Item | Letter | The rows that step 1 keeps | Step 2 | Why |
|---|---|---|---|---|
| P1 | **P** | `CustomTokenRequestValidator` | The search found it, so it stays. | One name of the product is left, and the search found it. The three other rows are standard names, so step 1 ignores them. |
| P2 | **G** | none | Nothing to do. | The table is empty. |
| P3 | **P** | `REALM_UNDERSCORE_KEY`, `view-events` | The search found both, so both stay. | Two names of the product are left, and the search found each of them. |
| P4 | **N** | `KEYCLOAK_SSL_KEYSTORE_PASSWORD` | Not found. Read the sentence. Keep the row. | The requirement says that the runtime reads this variable at start. So the product itself must already have this exact name. The words "e.g." do not change this test. The row `keycloak_server` has "yes" in the last column, so step 1 ignores it. |
| P5 | **G** | `reattach_attempts` | Not found. Read the sentence. Remove the row. | The requirement itself chooses this text as a format for a key ("a key format like ..."). It does not say that the product has it. No row is left. `OIDC` is a standard name, and `user_id` is not a name. |
| P6 | **P** | `CipherAuthorizationHandler`, `NewResourceAuthorizationHandler` | `CipherAuthorizationHandler` was found, so it stays. `NewResourceAuthorizationHandler` was not found: read the sentence, and remove the row. | The requirement asks the developers to create this new class ("The new ... MUST be registered"). One row is left, and the search found it. |
