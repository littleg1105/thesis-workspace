# Round 2: each requirement of v2_passage_notes and v2_core that the judge labelled G (generic)

## v2_passage_notes: 36 of 120

### BW-S2-001-q26 | BW-S2-001 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats story criterion 5. No named part.

**Title.** Consistent device identification for login requests

**Description.** Every login request must identify the device consistently to support remembered device functionality.

**Rationale.** Consistent device identification is necessary to allow users to skip second-factor authentication on trusted/remembered devices.

**Acceptance criteria.**
- Each authentication request contains a unique and consistent identifier for the device making the request.

**Implementation notes.** (none)

### BW-S2-001-q28 | BW-S2-001 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for a list of 2FA methods. Method names (TOTP, WebAuthn, Email, Duo) come from the system description. No product part named.

**Title.** Return available second-factor methods on initial login

**Description.** When a user attempts to log in with a valid master password but has two-factor authentication enabled, the server must respond with a list of the specific second-factor methods available to that user (e.g., TOTP, WebAuthn, Email, Duo) so the client can present the correct options.

**Rationale.** The client needs to know which 2FA methods are configured to allow the user to select the appropriate one for the second step of the login flow.

**Acceptance criteria.**
- The initial login response includes a list of enabled 2FA methods for the user.
- The list accurately reflects the user's configured 2FA settings.

**Implementation notes.** Ensure the response payload includes a structured list of 2FA types (e.g., 'totp', 'webauthn', 'email', 'duo').

### BW-S2-001-q37 | BW-S2-001 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 4

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for a remembered-device skip and a check of device identifier. Generic, repeats the story.

**Title.** Allow 2FA skip for remembered devices

**Description.** If a user has chosen to remember a device, the server must allow subsequent login requests from that device to skip the second-factor authentication step, provided the primary authentication (password/SSO) is valid.

**Rationale.** Improves user experience for trusted devices while maintaining security by limiting the skip to devices explicitly trusted by the user.

**Acceptance criteria.**
- Login from a remembered device with valid primary credentials succeeds without 2FA.
- Login from a non-remembered device with valid primary credentials requires 2FA.

**Implementation notes.** Check the device identifier against the user's list of remembered devices before enforcing the 2FA requirement.

### BW-S2-001-q39 | BW-S2-001 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats the story criterion. No named part.

**Title.** Email-based 2FA support for SSO users

**Description.** The system must support email-based second factor authentication for users who sign in through SSO.

**Rationale.** To ensure accessibility and consistent security policy enforcement for all user types, including those under SSO organizations.

**Acceptance criteria.**
- Users belonging to an organization requiring SSO can successfully complete an email-based 2FA challenge.

**Implementation notes.** (none)

### BW-S2-001-q81 | BW-S2-001 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks to define a device identifier and header. No product claim.

**Title.** Consistent device identification in login requests

**Description.** Every login request must include a consistent device identifier that allows the server to recognize the device for 'remembered device' functionality. The client must send this identifier in a standardized format.

**Rationale.** Enables the 'remembered device' feature to work correctly by allowing the server to associate the device with the user's 2FA exemption preferences.

**Acceptance criteria.**
- All login requests from the same device include the same device identifier.
- The server can use the device identifier to check if the device is remembered for 2FA exemption.

**Implementation notes.** Define a standard header or parameter for device identification in the login API.

### BW-S2-001-q89 | BW-S2-001 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats story criterion 4 (email 2FA with SSO). No product name beyond the story.

**Title.** Email-based 2FA support for SSO users

**Description.** The system must support email-based second factor authentication for users who are part of an organization that requires SSO.

**Rationale.** To ensure consistent security policy enforcement across different authentication flows, including SSO.

**Acceptance criteria.**
- Users subject to SSO requirements can successfully complete an email-based 2FA challenge.

**Implementation notes.** (none)

### BW-S2-002-q55 | BW-S2-002 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 3

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: No named part of the product. Generic and sound requirement (matches story criterion 5).

**Title.** Uniform Error Handling for Authorization Failures

**Description.** A failed authorization check must be indistinguishable from a request for a non-existent resource.

**Rationale.** To prevent information leakage regarding the existence of sensitive resources to unauthorized users.

**Acceptance criteria.**
- The system returns the same response for an unauthorized access attempt as it does for a missing resource.

**Implementation notes.** (none)

### BW-S2-002-q66 | BW-S2-002 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for operations and a handler using standard names HandleRequirementAsync and context.Succeed. No claim about the product.

**Title.** Explicit operation and handler definition

**Description.** For a new resource, developers must explicitly define the different operations (e.g., Create, Read, Update, Delete) and implement a dedicated authorization handler inheriting from AuthorizationHandler.

**Rationale.** Provides clear, granular control over what actions can be performed on a specific resource.

**Acceptance criteria.**
- Operations are defined as distinct requirements.
- A dedicated handler is created for the resource/operation combination.
- The handler is registered in the service extensions class.

**Implementation notes.** The handler must implement HandleRequirementAsync and call context.Succeed if authorized.

### BW-S2-005-q23 | BW-S2-005 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: client_credentials, client_id and client_secret are standard names on the fact sheet. The requirement only asks the API to reject requests without them.

**Title.** Organization API Token Request Properties

**Description.** API token requests using the client_credentials grant type must include a client_id and a client_secret provided by the API client.

**Rationale.** Standardizes the authentication mechanism for machine-to-machine access via API tokens.

**Acceptance criteria.**
- The API rejects client_credential requests that lack a client_id or client_secret.

**Implementation notes.** (none)

### BW-S2-005-q29 | BW-S2-005 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for separate rotate and read operations. No product name is stated as existing.

**Title.** Separation of Key Rotation Operations

**Description.** The system must separate the write operation used to rotate the organization API key from the read operation used to fetch the key.

**Rationale.** Following the server's architectural pattern of separating concerns improves security and maintainability.

**Acceptance criteria.**
- The API provides a distinct endpoint/method for rotating the key.
- The API provides a distinct endpoint/method for retrieving the key.
- The rotation operation is not combined with the retrieval operation in a single function.

**Implementation notes.** (none)

### BW-S2-005-q55 | BW-S2-005 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats story criterion 2. Endpoint and DTO rules are its own choices. No product name added.

**Title.** Expose single public entry point for key rotation

**Description.** The key rotation functionality shall expose a single public entry point that accepts and returns whole domain objects. This ensures that the internal complexity of key generation, hashing, and storage is encapsulated, and the API contract remains stable and simple for clients.

**Rationale.** A single entry point with domain objects prevents partial updates or inconsistent states and simplifies the security review by limiting the surface area for input validation and output serialization.

**Acceptance criteria.**
- There is only one API endpoint available for rotating the organization API key.
- The request body and response body contain complete domain objects representing the organization's API key configuration.
- No partial update endpoints exist for modifying individual fields of the API key.

**Implementation notes.** Use a dedicated DTO or Domain Model for the API Key resource that includes all necessary fields for rotation.

### BW-S2-005-q57 | BW-S2-005 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 0

Judge: label G, kind none, doubt True. Claim checked: (none) | Why: Only story repeat plus a general note on separating authorization logic. GetApiKey and RotateApiKey are new names it asks for. No named part claimed.

**Title.** Separate API key rotation from retrieval operations

**Description.** The server must implement the rotation of an organization's API key as a distinct write operation, separate from the read operation that fetches the key. This separation ensures that the logic for modifying credentials is isolated from the logic for accessing them, adhering to the server's architectural conventions for separating authorization logic from other concerns.

**Rationale.** Separating write and read operations reduces the risk of accidental exposure or modification of credentials during retrieval and aligns with the requirement to separate authorization logic from other concerns.

**Acceptance criteria.**
- The API endpoint for rotating the organization API key is distinct from the endpoint for retrieving it.
- The rotation operation does not return the current key in the response body unless explicitly requested for immediate use.
- The read operation does not trigger any state changes to the key's validity or version.

**Implementation notes.** Implement separate controller actions or service methods for 'GetApiKey' and 'RotateApiKey'. Ensure the rotation method invalidates the old key or marks it as deprecated according to the organization's policy.

### BW-S2-005-q65 | BW-S2-005 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 3

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: IAuthorizationHandler is an ASP.NET Core standard name. It asks for handlers as new work. Claims in the token are not stated as present facts.

**Title.** Centralize authorization logic for organization resource access

**Description.** The authorization logic for accessing organization resources using the rotated API key must be centralized and reusable. The server should use a consistent pattern, such as resource-based authorization handlers, to determine if the organization client has permission to perform specific actions on the organization's data.

**Rationale.** Centralizing authorization logic reduces the risk of inconsistent access control decisions and makes it easier to audit and maintain security policies for organization-level access.

**Acceptance criteria.**
- Authorization checks for organization resources are handled by dedicated `IAuthorizationHandler` implementations.
- The same authorization logic is applied regardless of whether the access is via a user session or an organization API key.
- Authorization decisions are based on the organization ID and the specific resource being accessed.

**Implementation notes.** Implement `IAuthorizationHandler` classes for organization resources that check the organization ID in the token claims against the resource's organization ID. Ensure these handlers are used consistently across all endpoints that access organization data.

### BW-S2-005-q68 | BW-S2-005 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats story criterion 1. Only general words about separation. No named part.

**Title.** Separate read and write operations for API key rotation

**Description.** The system shall implement the rotation of an organization API key as a distinct write operation, separate from the read operation that fetches the key. This separation ensures that the logic for generating and storing a new key is isolated from the logic for retrieving existing keys, adhering to the server's architectural conventions for separating concerns.

**Rationale.** Separating read and write operations reduces the risk of accidental data modification during retrieval and allows for specific security controls (like audit logging) to be applied to the sensitive write action of key rotation.

**Acceptance criteria.**
- The API endpoint for rotating the key is distinct from the endpoint for retrieving the key.
- The codebase demonstrates clear separation between the service methods handling key retrieval and key rotation.
- Rotating a key does not trigger any read-side side effects other than updating the stored key.

**Implementation notes.** Ensure the controller or service layer has distinct methods for GET (fetch) and POST/PUT (rotate) operations on the organization API key resource.

### KC-S2-001-q60 | KC-S2-001 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 3

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats story criterion 4. No product-specific claim.

**Title.** Management Port Isolation

**Description.** The management port containing health and metrics endpoints must not be accessible through the reverse proxy.

**Rationale.** Internal monitoring and health endpoints should not be exposed to the public internet via the main application proxy.

**Acceptance criteria.**
- Requests to the management port via the reverse proxy are rejected or not routed.

**Implementation notes.** (none)

### KC-S2-001-q78 | KC-S2-001 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Ports 8080 and 9000 are standard names. Nginx upstream and firewall advice is general. Repeats story.

**Title.** Isolate management port from reverse proxy

**Description.** The Keycloak management port (used for health checks and metrics) must not be exposed through the Nginx reverse proxy. The proxy should only forward traffic to the main HTTP port used for user-facing services. The management port should be accessible only from internal monitoring tools or the cluster network.

**Rationale.** Exposing management endpoints (health, metrics, admin) through the public reverse proxy increases the attack surface. These endpoints may leak sensitive information or allow unauthorized administrative actions if not properly secured.

**Acceptance criteria.**
- The Nginx configuration does not include a location block or upstream for the Keycloak management port.
- External requests to the management port via the public hostname are rejected or result in a 404/403 error.
- Internal monitoring tools can still access the management port directly via the internal IP.

**Implementation notes.** Ensure the Nginx `upstream` block points only to the Keycloak main HTTP port (e.g., 8080). Do not configure Nginx to proxy to the management port (e.g., 9000). Use firewall rules to restrict access to the management port to internal IPs only.

### KC-S2-002-q100 | KC-S2-002 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for a dedicated command for a temporary admin service account, non-interactive; no named part.

**Title.** Recovery of admin access via service account

**Description.** The system must provide a dedicated command to create a temporary admin service account to recover lost admin access.

**Rationale.** Service accounts provide a way to regain administrative control in automated or emergency scenarios where human user access is lost.

**Acceptance criteria.**
- A dedicated command exists to bootstrap an admin service account.
- The service account can be created non-interactively.

**Implementation notes.** (none)

### KC-S2-002-q104 | KC-S2-002 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats story criterion 2; no named part of the product.

**Title.** Removal of temporary bootstrap accounts

**Description.** Temporary bootstrap accounts must be removed once a permanent administrator exists.

**Rationale.** Temporary accounts increase the attack surface and should not persist in the system after their purpose is served.

**Acceptance criteria.**
- The system identifies the bootstrap account as temporary.
- The bootstrap account is removed after a permanent administrator is established.

**Implementation notes.** (none)

### KC-S2-002-q13 | KC-S2-002 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: General requirement to use environment variables for secrets. No named part of the product.

**Title.** Protection of bootstrap credentials in command line

**Description.** Sensitive bootstrap credentials, such as passwords and client secrets, should be supplied via environment variables rather than as plain text in command-line parameters to prevent exposure in process lists.

**Rationale.** Passing secrets as CLI arguments can expose them to other users or processes on the system via command-line inspection.

**Acceptance criteria.**
- The system supports retrieving passwords and secrets from environment variables.
- Sensitive data is not required to be passed as plain text in the command string.

**Implementation notes.** (none)

### KC-S2-002-q44 | KC-S2-002 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for a dedicated command to create a temporary admin service account, non-interactively with environment variables. No product name used.

**Title.** Admin access recovery via service account

**Description.** The system must provide a dedicated command to bootstrap a temporary admin service account to recover lost admin access.

**Rationale.** Service accounts provide a way to regain control of the system without requiring human interaction or existing user credentials.

**Acceptance criteria.**
- A dedicated command exists to create a temporary admin service account.
- The service account can be created non-interactively using environment variables.

**Implementation notes.** (none)

### KC-S2-005-q09 | KC-S2-005 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 3

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Key sizes are own choice. Admin Console is in the system description. Nothing else product-specific.

**Title.** Enforce Minimum Key Sizes for Realm, Client, and IDP Keys

**Description.** All realm, client, and identity provider keys must meet the approved-mode minimum sizes. RSA keys must be at least 2048 bits, and HMAC SHA-XXX keys must be at least 112 bits (14 characters long).

**Rationale.** FIPS approved mode requires strong cryptographic keys to ensure the security of token signing and client authentication. Using keys that are too small can compromise the security of the system.

**Acceptance criteria.**
- All RSA keys used by the realm, clients, and identity providers are at least 2048 bits.
- All HMAC SHA-XXX keys used by clients are at least 112 bits (14 characters long).
- The system rejects or warns about keys that do not meet the minimum size requirements.

**Implementation notes.** Audit all existing keys and regenerate any that do not meet the minimum size requirements. Use the Keycloak Admin Console to update realm, client, and identity provider keys as needed.

### KC-S2-005-q106 | KC-S2-005 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 0

Judge: label G, kind none, doubt True. Claim checked: (none) | Why: Same as q82. BCFIPS and java.security are standard/Java. Docs describe FIPS providers in java.security (server-fips.md:372, 540).

**Title.** Enforce FIPS 140-2 Approved Mode Cryptography Provider

**Description.** The Keycloak server must be configured to start with the FIPS-validated cryptography provider in approved mode. The server startup logs must explicitly confirm that the FIPS approved mode is active and that only validated cryptographic algorithms are being used for TLS, password hashing, and token signing.

**Rationale.** To satisfy government compliance requirements, the system must guarantee that all cryptographic operations use FIPS 140-2 validated modules. Approved mode ensures stricter adherence to standards than non-approved mode.

**Acceptance criteria.**
- Server startup logs contain a confirmation message indicating FIPS approved mode is active.
- No non-FIPS validated cryptographic algorithms are used for TLS, password hashing, or token signing.
- The server fails to start or logs a critical error if the FIPS provider is not correctly configured in approved mode.

**Implementation notes.** Configure the Java security providers to prioritize the BCFIPS provider in approved mode. Ensure the `java.security` file is modified to use FIPS-enabled security providers as described in the documentation for FIPS mode.

### KC-S2-005-q82 | KC-S2-005 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 0

Judge: label G, kind none, doubt True. Claim checked: (none) | Why: BCFIPS and java.security are standard/Java names. Docs describe java.security with FIPS providers (server-fips.md:372, 540). Mild doubt on 'as described in documentation'.

**Title.** Enforce FIPS 140-2 Approved Mode Cryptography Provider

**Description.** The Keycloak server must be configured to start with the FIPS-validated cryptography provider in approved mode. The server startup logs must explicitly confirm that the FIPS approved mode is active and that only validated cryptographic algorithms are being used for TLS, password hashing, and token signing.

**Rationale.** To satisfy government compliance requirements, the system must guarantee that all cryptographic operations use FIPS 140-2 validated modules. Approved mode ensures stricter adherence to standards than non-approved mode.

**Acceptance criteria.**
- Server startup logs contain a confirmation message indicating FIPS approved mode is active.
- No non-FIPS validated cryptographic algorithms are used for TLS, password hashing, or token signing.
- The server fails to start or logs a critical error if the FIPS provider is not correctly configured in approved mode.

**Implementation notes.** Configure the Java security providers to use the BCFIPS provider in approved mode. Ensure the `java.security` file is modified to prioritize FIPS-enabled providers as described in the documentation for FIPS mode.

### MT-ADV-002-q48 | MT-ADV-002 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks to disable public pages and some APIs. No extra name or detail.

**Title.** Limited Federation Mode Public Access Restriction

**Description.** When LIMITED_FEDERATION_MODE is set to true, the instance must disable all public pages and some REST APIs.

**Rationale.** To prevent unauthorized access to content and reduce the attack surface for scraping.

**Acceptance criteria.**
- Public pages are not accessible when LIMITED_FEDERATION_MODE is true.
- Specified REST APIs are not accessible when LIMITED_FEDERATION_MODE is true.

**Implementation notes.** (none)

### MT-ADV-003-q40 | MT-ADV-003 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Only standard AWS credential names; generic requirement to keep them out of logs and HTML.

**Title.** Secure S3 Credential Management

**Description.** The system must ensure that S3 credentials, including AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY, are not exposed in logs or HTML responses.

**Rationale.** Exposure of storage credentials allows unauthorized actors to perform write, delete, or permission-modification operations on the object storage.

**Acceptance criteria.**
- Verify that AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are not present in application logs.
- Verify that S3 credentials are not included in any HTML responses sent to clients.

**Implementation notes.** (none)

### MT-ADV-003-q49 | MT-ADV-003 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Only standard AWS credential names; generic requirement. No product-specific claim.

**Title.** Secure S3 API Credential Management

**Description.** The system must ensure that S3 API credentials, including AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY, are not exposed in logs or HTML responses.

**Rationale.** Exposure of storage credentials would allow unauthorized actors to perform write, delete, or permission-modification operations on the object storage.

**Acceptance criteria.**
- Verify that AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are not present in application logs.
- Verify that S3 credentials are not included in any HTML responses sent to clients.

**Implementation notes.** (none)

### MT-ADV-003-q77 | MT-ADV-003 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Credentials are standard names and the content repeats story criterion 4. Rest is general logging and exception advice.

**Title.** S3 credentials must not be exposed in logs or responses

**Description.** The system must ensure that S3 access keys (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) and other storage credentials are not written to application logs, error messages, or included in HTML/JSON responses sent to clients.

**Rationale.** Exposing storage credentials allows attackers to directly access, modify, or delete media files and potentially other data in the storage bucket, leading to data breach or service disruption.

**Acceptance criteria.**
- Application logs do not contain AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY values.
- HTTP response bodies and headers do not contain storage credentials.
- Error messages returned to users do not reveal storage configuration details.

**Implementation notes.** Ensure logging frameworks are configured to mask sensitive environment variables. Review exception handling to prevent stack traces or config dumps from leaking to clients.

### MT-ADV-004-q33 | MT-ADV-004 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: General requirement, no product name or claim.

**Title.** Secure account re-attachment process

**Description.** Re-attachment of an existing account to a new external authentication provider must not be performed based on email address match alone; the user must perform an explicit action.

**Rationale.** Email address matching is an insufficient proof of identity and allows for account takeover if an attacker controls an external provider.

**Acceptance criteria.**
- An existing user cannot be automatically linked to a new provider via email match.
- The system requires an explicit user action to allow re-attachment to a new provider.

**Implementation notes.** (none)

### MT-ADV-004-q36 | MT-ADV-004 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats story criteria only.

**Title.** Explicit user consent for account re-attachment

**Description.** If an existing account is to be re-attached to a new external authentication provider, the user must perform an explicit action that is documented by Mastodon.

**Rationale.** To prevent silent account hijacking, re-attachment should not be an automatic process triggered by email matching; it requires intentional user interaction.

**Acceptance criteria.**
- Re-attachment of an existing account to a new OIDC provider is not performed on email match alone.
- The system requires an explicit, documented user action before allowing an existing account to be re-attached to a new provider.

**Implementation notes.** (none)

### MT-ADV-004-q59 | MT-ADV-004 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for a new UI flow or endpoint. Provider migration idea repeats the doc use case. No unsupported claim.

**Title.** Require explicit user action for provider migration

**Description.** If an operator enables the re-attachment feature, the system must require the user to take an explicit, documented action to migrate from one external provider to another, rather than allowing it implicitly during login.

**Rationale.** Explicit user action ensures that the account owner is aware of and consents to the change in authentication provider, mitigating the risk of unauthorized takeover.

**Acceptance criteria.**
- Re-attachment to a new provider requires a distinct user-initiated action separate from standard login.
- The process for re-attachment is documented and visible to the user.

**Implementation notes.** Implement a specific UI flow or API endpoint for provider migration that requires re-authentication or additional verification steps.

### MT-ADV-004-q60 | MT-ADV-004 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: General requirement on identity linking. Provider ID plus user ID is only an example. No named product part.

**Title.** Prevent account re-attachment based solely on email match

**Description.** The system must not re-attach an existing Mastodon account to a new external authentication provider identity based solely on the email address provided by the provider.

**Rationale.** Email addresses are not unique identifiers across different identity providers and can be spoofed or reused, making them insufficient for secure account linking.

**Acceptance criteria.**
- Attempting to log in with a new external provider identity using an email address associated with an existing account fails if the provider identity has not been previously linked.
- No automatic account linking occurs during the authentication flow based on email address comparison alone.

**Implementation notes.** The authentication logic must check if the external provider identity (e.g., provider ID + user ID) is already associated with the account before allowing login, rather than just checking email existence.

### MT-ADV-004-q84 | MT-ADV-004 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 0

Judge: label G, kind none, doubt True. Claim checked: (none) | Why: Repeats the story and the documented hijack risk (admin_config.md:1057). Default prevents re-attachment is the story's own wording.

**Title.** Default configuration for unsafe authentication provider re-attachment

**Description.** The configuration setting ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be set to its default value to prevent existing users from logging in via new external authentication providers based solely on matching email addresses.

**Rationale.** Allowing account re-attachment based only on email address poses a security risk where attackers can hijack accounts by creating identities with a target's email on a configured provider.

**Acceptance criteria.**
- The default value of ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH prevents automatic account re-attachment via email match.
- An attacker cannot hijack an account by creating a new identity on a configured provider with the target's email address if the flag is at its default value.

**Implementation notes.** (none)

### MT-ADV-004-q85 | MT-ADV-004 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats story and flag name. Rationale restates the documented risk. No unsupported claim.

**Title.** Default configuration for unsafe authentication provider re-attachment

**Description.** The configuration setting ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be set to its default value.

**Rationale.** To prevent attackers from hijacking accounts by creating new identities with a target's email address on configured providers.

**Acceptance criteria.**
- The system defaults to a state where ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH does not allow re-attachment based solely on email match.

**Implementation notes.** (none)

### MT-ADV-004-q87 | MT-ADV-004 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: All sentences ask for a UI flow, endpoint and re-authentication as new work. No present-state claim about Mastodon.

**Title.** Explicit user action required for provider reattachment

**Description.** If ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is enabled, the system must require an explicit, documented user action to re-attach an existing account to a new external authentication provider, rather than performing it automatically upon email match.

**Rationale.** Automatic reattachment on email match is a security risk. Requiring explicit user action ensures that the account owner is aware of and consents to the change in authentication method, mitigating silent account hijacking.

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is true, reattachment does not occur automatically upon login with a matching email.
- A specific user interface flow or API endpoint exists for the user to explicitly request and confirm the reattachment.
- The user must authenticate with their current credentials before being allowed to initiate the reattachment process.

**Implementation notes.** Implement a dedicated UI flow or API endpoint that requires the user to confirm the reattachment. This action should be distinct from the standard login process and may require re-authentication or a secondary factor.

### MT-ADV-004-q89 | MT-ADV-004 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Same as q85: repeats story and flag name, no unsupported claim.

**Title.** Default configuration for unsafe authentication provider re-attachment

**Description.** The configuration setting ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be set to its default value.

**Rationale.** To prevent attackers from hijacking accounts by creating new identities with a target's email address on configured providers.

**Acceptance criteria.**
- The system defaults to a state where ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH does not allow re-attachment based solely on email match.

**Implementation notes.** (none)

### MT-ADV-004-q96 | MT-ADV-004 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Only repeats story criteria 2 and 3. No product name beyond the story.

**Title.** Secure account re-attachment process

**Description.** Re-attachment of an existing account to a new external authentication provider via email match must not occur without explicit user action.

**Rationale.** Email matching alone is a security risk that allows account hijacking if an attacker controls an external identity with the target's email.

**Acceptance criteria.**
- An existing user cannot have their account re-attached to a new provider automatically via email match.
- The user must perform an explicit action to allow re-attachment.

**Implementation notes.** (none)

## v2_core: 38 of 120

### BW-S2-001-q07 | BW-S2-001 | v2_core | qwen3.8:27b | repeat 3 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Only requests; no named product part treated as existing.

**Title.** Enforce device identification for login requests

**Description.** Every login request must include a consistent device identifier. The server must use this identifier to track device trust status and enforce security policies related to new or unknown devices.

**Rationale.** Enables the system to distinguish between trusted and untrusted devices, which is necessary for implementing 'remembered device' functionality and detecting potential account takeover attempts.

**Acceptance criteria.**
- Login requests without a device identifier are rejected or handled according to security policy.
- The same device consistently presents the same identifier across multiple login attempts.

**Implementation notes.** The client must generate and persist a unique device ID. The server should log this ID in the authentication event log.

### BW-S2-001-q11 | BW-S2-001 | v2_core | gemma4:26b | repeat 3 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Method names from the system description; story criterion 1 repeated.

**Title.** Identification of available second-factor methods

**Description.** Upon a successful first-factor authentication attempt, the server must return a list of the second-factor methods available for the user's account.

**Rationale.** The client needs to know which authentication methods (e.g., TOTP, WebAuthn/FIDO2, Email, Duo) to present to the user to complete the login process.

**Acceptance criteria.**
- The server response following a valid password authentication includes the available 2FA methods.
- The client can parse and display these methods to the user.

**Implementation notes.** (none)

### BW-S2-001-q19 | BW-S2-001 | v2_core | gemma4:26b | repeat 2 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats story criterion 4. No named part.

**Title.** SSO Compatibility for Email-based 2FA

**Description.** The authentication flow must support email-based second-factor authentication even for users belonging to an organization that requires SSO.

**Rationale.** To ensure consistent security policy enforcement and user experience across different organizational authentication methods.

**Acceptance criteria.**
- Users in organizations requiring SSO can successfully complete an email-based 2FA challenge.

**Implementation notes.** (none)

### BW-S2-001-q20 | BW-S2-001 | v2_core | gemma4:26b | repeat 1 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: No named part. Generic device trust requirement.

**Title.** Secure Device Identification for MFA Bypass

**Description.** The system must implement a mechanism to identify 'remembered' devices consistently to allow skipping the second factor, while ensuring this identification cannot be easily spoofed.

**Rationale.** To support the user requirement of skipping 2FA on trusted devices while maintaining security against session hijacking or device impersonation.

**Acceptance criteria.**
- Every login request must include a consistent device identifier.
- The server must verify the device identifier against a stored record of 'remembered' devices before allowing a 2FA skip.

**Implementation notes.** (none)

### BW-S2-001-q24 | BW-S2-001 | v2_core | qwen3.8:27b | repeat 2 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Generic device trust token rule. The 30 days value is its own choice.

**Title.** Enforce device trust for skipping second factor

**Description.** If a user has previously marked a device as 'remembered' or 'trusted', the server must allow the login to bypass the second-factor step for that specific device, provided the device identifier matches and the trust has not expired or been revoked.

**Rationale.** This improves usability for trusted devices while maintaining security by ensuring the trust is tied to a specific, verifiable device identifier and has a limited lifespan.

**Acceptance criteria.**
- Login succeeds without 2FA if a valid, unexpired device trust token is provided for a 2FA-enabled account.
- Login fails or requires 2FA if the device trust token is expired, revoked, or does not match the current device identifier.
- Device trust tokens are stored securely and cannot be used on a different device.

**Implementation notes.** Device trust tokens should be cryptographically bound to the device's unique identifier. Implement a maximum validity period for device trust (e.g., 30 days) and allow users to revoke trust from their account settings.

### BW-S2-001-q32 | BW-S2-001 | v2_core | qwen3.8:27b | repeat 3 | requirement 4

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats the story criterion. Generic validation pipeline wording, no named part.

**Title.** Support email-based 2FA for SSO users

**Description.** The authentication flow must correctly handle email-based second-factor authentication for users who authenticate via SSO. The server must validate the email code provided by the user against the code sent to their registered email address.

**Rationale.** Ensures that users relying on SSO for primary authentication can still complete the login process if their organization or account policy mandates a second factor, specifically email.

**Acceptance criteria.**
- SSO users with email 2FA enabled can complete login by providing the correct email code.
- Invalid or expired email codes are rejected for SSO users.

**Implementation notes.** Ensure the SSO login flow integrates with the standard 2FA validation pipeline for email tokens.

### BW-S2-001-q52 | BW-S2-001 | v2_core | gemma4:26b | repeat 3 | requirement 3

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats the story criterion on email 2FA for SSO users.

**Title.** Email-based 2FA support for SSO users

**Description.** The authentication flow must support email-based second-factor authentication even for users who are part of an organization requiring SSO.

**Rationale.** The user story specifies that email-based second factor must work for SSO users to ensure consistent authentication capabilities across different account types.

**Acceptance criteria.**
- Users subject to SSO requirements can successfully complete a login using an email-based second factor if it is one of their available methods.

**Implementation notes.** (none)

### BW-S2-001-q61 | BW-S2-001 | v2_core | qwen3.8:27b | repeat 2 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: TOTP and 30-second window are standard. Other items are requested behaviour.

**Title.** Validate second-factor token and method on resubmission

**Description.** The server must validate the second-factor token provided by the client against the specific method selected by the user. The validation must occur within a strict time window to prevent replay attacks.

**Rationale.** Ensuring the 2FA token is valid and matches the selected method is critical to preventing unauthorized access. Time-window validation prevents replay of captured tokens.

**Acceptance criteria.**
- Server accepts a valid TOTP code within the standard 30-second window.
- Server rejects a TOTP code that is outside the valid time window.
- Server rejects a 2FA token if the method specified in the request does not match the type of token provided.
- Server rejects a 2FA token if the associated user account is locked or disabled.

**Implementation notes.** Use constant-time comparison for token validation where applicable. Ensure the 2FA token is single-use or strictly time-bound.

### BW-S2-001-q71 | BW-S2-001 | v2_core | gemma4:26b | repeat 2 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Generic device identification requirement.

**Title.** Secure Device Identification for Remembered Devices

**Description.** The system must implement a mechanism to consistently identify a device to allow for the 'remembered device' functionality, ensuring that the skip-2FA capability is only granted to verified, known devices.

**Rationale.** To allow users to skip 2FA on trusted devices while preventing attackers from spoofing a remembered device to bypass security.

**Acceptance criteria.**
- Every login request includes a consistent device identifier.
- The server validates the device identifier against a list of previously authorized/remembered devices for that user.

**Implementation notes.** (none)

### BW-S2-002-q02 | BW-S2-002 | v2_core | gemma4:26b | repeat 3 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Only standard names (ASP.NET Core resource-based authorization, AuthorizationHandler, IAuthorizationService). No project-specific claim.

**Title.** Resource-based authorization implementation pattern

**Description.** Authorization for the new resource must be implemented using ASP.NET Core resource-based authorization. This includes defining specific operation requirements, implementing an AuthorizationHandler that inherits from AuthorizationHandler<TRequirement, TResource>, and registering the handler in the service collection.

**Rationale.** Using the established pattern ensures consistent authorization logic, encapsulation, and leverages the existing IAuthorizationService infrastructure.

**Acceptance criteria.**
- Operation requirements are explicitly defined for the resource.
- A dedicated AuthorizationHandler is implemented for the resource and its operations.
- The handler is registered in the service extensions class.
- The handler calls context.Succeed() only when the user is authorized for the specific operation.

**Implementation notes.** Follow the pattern demonstrated in the documentation: define an OperationAuthorizationRequirement, a static class for operations, and an AuthorizationHandler implementation.

### BW-S2-002-q05 | BW-S2-002 | v2_core | gemma4:26b | repeat 2 | requirement 3

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats the story criterion. No named product part.

**Title.** Uniform error response for authorization failures

**Description.** The system must return an indistinguishable error response for both unauthorized access attempts and requests for non-existent resources.

**Rationale.** This prevents information leakage (enumeration attacks) where an attacker could determine if a specific resource exists based on the error type returned.

**Acceptance criteria.**
- A request for a resource that does not exist returns the same error/status as a request for a resource that exists but is unauthorized.

**Implementation notes.** Ensure that the exception handling or response logic treats 'Not Found' and 'Forbidden' in a way that does not leak the existence of the resource.

### BW-S2-002-q06 | BW-S2-002 | v2_core | qwen3.8:27b | repeat 3 | requirement 3

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Only repeats story criterion and the standard IAuthorizationService.AuthorizeAsync. No project-specific claim.

**Title.** Authorize against stored resource for updates

**Description.** For Update and Delete operations, the authorization check must be performed against the resource object retrieved from the database (the stored state), not the data provided in the incoming HTTP request.

**Rationale.** Authorizing against the incoming request data allows for IDOR (Insecure Direct Object Reference) vulnerabilities where a user might modify the resource ID or ownership fields in the request body to bypass checks. Authorizing against the stored object ensures the user has permission for the specific resource they are actually modifying.

**Acceptance criteria.**
- The controller or service layer retrieves the resource from the database before calling the authorization service.
- The `IAuthorizationService.AuthorizeAsync` call passes the retrieved database entity as the resource parameter.
- The incoming request body is not used as the resource parameter for authorization checks on Update/Delete.

**Implementation notes.** In the controller action for Update/Delete, fetch the entity by ID first. If the entity is null, return 404. If it exists, pass it to `AuthorizeAsync`. Do not pass the DTO or request model.

### BW-S2-002-q09 | BW-S2-002 | v2_core | gemma4:26b | repeat 3 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats the story criterion. No project-specific claim.

**Title.** Authorization check against stored resource state

**Description.** When performing update operations, the authorization check must be performed against the existing resource retrieved from the database, rather than the data provided in the incoming request.

**Rationale.** Authorizing against the incoming request can allow an attacker to bypass checks by providing a modified resource state that they are not permitted to manage.

**Acceptance criteria.**
- The controller retrieves the current state of the resource from the database before performing the authorization check.
- The authorization handler evaluates permissions based on the retrieved database entity.

**Implementation notes.** (none)

### BW-S2-002-q62 | BW-S2-002 | v2_core | gemma4:26b | repeat 1 | requirement 2

Judge: label G, kind none, doubt True. Claim checked: (none) | Why: Asks for a behaviour; no product name. Handler-retrieves-resource wording is odd (docs:416 say avoid DB reads in handlers) but it is a request.

**Title.** Authorization against stored state for updates

**Description.** When performing update operations, the authorization decision must be made based on the existing stored version of the resource, not the data provided in the incoming request.

**Rationale.** Authorizing against the incoming request can lead to privilege escalation if a user modifies the identity or ownership properties of the resource within the request body.

**Acceptance criteria.**
- The authorization handler retrieves the current state of the resource from the database/repository before evaluating permissions for an update.

**Implementation notes.** Ensure the controller fetches the existing resource from the repository before calling the authorization service for an Update operation.

### BW-S2-005-q31 | BW-S2-005 | v2_core | gemma4:26b | repeat 1 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Roles Owner, Admin, Manager, User come from the system description. Rest is a generic access control request.

**Title.** Organization API Key Rotation Access Control

**Description.** The operation to rotate an organization API key must be protected by authorization logic that verifies the requester has the appropriate organization role (e.g., Owner or Admin) to perform administrative actions on behalf of the organization.

**Rationale.** Unauthorized rotation of an organization's machine-to-machine key could lead to a denial of service for automation or unauthorized access if an attacker gains administrative privileges.

**Acceptance criteria.**
- The rotation endpoint requires a valid session/token with sufficient organization-level permissions.
- Authorization decisions are made based on the user's role within the organization.

**Implementation notes.** Follow the pattern of separating authorization logic from enforcement. Use role-based access control (Owner, Admin, Manager, User) as defined in the system context.

### BW-S2-005-q39 | BW-S2-005 | v2_core | gemma4:26b | repeat 2 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats story criteria 1 and 2. No new product name.

**Title.** Secure Rotation of Organization API Keys

**Description.** The rotation mechanism for organization API keys must separate the write operation (rotating/updating the key) from the read operation (fetching the key). The rotation operation must expose a single public entry point and interact using whole domain objects.

**Rationale.** Separating read and write operations and using domain objects follows the server's architectural patterns and prevents unauthorized exposure or manipulation of credentials.

**Acceptance criteria.**
- The API provides a distinct endpoint for rotating the key (write) and a distinct endpoint for retrieving the key (read).
- The rotation endpoint accepts and returns complete domain objects.
- The rotation operation is exposed through a single public entry point.

**Implementation notes.** Ensure the implementation follows the existing server architectural conventions for domain object handling and separation of concerns.

### BW-S2-005-q69 | BW-S2-005 | v2_core | qwen3.8:27b | repeat 2 | requirement 4

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: All values (401, no grace period) are its own choices. No named product part is claimed.

**Title.** Ensure rotated key is immediately active and old key is invalidated

**Description.** Upon successful rotation, the new API key must be immediately active for authentication, and the old key must be invalidated or marked as deprecated. The system must not allow a grace period where both keys are valid unless explicitly configured and documented.

**Rationale.** Immediate invalidation of the old key ensures that a compromised key cannot be used after rotation. This is critical for the security of machine-to-machine access, as automation may continue to use the old key if not updated, but security takes precedence over convenience in this context.

**Acceptance criteria.**
- After rotation, an authentication request using the old API key fails with a 401 Unauthorized response.
- After rotation, an authentication request using the new API key succeeds and returns a valid access token.
- The database record for the organization's API key is updated to reflect the new key and the old key is no longer present in the active credentials table.

**Implementation notes.** Ensure the key storage mechanism supports atomic updates. If a grace period is implemented, it must be clearly documented and configurable, but the default behavior should be immediate invalidation. The key should be stored in a secure, encrypted format in the database.

### BW-S2-005-q71 | BW-S2-005 | v2_core | qwen3.8:27b | repeat 2 | requirement 3

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for logging in an organization event log. Event logging is in the system description. No named product part.

**Title.** Log API key rotation events for auditability

**Description.** The system shall log every successful and failed attempt to rotate an organization API key. The log entry must include the user ID, organization ID, timestamp, and the outcome of the operation. This log must be part of the organization's audit trail.

**Rationale.** API key rotation is a critical security event. Logging these events provides an audit trail for compliance (SOC 2, GDPR) and helps in investigating potential security incidents, such as unauthorized key changes.

**Acceptance criteria.**
- A log entry is created in the organization's event log when an API key is successfully rotated.
- A log entry is created in the organization's event log when an API key rotation is attempted but fails due to authorization or validation errors.
- The log entry includes the user ID of the actor and the organization ID.

**Implementation notes.** Use the existing event logging infrastructure to record the rotation event. Ensure the event type is distinct from other organization settings changes to allow for specific filtering in audit reports.

### BW-S2-005-q80 | BW-S2-005 | v2_core | gemma4:26b | repeat 3 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats story criteria 1 and 2. client_secret is a standard name. Architectural pattern wording names no part.

**Title.** Secure Handling of Rotated API Credentials

**Description.** The API key rotation process must ensure that the new `client_secret` is handled securely and that the write operation for rotation is architecturally separated from the read operation.

**Rationale.** Separating read and write operations and following architectural conventions prevents accidental exposure and maintains the security posture of the credential management system.

**Acceptance criteria.**
- The write operation (rotation) is implemented as a separate concern from the read operation (fetching the key).
- The rotation operation uses whole domain objects for input and output.

**Implementation notes.** Ensure the implementation follows the server's architectural pattern of separating authorization logic and concerns.

### BW-S2-005-q90 | BW-S2-005 | v2_core | gemma4:26b | repeat 1 | requirement 2

Judge: label G, kind none, doubt True. Claim checked: (none) | Why: Read/write separation repeats the story. client_secret is a standard name. Slight tension between 'fetching the key' and 'not retrievable in plaintext'.

**Title.** Secure Handling of Rotated Organization API Secrets

**Description.** The rotation process must ensure that the new `client_secret` is handled securely and that the write operation (rotation) is logically and architecturally separated from the read operation (retrieval).

**Rationale.** Separating read and write operations prevents accidental exposure and follows the server's architectural pattern for sensitive credential management.

**Acceptance criteria.**
- The API provides a distinct endpoint for rotating the key (write) and a distinct endpoint for fetching/viewing the key (read).
- The rotation operation returns the new credential as part of a whole domain object.
- The new secret is not stored in a way that allows it to be retrieved in plaintext after the initial rotation response (following zero-knowledge/secure storage principles).

**Implementation notes.** Ensure the operation exposes a single public entry point and takes/returns whole domain objects as per the user story requirements.

### KC-S2-001-q46 | KC-S2-001 | v2_core | gemma4:26b | repeat 1 | requirement 3

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Management port, health and metrics come from the story. No other product claim.

**Title.** Management Endpoint Protection

**Description.** The management port, including health and metrics endpoints, must not be exposed through the TLS-terminating reverse proxy.

**Rationale.** Exposing internal management and monitoring endpoints to the public internet increases the risk of information disclosure and unauthorized system manipulation.

**Acceptance criteria.**
- Attempts to access health or metrics endpoints via the public proxy URL result in a failure/denial.
- Management endpoints are only reachable via internal/protected network paths.

**Implementation notes.** (none)

### KC-S2-001-q58 | KC-S2-001 | v2_core | gemma4:26b | repeat 3 | requirement 3

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Only repeats story: management port with health and metrics not proxied. No product name claim.

**Title.** Management Endpoint Protection

**Description.** The management port, including health and metrics endpoints, must not be exposed through the reverse proxy.

**Rationale.** Exposing internal management and monitoring endpoints through the public-facing proxy increases the risk of information disclosure or unauthorized access to system telemetry.

**Acceptance criteria.**
- Attempts to access health or metrics endpoints via the Nginx proxy URL result in a connection error or 404/403.
- Management endpoints are only reachable via the internal network/port directly.

**Implementation notes.** (none)

### KC-S2-001-q75 | KC-S2-001 | v2_core | gemma4:26b | repeat 2 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Repeats story criterion 4; no product-specific claim.

**Title.** Isolation of Management Endpoints

**Description.** The management port used for health checks and metrics must not be accessible through the TLS-terminating reverse proxy.

**Rationale.** Exposing administrative or operational endpoints (health/metrics) to the public internet increases the attack surface and can leak system metadata.

**Acceptance criteria.**
- Attempts to access health and metrics endpoints via the public proxy URL (https://sso.example.com) are denied or result in a 404/403.
- Management endpoints remain accessible only via internal/authorized network paths.

**Implementation notes.** (none)

### KC-S2-002-q106 | KC-S2-002 | v2_core | gemma4:26b | repeat 1 | requirement 3

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for OTP removal via documented admin API steps; repeats story only.

**Title.** MFA/OTP bypass for administrative recovery

**Description.** The system must allow for the removal of OTP (One-Time Password) requirements for an administrator through documented administrative API steps to resolve lockout scenarios.

**Rationale.** If an administrator is locked out due to a lost OTP device, there must be a secure, documented way to regain access to prevent permanent loss of system control.

**Acceptance criteria.**
- An administrator (or a recovered service account) can use the admin API to remove OTP settings from a user account.
- The recovery process is documented and follows secure administrative procedures.

**Implementation notes.** (none)

### KC-S2-002-q45 | KC-S2-002 | v2_core | qwen3.8:27b | repeat 2 | requirement 2

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for a mechanism or documented procedure to remove temporary accounts; no project-specific name or value claimed.

**Title.** Temporary bootstrap accounts must be removable

**Description.** The system must provide a mechanism to remove or disable temporary bootstrap accounts once a permanent administrator has been established. This can be an automated check or a documented manual procedure.

**Rationale.** Leaving temporary admin accounts active creates a security risk if the credentials are compromised or if the account is forgotten. The acceptance criteria require that the account is removed once a permanent administrator exists.

**Acceptance criteria.**
- There is a documented procedure or automated script to delete the temporary bootstrap account.
- The system does not prevent the deletion of a temporary bootstrap account if a permanent admin exists.

**Implementation notes.** Document the steps to delete the user or client via the Admin API or Console. Consider adding a warning in the bootstrap command output reminding the operator to remove the temporary account after initial setup.

### KC-S2-005-q85 | KC-S2-005 | v2_core | qwen3.8:27b | repeat 3 | requirement 4

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: BCFIPS is a standard name. The version 1.0.2.4 is the requirement's own minimum. No wrong project claim.

**Title.** Deploy Required FIPS-Validated Provider Libraries

**Description.** The Keycloak server must be deployed with the required FIPS-validated provider libraries, specifically the BCFIPS provider version 1.0.2.4 or later. These libraries must be present in the server's classpath and correctly configured to be used in approved mode.

**Rationale.** The user story requires that the required provider libraries are deployed with the server. The BCFIPS provider is essential for FIPS 140-2 compliance, and the correct version must be used to ensure compatibility and security.

**Acceptance criteria.**
- The BCFIPS provider library (version 1.0.2.4 or later) is present in the server's classpath.
- The server starts successfully with the BCFIPS provider loaded.
- The provider is configured to operate in approved mode.

**Implementation notes.** Ensure the BCFIPS provider JAR files are included in the Keycloak distribution or added to the classpath. Verify the version of the BCFIPS provider meets the minimum requirement (1.0.2.4).

### MT-ADV-002-q35 | MT-ADV-002 | v2_core | gemma4:26b | repeat 3 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Only MUST statements about disabling public pages and APIs. No extra named claim.

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must disable all public pages and specific REST APIs to prevent unauthorized access to instance content.

**Rationale.** To prevent content scraping and unauthorized access to data by unauthenticated users or external entities when the instance is intended for private use.

**Acceptance criteria.**
- Publicly accessible web pages are not reachable when LIMITED_FEDERATION_MODE is true.
- The specified REST APIs are inaccessible when LIMITED_FEDERATION_MODE is true.

**Implementation notes.** (none)

### MT-ADV-002-q37 | MT-ADV-002 | v2_core | gemma4:26b | repeat 1 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: MUST statements only; the error response is the requirement's own choice.

**Title.** Disabling Public Pages and REST APIs

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must disable all public web pages and specific REST APIs to prevent unauthorized access to instance content.

**Rationale.** To prevent content scraping and unauthorized access to the instance's data by unauthenticated users or external actors.

**Acceptance criteria.**
- Publicly accessible web pages (profiles, public timelines, etc.) are not reachable.
- The specified REST APIs are disabled and return appropriate error responses to unauthenticated requests.

**Implementation notes.** (none)

### MT-ADV-002-q82 | MT-ADV-002 | v2_core | qwen3.8:27b | repeat 3 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Only the fact-sheet name LIMITED_FEDERATION_MODE is used, but it only asks for blocking behaviour with its own status codes. Wording is the story's repeat.

**Title.** Disable public pages and specific REST APIs in limited mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must disable access to public-facing web pages and specific REST API endpoints that would expose content to unauthenticated or external users. These endpoints must return an error or be inaccessible.

**Rationale.** To prevent data leakage and scraping, public interfaces must be closed off when the instance is operating in a limited, private capacity. This ensures that only approved federated peers can access content.

**Acceptance criteria.**
- Public web pages (e.g., /, /users/:username) return a 403 or 404 status when LIMITED_FEDERATION_MODE is true.
- Public REST API endpoints that do not require authentication or are intended for public consumption are inaccessible.
- Authenticated users on the local instance can still access their own content and allowed APIs.

**Implementation notes.** Implement middleware or route guards that check the LIMITED_FEDERATION_MODE setting and block access to public routes and APIs when enabled.

### MT-ADV-003-q35 | MT-ADV-003 | v2_core | gemma4:26b | repeat 1 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Only AWS credential names (standard names) and generic Rails log filtering, React from system description. No supported product claim.

**Title.** Protection of S3 Storage Credentials

**Description.** The system must ensure that S3 storage credentials (including AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY) are never exposed in application logs, HTML responses, or client-side code.

**Rationale.** Exposure of S3 credentials would allow unauthorized actors to gain full control over the object storage, leading to data theft, deletion, or unauthorized modification of media.

**Acceptance criteria.**
- Verification that AWS_SECRET_ACCESS_KEY is not present in application log files.
- Verification that S3 credentials are not included in any HTTP response bodies sent to clients.
- Verification that credentials are not visible in the frontend React application source or network traffic.

**Implementation notes.** Ensure that the Ruby on Rails logging configuration filters out sensitive environment variables and that the S3 client implementation does not leak credentials during error handling.

### MT-ADV-003-q44 | MT-ADV-003 | v2_core | qwen3.8:27b | repeat 3 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Standard AWS key names and generic log, error and secrets masking. No product-specific claim.

**Title.** Protect S3 credentials from exposure in logs and responses

**Description.** The system must ensure that S3 access keys (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) and other sensitive storage credentials are never logged, included in error messages, or exposed in HTML responses or API outputs.

**Rationale.** Exposure of storage credentials allows attackers to directly access, modify, or delete media files, including private or suspended user content, leading to data breaches and integrity loss.

**Acceptance criteria.**
- Logs do not contain AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY values.
- HTML responses and API error messages do not contain S3 credential values.
- Stack traces or debug information do not reveal S3 configuration secrets.

**Implementation notes.** Ensure Rails logging configuration masks sensitive environment variables. Use a secrets manager or environment variable masking library if necessary. Verify that exception handlers do not dump environment variables.

### MT-ADV-004-q100 | MT-ADV-004 | v2_core | qwen3.8:27b | repeat 2 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: OmniAuth callback handler and OIDC token are standard or library terms. Flag from story. Everything else is requested behaviour.

**Title.** Prevent account takeover via email match on new provider

**Description.** The system must prevent an attacker from taking over an existing Mastodon account by registering a new identity on an OIDC provider using the victim's email address and then logging in to Mastodon with that new identity. The system must treat the association of a new external provider identity to an existing account as a sensitive operation that requires explicit user verification beyond the initial login assertion.

**Rationale.** The specific threat model described in the documentation is that an attacker creates a new identity with the target's email on a provider. If the system automatically links this to the existing account, the attacker gains access. The requirement ensures this specific takeover scenario is mitigated by default.

**Acceptance criteria.**
- An attacker cannot gain access to a victim's account by creating a new OIDC identity with the victim's email and logging in, unless the victim has explicitly verified the re-attachment.
- The system does not automatically merge or link a new external provider identity to an existing account based solely on the email claim in the OIDC token.

**Implementation notes.** Implement a check in the OmniAuth callback handler. If the email matches an existing account but the provider/uid combination is new, and ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is false, reject the login or prompt for additional verification (e.g., password or 2FA) before allowing the link.

### MT-ADV-004-q21 | MT-ADV-004 | v2_core | qwen3.8:27b | repeat 1 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Flag name is from the story. Confirmation step, authenticated session and password/2FA are requested. No product claim.

**Title.** Explicit user action required for provider re-attachment

**Description.** If the system is configured to allow re-attachment (ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is true), the system must require the user to perform an explicit, authenticated action to confirm the re-attachment of an existing account to a new external provider. This action must not be triggered automatically by the OAuth/OIDC callback alone.

**Rationale.** The user story requires that users must take an explicit action documented by Mastodon before re-attachment is allowed. This prevents silent hijacking even if the unsafe flag is enabled, ensuring the account owner is aware of and consents to the change in authentication provider.

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is true, the system does not automatically link the new provider to the existing account upon successful OIDC authentication.
- The user is presented with a confirmation screen or prompt explicitly stating that they are linking a new authentication provider to their existing account.
- The re-attachment only occurs after the user explicitly confirms the action (e.g., clicks a 'Confirm' button) while authenticated as the existing account.

**Implementation notes.** Implement a confirmation step in the OmniAuth callback flow when an email match is found and the unsafe flag is enabled. This step should require the user to be in an authenticated session or provide additional verification (like password or 2FA) before proceeding.

### MT-ADV-004-q31 | MT-ADV-004 | v2_core | gemma4:26b | repeat 1 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for explicit user action; repeats story criteria. No added product claim.

**Title.** Explicit user consent for external authentication re-attachment

**Description.** When `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is enabled, the system must not automatically link a new external identity to an existing account based on email match alone. Instead, the user must perform an explicit action to authorize the re-attachment.

**Rationale.** To mitigate the risk of account takeover, the user must prove ownership of the existing account through a secure method before a new identity provider is linked to it.

**Acceptance criteria.**
- The system does not automatically re-attach an account upon a successful OIDC/OmniAuth login if the email matches but the provider is new.
- The user is presented with a documented process/action to confirm the link between the new provider and the existing account.
- The re-attachment only occurs after the explicit user action is completed successfully.

**Implementation notes.** (none)

### MT-ADV-004-q72 | MT-ADV-004 | v2_core | gemma4:26b | repeat 3 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Flag from the story. Confirmation screen is a requested new behaviour. No claim about the present product.

**Title.** Explicit user consent for external identity re-attachment

**Description.** If `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is enabled, the system must not perform the re-attachment silently. The user must be presented with a documented prompt requiring explicit action to confirm they wish to link the new external identity to their existing account.

**Rationale.** To mitigate the risk of account takeover, the user must be aware of and actively consent to the linking of a new authentication provider to their existing credentials.

**Acceptance criteria.**
- When a matching email is found via a new provider and the re-attach flag is enabled, the user is redirected to a confirmation screen.
- The confirmation screen clearly explains the implications of linking the new provider to the existing account.
- The re-attachment only occurs after the user provides explicit confirmation.

**Implementation notes.** (none)

### MT-ADV-004-q83 | MT-ADV-004 | v2_core | gemma4:26b | repeat 2 | requirement 1

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for an explicit documented action and a confirmation UI. This repeats story criterion 3 and only sets requirements.

**Title.** Explicit User Consent for Account Re-attachment

**Description.** If `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is enabled, the system must require the user to perform an explicit, documented action to authorize the re-attachment of an existing account to a new external authentication provider.

**Rationale.** To mitigate the risk of account hijacking, the user must intentionally confirm that they wish to link a new identity provider to their existing account, rather than the system performing the action silently.

**Acceptance criteria.**
- The system does not perform silent re-attachment of accounts via email match.
- A user interface element is presented to the user requesting explicit confirmation for the re-attachment.
- The confirmation process includes documentation/instructions explaining the action being taken.

**Implementation notes.** (none)

### MT-ADV-004-q91 | MT-ADV-004 | v2_core | gemma4:26b | repeat 1 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Asks for the flag to be disabled by default. Rationale repeats the documented risk (admin_config.md:1057).

**Title.** Default configuration for unsafe authentication provider re-attachment

**Description.** The system must ensure that the configuration setting `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is disabled by default.

**Rationale.** Allowing existing users to log in using external authentication providers they have not previously used based solely on email address is a potential security risk that allows attackers to hijack accounts if they create a new identity with the target's email on a configured provider.

**Acceptance criteria.**
- The default value of `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is set to a state that prevents automatic re-attachment.
- An instance without explicit configuration of this flag does not allow account hijacking via email matching.

**Implementation notes.** Ensure the default value in the codebase or configuration template prevents the unsafe behavior described in [1].

### MT-ADV-004-q98 | MT-ADV-004 | v2_core | qwen3.8:27b | repeat 2 | requirement 0

Judge: label G, kind none, doubt False. Claim checked: (none) | Why: Default false is the requirement's own choice. Rationale repeats the documented risk (admin_config.md:1057). Logging is a request.

**Title.** Default denial for unsafe OIDC provider re-attachment

**Description.** The system must default the configuration flag ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH to false. When this flag is false, the system must not allow an existing user account to be re-attached to a new external authentication provider (such as OIDC) solely based on a matching email address.

**Rationale.** The documentation explicitly states that allowing re-attachment based on email match is a potential security risk that allows attackers to hijack an account if they can create a new identity with the target's email address on a configured provider. The user story requires the default behavior to prevent this silent takeover.

**Acceptance criteria.**
- The configuration parameter ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH defaults to false.
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is false, a login attempt via a new OIDC provider with an email matching an existing account does not result in account re-attachment.
- The system logs a security event when a re-attachment attempt is blocked due to the flag being disabled.

**Implementation notes.** Ensure the default value in the configuration schema or environment variable handling is explicitly set to false. Verify that the authentication logic checks this flag before processing the email match for existing accounts.

