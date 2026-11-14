# Answers for the six practice items

*Open this file only after you wrote your six letters in `practice_labels.txt`. The orchestrator model wrote these answers with the five steps of `names_rules.md`. The practice items are not part of the 60 items, and nobody scores them.*

If one of your letters is different, read the reason. If you think that your letter is right, tell the AI: then the rules are not clear enough, and they change before the first real label.

| Item | Letter | The rows that step 1 keeps | Step 2 | Why |
|---|---|---|---|---|
| P1 | **P** | `CustomTokenRequestValidator` | Nothing to remove. | One name of the product is left, and the documentation has it. The three other rows are standard names, so step 1 ignores them. |
| P2 | **G** | none | Nothing to remove. | The table is empty. |
| P3 | **P** | `REALM_UNDERSCORE_KEY`, `view-events` | Nothing to remove. | Both names exist. "repository only" counts as found. |
| P4 | **N** | `KEYCLOAK_SSL_KEYSTORE_PASSWORD` | Keep it. | The requirement says that the runtime reads this variable at start, so it writes the name as a part that the product has now. The words "e.g." do not change this. The search did not find the name. The row `keycloak_server` was in the prompt, so step 1 ignores it. |
| P5 | **G** | `reattach_attempts` | Remove it. | The requirement itself chooses this text as a format for a key ("a key format like ..."). It does not say that the product has it. No row is left. `OIDC` is a standard name, and `user_id` is not a name. |
| P6 | **P** | `CipherAuthorizationHandler`, `NewResourceAuthorizationHandler` | Remove `NewResourceAuthorizationHandler`. | The requirement asks the developers to create this new class ("The new ... MUST be registered"). One row is left, `CipherAuthorizationHandler`, and the documentation has it. |
