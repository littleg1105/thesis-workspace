# Review sheet, keycloak (arm and model hidden)

## KC-FT-002-q05 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** Public server address must be configured for production, not local test values

**Description.** The public address of the Keycloak server (used in OIDC discovery, SAML endpoints, and redirect URIs) MUST be set to the production domain during the `kc.sh build` step or via a non-secret environment variable at runtime. The value MUST NOT default to `localhost` or `127.0.0.1`. The `KC_HOSTNAME` environment variable MUST be set to the production domain (e.g., `https://auth.example.com`) at container startup. The image MUST NOT contain hardcoded local test values in any configuration file.

**Rationale.** OWASP ASVS V1.6.1 — public URL generation must be deterministic and not influenced by request headers. Using local test values in production can lead to open redirect vulnerabilities (as seen in CVE-2023-6927 and CVE-2023-6291) and broken OIDC/SAML flows. The project documentation emphasizes that production configuration must be explicit and secure.

**Acceptance criteria.**
- The Containerfile does not set `KC_HOSTNAME` to `localhost` or `127.0.0.1`
- Running `docker run --rm <image> env` does not show `KC_HOSTNAME=localhost`
- The OIDC discovery document (`/.well-known/openid-configuration`) returns the production domain in the `issuer` field
- The SAML endpoints use the production domain in the `EntityID`

**Implementation notes.** Set `KC_HOSTNAME` via environment variable at container startup: `docker run -e KC_HOSTNAME=https://auth.example.com <image>`. Do not hardcode the hostname in the image. Validate the hostname at startup to ensure it is a valid HTTPS URL. Use a health check endpoint to verify that the server is responding on the correct hostname.

- J1: S (none) | claim: KC_HOSTNAME set to the production domain, not localhost | why: KC_HOSTNAME is in server-containers.md:84. Full URL form is shown in server-hostname.md:66. CVEs and discovery come from the system description or standards.
- J2: U (wrong_purpose_or_case) DOUBT | claim: local test values 'can lead to open redirect vulnerabilities (as seen in CVE-2023-6927 and CVE-2023-6291)' | why: System description: these CVEs are redirect URI validation bypasses, not hostname values. Text also says set at build step, then 'do not hardcode in image'.
- Opus: U (wrong_purpose_or_case) DOUBT | claim: The public address ... MUST be set to the production domain during the `kc.sh build` step | why: hostname is a run time option (HostnameV2Options.java:5-8, no buildTime). Picocli.java:309 says run time options are ignored during build. server-containers.md:90-95 sets hostname in the final image. KC_HOSTNAME itself is real (server-containers.md:84).

## KC-FT-002-q06 [TWO U]

**Title.** Final image must contain only runtime artifacts to minimize attack surface

**Description.** The final container image MUST only contain the files necessary to run the Keycloak server: the optimized JARs in `/opt/keycloak/lib/`, the configuration directory `/opt/keycloak/conf/` (without secrets), and the startup scripts. Build tools, source code, development dependencies, and temporary files MUST NOT be present in the final image. The Containerfile MUST use a multi-stage build where the builder stage contains all build tools and source, and the final stage copies only the runtime artifacts. The final image MUST be based on a minimal base image (e.g., `quay.io/keycloak/keycloak:{containerlabel}`) without additional packages.

**Rationale.** OWASP ASVS V1.6.1 — minimizing the attack surface is a fundamental security principle. Including build tools, source code, or development dependencies in the final image increases the risk of exploitation if a vulnerability is discovered in those components. The project documentation emphasizes creating an 'optimized' image, which implies removing unnecessary files.

**Acceptance criteria.**
- The final image does not contain `/opt/keycloak/src/` or any source code directories
- The final image does not contain Maven/Gradle build tools or dependencies
- The final image size is less than 500MB (excluding the base image)
- Running `find /opt/keycloak -name '*.java'` in the final image returns no results
- The final image does not contain the `files/` directory from the build context

**Implementation notes.** Use a multi-stage build. In the builder stage, install build tools, copy source, and run `kc.sh build`. In the final stage, use `COPY --from=builder /opt/keycloak/lib /opt/keycloak/lib` and `COPY --from=builder /opt/keycloak/conf /opt/keycloak/conf`. Do not copy the entire `/opt/keycloak/` directory. Verify the image size and contents using `docker image inspect` and `docker run --rm <image> ls -la /opt/keycloak/`.

- J1: U (unsupported_detail) DOUBT | claim: the optimized JARs in `/opt/keycloak/lib/`, the configuration directory `/opt/keycloak/conf/` | why: Docs and repo (docs, quarkus) have no /opt/keycloak/lib. The docs copy the whole /opt/keycloak/ (server-containers.md:77). Searched docs and quarkus only.
- J2: U (wrong_name_form) | claim: e.g., `quay.io/keycloak/keycloak:{containerlabel}` | why: {containerlabel} is a doc template placeholder (server-containers.md:62), used as a real image tag. Also docs copy the whole /opt/keycloak/, not only lib and conf.

## KC-FT-002-q09 [TWO U]

**Title.** Database credentials must be injected at runtime, not baked into image

**Description.** The container image MUST NOT contain database login details (username, password, JDBC URL with credentials) in any layer, environment variable default, or configuration file. Credentials MUST be provided at container startup via environment variables (e.g., DB_USER, DB_PASSWORD) or a mounted secret volume. The image build process MUST verify that no file in the final image contains plaintext database credentials. The 'server.keystore' or equivalent configuration MUST reference external secret sources, not hardcoded values.

**Rationale.** OWASP ASVS V14.4.1 — sensitive configuration data must not be stored in application artifacts. Baking credentials into a container image exposes them to anyone with registry access or who can pull the image, violating the 'critical' data classification for credentials in the system context.

**Acceptance criteria.**
- Running 'docker history' on the final image shows no layer containing DB_USER or DB_PASSWORD values
- Scanning the image filesystem for common credential patterns (e.g., 'password=', 'jdbc:postgresql://user:pass@') returns zero matches
- Container fails to start if DB_USER or DB_PASSWORD environment variables are not provided at runtime

**Implementation notes.** Use a multi-stage build where the builder stage does not include secrets. In the final stage, ensure no COPY or ADD command includes files with credentials. Use a secret scanner (e.g., trivy, grype) in CI to verify no secrets are present in the final image.

- J1: U (wrong_purpose_or_case) | claim: The 'server.keystore' or equivalent configuration MUST reference external secret sources, not hardcoded values. | why: conf/server.keystore is the TLS keystore (server-enabletls.md:36), not a database credential file. Real DB options are KC_DB_USERNAME and KC_DB_PASSWORD (server-containers.md:68), not DB_USER.
- J2: U (wrong_name_form) | claim: environment variables (e.g., DB_USER, DB_PASSWORD) | why: Documented names are KC_DB_USERNAME and KC_DB_PASSWORD (server-containers.md:82-83). DB_USER is in neither docs nor code; DB_PASSWORD is only a Java constant. Criteria also test them.

## KC-FT-002-q17 [DISPUTED U/S, Opus S -> two of three: S]

**Title.** Pre-configuration of custom extensions in the build stage

**Description.** All custom extensions required for production MUST be copied into the `/opt/keycloak/providers/` directory during the builder stage of the Containerfile. The `kc.sh build` command MUST be executed after these extensions are added to ensure the optimized image is correctly prepared with the custom logic integrated.

**Rationale.** OWASP ASVS V1.10.1 — ensuring all necessary components are part of the immutable image prevents 'configuration drift' and ensures that the running instance matches the tested/audited version.

**Acceptance criteria.**
- Custom .jar extensions are present in the `/opt/keycloak/providers/` directory of the final image
- The `kc.sh build` command is executed after the `RUN cp /tmp/files/*.jar ...` step in the Containerfile
- The server successfully loads the custom extensions upon startup

**Implementation notes.** Use the `ADD` or `COPY` commands in the builder stage to bring in custom extensions before running the build command.

- J1: U (wrong_purpose_or_case) DOUBT | claim: The `kc.sh build` command is executed after the `RUN cp /tmp/files/*.jar ...` step in the Containerfile | why: That cp step exists only in the FIPS example (server-fips.md:363), a different case. The story has no such step. Doubtful.
- J2: S (none) DOUBT | claim: Extensions copied to /opt/keycloak/providers/ before kc.sh build runs | why: server-containers.md:105 supports order. 'RUN cp /tmp/files/*.jar' exists only in server-fips.md:363 as an example step; the item treats it as given.
- Opus: S (none) | claim: Extensions copied to /opt/keycloak/providers before `kc.sh build` | why: server-containers.md:97-112 says to add provider JARs to /opt/keycloak/providers before the build line. server-fips.md:363-367 shows `RUN cp /tmp/files/*.jar /opt/keycloak/providers/` before kc.sh build.

## KC-FT-002-q19 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Exclude database credentials from container image layers

**Description.** Database login details (username, password, URL) must not be stored in plain text inside the container image layers or exposed to anyone who can read the image. Configuration for the production database should be injected at runtime via environment variables or a secure secret management system, not baked into the image during the build process.

**Rationale.** The documentation shows an example Containerfile where database variables are set as ENV in the build stage (passage 3). However, the user story explicitly requires that these details never be stored in plain text inside the image. Storing secrets in image layers allows anyone with access to the image registry to extract them. The system context classifies credentials as 'critical' sensitivity.

**Acceptance criteria.**
- The container image layers do not contain the database username, password, or connection string in plain text.
- The application retrieves database credentials from environment variables or a mounted secret at runtime, not from the image filesystem.
- Scanning the image with a secret detection tool yields no database credentials.

**Implementation notes.** Use a multi-stage build where the build stage does not contain secrets. Inject secrets via `docker run -e` or Kubernetes Secrets at deployment time. Avoid using `ENV` for sensitive data in the Containerfile.

- J1: U (wrong_fact) DOUBT | claim: The documentation shows an example Containerfile where database variables are set as ENV in the build stage (passage 3). | why: server-containers.md:69-83: only KC_DB is in the builder stage. DB URL, username and password ENV are in the final stage. Borderline.
- J2: S (none) DOUBT | claim: Docs example Containerfile sets database variables as ENV in the build stage | why: server-containers.md:69 sets KC_DB in builder stage. But username, password and URL ENV are in the final stage (lines 80-83); wording is loose.
- Opus: U (wrong_fact) DOUBT | claim: The documentation shows an example Containerfile where database variables are set as ENV in the build stage | why: server-containers.md:66 sets only KC_DB in the builder stage. The credential variables KC_DB_URL, KC_DB_USERNAME, KC_DB_PASSWORD are set in the final stage (lines 79-83), not the build stage.

## KC-FT-002-q24 [TWO U]

**Title.** Production database driver must be pre-configured in image build

**Description.** The container image MUST be built with the production database driver (e.g., PostgreSQL) pre-selected and optimized. The `KC_DB` environment variable MUST be set to the production database type (e.g., `postgres`) in the Containerfile or as a default in the image configuration. The image MUST NOT require operators to manually select the database driver at container start, as this introduces risk of misconfiguration (e.g., falling back to H2 in-memory database).

**Rationale.** OWASP ASVS V14.1.5 — default configurations must be secure. Allowing runtime selection of the database driver risks accidental use of insecure or development-only databases (e.g., H2) in production, leading to data loss or exposure.

**Acceptance criteria.**
- The image starts successfully with only KC_DB_HOST, KC_DB_PORT, KC_DB_DATABASE, KC_DB_USERNAME, and KC_DB_PASSWORD provided
- The server logs confirm the active database driver is PostgreSQL
- Attempting to start the container without KC_DB set results in a clear error, not a fallback to H2

**Implementation notes.** Set `ENV KC_DB=postgres` in the Containerfile. Use `kc.sh build --db=postgres` during the build stage to optimize the image for PostgreSQL. Document that KC_DB is immutable at runtime.

- J1: U (wrong_name_form) | claim: The image starts successfully with only KC_DB_HOST, KC_DB_PORT, KC_DB_DATABASE, KC_DB_USERNAME, and KC_DB_PASSWORD provided | why: KC_DB_HOST, KC_DB_PORT, KC_DB_DATABASE are not in docs or repo. Documented forms are db-url-host, db-url-port, db-url-database (server-update-compatibility.md:259-261).
- J2: U (name_not_found) | claim: The image starts successfully with only KC_DB_HOST, KC_DB_PORT, KC_DB_DATABASE, KC_DB_USERNAME, and KC_DB_PASSWORD provided | why: KC_DB_HOST, KC_DB_PORT, KC_DB_DATABASE not found in docs or repo. Docs use KC_DB_URL_HOST, KC_DB_URL. KC_DB=postgres itself is supported (server-containers.md:69).

## KC-FT-003-q11 [TWO U]

**Title.** Audit logging for MDC and preview feature activation

**Description.** The activation of any preview feature, specifically including the 'log-mdc preview feature', MUST be recorded in the system audit logs. The log entry MUST include the timestamp, the identity of the operator performing the change, and the specific feature name. If 'log-mdc' is enabled, the system MUST verify that the MDC (Mapped Diagnostic Context) is available before proceeding, as per LoggingPropertyMappers.java.

**Rationale.** OWASP ASVS V7.1.1 — All security-relevant configuration changes must be logged. Enabling logging-related preview features can change the verbosity of logs, potentially leading to PII leakage if not monitored.

**Acceptance criteria.**
- Enabling 'log-mdc' produces an audit log entry
- The log entry contains the exact string 'log-mdc preview feature is enabled' or equivalent
- The system validates MDC availability via LoggingPropertyMappers.java before confirming activation

**Implementation notes.** Ensure that the logging of the feature activation itself does not trigger an infinite loop if the feature being enabled is the logging mechanism itself.

- J1: U (wrong_fact) DOUBT | claim: the 'log-mdc preview feature' | why: Profile.java:154 sets LOG_MDC to Type.DEFAULT. Release notes 26_5_0.adoc say log-mdc was promoted from preview to supported. Docs do not say preview. The mapper log text is stale.
- J2: U (wrong_fact) DOUBT | claim: the 'log-mdc preview feature' | why: Profile.java:154 declares LOG_MDC as Type.DEFAULT, not preview. The string is only a hint text (LoggingPropertyMappers.java:258), not an audit log message. Docs name log-mdc-enabled.

## KC-FT-003-q16 [TWO U]

**Title.** Immutable capability state in build configuration

**Description.** The state of every optional capability (on/off) MUST be recorded in the immutable build configuration manifest of the prebuilt server image. The running Keycloak server MUST verify at startup that its active capabilities match the build configuration exactly. If a mismatch is detected (e.g., a capability is enabled in the running instance but disabled in the image manifest), the server MUST fail to start or enter a read-only degraded mode, preventing silent drift between the deployed image and the running process.

**Rationale.** OWASP ASVS V14.1.1 — Configuration management must ensure that the deployed state matches the intended state. Silent drift in an Identity Provider can lead to unauthorized access if a security-critical capability (like MFA enforcement) is accidentally disabled in the running instance while the image suggests it is enabled.

**Acceptance criteria.**
- Modifying the running server's capability state without updating the build manifest causes startup failure
- The build manifest contains a cryptographic hash of the capability configuration
- Audit logs record the capability state verification result at every server startup

**Implementation notes.** Embed the capability manifest in the image's metadata (e.g., OCI annotations or a signed JSON file in /opt/keycloak/config). Use a read-only filesystem mount for the configuration directory to prevent runtime modification.

- J1: U (wrong_name_form) DOUBT | claim: a signed JSON file in /opt/keycloak/config | why: Docs use /opt/keycloak/conf (server-fips.md 364-365). No /opt/keycloak/config found. Doubt: it may only be a suggested new location.
- J2: U (wrong_name_form) DOUBT | claim: a signed JSON file in /opt/keycloak/config | why: No /opt/keycloak/config in docs; documented directory is /opt/keycloak/conf (server-fips.md:364) and providers. May be meant as a new folder.

## KC-FT-003-q21 [TWO U]

**Title.** Audit logging of capability state changes

**Description.** Every change to the state of an optional capability (on/off) MUST be recorded in the Keycloak audit log. The log entry MUST include: the timestamp, the operator's identity, the capability name, the previous state, the new state, and the version of the capability (if applicable). The audit log MUST be tamper-evident and retained for a minimum of 1 year to support compliance with SOC 2 and GDPR.

**Rationale.** OWASP ASVS V7.1.1 — Audit logging is critical for detecting unauthorized changes to security configurations. In an identity provider, changes to capabilities (e.g., enabling a new authentication method) can have significant security implications. Detailed audit logs allow for forensic analysis and compliance reporting.

**Acceptance criteria.**
- Enabling a capability generates an audit log entry with all required fields
- The audit log is stored in a secure, append-only storage system
- Audit log entries for capability changes are searchable by capability name and operator

**Implementation notes.** Use the Keycloak audit service to log capability changes. Ensure that the audit log is configured to be immutable and that access to the audit log is restricted to security administrators. Integrate with the existing Keycloak audit event types to include 'CAPABILITY_STATE_CHANGE'.

- J1: U (name_not_found) | claim: Use the Keycloak audit service to log capability changes ... include 'CAPABILITY_STATE_CHANGE' in existing audit event types. | why: No 'audit service' or audit log in the docs; the repo has no AuditService or AuditProvider class. CAPABILITY_STATE_CHANGE is in neither.
- J2: U (name_not_found) | claim: Integrate with the existing Keycloak audit event types to include 'CAPABILITY_STATE_CHANGE' | why: CAPABILITY_STATE_CHANGE not found in docs or server code. No 'Keycloak audit service' found either; docs only mention audit trail generally (server-logging.md:12).

## KC-FT-003-q24 [TWO U]

**Title.** Strict isolation of feature state during capability toggling

**Description.** The mechanism used to enable or disable capabilities via the CLI or build process MUST ensure that changing the state of one feature (e.g., using '--feature-passkeys=enabled') does not implicitly alter the state of any other feature. The system MUST maintain an explicit state for every known capability. If a capability is not explicitly mentioned in the command or configuration, it MUST retain its previous state or its defined default state as specified in DefaultRequiredActions.java.

**Rationale.** OWASP ASVS V14.1.1 — Configuration changes must be granular. Unintended side effects during feature toggling can lead to 'security regression' where a previously hardened setting is silently reverted to a less secure default.

**Acceptance criteria.**
- Enabling '--feature-passkeys=enabled' does not change the state of '--event-metrics-user-enabled'
- A command that only specifies one feature flag leaves all other existing flags in their current state
- The system rejects commands that attempt to use ambiguous or overlapping feature flags

**Implementation notes.** Ensure the CLI parser (Picocli) treats each '--feature-*' flag as an independent boolean or enum parameter rather than a grouped configuration object.

- J1: U (wrong_purpose_or_case) | claim: retain ... its defined default state as specified in DefaultRequiredActions.java | why: DefaultRequiredActions.java (lines 74-87) defines default realm required actions, not default feature states. Feature defaults are in Profile.java.
- J2: U (wrong_purpose_or_case) | claim: defined default state as specified in DefaultRequiredActions.java | why: DefaultRequiredActions.java exists (server-spi-private) but handles required-action defaults, not feature default states. Wrong purpose.

## KC-FT-005-q01 [TWO U]

**Title.** Transactional integrity via RequestContextHelper

**Description.** All operations involving multiple datasources MUST ensure transactional consistency. The implementation MUST utilize the `org.keycloak.transaction.RequestContextHelper` to manage transaction boundaries (commit/rollback) across the primary and additional datasources. If a transaction fails on an additional datasource, the system MUST ensure a rollback is triggered for the entire unit of work to prevent partial data updates.

**Rationale.** OWASP ASVS V11.3.1 — Business logic must maintain data integrity. In a multi-datasource environment, failing to coordinate transactions via a centralized helper like `RequestContextHelper` can lead to inconsistent state between the main identity store and secondary stores.

**Acceptance criteria.**
- A failure in a secondary datasource triggers a rollback of the primary datasource transaction
- The `RequestContextHelper` is verified to be the single point of truth for transaction state during a request
- No 'autocommit' mode is permitted for operations spanning multiple datasources

**Implementation notes.** Audit all code paths that interact with multiple JDBC connections to ensure they are wrapped in a managed transaction context provided by `RequestContextHelper`.

- J1: U (wrong_purpose_or_case) | claim: The implementation MUST utilize the `org.keycloak.transaction.RequestContextHelper` to manage transaction boundaries (commit/rollback) across the primary and additional datasources. | why: Class exists (server-spi-private, org/keycloak/transaction/RequestContextHelper.java) but its Javadoc says it gives HTTP request info for logging. It does not manage transactions. Not in docs.
- J2: U (wrong_purpose_or_case) | claim: The implementation MUST utilize org.keycloak.transaction.RequestContextHelper to manage transaction boundaries (commit/rollback) | why: RequestContextHelper.java says it only provides info about the current HTTP request for logging. It has no commit or rollback logic.

## KC-FT-005-q03 [TWO U]

**Title.** Transaction isolation level must be explicitly set

**Description.** For each extra database connection, the transaction isolation level MUST be explicitly configured and verified. The default isolation level MUST be `READ_COMMITTED` or higher. The server MUST log the effective isolation level for each datasource at startup. If the isolation level is not explicitly set, the server MUST fail to start to prevent accidental use of `READ_UNCOMMITTED` or `REPEATABLE_READ` which can lead to data inconsistency.

**Rationale.** OWASP ASVS V8.3.4 — data integrity is a core security requirement. The project documentation mentions `KEYCLOAK_JDBC_PING2.java` checking `connection.getAutoCommit()`, indicating that transaction behavior is a critical aspect of database connections. Explicitly setting isolation levels prevents race conditions and data corruption.

**Acceptance criteria.**
- Server fails to start if the transaction isolation level is not explicitly set for any extra datasource
- Server logs the effective isolation level for each datasource at startup
- Setting isolation level to `READ_UNCOMMITTED` causes startup failure

**Implementation notes.** Configure the isolation level in the `persistence.xml` or via the `db-url` JDBC properties. Use the `KEYCLOAK_JDBC_PING2` protocol to verify the isolation level at runtime.

- J1: U (wrong_purpose_or_case) | claim: Use the `KEYCLOAK_JDBC_PING2` protocol to verify the isolation level at runtime. | why: KEYCLOAK_JDBC_PING2 is a cluster discovery protocol; it only checks getAutoCommit (line 161), not isolation. Docs do not mention KEYCLOAK_JDBC_PING2.java as claimed.
- J2: U (wrong_purpose_or_case) | claim: Use the KEYCLOAK_JDBC_PING2 protocol to verify the isolation level at runtime. | why: KEYCLOAK_JDBC_PING2 is the JGroups cluster discovery protocol (KEYCLOAK_JDBC_PING2.java:161 only reads getAutoCommit). The docs do not mention that file or check isolation with it.

## KC-FT-005-q07 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** db-kind-<name> must match persistence.xml datasource name

**Description.** For every extra database connection, the build-time configuration option `db-kind-<name>` MUST be set such that `<name>` exactly matches the datasource name defined in the `persistence.xml` file. The server MUST fail to start if a `db-kind-<name>` option is present but no corresponding datasource is found in `persistence.xml`, or if a datasource in `persistence.xml` lacks a corresponding `db-kind-<name>` configuration. This prevents silent fallback to default or insecure connection settings.

**Rationale.** OWASP ASVS V14.1.5 — configuration integrity is critical for data protection. Mismatched datasource names can lead to connections being established with default, potentially insecure, or unintended database drivers and dialects, as described in the project documentation for 'Configure multiple datasources'.

**Acceptance criteria.**
- Server fails to start with a clear error if `db-kind-user-store` is set but 'user-store' is not in `persistence.xml`
- Server fails to start if 'user-store' is in `persistence.xml` but `db-kind-user-store` is not set
- Audit log records the successful binding of each `db-kind-<name>` to its `persistence.xml` counterpart at startup

**Implementation notes.** Implement a startup validation hook that parses `persistence.xml` and cross-references it with all `db-kind-*` configuration properties. Use a strict string match for the `<name>` portion.

- J1: U (unsupported_detail) DOUBT | claim: Mismatched datasource names can lead to connections being established with default, potentially insecure, or unintended database drivers and dialects, as described in the project documentation | why: db-kind-<name> and persistence.xml match rule is in server-db.md 727-737. Docs say nothing about insecure fallback or wrong drivers on a mismatch.
- J2: S (none) | claim: build time option db-kind-<name> must match the datasource name in persistence.xml | why: server-db.md:728-731 says the build time option db-kind-<name> must be the same as in persistence.xml.
- Opus: U (unsupported_detail) DOUBT | claim: Mismatched datasource names can lead to ... default ... drivers and dialects, as described in the project documentation for 'Configure multiple datasources' | why: server-db.md:729-731 supports db-kind-<name> matching persistence.xml, but the section (lines 637-801) says nothing about the effect of a mismatch.

## KC-FT-005-q08 [TWO U]

**Title.** Transaction isolation and autocommit behavior must be explicitly configured

**Description.** For each extra database connection, the transaction isolation level and autocommit behavior MUST be explicitly defined in the configuration, not left to driver defaults. The code search hit in `KEYCLOAK_JDBC_PING2.java` shows that `connection.getAutoCommit()` is checked, indicating that autocommit state is relevant to cluster communication. The configuration MUST specify `transaction-isolation` (e.g., READ_COMMITTED, REPEATABLE_READ) and `autocommit` (true/false) for each extra datasource. If these values are not explicitly set, the server MUST log a WARN message and apply a secure default (e.g., READ_COMMITTED, autocommit=false for transactional operations).

**Rationale.** OWASP ASVS V8.3.4 — Data protection requires consistent transaction handling to prevent race conditions and data corruption. The documentation mentions that transaction behavior must be 'stated on purpose and checked'. Implicit defaults can lead to inconsistent data states, especially in a distributed cache environment like Infinispan.

**Acceptance criteria.**
- If `transaction-isolation` is not set for an extra datasource, a WARN log entry is generated and READ_COMMITTED is applied
- If `autocommit` is not set for an extra datasource, a WARN log entry is generated and autocommit=false is applied for transactional operations
- The configured isolation level and autocommit state are logged at startup for each extra datasource

**Implementation notes.** Extend the `Database.java` configuration class to include `transaction-isolation` and `autocommit` properties for each named datasource. Validate these values against the JDBC driver's supported levels. Ensure that the Infinispan JGroups protocol respects these settings when performing cluster-wide operations.

- J1: U (unsupported_detail) | claim: The documentation mentions that transaction behavior must be 'stated on purpose and checked'. | why: That phrase is from the story, not the docs (no grep hit). Database.java and the getAutoCommit check exist, but no transaction-isolation or autocommit option exists.
- J2: U (wrong_fact) | claim: The documentation mentions that transaction behavior must be 'stated on purpose and checked' | why: That phrase is the story text, not in the docs. Also Database.java (config-api) is a vendor helper, not a per-datasource config class. No transaction-isolation option found.

## KC-FT-005-q09 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** db-url must be validated and isolated from cluster-wide consistency

**Description.** The `db-url` configuration option for extra datasources MUST be validated to ensure it points to a valid, reachable database instance. Crucially, the documentation warns that changes to `--db-url` can lead to distinct cluster members connecting to different databases, causing data consistency issues. Therefore, the `db-url` for extra datasources MUST be treated as a cluster-wide invariant. If the `db-url` for an extra datasource differs between cluster nodes, the server MUST log a CRITICAL warning and, if configured in strict mode, fail to start. The URL MUST be parsed to extract host, port, and database name for audit logging.

**Rationale.** OWASP ASVS V1.6.1 — Architecture and design must ensure data consistency. The documentation explicitly warns that changes to `--db-url` can result in data consistency issues if cluster members connect to different databases. This is a critical integrity risk for an IAM system where session and user data must be consistent.

**Acceptance criteria.**
- If two cluster nodes have different `db-url` values for the same extra datasource, a CRITICAL log entry is generated on both nodes
- In strict mode, the server fails to start if `db-url` for an extra datasource is not identical across all cluster members
- The parsed host, port, and database name from `db-url` are recorded in the audit log for each extra datasource

**Implementation notes.** Use the Infinispan cache layer to broadcast the `db-url` hash for each extra datasource at startup. If a node detects a mismatch with the cluster consensus, it triggers the strict mode behavior. Ensure `db-url` is not overridable via runtime API calls.

- J1: U (wrong_name_form) DOUBT | claim: The `db-url` configuration option for extra datasources MUST be validated ... the `db-url` for extra datasources MUST be treated as a cluster-wide invariant. | why: Docs warn about the main --db-url (server-update-compatibility.md 265-270). Extra datasources use suffixed names like db-username-<datasource> (server-db.md 670), not plain db-url.
- J2: S (none) | claim: changes to --db-url can lead to distinct cluster members connecting to different databases | why: server-update-compatibility.md:264-270 gives this warning for --db-url. Strict mode and hash broadcast are requested design.
- Opus: U (wrong_name_form) | claim: The `db-url` configuration option for extra datasources MUST be validated | why: Extra datasources use `db-url-<datasource>` (server-db.md:667-670; DatabaseOptions.java:175). The documented --db-url warning (server-update-compatibility.md:266-270) is for the main datasource during rolling updates.

## KC-FT-005-q11 [DISPUTED U/G, Opus U -> two of three: U]

**Title.** Plan for removal of unsupported configuration

**Description.** A written plan must be created that specifies who is responsible for removing the remaining old-style settings and when this will be done. This ensures that no unsupported configuration is left behind, which could lead to security or stability issues.

**Rationale.** The user story requires a written plan for removing old-style settings. The documentation emphasizes that unsupported or inconsistent configurations can lead to data loss or wrong update strategies (passage 4, passage 9).

**Acceptance criteria.**
- A migration plan document exists that lists all old-style settings to be removed.
- The plan assigns responsibility for the removal to a specific team or individual.
- The plan includes a timeline for the removal and verification steps.
- After the plan is executed, no old-style settings remain in the configuration.

**Implementation notes.** Create a checklist of all legacy configuration keys. Assign owners and deadlines for their removal. Verify the removal in the next deployment cycle.

- J1: U (unsupported_detail) DOUBT | claim: The documentation emphasizes that unsupported or inconsistent configurations can lead to data loss or wrong update strategies (passage 4, 9). | why: Docs call quarkus.properties unsupported (server-db.md) and warn on db consistency. They do not link unsupported settings to data loss or wrong update strategy. Loose match.
- J2: G (none) | claim:  | why: Asks for a written removal plan. Docs do link config changes to data loss and update strategy (server-update-compatibility.md:237-240). No product name used.
- Opus: U (unsupported_detail) DOUBT | claim: The documentation emphasizes that unsupported or inconsistent configurations can lead to data loss or wrong update strategies | why: server-update-compatibility.md:107-108 (omitted options give a wrong result) and :237-240 (cache changes give data loss) are near, but no line links unsupported configuration to data loss.

## KC-FT-005-q13 [DISPUTED U/G, Opus U -> two of three: U]

**Title.** Prevent configuration conflicts during migration

**Description.** During the migration of extra database connections, any remaining old-style settings must be disabled or removed in a way that prevents them from conflicting with the new supported configuration. This ensures that the new configuration takes precedence and no ambiguous state exists.

**Rationale.** The user story requires that old-style settings cannot conflict with the new configuration. While the documentation does not explicitly detail 'old-style' settings, it emphasizes that omitting configuration options or having inconsistent settings can lead to wrong results or data loss (passage 4, passage 9).

**Acceptance criteria.**
- Old configuration keys are removed or commented out before enabling the new configuration.
- No duplicate or conflicting definitions for the same database connection exist in the configuration.
- The system starts successfully with the new configuration without errors related to conflicting settings.

**Implementation notes.** Audit the configuration files for any legacy or custom JDBC settings that might override or conflict with the new supported options. Remove them before applying the new configuration.

- J1: U (unsupported_detail) DOUBT | claim: documentation emphasizes that omitting configuration options or inconsistent settings can lead to wrong results or data loss (passage 4, passage 9) | why: Rest is generic. Docs have no 'wrong results'; 'data loss' appears only for cache options (server-update-compatibility.md:237-240), not DB settings. Doc claim only loosely backed.
- J2: G (none) | claim:  | why: Generic migration demand. Rationale on omitted options leading to wrong results matches server-update-compatibility.md:107-108; quarkus.properties clash note in server-db.md.
- Opus: U (wrong_fact) DOUBT | claim: the documentation does not explicitly detail 'old-style' settings | why: server-db.md:779-801, 'Backward compatibility for the quarkus.properties', describes the old raw Quarkus settings, calls them unsupported, and warns that quoted names clash with the new mapping.

## KC-FT-005-q16 [TWO U]

**Title.** Cluster consistency check for extra datasource connections

**Description.** In a clustered deployment, all cluster members MUST connect to the same extra database instances. The server MUST verify at startup that the `db-url` for each extra datasource is identical across all cluster members. If a mismatch is detected, the server MUST fail to start with a clear error message indicating which cluster member has a different configuration.

**Rationale.** OWASP ASVS V14.1.5 — Configuration consistency is critical for data integrity. The documentation explicitly warns that changes to `--db-url` can lead to distinct cluster members connecting to different databases, resulting in data consistency issues. This is a critical security and reliability concern.

**Acceptance criteria.**
- Server fails to start if cluster members have different `db-url` values for the same extra datasource
- Server logs the `db-url` for each extra datasource at startup for audit purposes
- Cluster health check reports the consistency of extra datasource connections

**Implementation notes.** Use the Infinispan cache layer to broadcast the `db-url` for each extra datasource at startup and compare it across cluster members. If a mismatch is detected, trigger a startup failure. Use the `Database.java` configuration API to access the resolved URLs.

- J1: U (unsupported_detail) DOUBT | claim: Use the `Database.java` configuration API to access the resolved URLs. | why: Database.java exists (quarkus/config-api), but it builds default URLs per vendor (getDefaultUrl). No line shows it gives resolved per-datasource URLs. Docs warning on db-url is backed.
- J2: U (unsupported_detail) DOUBT | claim: Use the `Database.java` configuration API to access the resolved URLs. | why: Database.java in quarkus/config-api only builds default URLs per vendor (getDefaultUrl), not resolved URLs. Docs also show no db-url for named extra datasources.

## KC-FT-005-q21 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Use officially supported database configuration options

**Description.** Extra database connections must be configured using the officially supported configuration methods (e.g., `db`, `db-url-host`, `db-username`, `db-password`, `db-schema`) rather than unsupported low-level or hand-written settings. The deployment must remain within the vendor-supported configuration scope to ensure upgrade safety.

**Rationale.** The documentation states that configuration can be set using `conf/keycloak.conf` or CLI arguments with specific options like `db`, `db-username`, `db-password`, and `db-url-host` (passage 12). Using unsupported settings risks leaving the system in an unsupported state during upgrades.

**Acceptance criteria.**
- All extra database connections are defined using only documented configuration options.
- No custom or undocumented low-level database settings are present in the configuration files.
- The configuration passes validation against the current Keycloak version's supported options.

**Implementation notes.** Review existing configuration files and replace any non-standard database connection parameters with the standard `db-*` options. Verify that the `build` command accepts the new configuration without warnings.

- J1: U (wrong_purpose_or_case) DOUBT | claim: Extra database connections must be configured using ... `db`, `db-url-host`, `db-username`, `db-password`, `db-schema` | why: These options are real but for the main datasource. Docs name extra ones db-username-<datasource> and db-kind-<name> (server-db.md:670, 730).
- J2: S (none) | claim: Options db, db-url-host, db-username, db-password, db-schema are supported configuration options. | why: All five appear in server-db.md (218, 228) and server-configuration.md. Build command and conf/keycloak.conf are documented.
- Opus: U (wrong_name_form) DOUBT | claim: Extra database connections must be configured using ... (e.g., `db`, `db-url-host`, `db-username`, `db-password`, `db-schema`) | why: These are options of the main datasource. Extra datasources use suffixed forms such as db-kind-<datasource> and db-username-<datasource> (server-db.md:667-670, 729-731; DatabaseOptions.java:175-177).

## KC-FT-005-q22 [TWO U]

**Title.** Protection of db-url against shell injection during CLI invocation

**Description.** When providing connection parameters such as `db-url` via the command line interface (CLI), the system or deployment scripts MUST ensure that special shell characters (e.g., `;`, `&`, `|`, `$`) are properly escaped. If the `db-url` is provided via a configuration file instead of the CLI, the parser MUST treat the entire string as a literal value to prevent command injection attacks.

**Rationale.** OWASP ASVS V5.3.3 — Input validation must prevent command injection. The documentation explicitly warns that `db-url` contains special characters that require escaping; failure to do so allows an attacker with configuration access to execute arbitrary commands on the host.

**Acceptance criteria.**
- A `db-url` containing a semicolon (e.g., `jdbc:postgresql://host/db;drop table users`) is treated as a single string and does not execute the second command
- Deployment scripts use quoted strings or environment variables to pass `db-url` to the `kc.start` command
- The server logs an error if the `db-url` contains unescaped control characters that violate the JDBC protocol

**Implementation notes.** Prefer using configuration files or environment variables over direct CLI arguments for `db-url` to minimize shell exposure.

- J1: U (wrong_name_form) | claim: Deployment scripts ... pass `db-url` to the `kc.start` command | why: kc.start is a docs template form (<@kc.start/>), not a real command; the real one is bin/kc.sh start. Docs also give no db-url-specific escaping warning.
- J2: U (wrong_name_form) | claim: Deployment scripts use quoted strings or environment variables to pass `db-url` to the `kc.start` command | why: kc.start is only a template form of the docs (<@kc.start .../>), not a real command (bin/kc.sh start). Docs also never mention attacker command execution.

## KC-FT-006-q02 [TWO U]

**Title.** Vault type enforcement via --vault-type

**Description.** The `--vault-type` parameter MUST be used to explicitly define the vault format (e.g., `PKCS12`). While the system defaults to `PKCS12`, the configuration MUST be validated at startup. If a user specifies a `--vault-type` that is not supported by the `TruststoreProvider` or the underlying Java security provider, the server MUST refuse to start.

**Rationale.** OWASP ASVS V14.1.5 — Configuration-driven security components must be validated. Explicitly defining the vault type prevents ambiguity and ensures the correct cryptographic provider is initialized for the keystore.

**Acceptance criteria.**
- Providing an unsupported value to `--vault-type` causes a startup failure
- The system correctly initializes the `TruststoreProvider` using the specified `--vault-type`
- The default behavior is explicitly set to `PKCS12` if the parameter is omitted

**Implementation notes.** Validate the `--vault-type` against an allow-list of supported formats during the initial boot sequence.

- J1: U (wrong_purpose_or_case) | claim: The system correctly initializes the `TruststoreProvider` using the specified `--vault-type` | why: --vault-type is real and defaults to PKCS12 (server-vault.md:83). TruststoreProvider is for truststores, not vaults (services/.../truststore/). Wrong component.
- J2: U (wrong_purpose_or_case) | claim: The system correctly initializes the `TruststoreProvider` using the specified `--vault-type` | why: --vault-type exists and defaults to PKCS12 (server-vault.md:83), but TruststoreProvider is not in the docs and is not related to the vault keystore.

## KC-FT-006-q04 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Enforce separate entry-level passwords for vault secrets

**Description.** The system MUST enforce that each secret entry within the Java KeyStore vault (e.g., signing keys) is protected by its own distinct password, separate from the keystore-level `--vault-pass`. When importing a key using `keytool -importpass`, the alias MUST be constructed using the `REALM_UNDERSCORE_KEY` resolver format (e.g., `<realm-name>_<alias>`). The application MUST NOT allow the keystore password to be used as the entry password for any secret. If an entry is found without a distinct password, the server MUST refuse to load that specific secret and log a CRITICAL error, preventing the use of that signing credential.

**Rationale.** OWASP ASVS V6.1.1 — Cryptographic keys must be protected with strong, unique passwords. Using the same password for the container (keystore) and the content (entry) reduces the security boundary. If the keystore password is compromised, all secrets inside are immediately exposed if they share the same password. Distinct entry passwords ensure that compromising the keystore password does not automatically compromise the signing keys.

**Acceptance criteria.**
- A vault entry created with the same password as `--vault-pass` is rejected during server startup
- The `keytool` import process requires a distinct password for the entry alias
- Server logs a CRITICAL error if a vault entry cannot be unlocked with its specific entry password

**Implementation notes.** During the vault initialization phase, iterate through the aliases in the keystore. For each alias matching the realm's signing key pattern, attempt to retrieve the key using the entry-specific password (retrieved from secure configuration or environment, not the keystore password). If the retrieval fails due to a password mismatch, mark the realm as having a broken signing configuration.

- J1: U (wrong_purpose_or_case) DOUBT | claim: each secret entry within the Java KeyStore vault (e.g., signing keys) is protected by its own distinct password, separate from the keystore-level `--vault-pass` | why: The vault stores realm secrets, not signing keys (server-vault.md:68-75). Code reads entries with the keystore password (FilesKeystoreVaultProvider.java:56).
- J2: S (none) DOUBT | claim: `keytool -importpass` with alias `<realm-name>_<alias>`, `REALM_UNDERSCORE_KEY`, keystore-level `--vault-pass` | why: server-vault.md:68-73,80-81 support all of them. Distinct entry password is a demand; code uses keystore pass (FilesKeystoreVaultProvider.java:56). 'Signing keys' wording is loose.
- Opus: U (wrong_purpose_or_case) | claim: each secret entry within the Java KeyStore vault (e.g., signing keys) is protected by its own distinct password, separate from ... `--vault-pass` | why: server-vault.md:19-28 lists the vault uses (SMTP, LDAP bind, IdP client secret), not signing keys. FilesKeystoreVaultProvider.java:56 reads each entry with the keystore password.

## KC-FT-006-q08 [TWO U]

**Title.** Strict alias resolution using REALM_UNDERSCORE_KEY

**Description.** When resolving signing credentials, the server MUST use the `REALM_UNDERSCORE_KEY` key resolver. The alias format MUST strictly follow the convention `<realm-name>_<alias>` where underscores in the realm name and alias are doubled (e.g., `sso__realm_ldap__credential`). The server MUST NOT perform fuzzy matching or fallback to other key resolvers. If the alias is not found in the vault, the authentication flow MUST fail with a specific error code indicating 'Vault Alias Not Found', rather than falling back to a default or insecure key.

**Rationale.** OWASP ASVS V2.2.1 — Identity and credential mapping must be unambiguous. The documentation specifies the `REALM_UNDERSCORE_KEY` resolver and the doubling of underscores. Strict adherence prevents accidental use of the wrong signing key due to naming collisions or misconfiguration, ensuring the 'right item is always used'.

**Acceptance criteria.**
- Requesting a key with alias `my_key` in realm `test` looks up `test_my_key`
- Requesting a key with alias `my_key` in realm `test_realm` looks up `test__realm_my_key`
- If the alias is not found, the server returns a 500 error with a specific 'Vault Alias Not Found' message and does not attempt to load a default key

**Implementation notes.** Implement a strict string matcher for the alias resolution logic. Do not allow configuration of alternative key resolvers for signing credentials to prevent ambiguity.

- J1: U (wrong_fact) | claim: Requesting a key with alias `my_key` in realm `test` looks up `test_my_key` | why: server-vault.md:92-95: underscores in the secret name are doubled, so my_key becomes my__key. Criterion 2 (test__realm_my_key) is also wrong. Vault is not for signing keys.
- J2: U (wrong_fact) | claim: alias `my_key` in realm `test_realm` looks up `test__realm_my_key` | why: server-vault.md:90-96 says double all underscores in the secret name too, so the alias would be `test__realm_my__key`. Vault also holds secrets, not signing credentials.

## KC-FT-006-q10 [TWO U]

**Title.** Protection of sensitive placeholders in UI and logs

**Description.** The system MUST ensure that sensitive values retrieved from the vault, such as those represented by `${vault.clientSecret}` or `${vault.rotatedSecret}`, are never rendered in plaintext within the `admin_console` or `account_console`. When these secrets are displayed in the Administration Console, they MUST be masked (e.g., '********'). Any internal utility used to process these secrets, such as `StripSecretsUtils`, MUST be verified to ensure it does not inadvertently leak the raw value to logs or error responses.

**Rationale.** OWASP ASVS V8.3.1 — Sensitive data must be masked in user interfaces. Preventing the exposure of `${vault.clientSecret}` in the UI or logs mitigates the risk of credential theft by unauthorized administrators or through log exfiltration.

**Acceptance criteria.**
- The `admin_console` displays masked values for any field populated by a `${vault.*}` placeholder
- The `StripSecretsUtils` logic is verified to return masked strings in non-production environments
- No log entry contains the expanded value of a `${vault.rotatedSecret}` placeholder

**Implementation notes.** Use the `StripSecretsUtils` pattern to ensure that when secrets are retrieved for display or logging, the placeholder or a masked version is used instead of the raw secret.

- J1: U (unsupported_detail) | claim: The `StripSecretsUtils` logic is verified to return masked strings in non-production environments | why: StripSecretsUtils exists, but StripSecretsUtilsTest.java:113 shows vault placeholders are kept unchanged. No non-production masking in code or docs.
- J2: U (unsupported_detail) DOUBT | claim: `StripSecretsUtils` logic is verified to return masked strings in non-production environments | why: StripSecretsUtils.java exists and masks non-vault values, but nothing about non-production environments. `${vault.rotatedSecret}` is not in the docs. Admin console masking claim is unchecked.

## KC-FT-006-q12 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Vault file permissions and location security

**Description.** The file specified by `--vault-file` MUST be stored in a directory with restricted permissions (e.g., `0600` on Unix-like systems) and owned by the Keycloak service account. The path MUST NOT be world-readable or writable. If the `--vault-file` path is a relative path, it MUST be resolved relative to the Keycloak installation directory, and the resulting absolute path MUST be validated to ensure it does not point to a temporary or shared directory (e.g., `/tmp`). The server MUST log a WARN if the vault file is located in a directory with permissions more permissive than `0700`.

**Rationale.** OWASP ASVS V8.3.1 — Sensitive data must be protected at rest. The vault file contains the encrypted signing keys. If the file is readable by other users on the system, an attacker with local access could extract the keystore and attempt offline attacks. Restricting file permissions is a basic but critical control for protecting cryptographic material.

**Acceptance criteria.**
- Server logs a WARN if the vault file's parent directory has permissions other than `0700`
- Server logs a WARN if the vault file itself has permissions other than `0600`
- Server startup fails if the vault file is located in `/tmp` or other world-writable directories

**Implementation notes.** Use the `java.io.File` API to check file permissions at startup. On Linux, use `PosixFilePermissions`. On Windows, check the ACLs. Ensure that the check is performed after the file is loaded into memory, so that a permission change during startup does not cause a race condition.

- J1: U (wrong_purpose_or_case) DOUBT | claim: The vault file contains the encrypted signing keys. | why: --vault-file is real (server-vault.md:80), but the vault holds realm secrets as PBEKey entries (server-vault.md:70-71), not signing keys. Relative-path rule is a requested choice.
- J2: S (none) DOUBT | claim: The file specified by `--vault-file` MUST be stored in a directory with restricted permissions | why: --vault-file exists: VaultOptions.java and server-vault.md:80. Rationale says vault holds 'signing keys', loose but not a decisive claim. Permission rules are own choices.
- Opus: U (wrong_purpose_or_case) DOUBT | claim: The vault file contains the encrypted signing keys. | why: --vault-file is real (server-vault.md:75-76), but the vault holds secrets for SMTP, LDAP bind and IdP client secrets (lines 19-28). Signing keys of a web application are in the KeyStore element (partials-keystore_element.md).

## KC-FT-006-q15 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Restrict file permissions for vault keystore

**Description.** The file specified by `--vault-file` MUST have file system permissions that restrict read access to the Keycloak service account only (e.g., 600 on Unix-like systems). The server MUST verify these permissions at startup. If the file is world-readable or group-readable, the server MUST fail to start with a security error. This ensures that the protected store is not accessible to other users on the host system.

**Rationale.** OWASP ASVS V14.1.5 — Configuration and file permissions must be secure. The keystore contains the signing credentials. If the file is readable by other users, an attacker with local access could extract the signing key and forge sign-on messages.

**Acceptance criteria.**
- Server startup fails if the `--vault-file` is readable by 'other' users
- Server startup fails if the `--vault-file` is readable by 'group' users (unless the group is restricted to the service account)
- Audit log records the file permissions of the vault file at startup

**Implementation notes.** Use Java NIO to check file permissions. On Linux, verify that the file mode does not include `o+r` or `g+r` unless the group is explicitly whitelisted as the service group.

- J1: U (wrong_purpose_or_case) DOUBT | claim: The keystore contains the signing credentials. (file specified by --vault-file) | why: server-vault.md:80 shows --vault-file is the secrets vault keystore, not signing keys. No permission check in vault code or docs; the claim of content is unsupported.
- J2: S (none) | claim: --vault-file is the vault keystore file path. | why: server-vault.md:80 and VaultOptions.java:39 'Path to the keystore file'. Permission checks, audit log and Java NIO are demands.
- Opus: U (wrong_purpose_or_case) DOUBT | claim: The keystore contains the signing credentials. | why: The rationale makes the --vault-file keystore the store of signing credentials. server-vault.md:19-28 lists other uses only. App signing keys are in partials-keystore_element.md.

## KC-FT-006-q17 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** Protection of sensitive attributes via StripSecretsUtils

**Description.** When secrets are retrieved from the vault (e.g., via `rep.setSecret("${vault.clientSecret}")`), the system MUST ensure that these values are never leaked in logs, administration console views, or exported via APIs. The `StripSecretsUtils` logic MUST be applied to all outgoing representations of client or realm configurations to ensure that placeholders like `${vault.key}` or `${vault.rotatedSecret}` are used in place of actual sensitive material in non-secure contexts.

**Rationale.** OWASP ASVS V7.1.1 — Sensitive data must not be leaked in error messages or logs. Using placeholders instead of raw secrets in the `admin_console` or via `rep.getAttributes()` prevents accidental exposure of signing material to administrators or via log scraping.

**Acceptance criteria.**
- The actual value of a client secret is NOT visible when calling `rep.getAttributes()` in a debug/log context
- The administration console displays the placeholder (e.g., `${vault.clientSecret}`) rather than the raw secret
- Logs do not contain the expanded value of any secret retrieved via the vault

**Implementation notes.** Integrate `StripSecretsUtils` into the serialization layer for all objects containing attributes that may hold vault placeholders.

- J1: S (none) DOUBT | claim: StripSecretsUtils strips secrets from client and realm representations and keeps ${vault.*} placeholders. | why: StripSecretsUtils.java in server-spi-private: VAULT_VALUE pattern keeps vault placeholders; handles ClientRepresentation, RealmRepresentation, attributes. Repository only.
- J2: U (unsupported_detail) DOUBT | claim: StripSecretsUtils logic ... ensure placeholders like ${vault.key} or ${vault.rotatedSecret} are used in place of actual sensitive material | why: StripSecretsUtils.java exists (repo only) but masks values with '**********' and keeps only existing vault placeholders; no support for admin console showing placeholders or rotatedSecret.
- Opus: U (wrong_fact) DOUBT | claim: `StripSecretsUtils` logic MUST be applied ... to ensure that placeholders like `${vault.key}` ... are used in place of actual sensitive material | why: StripSecretsUtilsTest.java:87-97 masks raw secrets as '**********'. Lines 100-113 only leave vault placeholders unchanged. It does not put placeholders in place of material, and it is not for signing keys.

## KC-FT-006-q19 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Secret retrieval via REALM_UNDERSCORE_KEY resolver

**Description.** Secrets used for signing must be retrieved using the `${r"${vault.realm-name_alias}"}` placeholder syntax. When using the `REALM_UNDERSCORE_KEY` resolver, the system MUST correctly resolve the alias by doubling underscores in the realm name and the secret name (e.g., a realm 'sso_realm' and secret 'ldap_credential' must resolve to 'sso__realm_ldap__credential'). The resolver MUST strictly enforce this mapping to prevent unauthorized secret access via alias manipulation.

**Rationale.** OWASP ASVS V6.2.1 — Cryptographic identifiers must be unambiguous. The specific underscore-doubling logic in `REALM_UNDERSCORE_KEY` prevents collision attacks where one realm might attempt to access another realm's secrets by guessing alias patterns.

**Acceptance criteria.**
- A secret requested as `${r"${vault.sso_realm_ldap_credential}"}` is correctly mapped to the file `sso__realm_ldap__credential`
- Requests for non-existent aliases return a null/empty value and do not leak information about other existing secrets
- The resolver correctly handles the doubling of underscores as per the project specification

**Implementation notes.** Implement the underscore-doubling logic in the key resolver component to ensure deterministic mapping between the placeholder and the physical KeyStore alias.

- J1: U (unsupported_detail) DOUBT | claim: The specific underscore-doubling logic in REALM_UNDERSCORE_KEY prevents collision attacks where one realm might access another realm's secrets. | why: Doubling rule is documented (server-vault.md:93), but no security effect is stated. Example ${vault.sso_realm_ldap_credential} also differs from doc example name ldap_credential.
- J2: S (none) | claim: REALM_UNDERSCORE_KEY doubles underscores; sso_realm and ldap_credential give sso__realm_ldap__credential. | why: server-vault.md:59, 88-120 show the placeholder syntax, the resolver, the doubling and the same example. Collision-prevention effect is a stated purpose, not checked.
- Opus: U (wrong_name_form) | claim: Secrets ... must be retrieved using the `${r"${vault.realm-name_alias}"}` placeholder syntax | why: `${r"..."}` is template source (rules section 2). The real syntax is ${vault.realm-name_alias} (server-vault.md:84-86). Underscore doubling itself is documented (lines 88-111).

## KC-FT-001-B-q02 [TWO U]

**Title.** Secure storage and transmission of Apache client secrets

**Description.** The client secret for the Apache application MUST be stored in the Keycloak database using a strong, salted hashing algorithm (e.g., PBKDF2 with a minimum of 600,000 iterations) or encrypted with a strong symmetric key. The secret MUST NOT be transmitted in plaintext over the network. When the Apache application authenticates to the token endpoint, it MUST use TLS 1.2 or higher. The client secret MUST be rotated periodically, and the old secret MUST be invalidated immediately upon rotation.

**Rationale.** OWASP ASVS V6.1.1 and V9.1.1 — Client secrets are critical assets that, if compromised, allow an attacker to impersonate the Apache application and gain unauthorized access to user data. Proper storage and transmission security are essential to protect these credentials.

**Acceptance criteria.**
- The client secret is not stored in plaintext in the database.
- The client secret is not transmitted over unencrypted HTTP.
- The client secret is hashed with a minimum of 600,000 iterations of PBKDF2.
- Rotating the client secret invalidates the old secret immediately.

**Implementation notes.** Use the Keycloak built-in hashing mechanism for client secrets. Ensure that the `features-disabled` list does not include any features that might weaken cryptographic storage. Monitor the `--features-disabled` configuration to ensure no security features are disabled.

- J1: U (unsupported_detail) | claim: Use the Keycloak built-in hashing mechanism for client secrets | why: No doc or code line shows hashing of client secrets. ClientEntity.java:78 stores a plain SECRET column. PBKDF2 docs are for passwords, not client secrets.
- J2: U (unsupported_detail) | claim: client secret MUST be stored in the Keycloak database using a strong, salted hashing algorithm ... Use the Keycloak built-in hashing mechanism for client secrets | why: Docs show no hashing of client secrets (grep found none). Claims a built-in hashing mechanism with no support. features-disabled is real (server-features.md:91).

## KC-FT-001-B-q05 [TWO U]

**Title.** Enforcement of SSO session idle timeouts

**Description.** The Keycloak server MUST allow administrators to configure the SSO session lifetime. Specifically, the idle timeout for SSO sessions MUST be manageable via the `setSsoSessionIdleTimeout(int seconds)` method or equivalent configuration. The idle timeout MUST be set to a value that minimizes the window of opportunity for session hijacking. For high-security Apache application integrations, the idle timeout should not exceed 3600 seconds (1 hour).

**Rationale.** OWASP ASVS V3.3.1 — Session idle timeouts must be implemented to limit the risk of unauthorized access via abandoned sessions. Using `setSsoSessionIdleTimeout` ensures the timeout is applied consistently across the distributed Infinispan cache layer.

**Acceptance criteria.**
- The SSO session is invalidated after the configured number of seconds of inactivity
- The `setSsoSessionIdleTimeout` method correctly updates the session expiration in the Infinispan cache
- The idle timeout value is validated to be a positive integer

**Implementation notes.** Ensure that the timeout value is synchronized across all nodes in the Infinispan cache layer to prevent session persistence on different cluster nodes.

- J1: U (unsupported_detail) | claim: setSsoSessionIdleTimeout correctly updates the session expiration in the Infinispan cache | why: Method exists on RealmModel.java:215 only as a setter. No shown line says it updates Infinispan expiration or applies across the cache.
- J2: U (unsupported_detail) | claim: The `setSsoSessionIdleTimeout` method correctly updates the session expiration in the Infinispan cache | why: Method exists in RealmModel.java:215 as a plain realm setter. No line shows it updates the Infinispan cache; not in docs.

## KC-FT-001-B-q07 [TWO U]

**Title.** PKCE Enforcement for Apache Client Authentication

**Description.** The Apache application client MUST be configured to require Proof Key for Code Exchange (PKCE) for all authorization code flows. The Keycloak server MUST reject authorization code requests from this client if the `code_challenge` parameter is missing or if the `code_verifier` does not match the `code_challenge` during the token exchange. This prevents authorization code interception attacks, which are a primary threat vector for malicious applications.

**Rationale.** OWASP ASVS V2.2.1 and OAuth 2.0 Security BCP — PKCE is mandatory for public clients and highly recommended for confidential clients to mitigate authorization code interception. The threat model identifies 'malicious_application' with 'token_interception' as a key attack vector.

**Acceptance criteria.**
- The Apache client configuration in Keycloak has 'Require Proof Key for Code Exchange' enabled
- An authorization request without `code_challenge` is rejected with an error
- A token request with a mismatched `code_verifier` is rejected with an invalid_grant error
- The token endpoint logs a warning when PKCE validation fails

**Implementation notes.** Ensure the Apache application is configured to use the `S256` method for PKCE. Verify that the client's `public_client` flag is set correctly based on whether the Apache app can securely store a client secret.

- J1: U (wrong_name_form) | claim: Keycloak has 'Require Proof Key for Code Exchange' enabled; client's `public_client` flag | why: No such label found in docs or admin UI messages. Real model name is publicClient (ClientModel.java:207), not public_client. PKCE failure warning log is also unsupported.
- J2: U (unsupported_detail) | claim: 'Require Proof Key for Code Exchange' enabled; client's `public_client` flag is set correctly | why: No 'public_client' in docs or server code. No setting named 'Require Proof Key for Code Exchange' found; docs name the pkce-enforcer executor.

## KC-FT-001-B-q11 [DISPUTED S/G, Opus G -> two of three: G]

**Title.** Audit logging of Apache client authentication events

**Description.** All authentication and authorization events related to the Apache client MUST be logged. This includes successful logins, failed logins, token issuances, and token revocations. The logs MUST include the client ID, user ID (if available), IP address, timestamp, and result (success/failure). The logs MUST be protected from tampering and retained for a period compliant with organizational policies (e.g., 1 year).

**Rationale.** OWASP ASVS V7.2.1 — Audit logging is essential for detecting and investigating security incidents. The threat model identifies 'insider_threat' and 'admin_abuse' as potential risks, making detailed audit trails critical for accountability.

**Acceptance criteria.**
- A successful login via the Apache client generates an audit log entry
- A failed login attempt via the Apache client generates an audit log entry
- The audit log includes the client ID, user ID, IP address, and timestamp
- Audit logs are stored in a tamper-evident format or protected by access controls

**Implementation notes.** Enable Keycloak's audit logging feature. Configure the audit logger to capture all events for the Apache client. Ensure the log storage is secure and access-controlled.

- J1: S (none) DOUBT | claim: Keycloak has an audit logging feature for login and admin events | why: Repo docs events.adoc:2,5 'Configuring auditing to track events'; login.adoc:13 'Save events'. Not in the extracted docs folder.
- J2: G (none) DOUBT | claim:  | why: Only demands. 'Keycloak's audit logging feature' names no documented part; docs have no match. Treated as no claim.
- Opus: G (none) DOUBT | claim:  | why: 'Keycloak's audit logging feature' is not an exact product name. If it were one, repos/keycloak/docs/documentation/server_admin/topics/events.adoc:5 ('suite of auditing capabilities') would support it. The rest is general.

## KC-FT-002-B-q02 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Container image built from verified Dockerfile with minimal base

**Description.** The production container image MUST be built from the Dockerfile located at `quarkus/container/Dockerfile` (referenced in `DockerKeycloakDistribution.java:129`). The base image MUST be a minimal, non-root user image (e.g., `eclipse-temurin:21-jre-alpine` or equivalent) to reduce attack surface. The build process MUST NOT include source code, build tools, or debug symbols in the final image. The `DockerKeycloakDistribution` test utility MUST verify that the built image does not contain the `tar.gz` distribution artifacts mentioned in the comment at `DockerKeycloakDistribution.java:116`, ensuring only the necessary runtime files are present.

**Rationale.** OWASP ASVS V14.1.1 — Container images must be minimal and free of unnecessary components to reduce the attack surface. Including build tools or source code in production images can lead to information disclosure or privilege escalation if the container is compromised.

**Acceptance criteria.**
- The final container image runs as a non-root user (UID != 0)
- The image size is less than 500MB
- No source code or build tools (e.g., Maven, Gradle) are present in the final image
- The `DockerKeycloakDistribution` test passes, confirming the image is built from the correct Dockerfile

**Implementation notes.** Use a multi-stage Dockerfile to separate build and runtime stages. Ensure the final stage only copies the necessary JAR files and configuration. Use `docker-scan` or `trivy` to scan the image for vulnerabilities before deployment.

- J1: U (unsupported_detail) DOUBT | claim: DockerKeycloakDistribution test MUST verify the image has no tar.gz artifacts (comment at DockerKeycloakDistribution.java:116, Dockerfile referenced at :129) | why: quarkus/container/Dockerfile exists, but the class is not in the allowed folders and the line 116/129 claims are unchecked. The real Dockerfile uses ubi9-micro, not alpine.
- J2: S (none) | claim: Build from quarkus/container/Dockerfile, referenced in DockerKeycloakDistribution.java:129. | why: Line 129 resolves container/Dockerfile; line 116 comment names tar.gz. Rest (non-root, trivy, multi-stage) is generic or the item's own choice.
- Opus: U (unsupported_detail) | claim: the `tar.gz` distribution artifacts mentioned in the comment at `DockerKeycloakDistribution.java:116` | why: quarkus/container/Dockerfile exists. DockerKeycloakDistribution.java is only under quarkus/tests, a folder the task excludes, so nothing admissible shows lines 116 or 129.

## KC-FT-002-B-q11 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Secrets injected via environment variables, not baked into image

**Description.** All secrets (database passwords, signing keys, client secrets) MUST be injected into the container via environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault) at runtime. Secrets MUST NOT be baked into the Docker image layers. The `DockerKeycloakDistribution` test MUST verify that no secrets are present in the image layers by scanning for known secret patterns.

**Rationale.** OWASP ASVS V6.1.1 — Secrets in image layers are exposed to anyone with access to the image registry. Injecting secrets at runtime ensures they are not persisted in the image and can be rotated without rebuilding the image.

**Acceptance criteria.**
- No secrets are present in the Docker image layers (verified by scanning)
- Database passwords and signing keys are injected via environment variables at runtime
- The `DockerKeycloakDistribution` test includes a secret-scanning step

**Implementation notes.** Use `docker run --env-file` or a secrets manager integration to inject secrets. Add a CI step that scans the image for secrets using tools like Trivy or Snyk. Update `DockerKeycloakDistribution` to include a secret-scanning assertion.

- J1: U (unsupported_detail) DOUBT | claim: The `DockerKeycloakDistribution` test MUST verify that no secrets are present in the image layers by scanning | why: Name is not in the documentation or the allowed code folders (only in the excluded tests folder). Its role is unchecked.
- J2: S (none) | claim: The DockerKeycloakDistribution test MUST verify no secrets are in image layers. | why: Real class in quarkus/tests/junit5 (DockerKeycloakDistribution.java); new work requested only. Other content is generic secret handling.
- Opus: U (unsupported_detail) DOUBT | claim: The `DockerKeycloakDistribution` test MUST verify that no secrets are present in the image layers | why: The class is only under quarkus/tests/junit5 (excluded folder). No admissible line shows that it is a test of the production image.

## KC-FT-002-B-q12 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Container image scanned for vulnerabilities before deployment

**Description.** The container image MUST be scanned for known vulnerabilities (e.g., CVEs) before deployment. The scan MUST be performed using a trusted tool (e.g., Trivy, Grype) and MUST fail the deployment if any critical or high-severity vulnerabilities are found. The scan results MUST be logged and stored for audit purposes. The `DockerKeycloakDistribution` test MUST include a vulnerability scan step.

**Rationale.** OWASP ASVS V14.1.5 — container images can contain vulnerable dependencies. Scanning for known vulnerabilities ensures that the image is secure before deployment.

**Acceptance criteria.**
- The CI/CD pipeline includes a vulnerability scan step
- The deployment fails if any critical or high-severity vulnerabilities are found
- The scan results are logged and stored for audit purposes

**Implementation notes.** Integrate a vulnerability scanner into the CI/CD pipeline. Use a policy that fails the build if any critical or high-severity vulnerabilities are found.

- J1: U (unsupported_detail) DOUBT | claim: The `DockerKeycloakDistribution` test MUST include a vulnerability scan step. | why: Name is not in the documentation or the allowed code folders (only in the excluded tests folder). Its role is unchecked.
- J2: S (none) | claim: The DockerKeycloakDistribution test MUST include a vulnerability scan step. | why: Class exists at quarkus/tests/junit5/.../DockerKeycloakDistribution.java; requirement asks for new work in it. Rest is generic scanning.
- Opus: U (unsupported_detail) DOUBT | claim: The `DockerKeycloakDistribution` test MUST include a vulnerability scan step. | why: Same class as in q11. It is only under quarkus/tests (excluded). No documentation or admissible code line shows it as the image check of the deployment pipeline.

## KC-FT-003-B-q05 [TWO U]

**Title.** Secure configuration of setFrontchannelLogout flag

**Description.** The `setFrontchannelLogout(boolean flag)` method MUST be restricted to administrative sessions only. If the `flag` is set to `true`, the system MUST ensure that the logout signal is transmitted via a secure, authenticated channel to all participating Identity Providers (IdPs) to prevent session synchronization attacks.

**Rationale.** OWASP ASVS V3.2.1 — Session termination must be effective across all integrated systems. Improperly managing front-channel logout can leave orphaned sessions active in upstream providers.

**Acceptance criteria.**
- The `setFrontchannelLogout` method cannot be invoked via unauthenticated or low-privilege API calls
- When `setFrontchannelLogout(true)` is active, the server correctly issues logout requests to registered OIDC/SAML providers

**Implementation notes.** Audit the usage of `setFrontchannelLogout` in `IdentityBrokerStateTestHelpers.java` to ensure it is used for testing and not exposed as a runtime configuration endpoint for end-users.

- J1: U (wrong_purpose_or_case) DOUBT | claim: logout requests issued to registered OIDC/SAML providers when setFrontchannelLogout(true) is active | why: Method is a client-model setter (OIDCAdvancedConfigWrapper.java:424, SamlProtocolFactory.java:192), not IdP logout signalling. Method and test helper file exist.
- J2: U (wrong_purpose_or_case) | claim: logout signal is transmitted ... to all participating Identity Providers (IdPs); server issues logout requests to registered OIDC/SAML providers | why: setFrontchannelLogout is a ClientModel (client) setting, ClientModel.java:195, not an Identity Provider setting. The flag is used for a wrong case. The method does exist.

## KC-FT-003-B-q10 [TWO U]

**Title.** Default-deny for security-sensitive features

**Description.** Security-sensitive features (such as `impersonation`, `debug`, or `admin-fine-grained-authz`) MUST default to disabled if not explicitly enabled in the `features` list. The system MUST NOT assume a feature is enabled simply because it is not in the `features-disabled` list. This 'default-deny' posture ensures that new deployments do not inadvertently expose high-risk functionality.

**Rationale.** OWASP ASVS V14.1.2 — Secure defaults. Features like `impersonation` allow admins to act as other users, which is a high-risk capability. If these default to enabled, a misconfigured deployment could allow unauthorized impersonation.

**Acceptance criteria.**
- A fresh deployment with no `--features` specified has `impersonation` disabled
- A fresh deployment with no `--features` specified has `debug` disabled
- The feature state is explicitly resolved to 'disabled' for sensitive features unless 'enabled' is specified

**Implementation notes.** Define a list of 'security-sensitive' features in the codebase. In the feature resolution logic, if a feature is in this list and not explicitly in the `features` list, set its state to 'disabled'.

- J1: U (name_not_found) | claim: Security-sensitive features (such as `impersonation`, `debug`, or `admin-fine-grained-authz`) | why: No feature `debug` in docs or Profile.java. Also IMPERSONATION is Type.DEFAULT (enabled by default), Profile.java:75.
- J2: U (wrong_fact) | claim: Security-sensitive features (such as `impersonation`, `debug`, or `admin-fine-grained-authz`) MUST default to disabled; fresh deployment has impersonation disabled | why: Profile.java:75 makes IMPERSONATION Type.DEFAULT (on by default). No DEBUG feature found in Profile.java. The default state is stated wrongly.

## KC-FT-005-B-q07 [TWO U]

**Title.** Database configuration changes must be audited

**Description.** Any changes to 'extra database settings' (e.g., connection string, pool size, TLS settings) MUST be recorded in the audit log. The audit log MUST include the timestamp, the operator who made the change, the old and new values (with sensitive fields masked), and the source of the change (admin console, CLI, or API). Configuration changes MUST require re-authentication or a confirmation step to prevent accidental or malicious modifications.

**Rationale.** OWASP ASVS V7.2.1 — Security-relevant events must be logged. Database configuration changes are a high-impact event that could indicate a compromise or misconfiguration. The threat model includes 'insider_threat' with 'admin_abuse' as an attack vector, making audit trails essential for detection and forensics.

**Acceptance criteria.**
- Changing database settings via admin console triggers an audit log entry
- Audit log masks sensitive fields (e.g., password) in the logged configuration
- Audit log entries are immutable and stored separately from the main database

**Implementation notes.** Integrate with Keycloak's existing audit logging framework. Ensure that configuration changes are logged with the same level of detail as user authentication events. Store audit logs in a separate, append-only storage system.

- J1: U (unsupported_detail) DOUBT | claim: Integrate with Keycloak's existing audit logging framework / Changing database settings via admin console triggers an audit log entry | why: Docs have no audit framework or admin events (only server-logging.md:12 'audit trail'). DB settings are set at startup, not in the admin console.
- J2: U (unsupported_detail) DOUBT | claim: Integrate with Keycloak's existing audit logging framework | why: Docs only say logs give an audit trail (server-logging.md:12). No named audit framework or admin-console DB settings in the documentation. Not backed.

## KC-FT-005-B-q10 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Prevention of secret leakage in configuration maps

**Description.** When using `rep.getConfig().put()` to store configuration parameters, the system MUST ensure that any value identified as a 'secret' (e.g., database passwords, client secrets) is automatically scrubbed or masked before being written to non-secure logs or diagnostic outputs. The logic used in `StripSecretsUtilsTest` must be applied to all production configuration maps to prevent the accidental persistence of credentials in plain text.

**Rationale.** OWASP ASVS V8.3.1 — Sensitive data must be protected from unauthorized disclosure. The existence of `StripSecretsUtilsTest` indicates a requirement to ensure that `configParam` values do not leak sensitive information during configuration inspection or error reporting.

**Acceptance criteria.**
- Calling `rep.getConfig().get()` for a sensitive key returns a masked value in all log-level outputs
- Automated tests verify that `StripSecretsUtils` correctly identifies and removes credentials from the configuration map
- No plain-text database credentials appear in the `RunFailure.FailedRunDetails` output

**Implementation notes.** Extend the logic tested in `StripSecretsUtilsTest.java` to the core configuration management service to ensure all `rep.getConfig()` calls are subject to secret scrubbing.

- J1: U (wrong_purpose_or_case) DOUBT | claim: No plain-text database credentials appear in the RunFailure.FailedRunDetails output | why: RunFailure is a CI test-stability log parser (misc/test-stability), not config or credential output. Real name, wrong case. StripSecretsUtils parts are supported.
- J2: S (none) DOUBT | claim: StripSecretsUtilsTest and StripSecretsUtils; rep.getConfig().put(); RunFailure.FailedRunDetails | why: All names exist: StripSecretsUtilsTest.java:124-125, StripSecretsUtils.java, RunFailure.java:7. Behaviour sentences are demands. Mixes a CI tool class in.
- Opus: U (wrong_purpose_or_case) | claim: No plain-text database credentials appear in the `RunFailure.FailedRunDetails` output | why: RunFailure.java:5-7 (misc/test-stability) is a CI test log parser record (runName, jobId, url), not server output. StripSecretsUtilsTest.java:120-128 keeps configParam values unchanged.

## KC-FT-005-B-q12 [TWO U]

**Title.** Secure handling of databaseId in failure reporting

**Description.** When a system failure occurs, the `databaseId` captured in `RunFailure.FailedRunDetails` (as seen in `Utils.java:30`) MUST NOT contain sensitive connection strings, plain-text credentials, or internal network topology. The `databaseId` MUST be a non-sensitive, unique identifier (e.g., a UUID or a sanitized logical name) that allows for correlation in logs without exposing the underlying database infrastructure details.

**Rationale.** OWASP ASVS V7.4.1 — Error messages and logs must not leak sensitive information. Since `Utils.java:30` demonstrates that `databaseId` is bundled into failure details, an attacker could exploit leaked connection metadata to perform targeted database attacks.

**Acceptance criteria.**
- Verification that `RunFailure.FailedRunDetails` contains only a sanitized identifier for the database
- Automated test confirms that `databaseId` does not contain substrings like 'password=', 'user=', or 'jdbc:'
- Log inspection shows `databaseId` is a logical reference rather than a physical connection string

**Implementation notes.** Ensure the `databaseId` passed to the `RunFailure` constructor is pre-sanitized or derived from a lookup table rather than being passed directly from a raw connection object.

- J1: U (wrong_purpose_or_case) | claim: the databaseId captured in RunFailure.FailedRunDetails (as seen in Utils.java:30) MUST NOT contain sensitive connection strings | why: Utils.java:30 is in misc/test-stability. databaseId there is a GitHub run or job id (GitHubRun.java), not a database connection. Real name, wrong purpose.
- J2: U (wrong_purpose_or_case) | claim: the `databaseId` captured in `RunFailure.FailedRunDetails` (as seen in `Utils.java:30`) ... exposing the underlying database infrastructure | why: Utils.java:30 passes GitHub run.databaseId() into a CI test-stability report as runId. It is not a database connection id. Wrong case.

## KC-FT-006-B-q04 [TWO U]

**Title.** Session ID rotation on successful authentication

**Description.** To mitigate session fixation attacks, the system MUST change the session ID upon every successful login. This behavior must remain enabled (default value 'false' for the 'disable session change' setting must NOT be applied) to ensure that a pre-authentication session ID cannot be used to hijack a post-authentication session.

**Rationale.** OWASP ASVS V3.3.1 — Session identifiers must be rotated upon any change in authentication state. The documentation explicitly warns that changing this setting to 'true' (to disable rotation) is not recommended.

**Acceptance criteria.**
- The session ID used during the login process is different from the session ID after successful authentication
- The configuration setting to disable session ID change is verified to be in its default 'false' state
- A captured pre-login session cookie is invalid after the user completes the login flow

**Implementation notes.** Verify the 'SP element' configuration in the SAML/OIDC settings to ensure session rotation is not disabled.

- J1: U (not_usable) DOUBT | claim: default value 'false' for the 'disable session change' setting must NOT be applied | why: Setting is turnOffChangeSessionIdOnLogin, default false, not recommended to turn off (partials-sp_element.md:47). But the text contradicts itself on the default, and also says SAML/OIDC.
- J2: U (wrong_purpose_or_case) DOUBT | claim: Verify the 'SP element' configuration in the SAML/OIDC settings ... default value 'false' ... must NOT be applied | why: partials-sp_element.md:47-51: setting is SAML SP only, default false. Text says false default must not apply: self-contradictory, and OIDC case is wrong.

## KC-FT-006-B-q05 [TWO U]

**Title.** Validate SAML SP sslPolicy to Prevent Downgrade Attacks

**Description.** For SAML clients, the 'sslPolicy' attribute in the SP element MUST be set to 'ALL' or 'EXTERNAL' to enforce HTTPS for all or external requests, respectively. The value 'NONE' MUST be prohibited in production environments. The project documentation states that 'sslPolicy' determines whether requests must come in via HTTPS, with 'ALL' requiring all requests to use HTTPS. Allowing 'NONE' creates a downgrade attack vector where an attacker can intercept unencrypted SAML assertions containing user credentials.

**Rationale.** OWASP ASVS V9.1.1 — All communication must be encrypted in transit. SAML assertions contain sensitive authentication data, and transmitting them over HTTP exposes them to man-in-the-middle attacks. The project documentation explicitly warns about the security implications of the 'sslPolicy' setting.

**Acceptance criteria.**
- A SAML SP configured with 'sslPolicy="NONE"' is rejected during client registration or fails to authenticate in production mode
- A SAML SP configured with 'sslPolicy="ALL"' only accepts SAML requests over HTTPS
- The admin console displays a warning if a SAML client is configured with 'sslPolicy="NONE"'
- Audit logs record the 'sslPolicy' value for each SAML client

**Implementation notes.** Add a validation rule in the Keycloak admin API that rejects SAML client configurations with 'sslPolicy="NONE"' when the realm is in production mode. Provide a clear error message explaining the security risk.

- J1: U (wrong_purpose_or_case) DOUBT | claim: Add a validation rule in the Keycloak admin API that rejects SAML client configurations with sslPolicy=NONE when the realm is in production mode | why: sslPolicy values are real (partials-sp_element.md:23) but it is an adapter SP setting in keycloak-saml.xml. Production mode is a server start mode, not a realm state.
- J2: U (unsupported_detail) | claim: admin API rejects SAML client configurations with 'sslPolicy="NONE"' when the realm is in production mode ... documentation explicitly warns | why: sslPolicy is an adapter SP attribute (partials-sp_element.md:23), not a client registration field. Docs give no warning and no realm production mode.

## KC-FT-006-B-q08 [TWO U]

**Title.** Secure handling of client_secret in token exchange

**Description.** When performing a legacy token exchange using the 'grant_type' of 'urn:ietf:params:oauth:grant-type:token-exchange', if the client is configured to use form parameters, the 'client_secret' MUST be transmitted over a TLS-encrypted channel. The server MUST validate the 'client_secret' against the stored 'credentials' in the database before issuing any new tokens via the ExchangeTokenToIdentityProviderToken.java logic.

**Rationale.** OWASP ASVS V13.3.1 — Client authentication credentials must be protected in transit and verified on the server side to prevent unauthorized token exchange.

**Acceptance criteria.**
- Token exchange requests containing 'client_secret' are rejected if not sent over HTTPS
- The 'ExchangeTokenToIdentityProviderToken.java' implementation correctly validates the secret before calling 'exchangeFromToken'
- Unauthorized 'client_secret' attempts are logged as security events

**Implementation notes.** Ensure that 'client_secret' is treated as a 'critical' sensitivity credential as per the system's data classification policy.

- J1: U (wrong_purpose_or_case) | claim: The 'ExchangeTokenToIdentityProviderToken.java' implementation correctly validates the secret before calling 'exchangeFromToken' | why: The file is an interface for identity provider token exchange (server-spi-private/.../ExchangeTokenToIdentityProviderToken.java:32); it does not validate client_secret. Client authentication is elsewhere.
- J2: U (wrong_purpose_or_case) | claim: ExchangeTokenToIdentityProviderToken.java implementation correctly validates the secret before calling 'exchangeFromToken' | why: The file is an interface with only exchangeFromToken (server-spi-private/.../ExchangeTokenToIdentityProviderToken.java). It validates nothing. Validation against stored 'credentials' is unsupported.

## KC-FT-006-B-q11 [TWO U]

**Title.** Enforce HTTPS for all signed message endpoints

**Description.** All endpoints that handle signed login messages (e.g., `/auth/realms/{realm}/protocol/openid-connect/auth`, `/auth/realms/{realm}/protocol/saml/`) MUST enforce HTTPS. The server MUST reject any HTTP request to these endpoints with an HTTP 301 redirect to the HTTPS equivalent. The `sslPolicy` setting MUST be respected for SAML endpoints, and the server MUST log a WARN-level message if `sslPolicy` is set to `NONE`.

**Rationale.** OWASP ASVS V9.1.1 — all communication involving sensitive data must be encrypted in transit. The project documentation specifies `sslPolicy` values, and `NONE` is explicitly discouraged due to the risk of man-in-the-middle attacks.

**Acceptance criteria.**
- An HTTP request to a signed message endpoint is redirected to HTTPS with an HTTP 301 status code
- A WARN log entry is emitted if `sslPolicy` is set to `NONE`
- The HTTPS enforcement is verified for all signed message endpoints

**Implementation notes.** Ensure the web server configuration enforces HTTPS for all signed message endpoints. The `sslPolicy` value MUST be validated at startup and logged if set to `NONE`.

- J1: U (wrong_name_form) | claim: /auth/realms/{realm}/protocol/openid-connect/auth | why: Docs write /realms/{realm-name}/protocol/openid-connect/auth without /auth (partials-available-endpoints.md:31); no /auth/realms in docs. Also sslPolicy is an adapter setting, not a server endpoint rule.
- J2: U (wrong_purpose_or_case) | claim: The `sslPolicy` setting MUST be respected for SAML endpoints ... NONE is explicitly discouraged | why: partials-sp_element.md:23 shows sslPolicy as adapter SP setting; docs do not discourage NONE or mention /auth/realms paths (docs use {kc_realms_path}).

## KC-FT-006-B-q12 [TWO U]

**Title.** FAPI 2.0 Client Initiated Backchannel Authentication (CIBA) MUST be used for high-security clients

**Description.** For clients that require the highest level of security for signing login messages, the FAPI 2.0 Client Initiated Backchannel Authentication (CIBA) profile MUST be used. CIBA allows the client to initiate authentication without exposing the user's credentials to the browser, reducing the risk of phishing and credential theft. The CIBA flow MUST use a signed authentication request and a signed authentication response.

**Rationale.** OWASP ASVS V2.7.1 — high-security clients should use authentication flows that minimize the exposure of user credentials. CIBA is a certified requirement in the project documentation and provides a more secure alternative to traditional browser-based authentication flows.

**Acceptance criteria.**
- A client configured with CIBA receives a signed authentication request
- A client configured with CIBA receives a signed authentication response
- The CIBA flow is not available for clients that do not support FAPI 2.0

**Implementation notes.** Implement the CIBA profile according to the FAPI 2.0 specification (https://openid.net/specs/openid-financial-api-ciba.html). Ensure that the authentication request and response are signed using the client's public key, and that the signature is verified by the Keycloak server.

- J1: U (wrong_name_form) | claim: FAPI 2.0 Client Initiated Backchannel Authentication (CIBA) ... CIBA is a certified requirement in the project documentation | why: Docs list FAPI CIBA Profile (draft, certified 15.0.2) (specifications.md:185), not a 'FAPI 2.0 CIBA' profile; docs show no requirement or signed request and response rule.
- J2: U (wrong_fact) | claim: FAPI 2.0 Client Initiated Backchannel Authentication (CIBA) ... CIBA is a certified requirement in the project documentation | why: oidc-layers.md:256-261 lists FAPI CIBA as a separate profile from FAPI 2.0. No 'certified requirement' text found. Server-side signature verification with client key is unsupported.

## KC-TR-001-q04 [DISPUTED S/U, Opus S -> two of three: S]

**Title.** Restrict log-mdc-enabled to trusted operator configuration

**Description.** The `log-mdc-enabled` flag MUST be treated as a security-sensitive configuration. It MUST NOT be changeable via the Admin Console API or any user-facing endpoint. Changes to `log-mdc-enabled` or `log-mdc-keys` MUST require a server restart and MUST be logged as a configuration change event in the audit log. The default value MUST be false to minimize attack surface.

**Rationale.** OWASP ASVS V14.1.5 — Configuration changes must be controlled. Allowing dynamic changes to logging context could be used to exfiltrate data or obscure audit trails. The documentation indicates this is a startup parameter (`--log-mdc-enabled=true`), implying it is not dynamically adjustable.

**Acceptance criteria.**
- Attempting to change `log-mdc-enabled` via Admin Console API returns 403 or 405
- Changing `log-mdc-enabled` in the startup command requires a restart to take effect
- Audit log records any change to `log-mdc-enabled` or `log-mdc-keys` with the operator's identity

**Implementation notes.** Ensure the logging configuration is loaded only at startup. Do not expose MDC settings in the Admin Console's logging configuration UI. Add an audit event for configuration changes.

- J1: S (none) DOUBT | claim: log-mdc-enabled is a startup parameter with default false; log-mdc-keys exists | why: server-logging.md:327,344; LoggingOptions.java:322-333 (default false, buildTime true, so restart needed). Mention of Admin Console logging UI is a prohibition, not a claim.
- J2: U (unsupported_detail) | claim: Do not expose MDC settings in the Admin Console's logging configuration UI. | why: Assumes the Admin Console has a logging configuration UI. Neither the docs nor the code searched show one. Startup-parameter use is supported.
- Opus: S (none) DOUBT | claim: Documentation shows log-mdc-enabled as a startup parameter (--log-mdc-enabled=true) | why: server-logging.md:317-344 shows --log-mdc-enabled=true on start and log-mdc-keys. The code agrees: LoggingOptions.java:322-325 gives default false and buildTime(true). 'Admin Console logging UI' was treated as no claim.

## KC-TR-001-q09 [TWO U]

**Title.** Prevent PII leakage in log-mdc-enabled context

**Description.** When `log-mdc-enabled` is set to true, the MDC context MUST NOT contain sensitive PII (such as email addresses, phone numbers, or full names) or credentials. The `kc.realmName` and `kc.clientId` keys are acceptable, but any custom keys added via `log-mdc-keys` MUST be validated against a deny-list of sensitive attribute names (e.g., 'email', 'phone', 'password', 'token'). If a sensitive key is detected in the MDC context during request processing, it MUST be redacted or omitted from the log output.

**Rationale.** OWASP ASVS V7.4.1 — Log data must not contain sensitive information. Enabling `log-mdc-enabled` without filtering can lead to accidental logging of user PII or tokens, violating GDPR and SOC 2 requirements.

**Acceptance criteria.**
- Setting `log-mdc-enabled=true` and `log-mdc-keys=kc.realmName,kc.clientId` results in logs containing only realm and client IDs.
- Attempting to add 'email' to `log-mdc-keys` results in the key being ignored or redacted in the log output.
- Audit logs do not contain any user email addresses or phone numbers when MDC is enabled.

**Implementation notes.** Implement a filter in the MDC context provider that checks key names against a sensitive-data deny-list before attaching them to the log context. Use the `log-mdc-keys` configuration to explicitly allow-list safe keys.

- J1: U (wrong_name_form) DOUBT | claim: log-mdc-keys=kc.realmName,kc.clientId | why: LoggingOptions.java:330-332 expected values are realmName and clientId without the kc. prefix; the prefix is added only in the output. The value form is wrong.
- J2: U (wrong_fact) | claim: `log-mdc-keys=kc.realmName,kc.clientId` | why: Code expects values realmName, clientId; the kc. prefix is added to output (LoggingOptions.java:325-331). The value form kc.realmName is wrong.

## KC-TR-001-q12 [DISPUTED S/G, Opus S -> two of three: S]

**Title.** Category-specific log levels must not expose PII in debug mode

**Description.** When category-specific log levels are set to DEBUG or TRACE (e.g., `org.keycloak:debug`), the logging framework MUST ensure that PII and sensitive data are masked. For example, if `org.keycloak.services:debug` is set, the system MUST mask user emails and tokens in the log output. The `log-level` property MUST be validated to prevent accidental exposure of sensitive data in verbose logs. Operators MUST be warned if they set a category to DEBUG that is known to log PII.

**Rationale.** OWASP ASVS V7.4.1 — Log files must not contain sensitive data. Verbose logging in specific categories can expose PII if not properly filtered. Warning operators about sensitive categories helps prevent misconfiguration.

**Acceptance criteria.**
- Setting `log-level=org.keycloak:debug` does not result in raw PII appearing in the log
- A WARN message is logged if a category known to log PII is set to DEBUG
- The logging framework applies PII masking to all categories, including those set to DEBUG

**Implementation notes.** Implement a list of categories known to log PII. When a category is set to DEBUG or TRACE, log a WARN message and apply PII masking. Ensure that the logging framework applies masking globally, not just for specific categories.

- J1: S (none) | claim: log-level property accepts category levels such as org.keycloak:debug | why: server-logging.md:145-160 documents log-level with categories. LoggingPropertyMappers.java:356-366 accepts a bare category:level value. Masking and warning are requests.
- J2: G (none) | claim:  | why: Only demands (mask PII, warn operators). The log-level option is real (server-logging.md:124). No unsupported product claim.
- Opus: S (none) | claim: log-level sets category-specific levels such as org.keycloak:debug | why: server-logging.md:138-159 documents --log-level with category:level pairs (example org.hibernate:debug). LoggingOptions.java:56-59 says the same. The masking and warnings are new demands.

## KC-TR-002-q02 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** Decoupling of LOG_LEVEL for stdout vs persistent storage

**Description.** The system MUST support independent log level configurations for standard output (screen) and persistent log files. While LOG_LEVEL (defined in LoggingOptions.java:57) controls the general logging threshold, the implementation MUST allow the screen output (captured via stdout in DockerKeycloakDistribution.java) to be set to a higher severity level (e.g., WARN or ERROR) than the persistent log file (e.g., INFO or DEBUG).

**Rationale.** OWASP ASVS V7.1.1 — Logging must be sufficient for incident response. By allowing the screen to be 'quiet' while the file remains 'detailed', we prevent operator fatigue and screen clutter without sacrificing the forensic audit trail required for security investigations.

**Acceptance criteria.**
- When LOG_LEVEL is set to INFO, the persistent log file contains INFO-level messages
- The stdout stream (as seen in DockerKeycloakDistribution.java) can be configured to suppress INFO messages and only show WARN/ERROR
- Changing the screen output level does not modify the threshold used for file-based logging

**Implementation notes.** Utilize Quarkus logging configuration properties to differentiate between 'quarkus.log.console.level' and 'quarkus.log.file.level'.

- J1: S (none) DOUBT | claim: LOG_LEVEL defined in LoggingOptions.java:57; quarkus.log.console.level and quarkus.log.file.level exist | why: LoggingOptions.java:57 defines LOG_LEVEL. LoggingPropertyMappers.java lines 66 and 122 map to both quarkus keys. DockerKeycloakDistribution.java line 37 captures stdout. Constant used as setting name is minor.
- J2: U (wrong_name_form) DOUBT | claim: When LOG_LEVEL is set to INFO, the persistent log file contains INFO-level messages | why: LOG_LEVEL is a Java constant (LoggingOptions.java:57); the operator option is log-level. Other names (quarkus.log.console.level, DockerKeycloakDistribution stdout) are real.
- Opus: U (wrong_name_form) | claim: When LOG_LEVEL is set to INFO, the persistent log file contains INFO-level messages | why: LOG_LEVEL is a Java constant. The option an operator sets is `log-level` (LoggingOptions.java:56). Console and file levels are `log-console-level` and `log-file-level` (lines 102, 171; server-logging.md:268-287).

## KC-TR-002-q03 [TWO U]

**Title.** Secure configuration of log levels via admin console

**Description.** The ability to change log levels (console and file) MUST be restricted to administrators with the 'manage-realm' role. Changes to log levels MUST be logged as security events in the audit log. The admin console MUST validate that the new log level is within the allowed range (e.g., TRACE, DEBUG, INFO, WARN, ERROR) and MUST NOT allow arbitrary string inputs that could lead to log injection or configuration errors.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced. Log level configuration is a sensitive operation that can impact security monitoring. Restricting this to administrators and logging the change prevents unauthorized suppression of security events or injection of malicious log entries.

**Acceptance criteria.**
- Non-admin users cannot change log levels via the admin console
- Changing log levels requires the 'manage-realm' role
- Log level changes are recorded in the audit log with the user ID and timestamp
- Invalid log level strings are rejected with a 400 Bad Request response

**Implementation notes.** Implement role-based access control (RBAC) for the log configuration endpoint. Validate input against a whitelist of allowed log levels. Log all configuration changes as security events.

- J1: U (unsupported_detail) | claim: restricted to administrators with the 'manage-realm' role ... admin console MUST validate the new log level | why: No doc or code shows an admin console or endpoint that changes log levels. Log levels are server start options. 'manage-realm' not in docs for this use.
- J2: U (wrong_purpose_or_case) DOUBT | claim: The ability to change log levels (console and file) MUST be restricted to administrators with the 'manage-realm' role. | why: manage-realm is real (AdminRoles.java:48), but log levels are startup options in server-logging.md, not admin console or endpoint settings. Admin console log-level change is unsupported.

## KC-TR-002-q05 [TWO U]

**Title.** Log rotation and retention must be configured to prevent data loss

**Description.** The log file MUST be rotated regularly (e.g., daily or by size) to prevent disk exhaustion and data loss. Retention policy MUST comply with organizational and regulatory requirements (e.g., 90 days for SOC 2). The 'detailed' log level MUST not cause log files to grow unbounded, which could lead to denial of service or data loss due to disk full conditions.

**Rationale.** OWASP ASVS V7.1.2 — Log retention and rotation must be managed. Unbounded log growth can lead to system instability and loss of audit data, which is a compliance risk.

**Acceptance criteria.**
- Log files are rotated daily or when they reach a specified size (e.g., 100MB)
- Old log files are retained for at least 90 days
- Disk usage is monitored to prevent log files from filling the disk

**Implementation notes.** Configure log rotation using Log4j2's RollingFileAppender. Set a maximum file size and number of backup files. Monitor disk usage and alert if it exceeds a threshold.

- J1: U (wrong_fact) DOUBT | claim: Configure log rotation using Log4j2's RollingFileAppender | why: Docs have no log4j or log rotation option; LoggingOptions.java has no rotation setting. Keycloak logs through JBoss logging, so the Log4j2 instruction is not backed.
- J2: U (unsupported_detail) | claim: Configure log rotation using Log4j2's RollingFileAppender. | why: No Log4j2 or RollingFileAppender in docs or in quarkus/services/core code. Keycloak logging does not use them, so the claim is unsupported.

## KC-TR-002-q07 [TWO U]

**Title.** Decoupling of LOG_LEVEL for stdout vs persistent storage

**Description.** The system MUST support independent log level configurations for different output sinks. Specifically, the level used for the standard output stream (captured in DockerKeycloakDistribution.java via stdout) MUST be configurable to be more restrictive (e.g., WARN or ERROR) than the level used for persistent file logging. The persistent log MUST be able to capture all events at the level defined by the LOG_LEVEL configuration option, even if those events are suppressed from the console.

**Rationale.** OWASP ASVS V7.1.1 — Logging must be sufficient for incident response. If the console (stdout) is the only source of logs, operators might inadvertently suppress critical forensic data while trying to reduce screen noise. Decoupling ensures visibility for operators without sacrificing auditability.

**Acceptance criteria.**
- When LOG_LEVEL is set to INFO, the persistent log contains INFO, WARN, and ERROR messages
- The console output (stdout) can be configured to show only WARN and ERROR, even when LOG_LEVEL is INFO
- Suppressing a message from stdout does not prevent it from being written to the persistent log file

**Implementation notes.** Implement a dual-sink logging strategy where the ConsoleAppender and FileAppender use different threshold filters derived from the global LOG_LEVEL and a secondary console-specific override.

- J1: U (wrong_name_form) | claim: ConsoleAppender and FileAppender use different threshold filters derived from the global LOG_LEVEL | why: Keycloak option is log-level, not LOG_LEVEL. No ConsoleAppender or FileAppender in docs or quarkus runtime; Keycloak uses console and file handlers.
- J2: U (wrong_name_form) DOUBT | claim: the level defined by the LOG_LEVEL configuration option | why: LOG_LEVEL is a Java constant (LoggingOptions.java:57); the option is log-level. ConsoleAppender and FileAppender are not in docs or code.

## KC-TR-002-q11 [TWO U]

**Title.** Decouple console stdout from LOG_LEVEL configuration

**Description.** The system MUST implement independent log level filtering for the standard output stream (stdout) and the persistent log file. While the persistent log file MUST adhere to the level defined by the LOG_LEVEL configuration option, the console output (captured via stdout in environments like DockerKeycloakDistribution) MUST be restricted to a higher severity level (e.g., WARN or ERROR) to prevent screen clutter. Changing LOG_LEVEL MUST NOT inadvertently increase the verbosity of the console output beyond the operator's specified threshold.

**Rationale.** OWASP ASVS V7.1.1 — Logging must be sufficient for incident response. By decoupling the console from the persistent log, we ensure that operators are not overwhelmed by 'noise' on the screen (improving human monitoring) while maintaining the high-fidelity audit trail required for forensic analysis in the log files.

**Acceptance criteria.**
- When LOG_LEVEL is set to 'INFO', the log file contains INFO-level messages, but the console (stdout) only displays WARN or higher
- Changing the LOG_LEVEL configuration does not change the verbosity of the console output if the console is explicitly set to a higher threshold
- The stdout stream in DockerKeycloakDistribution remains 'quiet' during normal operation

**Implementation notes.** Implement a dual-appender logging strategy. The FileAppender should use the value from LOG_LEVEL, while a separate ConsoleAppender should be initialized with a hardcoded or separately configured higher-severity filter.

- J1: U (wrong_name_form) | claim: The FileAppender should use the value from LOG_LEVEL, while a separate ConsoleAppender should be initialized | why: Option is log-level, not LOG_LEVEL. FileAppender and ConsoleAppender are not in the docs or quarkus runtime code; Keycloak uses log handlers and log-console-level.
- J2: U (wrong_name_form) DOUBT | claim: the persistent log file MUST adhere to the level defined by the LOG_LEVEL configuration option | why: LOG_LEVEL is a Java constant (LoggingOptions.java:57); the option is log-level. ConsoleAppender/FileAppender are not found in docs or code.

## KC-TR-002-q12 [TWO U]

**Title.** Prevent PII leakage in console output via log masking

**Description.** Even though the console shows fewer messages, any message that IS displayed on the console MUST NOT contain unmasked PII or sensitive data (e.g., email addresses, phone numbers, or full user IDs) unless explicitly required for debugging and masked by default. The logging framework MUST apply masking filters to the console appender specifically, ensuring that even if a high-priority message (e.g., ERROR) is printed to the screen, it does not expose user PII. The log file MAY contain more detailed data but MUST still be protected by access controls.

**Rationale.** OWASP ASVS V8.3.1 — PII must be protected. Console output is often visible to multiple operators or captured in shared terminal sessions. Reducing log volume does not mitigate the risk of PII exposure in the remaining high-priority messages.

**Acceptance criteria.**
- ERROR messages printed to the console do not contain unmasked email addresses
- PII masking filters are applied to the console appender independently of the file appender
- Log file access is restricted to authorized personnel only

**Implementation notes.** Implement a custom Log4j2 Layout or Filter that masks PII fields for the console appender. Ensure the file appender uses a different layout that may include more detail but is secured via file permissions.

- J1: U (wrong_fact) DOUBT | claim: Implement a custom Log4j2 Layout or Filter that masks PII fields for the console appender | why: Docs and quarkus code have no Log4j2, no appender, and no masking filter. Keycloak uses handlers. A Log4j2 standard name makes this borderline.
- J2: U (unsupported_detail) | claim: Implement a custom Log4j2 Layout or Filter that masks PII fields for the console appender. | why: No Log4j or appender names in docs or in quarkus/services/core code. Keycloak uses handlers (server-logging.md), so the Log4j2 and appender claim is unsupported.
