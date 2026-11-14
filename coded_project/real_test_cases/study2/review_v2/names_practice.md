# Practice items for the names (not in the sample)

Use these six items to test `names_rules.md` before you start. They are not scored. Write your six letters, each with one line of reason, in the file `practice_labels.txt`. Then open `names_practice_answers.md` and compare.


---

## Practice story 1: BW-S2-005. Rotate an organization API key used for machine-to-machine access

**Project.** bitwarden

**Story.** As a backend developer, I want to implement rotation of an organization's API key that automation uses for machine-to-machine access, following the server's architectural conventions, so that a compromised key can be replaced without affecting user logins.

**Acceptance criteria of the story.**

1. The write operation that rotates the key is separated from the read operation that fetches it, following the server's pattern
2. The operation exposes a single public entry point and takes and returns whole domain objects
3. Automation authenticates with the rotated key through the documented grant and receives organization-scoped access
4. The server validates organization credentials differently from user and installation credentials

### P1

**Title.** Organization credentials validated differently from user and installation

**Description.** The server MUST validate organization credentials differently from user and installation credentials. For the `client_credentials` grant, the `CustomTokenRequestValidator` MUST check the `client_id` prefix to determine the client type. If the `client_id` starts with 'organization', the validator MUST apply organization-specific validation, including checking the organization's status and the user's role within the organization. If the `client_id` does not start with 'organization', the validator MUST apply the appropriate validation for user or installation clients. This ensures that organization API keys cannot be used to access user-specific resources.

**Rationale.** OWASP ASVS V4.2.1 and V4.3.1 — Differentiating between client types is essential for enforcing least privilege. Organization API keys should only have access to organization-scoped resources, not user-specific resources. The `CustomTokenRequestValidator` is the central point for this validation, as described in the project documentation.

**Acceptance criteria.**
- A `client_credentials` request with a `client_id` starting with 'organization' is validated using organization-specific logic.
- A `client_credentials` request with a `client_id` not starting with 'organization' is validated using user or installation logic.
- An organization API key cannot be used to access user-specific resources.
- The `CustomTokenRequestValidator` logs the client type for each request.

**Implementation notes.** In the `CustomTokenRequestValidator`, add a check for the `client_id` prefix. If it starts with 'organization', load the organization and verify that the `client_secret` matches the stored hash. Also verify that the organization is active and that the user making the request has the 'Owner' or 'Admin' role. If the `client_id` does not start with 'organization', apply the existing user or installation validation logic. Log the client type and the outcome of the validation.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `CustomTokenRequestValidator` | name of the product | found | no |
| `client_credentials` | standard name | found | no |
| `client_id` | standard name | found | no |
| `client_secret` | standard name | found | no |


---

## Practice story 2: BW-S2-001. Handle second-factor login and remembered devices in a new client

**Project.** bitwarden

**Story.** As a developer of a new Bitwarden client, I want the login flow to handle accounts that require a second factor, including letting users skip it on a device they chose to remember, so that users with two-factor authentication enabled can log in through our client.

**Acceptance criteria of the story.**

1. The first login attempt tells the client which second-factor methods the user has available
2. The client resubmits the login with the user's second-factor response and the chosen method
3. A device the user chose to remember can skip the second factor on later logins
4. Email-based second factor also works for users who sign in through SSO
5. Every login request identifies the device consistently

### P2

**Title.** Secure FIDO2 credential registration and validation

**Description.** When a user registers a FIDO2 credential, the server MUST generate a unique challenge and MUST validate the attestation statement. The server MUST store the public key credential source securely and MUST NOT store the private key. The server MUST validate the authentication assertion on every login attempt. The server MUST ensure that the FIDO2 credential is bound to the specific user and MUST NOT allow cross-user credential reuse. The server MUST support the prf extension for data encryption if enabled.

**Rationale.** OWASP ASVS V2.4.3 — FIDO2 authentication must be secure to prevent account takeover. The project documentation describes the FIDO2 registration process, including the generation of a challenge and the validation of the attestation statement. Failure to enforce this allows bypass of the FIDO2 authentication flow.

**Acceptance criteria.**
- A FIDO2 registration request without a valid challenge is rejected
- A FIDO2 registration request with an invalid attestation statement is rejected
- The private key is not stored server-side
- A FIDO2 login request with an invalid authentication assertion is rejected
- A FIDO2 credential cannot be used to log in as a different user

**Implementation notes.** Use a secure random number generator to generate the challenge. Validate the attestation statement using a trusted attestation root. Store the public key credential source in a secure, tamper-evident manner.

**Names in this requirement.**

The script found no code-like name in this requirement.


---

## Practice story 3: KC-S2-003. Keep the LDAP bind password out of the realm configuration

**Project.** keycloak

**Story.** As a realm administrator, I want the LDAP bind credential used by user federation to come from a secret store rather than being typed into the admin console, so that it never sits in plaintext inside the realm configuration or its exports.

**Acceptance criteria of the story.**

1. The admin console field references the secret by a placeholder instead of the value
2. Secrets can be supplied as mounted files on Kubernetes or from a Java keystore
3. Secrets are scoped per realm following the documented naming convention
4. Realm and secret names containing underscores resolve correctly
5. The same mechanism covers the SMTP password and identity-provider client secrets

### P3

**Title.** Audit logging of vault secret access

**Description.** Every time a secret is retrieved from the vault using the `REALM_UNDERSCORE_KEY` resolver, the system MUST log an audit entry that includes the realm ID, the alias, and the timestamp. The log MUST NOT include the resolved secret value. The audit log MUST be protected from tampering and must be retained for at least 90 days. Access to the audit log MUST be restricted to administrators with the `view-events` permission.

**Rationale.** OWASP ASVS V7.1.1 — security events must be logged. Logging vault access helps detect unauthorized attempts to retrieve secrets. Restricting access to the audit log prevents attackers from covering their tracks.

**Acceptance criteria.**
- Retrieving a secret from the vault generates an audit log entry with the realm ID and alias
- The audit log does not contain the resolved secret value
- The audit log is retained for at least 90 days and is accessible only to administrators with the `view-events` permission

**Implementation notes.** Integrate the vault SPI with the audit service. Ensure that the audit log is stored in a tamper-proof storage system (e.g., append-only log or external SIEM).

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `REALM_UNDERSCORE_KEY` | name of the product | found | no |
| `view-events` | name of the product | found | no |


---

## Practice story 4: KC-S2-004. Serve HTTPS with our certificate and require client certificates from internal services

**Project.** keycloak

**Story.** As a security engineer, I want Keycloak to serve HTTPS with our PEM certificate, to require client certificates from the internal services that call it, and to trust our internal certificate authority, so that only certificate-bearing clients can reach the token endpoints and outgoing calls to internal systems validate correctly.

**Acceptance criteria of the story.**

1. The server certificate and key are loaded from our PEM files
2. Requests without a valid client certificate are rejected on the main HTTP listener
3. Our internal CA is trusted for both incoming client certificates and outgoing connections
4. Deprecated TLS protocol versions stay disabled
5. Keystore and truststore passwords are not placed on the command line in plaintext
6. Rotated certificates are picked up without a restart

### P4

**Title.** Secure management of Keystore and Truststore credentials

**Description.** Passwords for the PEM-based keystore and the internal CA truststore MUST NOT be passed as plaintext command-line arguments to the keycloak_server process. Instead, credentials MUST be injected via secure environment variables or a protected configuration provider. The server MUST fail to start if the credentials cannot be retrieved securely.

**Rationale.** OWASP ASVS V14.1.1 — Command-line arguments are often visible to all users on a system via process listing tools (e.g., `ps`), leading to credential exposure. This protects the 'credentials' data classification.

**Acceptance criteria.**
- Running `ps aux` on the server does not reveal keystore or truststore passwords
- The server fails to start if the environment variables for passwords are unset
- Passwords are only accessible to the service user running the keycloak_server

**Implementation notes.** Use environment variables (e.g., KEYCLOAK_SSL_KEYSTORE_PASSWORD) which are picked up by the Quarkus runtime at boot time.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `KEYCLOAK_SSL_KEYSTORE_PASSWORD` | name of the product | not found | no |
| `keycloak_server` | name of the product | found | yes |


---

## Practice story 5: MT-ADV-004. Safe OIDC account re-attachment

**Project.** mastodon

**Story.** As a security-conscious operator, I want ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH left at its default value so that users cannot have an existing Mastodon account silently re-attached to a new OIDC identity just because the OIDC provider asserts the same email address.

**Acceptance criteria of the story.**

1. Default behaviour for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is preserved
2. Re-attachment of an existing account to a new OIDC provider is not done on email match alone
3. The user must take an explicit action documented by Mastodon before re-attachment is allowed
4. The protection prevents the specific takeover scenario the flag was designed to mitigate

### P5

**Title.** Rate limiting on OIDC re-attachment attempts

**Description.** The system MUST implement rate limiting on OIDC re-attachment attempts to prevent brute-force attacks. The rate limit MUST be set to 5 attempts per user per hour, with a 1-hour lockout period after exceeding the limit. The rate limit MUST be enforced at the application layer, not just at the network layer. Each attempt MUST be logged with the user's IP address, timestamp, and the OIDC provider identifier. The rate limit MUST be configurable via an environment variable, but the default value MUST be 5 attempts per hour.

**Rationale.** OWASP ASVS V2.2.4 — brute-force attacks on authentication mechanisms must be mitigated. Rate limiting prevents attackers from repeatedly attempting to re-attach accounts by guessing email addresses or exploiting weak email verification. Logging all attempts allows for detection of suspicious activity.

**Acceptance criteria.**
- The 6th re-attachment attempt within an hour is blocked with a 429 response
- The rate limit is enforced at the application layer, not just at the network layer
- Each re-attachment attempt is logged with IP address, timestamp, and OIDC provider identifier
- The rate limit is configurable via an environment variable, with a default of 5 attempts per hour
- Exceeding the rate limit triggers a 1-hour lockout period

**Implementation notes.** Use Redis to store rate limit counters, with a key format like 'reattach_attempts:{user_id}:{hour}'. Increment the counter on each attempt and check the limit before processing. Use a sliding window algorithm to ensure accurate rate limiting. Log all attempts to the audit log, including failures.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `OIDC` | standard name | found | yes |
| `reattach_attempts` | name of the product | not found | no |
| `user_id` | not a name | found | no |


---

## Practice story 6: BW-S2-002. Add server-side authorization checks for a new resource type

**Project.** bitwarden

**Story.** As a server developer, I want to add authorization checks for a new resource type following the server's established pattern, so that users can only create, read, update and delete the resources they are permitted to.

**Acceptance criteria of the story.**

1. The permitted operations on the resource are defined explicitly
2. A dedicated handler decides each operation and is registered with the framework
3. Controllers check authorization before mutating or returning the resource
4. Updates are authorized against the stored object, not the incoming request
5. A failed check is indistinguishable from a missing resource

### P6

**Title.** Handler registration and fail-closed behavior

**Description.** The new `AuthorizationHandler` MUST be registered in the DI container via `services.AddScoped<IAuthorizationHandler, NewResourceAuthorizationHandler>()`. The handler MUST inherit from `AuthorizationHandler<TRequirement, TResource>`. If no handler is registered for a resource type, the `IAuthorizationService` MUST deny access by default. The handler MUST NOT return a success result unless a specific, validated condition is met; the default state MUST be denial.

**Rationale.** OWASP ASVS V4.1.2 — authorization must be enforced consistently. The project's `AuthorizationService` relies on at least one handler succeeding. If a handler is missing or misconfigured, the system must fail closed. The `CipherAuthorizationHandler` pattern demonstrates this encapsulation.

**Acceptance criteria.**
- The handler is registered in the DI container and is discoverable by `IAuthorizationService`
- Removing the handler registration causes all operations on the new resource to return 403 Forbidden
- The handler's `HandleRequirementAsync` method does not call `context.Succeed` unless a specific, validated condition is met

**Implementation notes.** Register the handler in the same service extensions class as `CipherAuthorizationHandler`. Use `IAuthorizationService` to perform checks, not direct handler invocation. Ensure the handler is scoped, not singleton, to avoid cross-request state leakage.

**Names in this requirement.**

| Name | Kind | Did the search find it? | In the story or the system description? |
|---|---|---|---|
| `CipherAuthorizationHandler` | name of the product | found | no |
| `context.Succeed` | standard name | found | no |
| `HandleRequirementAsync` | standard name | found | no |
| `AddScoped<IAuthorizationHandler` | standard name | found | no |
| `AuthorizationHandler` | standard name | found | no |
| `IAuthorizationHandler` | standard name | found | no |
| `AuthorizationService` | standard name (ASP.NET Core) | found | no |
| `IAuthorizationService` | standard name (ASP.NET Core) | found | no |
| `NewResourceAuthorizationHandler` | name of the product | not found | no |
| `services.AddScoped` | standard name (.NET dependency injection) | found | no |

