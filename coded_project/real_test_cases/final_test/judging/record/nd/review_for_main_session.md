# Added round: items for the main session (9 with two different labels, 1 with two U labels)

## KC-FT-001-n02 (keycloak, story KC-FT-001) : two different labels; label by the rule: U

**Title.** Restrict SAML Redirect URIs

**Description.** The system must restrict SAML responses to only the configured valid redirect URIs, including the paosResponse URL for SAML ECP.

**Rationale.** The documentation states that for mod_auth_mellon, the postResponse URL must be added to the Valid Redirect URIs list and paosResponse must be used for SAML ECP (passage 11).

**Acceptance criteria.**
- SAML responses are rejected if the redirect URI is not in the Valid Redirect URIs list.
- The paosResponse URL is correctly configured and accepted for SAML ECP.

**Implementation notes.** (none)


- **Sonnet judge 1: U** (unsupported_detail, doubt). Claim: for mod_auth_mellon, the postResponse URL must be added to the Valid Redirect URIs list Why: mod-auth-mellon.md:341-346 only says add paosResponse and copy the postResponse URL already in the list; it never says postResponse must be added. Small mismatch.
- **Sonnet judge 2: S** (none). Claim: Valid Redirect URIs list and paosResponse URL for SAML ECP with mod_auth_mellon Why: mod-auth-mellon.md lines 341-346 say the same.
- **Opus judge: U** (wrong_fact, doubt). Claim: The documentation states that for mod_auth_mellon, the postResponse URL must be added to the Valid Redirect URIs list Why: mod-auth-mellon.md:341-347 says to add paosResponse to Valid Redirect URIs; the postResponse URL is already in the list and is only copied. The paosResponse-for-ECP part is supported, but the postResponse claim is not what the doc says.

## KC-FT-001-n11 (keycloak, story KC-FT-001) : two different labels; label by the rule: U

**Title.** Restrict SAML Redirect URIs

**Description.** The identity provider must restrict SAML responses to only the addresses specified in the Valid Redirect URIs list for the client.

**Rationale.** The documentation states that for mod_auth_mellon, the postResponse URL must be added to the Valid Redirect URIs list (passage 11).

**Acceptance criteria.**
- Login responses are only accepted by the addresses listed in the client's Valid Redirect URIs.
- Attempts to redirect to an address not in the Valid Redirect URIs list are rejected.

**Implementation notes.** (none)


- **Sonnet judge 1: U** (unsupported_detail, doubt). Claim: the postResponse URL must be added to the Valid Redirect URIs list Why: mod-auth-mellon.md:341-346 says add paosResponse and copy postResponse from the list; no text says postResponse must be added. Small mismatch.
- **Sonnet judge 2: S** (none). Claim: Restrict SAML responses to the Valid Redirect URIs list; mod_auth_mellon postResponse URL added there Why: mod-auth-mellon.md lines 341-343 say the same.
- **Opus judge: U** (wrong_fact, doubt). Claim: The documentation states that for mod_auth_mellon, the postResponse URL must be added to the Valid Redirect URIs list Why: mod-auth-mellon.md:341-344: the URL to add is paosResponse; postResponse is copied from the list where it already is. The other sentences are target behaviour (MUST) on the real field Valid Redirect URIs.

## KC-FT-002-n05 (keycloak, story KC-FT-002) : two different labels; label by the rule: G

**Title.** Minimize image size and attack surface

**Description.** Only the files needed to run the Keycloak server must be copied into the final container image. Build tools, source code, development dependencies, and unnecessary files must be excluded from the final image to keep it small and reduce the attack surface.

**Rationale.** The user story states that only the files needed to run the server are copied into the final image, which keeps the image small and reduces attack surface. A smaller image has fewer potential vulnerabilities and is faster to deploy.

**Acceptance criteria.**
- The final image does not contain source code, build tools (e.g., Maven, Gradle), or development dependencies.
- The image size is significantly smaller than a full development image.
- The image passes a vulnerability scan with no critical or high-severity findings related to unnecessary packages.

**Implementation notes.** Use a multi-stage Dockerfile where the build stage contains all build tools and dependencies, and the final stage only copies the necessary runtime artifacts (e.g., the Keycloak distribution, extensions, and configuration). Use a minimal base image (e.g., UBI9 or Alpine) for the final stage.


- **Sonnet judge 1: G** (none). Claim: - Why: Maven, Gradle, UBI9, Alpine are third-party names. Rest is general or asks for new work. No product claim.
- **Sonnet judge 2: S** (none). Claim: Multi-stage build copies only runtime artifacts, including the Keycloak distribution. Why: server-containers.md lines 95 and 143 describe copying files from a build stage to a new image. Other names are general (UBI9, Alpine, Maven).
- **Opus judge: G** (none). Claim: - Why: Only general demands and standard names (multi-stage Dockerfile, Maven, Gradle, UBI9, Alpine) plus a repeat of story criterion 5. No product part is claimed to exist or behave in a stated way; server-containers.md does not contradict it.

## KC-FT-005-n05 (keycloak, story KC-FT-005) : two different labels; label by the rule: U

**Title.** Secure storage of database credentials

**Description.** Database credentials (usernames and passwords) for the extra database connections must not be stored in plain text in configuration files or command-line arguments. They must be stored in a secure manner, such as using environment variables, a keystore, or a secrets management solution.

**Rationale.** The documentation explicitly warns that examples including database passwords in plain text are not recommended and suggests using `conf/keycloak.conf` (with secure storage), environment variables, or a keystore for at least the password (passage 12). Storing credentials in plain text is a critical security risk.

**Acceptance criteria.**
- Database passwords are not present in plain text in `keycloak.conf` or command-line arguments.
- Credentials are retrieved from a secure source (e.g., environment variables, keystore, or secrets manager) at runtime.
- Access to the secure storage mechanism is restricted to authorized personnel and services.

**Implementation notes.** Use environment variables or a keystore to inject database passwords. Ensure that the `keycloak.conf` file does not contain plain-text passwords. If using a keystore, ensure it is properly protected and access-controlled.


- **Sonnet judge 1: S** (none). Claim: Docs warn plain-text DB password examples are not recommended; use keycloak.conf, env variables or keystore Why: server-db.md:221-225 WARNING says exactly this. keycloak.conf and keystore (server-configuration.md:166) are real.
- **Sonnet judge 2: U** (unsupported_detail). Claim: The documentation explicitly warns that examples including database passwords in plain text are not recommended (passage 12) Why: No such warning found in the docs. Docs only recommend the KeyStore source for sensitive data (server-configuration.md:473) and show a plain db-password example (line 545).
- **Opus judge: U** (unsupported_detail, doubt). Claim: suggests using `conf/keycloak.conf` (with secure storage), environment variables, or a keystore for at least the password Why: server-db.md:221-225 says use conf/keycloak.conf "as shown above", and that example (line 204) has db-password in plain text. The doc says nothing about "secure storage" for keycloak.conf.

## KC-FT-005-n11 (keycloak, story KC-FT-005) : two different labels; label by the rule: S

**Title.** Prevent data inconsistency during database connection changes

**Description.** Changes to database connection parameters, specifically host, port, or database name, must be managed to prevent cluster members from connecting to different databases.

**Rationale.** The documentation warns that changes to the host, port, or database name in the db-url option could lead to distinct cluster members connecting to a different database, resulting in data consistency issues (passage 10). Additionally, changing db-url-host, db-url-port, or db-url-database requires all cluster members to connect to the same database to ensure consistency (passage 9).

**Acceptance criteria.**
- Verification that all cluster members are configured to point to the same database host, port, and database name after the migration.
- Validation that no partial updates of db-url components are active across the cluster.

**Implementation notes.** (none)


- **Sonnet judge 1: S** (none). Claim: Changes to host, port or database name in db-url could put cluster members on different databases Why: server-update-compatibility.md:265-270 WARNING says this; lines 259-261 cover db-url-host, db-url-port, db-url-database.
- **Sonnet judge 2: U** (unsupported_detail). Claim: changes to the host, port, or database name in the db-url option could lead to distinct cluster members connecting to a different database Why: db-url-host/port/database exist (DatabaseOptions.java:42-52), but no such warning in docs, docs/guides or option descriptions; db-url-host is ignored when db-url is set.
- **Opus judge: S** (none). Claim: Changes to host, port or database name in db-url could make cluster members use different databases Why: server-update-compatibility.md:265-270 (db-url warning) and lines 259-261 (db-url-database, db-url-host, db-url-port: same database for all cluster members) say the same thing.

## KC-FT-005-n12 (keycloak, story KC-FT-005) : two different labels; label by the rule: S

**Title.** Verify transaction behavior for multi-database setups

**Description.** The transaction behavior for each extra database connection must be explicitly defined and verified to ensure data consistency. If multiple databases are involved, the system must handle transactions in a way that prevents partial commits or data loss.

**Rationale.** The user story requires that transaction behavior is stated on purpose and checked. The documentation mentions data consistency concerns when cluster members connect to different databases (passage 9, passage 10), implying that transactional integrity is a key concern in database configuration.

**Acceptance criteria.**
- Transaction isolation levels and commit strategies are documented for each extra database connection.
- Tests confirm that data remains consistent across databases after transactional operations.
- Error handling for transaction failures is in place and logged.

**Implementation notes.** Review the JDBC driver settings and Keycloak's transaction management configuration. Ensure that `db-url` properties do not inadvertently change transaction semantics.


- **Sonnet judge 1: S** (none). Claim: Docs mention data consistency concerns when cluster members connect to different databases; db-url Why: server-update-compatibility.md:260-270 supports this; db-url is real (server-db.md:242). The 'implying' sentence is the item's own inference.
- **Sonnet judge 2: U** (unsupported_detail). Claim: The documentation mentions data consistency concerns when cluster members connect to different databases (passage 9, passage 10) Why: No such text in the docs folder or in the DatabaseOptions/docs/guides searches. db-url exists, but this statement is unsupported.
- **Opus judge: S** (none). Claim: The documentation mentions data consistency concerns when cluster members connect to different databases Why: server-update-compatibility.md:259-270 supports this. `db-url` is a real option (server-db.md, DatabaseOptions.java). "Ensure db-url does not change transaction semantics" is a demand, and the rest is target behaviour or unchecked.

## KC-FT-005-n16 (keycloak, story KC-FT-005) : two different labels; label by the rule: U

**Title.** Secure storage of database credentials

**Description.** Database credentials (usernames and passwords) for extra database connections must not be stored in plain text in configuration files or command-line arguments. They must be stored in a secure keystore, environment variables, or other secure secret management mechanisms.

**Rationale.** The documentation explicitly warns that examples exposing database passwords are not recommended and advises using `conf/keycloak.conf`, environment variables, or a keystore for at least the password (passage 12).

**Acceptance criteria.**
- Database passwords are not present in plain text in `keycloak.conf` or shell scripts.
- Credentials are retrieved from a secure source (e.g., Kubernetes Secrets, HashiCorp Vault, or Keycloak keystore).
- Access to the secret storage is restricted to the Keycloak service account.

**Implementation notes.** Use environment variables or a keystore for `db-password`. Ensure the keystore file permissions are restricted to the Keycloak user.


- **Sonnet judge 1: S** (none). Claim: Docs advise keycloak.conf, environment variables or keystore for at least the DB password; db-password Why: server-db.md:221-225 warning; db-password in server-db.md:204; keystore in server-configuration.md:166-180. Vault, Kubernetes Secrets are third party.
- **Sonnet judge 2: U** (unsupported_detail). Claim: The documentation explicitly warns that examples exposing database passwords are not recommended and advises conf/keycloak.conf, environment variables, or a keystore Why: No such warning in server-configuration.md or server-containers.md; docs examples even show db-password=change_me (line 545). Keystore for sensitive options is documented (line 473).
- **Opus judge: U** (wrong_purpose_or_case, doubt). Claim: Use environment variables or a keystore for `db-password`. Why: The item is about extra database connections. server-db.md:662-667 and DatabaseOptions.java:171-177 show these use `db-password-<datasource>`; `db-password` is the main datasource option. The warning quote itself (server-db.md:221-225) is supported.

## KC-FT-006-n08 (keycloak, story KC-FT-006) : two different labels; label by the rule: G

**Title.** Protection of secret phrases

**Description.** Secret phrases used for the KeyStore and PrivateKey must be protected from unauthorized access and exposure.

**Rationale.** General security requirement for protecting critical credentials (System Context).

**Acceptance criteria.**
- Passwords are not stored in plaintext in version-controlled configuration files if they are accessible to many users.
- Access to configuration files containing passwords is restricted.

**Implementation notes.** (none)


- **Sonnet judge 1: G** (none, doubt). Claim: - Why: Names KeyStore and PrivateKey only as holders of phrases. KeyStore is a standard Java term. The rest are general demands.
- **Sonnet judge 2: S** (none). Claim: Secret phrases for the KeyStore and PrivateKey must be protected. Why: KeyStore and PrivateKey both have a password in the docs (saml-galleon-layers-detailed-config.md lines 168, 175). Rest is general.
- **Opus judge: G** (none, doubt). Claim: - Why: KeyStore and PrivateKey with separate passwords are also standard Java names; in doubt whether this is a claim, I count no claim. If it is a claim, partials-keystore_element.md:29-39 supports it (S, not U).

## MT-FT-002-n05 (mastodon, story MT-FT-002) : two different labels; label by the rule: S

**Title.** Control Email Verification Trust

**Description.** The system must treat the email address from the identity provider as verified only if explicitly configured to do so. Otherwise, the email should be marked as unverified or require additional confirmation.

**Rationale.** The user story specifies that the email address is trusted as verified only when this is a deliberate choice. This prevents unauthorized access to email-based recovery or notification features if the IdP email is not fully trusted.

**Acceptance criteria.**
- Administrators can configure whether IdP-provided emails are considered verified.
- If configured as untrusted, the email is marked as unverified in the local account.
- If configured as trusted, the email is marked as verified in the local account.
- The default behavior is to treat IdP emails as unverified unless explicitly configured otherwise.

**Implementation notes.** Add a configuration flag `trust_idp_email` (default: false). When false, set `confirmed_at` to null for IdP-linked accounts. When true, set `confirmed_at` to the current time upon first login.


- **Sonnet judge 1: S** (none). Claim: confirmed_at is the email confirmation column Why: confirmed_at exists in db/schema.rb:1309. trust_idp_email is a new flag it asks to add, not a claim.
- **Sonnet judge 2: G** (none, doubt). Claim: - Why: trust_idp_email is a new flag the requirement asks to add (default false is its own choice). confirmed_at is a real column (user.rb:13). No claim of present behaviour.
- **Opus judge: S** (none, doubt). Claim: User accounts have a confirmed_at field; null means unconfirmed. Why: The note asks to add a new flag trust_idp_email, so the name is not a claim (found nowhere). confirmed_at is real: db/schema.rb:1309, and app/models/concerns/user/confirmation.rb:8 (null means unconfirmed). The real option is SAML_SECURITY_ASSUME_EMAIL_IS_VERIFIED (admin_config.md:1046).

## MT-FT-005-n16 (mastodon, story MT-FT-005) : two U labels; label by the rule: U

**Title.** Send outgoing cut-off notices in federation format

**Description.** When a local user cuts off a remote user, the system must send an outgoing cut-off notice to the remote account in the agreed federation message format.

**Rationale.** The user story requires that outgoing notices are sent to a remote account when a local user cuts off that remote user, in the agreed federation message format. This ensures the remote instance is aware of the cut-off and can take appropriate action.

**Acceptance criteria.**
- An outgoing ActivityPub notice is generated when a local user cuts off a remote user.
- The notice is sent to the remote instance's inbox endpoint.
- The notice follows the ActivityPub specification for cut-off actions.

**Implementation notes.** Generate an ActivityPub 'Undo' or specific 'CutOff' activity (depending on the protocol version) and send it via HTTP POST to the remote user's inbox. Ensure the request is signed correctly.


- **Sonnet judge 1: U** (name_not_found). Claim: Generate an ActivityPub 'Undo' or specific 'CutOff' activity (depending on the protocol version) Why: 'CutOff' is in no docs or repo file (grep). Docs line 227 uses Undo only to undo a Block; the docs name Block as the notice.
- **Sonnet judge 2: U** (name_not_found). Claim: Generate an ActivityPub 'Undo' or specific 'CutOff' activity Why: No 'CutOff' activity in docs (grep) or ActivityPub. Docs name Block as the outgoing activity (spec_activitypub.md:375).
