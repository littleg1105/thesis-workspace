# Names in 30 requirements of the final test (your own check)

1. Read `names_rules.md` first. The rules are the rules of 15 November. One difference: these stories have no fact sheet. So the column "Kind" comes from AI classifiers only, and "found" means that the documentation, the system description or the source code of the product contains the name.
2. Open this file in the Markdown preview.
3. Each requirement has a table of the code-like names in its text. Below the table, one line for each found name shows where the search found it.
4. Give each requirement one letter, P, N or G, in `labels_names_george.csv` (columns: item, label, note).
5. The file does not show which version of the tool made a requirement. Do not try to find out. Do not let the style, the length or a passage number in a requirement change your letter.
6. Do not open the folder `key_do_not_open` or the folder `work`.
7. When all 30 letters are in the file, tell the AI session. It runs the comparison.


---


## Story 1 of 13: KC-FT-005

**Project.** keycloak

**Story.** As a platform operator, I want to move the extra database connections of our identity server from old hand-written low-level settings to the officially supported configuration, so that upgrades stay safe and the setup is not left in an unsupported state.

**Acceptance criteria of the story.**

1. The extra database connections use only the officially supported configuration method, so the deployment stays within what the vendor supports.
2. While the move is still in progress, any old-style settings that remain are written so that they cannot conflict with the new configuration.
3. Each extra database connection keeps a clear name, database type, account and connection address after the move, with nothing lost.
4. Transaction behavior of each extra database connection is stated on purpose and checked, so data stays consistent across databases.
5. A written plan names who removes the remaining old-style settings, and when, so no unsupported configuration is left behind.


### R01

**Title.** Secure database credential management

**Description.** Database credentials, including db-username and db-password, must not be exposed in command-line arguments and should be managed via conf/keycloak.conf, environment variables, or a keystore.

**Rationale.** The documentation states that including passwords in command-line examples exposes them and is not recommended; instead, use conf/keycloak.conf, environment variables, or keystore (passage 12).

**Acceptance criteria.**
- Database passwords are not visible in process lists or command history.
- Credentials are retrieved from secure sources like conf/keycloak.conf or environment variables.

**Implementation notes.** (none)

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `conf/keycloak.conf` | name of the product | found | no |
| `db-password` | name of the product | found | no |
| `db-username` | name of the product | found | no |

**Where the search found each name.**

- `conf/keycloak.conf`: documentation, server-configuration.md, line 22: `` 3. Options defined in the `conf/keycloak.conf` file, or in a ``
- `db-password`: documentation, server-configuration.md, line 180: `keytool -importpass -alias kc.db-password -keystore keystore.p12 -storepass keystorepass -storetype PKCS12 -v`
- `db-username`: documentation, server-configuration.md, line 544: `db-username=keycloak`


### R02

**Title.** Cluster consistency check for extra datasource connections

**Description.** In a clustered deployment, all cluster members MUST connect to the same extra database instances. The server MUST verify at startup that the `db-url` for each extra datasource is identical across all cluster members. If a mismatch is detected, the server MUST fail to start with a clear error message indicating which cluster member has a different configuration.

**Rationale.** OWASP ASVS V14.1.5 — Configuration consistency is critical for data integrity. The documentation explicitly warns that changes to `--db-url` can lead to distinct cluster members connecting to different databases, resulting in data consistency issues. This is a critical security and reliability concern.

**Acceptance criteria.**
- Server fails to start if cluster members have different `db-url` values for the same extra datasource
- Server logs the `db-url` for each extra datasource at startup for audit purposes
- Cluster health check reports the consistency of extra datasource connections

**Implementation notes.** Use the Infinispan cache layer to broadcast the `db-url` for each extra datasource at startup and compare it across cluster members. If a mismatch is detected, trigger a startup failure. Use the `Database.java` configuration API to access the resolved URLs.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `--db-url` | name of the product | found | no |
| `Database.java` | name of the product | found | no |
| `db-url` | name of the product | found | no |

**Where the search found each name.**

- `--db-url`: documentation, server-configuration.md, line 39: `` | Command line parameters | `--db-url=cliValue` | ``
- `Database.java`: source code, quarkus/config-api/src/main/java/org/keycloak/config/database/Database.java: the file name is the name
- `db-url`: documentation, server-configuration.md, line 34: `` The following example shows how the `db-url` value is set in four ``


### R03

**Title.** Transaction isolation level must be explicitly set

**Description.** For each extra database connection, the transaction isolation level MUST be explicitly configured and verified. The default isolation level MUST be `READ_COMMITTED` or higher. The server MUST log the effective isolation level for each datasource at startup. If the isolation level is not explicitly set, the server MUST fail to start to prevent accidental use of `READ_UNCOMMITTED` or `REPEATABLE_READ` which can lead to data inconsistency.

**Rationale.** OWASP ASVS V8.3.4 — data integrity is a core security requirement. The project documentation mentions `KEYCLOAK_JDBC_PING2.java` checking `connection.getAutoCommit()`, indicating that transaction behavior is a critical aspect of database connections. Explicitly setting isolation levels prevents race conditions and data corruption.

**Acceptance criteria.**
- Server fails to start if the transaction isolation level is not explicitly set for any extra datasource
- Server logs the effective isolation level for each datasource at startup
- Setting isolation level to `READ_UNCOMMITTED` causes startup failure

**Implementation notes.** Configure the isolation level in the `persistence.xml` or via the `db-url` JDBC properties. Use the `KEYCLOAK_JDBC_PING2` protocol to verify the isolation level at runtime.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `connection.getAutoCommit` | standard name | found | no |
| `db-url` | name of the product | found | no |
| `KEYCLOAK_JDBC_PING2.java` | name of the product | found | no |
| `persistence.xml` | standard name | found | no |
| `READ_COMMITTED` | standard name | found | no |
| `READ_UNCOMMITTED` | standard name | not found | no |
| `REPEATABLE_READ` | standard name | found | no |

**Where the search found each name.**

- `connection.getAutoCommit`: source code, model/infinispan/src/main/java/org/keycloak/jgroups/protocol/KEYCLOAK_JDBC_PING2.java, line 161: `boolean isAutocommit = connection.getAutoCommit();`
- `db-url`: documentation, server-configuration.md, line 34: `` The following example shows how the `db-url` value is set in four ``
- `KEYCLOAK_JDBC_PING2.java`: source code, model/infinispan/src/main/java/org/keycloak/jgroups/protocol/KEYCLOAK_JDBC_PING2.java: the file name is the name
- `persistence.xml`: documentation, server-db.md, line 656: `` things - the JPA `persistence.xml` file and {project_name} ``
- `READ_COMMITTED`: documentation, server-db.md, line 510: `` `READ_COMMITTED`, which can lead to deadlocks during high load. ``
- `REPEATABLE_READ`: source code, model/infinispan/src/main/java/org/keycloak/models/cache/infinispan/RealmCacheSession.java, line 93: `* - We had to do it this way because Infinispan REPEATABLE_READ`


---


## Story 2 of 13: KC-FT-002

**Project.** keycloak

**Story.** As a platform engineer, I want to package our identity server as a container image that talks to our production database and includes our custom extensions, so that every deployment starts the same way without extra setup.

**Acceptance criteria of the story.**

1. Database login details must never be stored in plain text inside the image or exposed to people who can read the image.
2. The image must start with the production database already chosen, so operators do not repeat that setup at every container start.
3. The public address of the server must be set correctly for production and must not stay at a local test value.
4. Custom extensions must be added to the image before the server is prepared, so the final image really contains them.
5. Only the files needed to run the server are copied into the final image, which keeps the image small and reduces attack surface.


### R04

**Title.** Multi-stage build to minimize attack surface and exclude build-time secrets

**Description.** The Containerfile MUST utilize a multi-stage build pattern. The first stage (builder) is used to compile extensions and run the `kc.sh build` command. The second stage MUST only copy the necessary runtime artifacts from the builder stage to the final image. Sensitive build-time files, such as source code or temporary credentials used during the build process, MUST NOT be present in the final image layers.

**Rationale.** OWASP ASVS V14.1.1 — minimizing the attack surface by ensuring only required binaries and libraries are present in the production environment reduces the footprint available to an attacker.

**Acceptance criteria.**
- The final image contains no source code or build tools (e.g., compilers, git) used in the builder stage
- Running `docker history` on the final image shows no layers containing sensitive build-time configuration
- The final image size is significantly smaller than the builder image

**Implementation notes.** Follow the pattern shown in the provided Containerfile example: use `FROM ... AS builder` and then `COPY --from=builder` to the final production image.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `--from` | standard name | found | no |
| `kc.sh` | name of the product | found | no |

**Where the search found each name.**

- `--from`: documentation, server-containers.md, line 77: `COPY --from=builder /opt/keycloak/ /opt/keycloak/`
- `kc.sh`: documentation, server-caching.md, line 344: `bin/kc.sh start --features-disabled=persistent-user-sessions ...`


---


## Story 3 of 13: KC-FT-003

**Project.** keycloak

**Story.** As a platform operator, I want to switch on one optional capability of our login server at a chosen version in a prebuilt image, so that all other capabilities we already switched on stay exactly as they are.

**Acceptance criteria of the story.**

1. Only the one requested optional capability changes state, and every other capability keeps the state it had before the change.
2. The capability is turned on at an explicit, reviewed version, so a later upgrade cannot silently change its behaviour.
3. Experimental or preview capabilities are switched on only after a documented review, because they may carry weaker security guarantees.
4. The capability that is switched on is recorded in the build configuration so the running server and the image always match.
5. Capabilities that are not needed stay switched off, which keeps the attack surface of the server small.


### R05

**Title.** Record enabled capabilities in build configuration

**Description.** The state of enabled and disabled providers must be persisted in the server's build configuration. This ensures that the running server and the prebuilt image always match, providing an auditable trail of which capabilities are active.

**Rationale.** The user story requires that the capability that is switched on is recorded in the build configuration. Passage 14 states that build options are persisted into the server image, and the server does not perform additional steps to interpret configuration options at runtime.

**Acceptance criteria.**
- Verify that the build artifact contains a record of all enabled and disabled providers.
- Verify that the running server's active providers match the build configuration record.

**Implementation notes.** Leverage the Quarkus re-augmentation process to persist provider states in the image.

**Names in this requirement.**

The script found no code-like name in this requirement.


### R06

**Title.** Strict validation of tech preview and experimental features

**Description.** Any capability identified as a 'tech preview' or 'experimental' (e.g., those accessible via the 'enable all tech preview features' option in Build.java) MUST be explicitly enabled by name. The system MUST NOT allow a single 'enable-all' flag to be used in production environments without a high-severity audit log entry. Experimental features MUST be treated as having reduced security guarantees and MUST be isolated from core authentication logic where possible.

**Rationale.** OWASP ASVS V1.1.1 — The attack surface must be minimized. Enabling all tech preview features by default or via a single flag exposes the system to unvetted code paths that may contain vulnerabilities.

**Acceptance criteria.**
- The 'enable all tech preview features' option is not available in the production build profile
- Enabling an experimental feature requires an explicit, named flag (e.g., '--feature-name=enabled')
- Audit logs record the activation of any feature identified as 'tech preview' or 'experimental'

**Implementation notes.** Implement a 'feature-gate' pattern where experimental features are wrapped in conditional logic that checks for an explicit 'enabled' status at runtime.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `--feature-name` | not a name | not found | no |
| `Build.java` | name of the product | found | no |

**Where the search found each name.**

- `Build.java`: source code, quarkus/runtime/src/main/java/org/keycloak/quarkus/runtime/cli/command/Build.java: the file name is the name


### R07

**Title.** Minimized Attack Surface via Explicit Provider Management

**Description.** All optional capabilities and providers must be explicitly configured; capabilities not required for the specific deployment must remain in a disabled state.

**Rationale.** The documentation provides mechanisms to enable or disable specific providers using the 'enabled' property (passage 6).

**Acceptance criteria.**
- Verification that all non-essential providers are set to enabled=false in the build configuration.
- Verification that only the intended capability is enabled in the resulting optimized image.

**Implementation notes.** (none)

**Names in this requirement.**

The script found no code-like name in this requirement.


---


## Story 4 of 13: BW-FT-005

**Project.** bitwarden

**Story.** As a developer on the password manager team, I want to write code that saves a user's passwordless login keys and separate code that lets users sign in with them, so that the two features stay clearly apart and easy to maintain.

**Acceptance criteria of the story.**

1. Code that stores a user's login keys in their vault is clearly separated from code that signs users in to the service itself.
2. A reader can tell from the name of any class or type which of the two roles it belongs to.
3. The old second step login method is kept distinct from the new passwordless sign-in feature in the code.
4. The name of the stored item is the same in every part of the code and does not change with the way the feature is advertised.
5. New code follows the agreed team rules for naming, so later changes do not mix up the two kinds of work.


### R08

**Title.** Cryptographic separation of MasterPasswordAuthenticationData and Passkey derivation

**Description.** The system MUST maintain a strict logical and cryptographic separation between the legacy authentication flow using `MasterPasswordAuthenticationData` and the new passwordless flow. For passwordless flows leveraging the `prf` extension, the client MUST derive a unique 32-byte value from the WebAuthn assertion using the provided salt. This derived key MUST NOT be used for the `serverAuthorizationMasterKeyHash` calculation, which is reserved for master password-based authentication.

**Rationale.** OWASP ASVS V2.1.1 — Authentication mechanisms must be distinct. Mixing the derivation logic of `MasterPasswordAuthenticationData` with passkey-derived keys could lead to cross-protocol attacks where a weakness in one derivation path compromises the other.

**Acceptance criteria.**
- The key derivation path for `MasterPasswordAuthenticationData` uses PBKDF2-SHA256 with 600,000 iterations and is distinct from the `prf` extension output
- A passkey-derived key cannot be used to satisfy the `serverAuthorizationMasterKeyHash` requirement
- The `prf` extension salt is unique per user/credential and is not reused for master password salts

**Implementation notes.** Ensure that the `MasterPasswordAuthenticationData` object is only instantiated during password-based flows and that the `prf` extension logic is encapsulated within the WebAuthn/Passkey handler.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `MasterPasswordAuthenticationData` | name of the product | found | no |
| `prf` | standard name | found | no |
| `serverAuthorizationMasterKeyHash` | name of the product | found | no |

**Where the search found each name.**

- `MasterPasswordAuthenticationData`: documentation, architecture/crypto-guide.md, line 174: `[MasterPasswordAuthenticationData](https://github.com/bitwarden/sdk-internal/blob/c60a5d794732d2c0fc203feb21ce5851d5325fe1/crates/bitwarden-core/src/key_manage…`
- `prf`: documentation, deep-dives/passkeys/implementations/relying-party/prf.md, line 11: `` Passkeys inherently provide the mechanism for authentication. The `prf` extension introduced in the ``
- `serverAuthorizationMasterKeyHash`: documentation, architecture/crypto-guide.md, line 176: `serverAuthorizationMasterKeyHash, the KDF settings and salt used. The cryptography is the same as`


### R09

**Title.** Naming convention for FIDO2 Credential storage

**Description.** When implementing code for storing credentials in the vault (Provider code), the term 'Fido2' and 'Credential' must be used.

**Rationale.** The documentation states that when working with Provider code (storing a credential in the vault), use Fido2, and use the term Credential (and not Passkey) when referring to a FIDO2 Credential in code (passage 1).

**Acceptance criteria.**
- Code responsible for vault storage uses 'Fido2' and 'Credential' in class and type names.

**Implementation notes.** Examples provided in documentation include Fido2Credential and Fido2Client.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `Fido2Client` | name of the product | found | no |
| `Fido2Credential` | name of the product | found | no |

**Where the search found each name.**

- `Fido2Client`: documentation, deep-dives/passkeys/naming-convention.md, line 16: `` - Example: `Fido2Credential`, `Fido2Client`. ``
- `Fido2Credential`: documentation, deep-dives/passkeys/naming-convention.md, line 16: `` - Example: `Fido2Credential`, `Fido2Client`. ``


---


## Story 5 of 13: MT-FT-006

**Project.** mastodon

**Story.** As a server administrator, I want to turn on advanced text lookup for our community's posts, so that members can find their own content while strangers cannot be hunted down through it.

**Acceptance criteria of the story.**

1. Only people who are signed in can use the post lookup, and anonymous visitors get no results from it.
2. A member can only find posts that they wrote, saved, liked or were mentioned in, never arbitrary posts from the whole server.
3. Nobody can search the whole stored collection for charged words in order to track down and target the authors.
4. Queries that combine several filters behave predictably, and a member cannot widen results beyond what the combination allows.
5. When someone enters the complete web address of a post or account hosted elsewhere, our server handles it safely.


### R10

**Title.** Secure handling of remote URL lookups in search

**Description.** When a user enters a complete web address of a post or account hosted on a remote instance, the server MUST validate the URL against a strict allow-list of trusted domains or the instance's blocklist/allowlist. The server MUST NOT fetch arbitrary URLs from untrusted domains. The fetched content MUST be treated as untrusted input and sanitized before being displayed. The server MUST enforce rate limiting on remote URL lookups to prevent SSRF and DoS attacks.

**Rationale.** OWASP ASVS V5.4.1 — Server-side request forgery (SSRF) is a critical vulnerability when fetching remote content. The documentation states 'Searching for a remote post or account's full URL will cause the server to fetch it if it is not already in the database.' Without proper validation, this could be exploited for SSRF or to bypass domain blocking.

**Acceptance criteria.**
- A search query with a URL from a blocked domain returns no results and does not fetch the URL
- A search query with a URL from an untrusted domain is rejected or fetched only if the domain is in the allowlist
- Remote URL lookups are rate-limited to prevent DoS (e.g., max 10 per minute per user)
- Fetched remote content is sanitized and does not execute scripts or load external resources
- The server does not leak internal IP addresses or network topology in error messages for failed remote lookups

**Implementation notes.** Validate the URL's domain against the instance's blocklist/allowlist before fetching. Use a dedicated HTTP client with strict timeouts and no redirects to untrusted domains. Sanitize all fetched content using the same sanitization pipeline as other user-generated content. Log all remote URL lookups for audit.

**Names in this requirement.**

The script found no code-like name in this requirement.


### R11

**Title.** Exclude unlisted posts from search index

**Description.** Posts marked as 'Quiet Public' (unlisted) MUST NOT be included in the full-text search index. The documentation states: 'Your post will not appear in search results, even if your account has opted-in to full text search.' The indexing pipeline MUST check the post's visibility level and exclude unlisted posts from the Elasticsearch index. This ensures that users who choose a lower visibility level are not exposed via search.

**Rationale.** OWASP ASVS V8.3.1 — Data protection requires that data with lower visibility levels is not exposed through other channels. The documentation explicitly states that unlisted posts should not appear in search results. Failing to exclude them violates user privacy expectations and the platform's privacy controls.

**Acceptance criteria.**
- A post marked as 'unlisted' is not returned in any search query
- The Elasticsearch index does not contain documents for unlisted posts
- Changing a post's visibility to 'unlisted' removes it from the search index within a reasonable time frame

**Implementation notes.** Update the search indexing job to filter out posts with `visibility = 'unlisted'`. Ensure that when a post's visibility is changed, the search index is updated to reflect the change.

**Names in this requirement.**

The script found no code-like name in this requirement.


### R12

**Title.** Secure handling of remote URL lookups in search

**Description.** When a user enters a complete web address of a post or account hosted on another instance, the server MUST validate the URL against a strict allowlist of trusted domains or perform SSRF-safe fetching. The server MUST NOT follow redirects to internal IP addresses or private network ranges. The fetched content MUST be treated as untrusted input and sanitized before being stored or displayed. This ensures 'our server handles it safely' when fetching remote content.

**Rationale.** OWASP ASVS V5.4.1 — Server-side request forgery (SSRF) is a critical vulnerability when fetching external URLs. Allowing arbitrary URL lookups without validation can expose internal services or leak sensitive data.

**Acceptance criteria.**
- Searching for `http://192.168.1.1/status/123` is rejected or fails safely without exposing internal errors
- Searching for a valid remote URL fetches the content but sanitizes HTML and scripts before storage
- Redirects to internal IPs (e.g., 10.0.0.0/8) are blocked during the fetch process

**Implementation notes.** Use a dedicated HTTP client with SSRF protection (e.g., `Faraday` with a custom resolver that blocks private IP ranges). Validate the final URL after redirects. Sanitize fetched HTML using `Loofah` or similar library before storing in the database.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `Faraday` | standard name | found | no |
| `http://192.168.1.1/status/123` | not a name | not found | no |
| `Loofah` | standard name | not found | no |

**Where the search found each name.**

- `Faraday`: source code, app/lib/admin/metrics/dimension/software_versions_dimension.rb, line 68: `rescue Faraday::ConnectionFailed, Elasticsearch::Transport::Transport::Error`


### R13

**Title.** Access Control for Full-Text Search

**Description.** Full-text search must only be accessible to logged-in users. Anonymous visitors must not receive any search results.

**Rationale.** The documentation states that Mastodon's full-text search allows logged-in users to find results (passage 6).

**Acceptance criteria.**
- A user without an active session cannot perform a full-text search.
- An anonymous visitor attempting to access search functionality receives no results.

**Implementation notes.** (none)

**Names in this requirement.**

The script found no code-like name in this requirement.


---


## Story 6 of 13: BW-FT-002

**Project.** bitwarden

**Story.** As a security engineer, I want to review how our password manager's browser add-on handles passkey sign-ins on web pages, so that untrusted page code cannot reach the stored credentials.

**Acceptance criteria of the story.**

1. Code running inside a web page must only talk to the add-on through a narrow, controlled path and never touch stored credentials directly.
2. Every passkey request from a page must be checked and handled by one trusted component that runs inside the add-on.
3. Stored credentials must be read only by the component that signs passkey challenges, and only after the user has been asked.
4. Requests that the add-on does not handle must pass safely to the browser's own passkey support without being changed.
5. The design must support only the features it needs, so it carries no extra protocol code that could widen the attack surface.


### R14

**Title.** Secure key derivation using the prf client extension

**Description.** When using passkeys for account decryption, the client MUST utilize the `prf` client extension to derive a cryptographically secure key. The `prf` extension MUST be used to generate a secret that is unique to each credential. This secret MUST be hashed with a salt provided by the relying party to produce a 32-byte value. This value MUST be used to encrypt/decrypt the user's symmetric key, ensuring that the decryption capability is tied to the possession of the passkey and is not accessible via the master password alone if configured for passkey-only decryption.

**Rationale.** OWASP ASVS V6.2.1 — Cryptographic keys must be derived using strong, industry-standard algorithms. Using the `prf` extension ensures that the decryption key is cryptographically bound to the WebAuthn assertion, preventing attackers from using a stolen master password to decrypt data if the user has enforced passkey-based decryption.

**Acceptance criteria.**
- The 32-byte value produced by the `prf` extension is used as the basis for symmetric key derivation
- The salt used in the hashing process is provided by the Bitwarden relying party and is not user-controlled
- Decryption fails if the `prf` output does not match the expected derivation path

**Implementation notes.** Implement the `prf` extension logic according to the W3C WebAuthn specification. Ensure the salt is handled as sensitive metadata.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `prf` | standard name | found | no |

**Where the search found each name.**

- `prf`: documentation, deep-dives/passkeys/implementations/relying-party/prf.md, line 11: `` Passkeys inherently provide the mechanism for authentication. The `prf` extension introduced in the ``


### R15

**Title.** Isolate page code from stored credentials via controlled messaging

**Description.** Code running inside a web page must communicate with the browser extension only through a defined messenger interface (Page Script to Content Script to Background Script). The page script must not have direct access to the Vault or the FIDO2 Authenticator components within the extension.

**Rationale.** The documentation states that the architecture involves a 'Page Script' communicating with a 'Content Script' which then communicates with the 'Background Script' (passage 3). This separation ensures that untrusted page code cannot directly access the 'Vault' or 'FIDO2 Authenticator' components located in the Extension context (passage 3).

**Acceptance criteria.**
- Verify that the Page Script does not contain direct references to the Vault database or FIDO2 Authenticator.
- Verify that all communication from the Page Script to the Extension goes through the Content Script messenger.
- Verify that the Content Script acts as a proxy and does not expose raw vault data to the Page Script.

**Implementation notes.** Ensure the Content Script validates the origin of messages from the Page Script before forwarding them to the Background Script. The Background Script should be the only component with access to the Vault.

**Names in this requirement.**

The script found no code-like name in this requirement.


---


## Story 7 of 13: BW-FT-006

**Project.** bitwarden

**Story.** As a backend developer, I want to add permission checks to a new feature that lets team members work on shared items, so that each person can only do the actions they are allowed to do on each item.

**Acceptance criteria of the story.**

1. Every action on a shared item is allowed only after a decision that considers the person, the item, and the wanted action.
2. The rules that allow or deny actions live in separate, focused pieces of code that the owning team can maintain on its own.
3. Access is granted if at least one rule approves the action, and it is denied when no rule approves it.
4. Reading many items at once does not skip the permission rules or quietly copy them into places where they can drift apart.
5. Permission checks that run once for each item in a list do not cause slow or excessive database work.


### R16

**Title.** Mandatory IAuthorizationHandler implementation for shared item actions

**Description.** All endpoints modifying or accessing shared items MUST utilize the ASP.NET Core resource-based authorization pattern by implementing specific IAuthorizationHandler classes. The authorization logic MUST be separated from the controller/service layer and encapsulated within these handlers. The system MUST NOT rely on inline permission checks or direct database queries for authorization decisions within the request pipeline. Each handler MUST explicitly define the resource (shared item) and the operation (action) being evaluated.

**Rationale.** OWASP ASVS V4.1.1 — Access control logic must be centralized and consistent. The project documentation (0022-server-authorization.md) explicitly mandates the use of IAuthorizationHandler to separate authorization logic from other concerns, preventing logic drift and ensuring maintainability by the owning team.

**Acceptance criteria.**
- Code review confirms no direct permission checks (e.g., if (user.Role == 'Admin')) exist in Controllers or Services for shared item endpoints
- Each shared item endpoint invokes IAuthorizationService.AuthorizeAsync with a specific resource and operation
- IAuthorizationHandler implementations are unit-tested in isolation from the HTTP pipeline

**Implementation notes.** Create a dedicated namespace for SharedItemAuthorizationHandlers. Ensure each handler is registered in the DI container. Use the AuthorizeOrThrowAsync extension method to enforce the 'deny by default' pattern where a failed check results in a 404/403 response.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `0022-server-authorization.md` | name of the product | found | no |
| `ASP.NET` | standard name | found | yes |
| `AuthorizeAsync` | standard name | found | no |
| `AuthorizeOrThrowAsync` | name of the product | found | no |
| `IAuthorizationHandler` | standard name | found | no |
| `IAuthorizationService` | standard name | found | no |
| `IAuthorizationService.AuthorizeAsync` | standard name | not found | no |
| `server-authorization.md` | name of the product | found | no |
| `SharedItemAuthorizationHandlers` | name of the product | not found | no |
| `user.Role` | not a name | not found | no |

**Where the search found each name.**

- `0022-server-authorization.md`: documentation, deep-dives/authorization.md, line 245: `[adr]: ../adr/0022-server-authorization.md`
- `ASP.NET`: documentation, architecture/0022-server-authorization.md, line 72: `### ASP.NET Core resource-based authorization`
- `AuthorizeAsync`: documentation, deep-dives/authorization.md, line 73: `var authorizationResult = await _authorizationService.AuthorizeAsync(User, resource, operation);`
- `AuthorizeOrThrowAsync`: documentation, deep-dives/authorization.md, line 80: `` We provide an extension method, `AuthorizeOrThrowAsync`, which encapsulates this pattern of throwing ``
- `IAuthorizationHandler`: documentation, architecture/0022-server-authorization.md, line 80: `` To define authorization logic, developers implement one or more `IAuthorizationHandler` classes for ``
- `IAuthorizationService`: documentation, architecture/0022-server-authorization.md, line 83: `` Authorization checks are handled by the default implementation of `IAuthorizationService`, which ``
- `server-authorization.md`: documentation, deep-dives/authorization.md, line 245: `[adr]: ../adr/0022-server-authorization.md`


### R17

**Title.** Enforcement of authorization via AuthorizeOrThrowAsync

**Description.** To prevent accidental bypass of permission checks, all endpoints accessing shared items MUST use the `AuthorizeOrThrowAsync` extension method. If the `authorizationResult.Succeeded` property is false, the system MUST throw a `NotFoundException`. This ensures that unauthorized access attempts do not leak information about the existence of a resource by returning a 403 Forbidden instead of a 404 Not Found.

**Rationale.** OWASP ASVS V4.3.2 — Unauthorized access attempts should not reveal the existence of resources. Using `AuthorizeOrThrowAsync` to throw a `NotFoundException` provides a consistent way to fail-closed and prevents resource enumeration.

**Acceptance criteria.**
- When `_authorizationService.AuthorizeAsync` returns failure, `AuthorizeOrThrowAsync` successfully throws a `NotFoundException`
- API responses for unauthorized shared item access return HTTP 404 instead of HTTP 403
- Code reviews confirm `AuthorizeOrThrowAsync` is used for all shared item CRUD operations

**Implementation notes.** Ensure the global exception handler is configured to map `NotFoundException` to a standard HTTP 404 response.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `_authorizationService.AuthorizeAsync` | standard name | found | no |
| `authorizationResult.Succeeded` | standard name | found | no |
| `AuthorizeOrThrowAsync` | name of the product | found | no |
| `NotFoundException` | name of the product | found | no |

**Where the search found each name.**

- `_authorizationService.AuthorizeAsync`: documentation, deep-dives/authorization.md, line 73: `var authorizationResult = await _authorizationService.AuthorizeAsync(User, resource, operation);`
- `authorizationResult.Succeeded`: documentation, deep-dives/authorization.md, line 74: `if (!authorizationResult.Succeeded)`
- `AuthorizeOrThrowAsync`: documentation, deep-dives/authorization.md, line 80: `` We provide an extension method, `AuthorizeOrThrowAsync`, which encapsulates this pattern of throwing ``
- `NotFoundException`: documentation, deep-dives/authorization.md, line 76: `throw new NotFoundException();`


---


## Story 8 of 13: BW-FT-004

**Project.** bitwarden

**Story.** As a backend developer, I want to find the recorded design decision on how the server authorizes requests, so that my new work follows the agreed approach.

**Acceptance criteria of the story.**

1. The developer can locate the written design decision about server authorization from the guide that explains how permissions are checked.
2. The developer can find outside reference material on authorization that depends on the specific resource being accessed.
3. The design decision is kept in a separate place from the guide, and the guide points to it.
4. New server work follows the recorded decision, so permission checks stay consistent across the product.


### R18

**Title.** Resource-based authorization documentation

**Description.** The authorization documentation must include reference material explaining authorization logic that depends on the specific resource being accessed.

**Rationale.** The documentation describes resource-based authorization as making decisions based on the resource being accessed, the user, and the operations (passage 6).

**Acceptance criteria.**
- The documentation provides information or references regarding authorization logic tied to specific resources.

**Implementation notes.** (none)

**Names in this requirement.**

The script found no code-like name in this requirement.


---


## Story 9 of 13: MT-FT-003

**Project.** mastodon

**Story.** As an administrator, I want to store my server's uploaded media in an external cloud storage bucket with a dedicated service account, so that media stays available to visitors without exposing more data than needed.

**Acceptance criteria of the story.**

1. Visitors can fetch a single media file if they know its address, but nobody can browse or enumerate the bucket contents.
2. The service account used by the server gets only the rights it needs for the bucket, and no rights on other resources.
3. Buckets created long ago are checked for old public-access settings that could override the new rules.
4. Large media uploads from the server complete reliably without failed or partial transfers.
5. Access rules for public visitors and for the server account are kept separate and are easy to review.


### R19

**Title.** S3_MULTIPART_THRESHOLD and S3_RETRY_LIMIT for reliability

**Description.** The S3_MULTIPART_THRESHOLD MUST be set to a value that ensures large files are uploaded in parts, improving reliability and allowing for resumable uploads. The S3_RETRY_LIMIT MUST be set to a reasonable value (e.g., 3-5) to handle transient network errors without causing excessive load or data corruption. The server MUST log any failed uploads and provide a mechanism for administrators to retry or clean up partial uploads. This ensures that large media uploads complete reliably, as required by the acceptance criteria.

**Rationale.** OWASP ASVS V7.1.1 — Error handling and logging. The documentation specifies S3_MULTIPART_THRESHOLD and S3_RETRY_LIMIT. Without proper multipart handling, large uploads may fail, leading to data loss or incomplete media. Without proper retry logic, transient errors may cause unnecessary failures.

**Acceptance criteria.**
- Files larger than S3_MULTIPART_THRESHOLD are uploaded using multipart upload
- The server retries failed uploads up to S3_RETRY_LIMIT times
- Failed uploads are logged with sufficient detail for debugging
- Partial uploads are cleaned up after a certain period to prevent storage bloat

**Implementation notes.** Set S3_MULTIPART_THRESHOLD to a value appropriate for the expected media file sizes (e.g., 100MB). Set S3_RETRY_LIMIT to 3. Implement a background job to clean up incomplete multipart uploads after 24 hours.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `S3_MULTIPART_THRESHOLD` | name of the product | found | no |
| `S3_RETRY_LIMIT` | name of the product | found | no |

**Where the search found each name.**

- `S3_MULTIPART_THRESHOLD`: documentation, admin_config.md, line 854: `` #### `S3_MULTIPART_THRESHOLD` ``
- `S3_RETRY_LIMIT`: documentation, admin_config.md, line 846: `` #### `S3_RETRY_LIMIT` ``


### R20

**Title.** Principle of least privilege for service account

**Description.** The service account used by Mastodon must be granted only the specific permissions required for its operations (read, write, and delete) and must not have access to other resources.

**Rationale.** The documentation states that for MinIO, an account specific to Mastodon should have a policy allowing 's3:\*' on the specific bucket resource (passage 4). For Wasabi, a 'mastodon-readwrite' policy should grant read and write access to the bucket (passage 5). For Scaleway, an IAM policy should allow reading, writing, and deleting objects in the specific project (passage 7).

**Acceptance criteria.**
- The service account can perform write, delete, and permission-modification operations on the bucket (passage 2).
- The service account cannot access resources outside of the designated bucket/project.

**Implementation notes.** (none)

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `mastodon-readwrite` | not a name | found | no |
| `MinIO` | standard name | found | no |

**Where the search found each name.**

- `mastodon-readwrite`: documentation, admin_optional_object_storage.md, line 275: `` Create a new `mastodon-readwrite` policy (see above): ``
- `MinIO`: documentation, admin_optional_object_storage.md, line 218: `### MinIO`


### R21

**Title.** S3_PERMISSION configuration for ACL-less backends

**Description.** When using a storage backend that does not support ACLs (such as Cloudflare R2), the S3_PERMISSION environment variable MUST be set to an empty string to prevent the application from attempting to set ACLs, which would cause errors. However, because ACLs are not supported, the system MUST implement an alternative mechanism to restrict access to media from suspended users, such as server-side validation of user status before serving the file or using signed URLs with short TTLs. The documentation warns that without ACLs, media from suspended users remains accessible; this requirement mandates a compensating control.

**Rationale.** OWASP ASVS V4.2.1 — Access Control for Data. The documentation explicitly warns: 'Without support for ACLs, media files from temporarily-suspended users will remain accessible.' This is a critical data protection gap. Setting S3_PERMISSION to empty is a configuration requirement, but the security requirement is to ensure that suspended users' data is not publicly accessible despite the lack of ACLs.

**Acceptance criteria.**
- If S3_PERMISSION is empty, the server does not attempt to set ACLs on upload
- A request for a media file belonging to a suspended user returns 403 or 404, even if the file exists in the bucket
- The configuration S3_PERMISSION is documented in the deployment guide as a required setting for R2

**Implementation notes.** Implement a middleware or controller check that verifies the user's status before serving any media file. If the user is suspended, return a 403 Forbidden. This compensates for the lack of bucket-level ACLs.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `S3_PERMISSION` | name of the product | found | no |

**Where the search found each name.**

- `S3_PERMISSION`: documentation, admin_config.md, line 856: `` #### `S3_PERMISSION` ``


### R22

**Title.** Restrict anonymous bucket access to single object retrieval

**Description.** The external object storage bucket must be configured to allow anonymous read access only for retrieving specific objects (e.g., s3:GetObject) and must explicitly deny or not grant permissions for listing bucket contents (e.g., s3:ListBucket).

**Rationale.** The documentation states that for MinIO, a custom policy should allow read-only access to objects without allowing listing them (passage 4). For Wasabi, the policy should allow objects to be anonymously readable but not listable (passage 5). For DigitalOcean Spaces, file listing must be restricted (passage 6). This prevents enumeration of media files.

**Acceptance criteria.**
- An anonymous HTTP GET request to a known media file URL returns the file content.
- An anonymous HTTP GET request to the bucket root or a listing endpoint returns a 403 Forbidden or 404 Not Found error.
- The bucket policy does not contain 's3:ListBucket' or equivalent actions for the anonymous principal.

**Implementation notes.** Configure the bucket policy to grant 's3:GetObject' to the anonymous principal ('\*') but exclude 's3:ListBucket'. Ensure legacy ACLs that might grant broader access are disabled or overridden by the policy.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `DigitalOcean` | standard name | found | no |
| `GetObject` | standard name | found | no |
| `ListBucket` | standard name | not found | no |
| `MinIO` | standard name | found | no |

**Where the search found each name.**

- `DigitalOcean`: documentation, admin_optional_object_storage.md, line 350: `### DigitalOcean Spaces`
- `GetObject`: documentation, admin_optional_object_storage.md, line 237: `"s3:GetObject"`
- `MinIO`: documentation, admin_optional_object_storage.md, line 218: `### MinIO`


---


## Story 10 of 13: KC-FT-006

**Project.** keycloak

**Story.** As a platform engineer, I want our web application to sign its outgoing sign-on messages with credentials held in a protected store, so that partner systems can trust the messages came from us.

**Acceptance criteria of the story.**

1. The location of the protected store is given in exactly one clear way, and the setup does not work if no location is given.
2. The protected store is always locked with a secret phrase that is supplied, and that phrase is never left out or empty.
3. The secret signing material inside the store has its own separate secret phrase, because the store phrase alone does not unlock it.
4. Each signing item inside the store is chosen by the short name that points to it, so the right item is always used.
5. Secret phrases used to open the store are kept out of places that many people can read or copy.


### R23

**Title.** Key selection via alias

**Description.** The system must select specific keys and certificates from the KeyStore using an alias.

**Rationale.** The documentation states that the PrivateKey and Certificate elements define an alias that points to the key or cert within the keystore (passage 1).

**Acceptance criteria.**
- The configuration uses an alias attribute to reference the PrivateKey.
- The configuration uses an alias attribute to reference the Certificate.

**Implementation notes.** (none)

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `KeyStore` | name of the product | found | no |
| `PrivateKey` | name of the product | found | no |

**Where the search found each name.**

- `KeyStore`: documentation, partials-idp_keys_subelement.md, line 47: `<KeyStore resource="/WEB-INF/keystore.jks" password="store123">`
- `PrivateKey`: documentation, partials-keystore_element.md, line 11: `<PrivateKey alias="myPrivate" password="test123"/>`


---


## Story 11 of 13: BW-FT-003

**Project.** bitwarden

**Story.** As a client app developer, I want to store and use the credentials the server returns after a successful login, so that the user stays signed in and later requests are authorized.

**Acceptance criteria of the story.**

1. The signed identity data from the server is used to build the profile of the signed-in user in the app.
2. The credential that proves identity on later server requests is kept only in the app's managed account data.
3. The longer-lived credential is kept so the app can get a new proof of identity without asking the user to log in again.
4. Credentials are never written to logs, shared with other accounts or kept outside the place the app designates for them.
5. Identity claims received from the server are trusted only after the app checks that the response is genuine.


### R24

**Title.** Verification of server identity responses

**Description.** The application must verify the authenticity and integrity of the server response before trusting identity claims.

**Rationale.** The user story requires that identity claims received from the server are trusted only after the app checks that the response is genuine.

**Acceptance criteria.**
- The application performs a check to ensure the response is genuine before processing claims.
- Invalid or tampered responses are rejected and not used to build the user profile.

**Implementation notes.** (none)

**Names in this requirement.**

The script found no code-like name in this requirement.


### R25

**Title.** Secure storage and usage of authentication tokens

**Description.** The application must store the JWT access_token and refresh_token in the AccountTokens in state for use on subsequent API requests. The claims from the access_token must be used to initialize the user's AccountProfile in state.

**Rationale.** The documentation states that the response contains a JWT access_token containing user claims and a refresh_token, and that the access_token and refresh_token are stored on the AccountTokens in state, while access_token claims initialize the AccountProfile in state (passage 12).

**Acceptance criteria.**
- The access_token is stored in AccountTokens in state.
- The refresh_token is stored in AccountTokens in state.
- The user's AccountProfile in state is initialized using claims from the access_token.
- Subsequent API requests use the stored tokens for authentication.

**Implementation notes.** (none)

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `access_token` | standard name | found | no |
| `AccountProfile` | name of the product | found | no |
| `AccountTokens` | name of the product | found | no |
| `refresh_token` | standard name | found | no |

**Where the search found each name.**

- `access_token`: documentation, deep-dives/authentication/index.md, line 132: `` | User | Used for individual users to perform actions using their own API token. In this case, the user’s claims are added to the `access_token` as if the user… ``
- `AccountProfile`: documentation, deep-dives/authentication/index.md, line 251: `` The claims on the `access_token` are used to initialize the user's `AccountProfile` in state, and ``
- `AccountTokens`: documentation, deep-dives/authentication/index.md, line 252: `` the `access_token` and `refresh_token` are stored on the `AccountTokens` in state for use on ``
- `refresh_token`: documentation, deep-dives/authentication/index.md, line 248: `` subsequent API requests to authenticate the user, as well as a `refresh_token` that can be used to ``


### R26

**Title.** Secure handling of longer-lived credentials for session refresh

**Description.** The longer-lived credential (refresh token) MUST be stored with the same security controls as the access token, in the app's managed account data. The client MUST NOT store the refresh token in a location that is accessible to other processes or applications. When the client uses the refresh token to obtain a new access token, it MUST send the request over a secure channel (TLS) and MUST validate the response using the same schema validation as the initial login. The refresh token MUST be invalidated on the server side if the user changes their master password or 2FA settings.

**Rationale.** OWASP ASVS V3.2.1 — Session tokens must be managed securely. The refresh token is a high-value target for attackers because it allows long-term access to the user's account. Proper storage and validation of the refresh token and its responses are critical to prevent account takeover.

**Acceptance criteria.**
- The refresh token is stored in the same secure storage as the access token
- The client validates the `UserDecryptionOptions` in the refresh token response using the same schema as the initial login
- If the user changes their master password, the client is forced to re-authenticate and the old refresh token is rejected by the server

**Implementation notes.** Ensure the refresh token is stored in the secure storage with the same access controls as the access token. Implement a secure token refresh flow that handles errors gracefully without exposing token details in error messages.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `UserDecryptionOptions` | name of the product | found | no |

**Where the search found each name.**

- `UserDecryptionOptions`: documentation, deep-dives/authentication/index.md, line 221: `` | `UserDecryptionOptions` | The ways that the user has available to them to decrypt their symmetric key. See [User Decryption Options](#appendix-userdecryption… ``


---


## Story 12 of 13: MT-FT-005

**Project.** mastodon

**Story.** As a developer of a federated social server, I want to handle incoming notices that a local user has been cut off by a remote account, so that the local user is protected from that account's profile, posts and mentions.

**Acceptance criteria of the story.**

1. Incoming cut-off notices are acted on only when the targeted account belongs to the local domain, and are ignored in every other case.
2. The sender of each notice is verified as its real origin before anything changes in what a local user can see.
3. After a notice is processed, the remote account's public pages and messages are no longer visible to the affected local user.
4. The affected local user cannot mention the remote account once the cut-off is recorded, and attempts to do so are refused.
5. Outgoing notices are sent to a remote account when a local user cuts off that remote user, in the agreed federation message format.


### R27

**Title.** Enforcement of remote block visibility and mentions

**Description.** When a Block activity is processed, the system must hide the remote actor's profile and posts from the local user and disallow mentions of that actor by the local user.

**Rationale.** Mastodon interprets a Block activity where the object is an actor on the local domain as a signal to hide the actor's profile and posts from the local user, as well as disallowing mentions of that actor by that local user (passage 4).

**Acceptance criteria.**
- The remote actor's profile is not visible to the local user.
- The remote actor's posts are not visible to the local user.
- Attempts by the local user to mention the remote actor are refused.

**Implementation notes.** (none)

**Names in this requirement.**

The script found no code-like name in this requirement.


### R28

**Title.** Verification of remote Block activity origin

**Description.** The system must verify the signature of incoming Block activities to ensure they originate from the claimed sender before processing.

**Rationale.** The sender of each notice must be verified as its real origin before any changes are made to local user visibility (User Story).

**Acceptance criteria.**
- Incoming Block activities without a valid signature are rejected.
- The system identifies the true actor/sender via signature verification.

**Implementation notes.** (none)

**Names in this requirement.**

The script found no code-like name in this requirement.


---


## Story 13 of 13: KC-FT-001

**Project.** keycloak

**Story.** As a platform administrator, I want to register our Apache-hosted web application as a client of the identity provider and send each user's team memberships to it, so that the application can decide who may see which pages.

**Acceptance criteria of the story.**

1. Login responses to the web application are accepted only from the addresses that the application is expected to use.
2. Sign-in messages are sent in the way the identity provider requires for this client, and the client settings are saved.
3. Command-line and non-browser clients can complete sign-in, and only through the response address meant for them.
4. The web application receives the membership information of each signed-in user, because the identity provider does not send it unless told to.
5. The membership information reaches the application under one agreed attribute name, set up only for this client.


### R29

**Title.** Enforce POST binding for SAML responses

**Description.** The SAML client configuration must have 'Force POST Binding' enabled to ensure that sign-in messages are sent via HTTP POST, as required by the identity provider for this client type.

**Rationale.** The user story states that sign-in messages must be sent in the way the identity provider requires. Passage 11 explicitly instructs to ensure 'Force POST Binding' is On for the Mellon SP client.

**Acceptance criteria.**
- The 'Force POST Binding' setting is enabled for the client.
- SAML responses are transmitted using the HTTP POST binding method.

**Implementation notes.** In the Keycloak Admin Console, navigate to the client settings and toggle 'Force POST Binding' to On.

**Names in this requirement.**

The script found no code-like name in this requirement.


### R30

**Title.** Secure Group attribute mapping via Group list Mapper

**Description.** To support group-based access, the IdP MUST be configured to supply user memberships using a \*\*Group list\*\* Mapper. The mapper MUST be configured with a specific SAML attribute name (e.g., `groups`) to ensure the application receives membership data in a predictable format. The mapping MUST only be enabled for the specific client requiring it to prevent unnecessary PII leakage to other clients.

**Rationale.** OWASP ASVS V4.1.1 — Authorization decisions must be based on verified attributes. By using a dedicated \*\*Group list\*\* mapper, the system ensures that group information is explicitly requested and formatted correctly for the Service Provider.

**Acceptance criteria.**
- The SAML assertion contains the attribute name defined in the \*\*Group list\*\* mapper (e.g., 'groups')
- The attribute value contains the correct list of user group memberships
- Groups are not sent to clients that do not have a \*\*Group list\*\* mapper configured

**Implementation notes.** When configuring the mapper, ensure the 'Name' is set to `group list` and the SAML attribute name is set to `groups` as per the documented procedure.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `groups` | not a name | found | no |

**Where the search found each name.**

- `groups`: documentation, mod-auth-mellon.md, line 355: `does not supply the user’s groups unless the IdP is configured to supply`

