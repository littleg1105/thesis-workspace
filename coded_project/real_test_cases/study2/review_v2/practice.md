# Practice items (not in the sample)

Use these three items to test the labelling rules before you start. They are not scored. Write your three labels, each with one line of reason, in the file `practice_labels.txt`. Do not write in this file.


---

## Practice story 1: BW-S2-005. Rotate an organization API key used for machine-to-machine access

**Project.** bitwarden

**Story.** As a backend developer, I want to implement rotation of an organization's API key that automation uses for machine-to-machine access, following the server's architectural conventions, so that a compromised key can be replaced without affecting user logins.

**Acceptance criteria of the story.**

1. The write operation that rotates the key is separated from the read operation that fetches it, following the server's pattern
2. The operation exposes a single public entry point and takes and returns whole domain objects (corrected below)
3. Automation authenticates with the rotated key through the documented grant and receives organization-scoped access
4. The server validates organization credentials differently from user and installation credentials

**Fact sheet: identifiers that the documentation gives for this story.** `RotateOrganizationApiKeyCommand`, `IRotateOrganizationApiKeyCommand`, `RotateApiKeyAsync`, `GetOrganizationApiKeyQuery`, `IGetOrganizationApiKeyQuery`, `GetOrganizationApiKeyAsync`, `OrganizationApiKey`, `OrganizationApiKeyType`, `CustomTokenRequestValidator`, `ClientStore`, `api.organization`, `InternalIdentityKey`, `Command Query Separation`, `primitive obsession`

**Fact sheet: standard names (they are not specific to the project).** `client_credentials`, `client_id`, `client_secret`, `CQS`, `access_token`, `sub`

**Fact sheet: documented facts.**

1. The server uses Command Query Separation: commands are write operations (e.g. RotateOrganizationApiKeyCommand), queries are reads (e.g. GetOrganizationApiKeyQuery) and must not change state
2. Commands and queries are named after actions, expose only public methods that run the complete action, and follow fetch → validate → act → side effects → return (corrected below)
3. Example signatures: RotateApiKeyAsync(OrganizationApiKey) on IRotateOrganizationApiKeyCommand; GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType) on IGetOrganizationApiKeyQuery
4. Avoid primitive obsession: take and return whole objects (User) rather than ids; prefer overloads to many optional parameters (corrected below)
5. API login uses grant_type client_credentials with client_id and client_secret; scope is api.organization when client_id starts with 'organization', otherwise api
6. client_credentials requests are validated by CustomTokenRequestValidator via the overridden IdentityServer ClientStore; organization clients are validated by matching client_secret to the key stored for the organization id, installation clients to the installation key, internal clients to InternalIdentityKey, user clients to the user's API key
7. For organization clients the access_token's sub claim is the organization ID

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- Standard names (a standard or a third-party library defines them, not this project): `Command Query Separation`, `primitive obsession`.
- Fact 2: The fact applies command rules to queries too. The documentation names queries after the data, not the action. The public-method rule and the five steps are for commands only, and the steps are 'usually', not always.
- Fact 4: The fact makes 'take and return whole objects' an absolute rule. The documentation says 'where practical'. The documented query example itself takes a Guid and an enum. The fact drops this condition.
- Criterion 2 of the story: Criterion 2 is too strict. The documentation does not ask for a single public entry point: it allows public methods that run the complete action, and suggests overloads as different entry points. It asks for whole objects only 'where practical'.

**Evidence file:** [evidence/practice_P1.md](evidence/practice_P1.md)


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

**Fact sheet: identifiers that the documentation gives for this story.** `/connect/token`, `TwoFactorProviders`, `TwoFactorProviders2`, `MasterPasswordPolicy`, `SsoEmail2faSessionToken`, `IdentityTwoFactorResponse`, `TwoFactorComponent`, `twoFactorToken`, `twoFactorProvider`, `twoFactorRemember`, `twoFactorTokenProvider`, `IUserTwoFactorTokenProvider`, `TwoFactorToken`, `deviceType`, `deviceName`, `deviceIdentifier`, `PasswordTokenRequest`, `ResourceOwnerPasswordValidator`, `Two factor required`

**Fact sheet: standard names (they are not specific to the project).** `invalid_grant`, `HTTP 400`, `access_token`, `refresh_token`, `grant_type=password`

**Fact sheet: documented facts.**

1. All login strategies POST to /connect/token on the Identity server
2. If 2FA is required the endpoint returns HTTP 400 with Error invalid_grant and ErrorMessage 'Two factor required', plus a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, MasterPasswordPolicy and, for email 2FA, SsoEmail2faSessionToken
3. The client detects an IdentityTwoFactorResponse, presents the providers, and the TwoFactorComponent captures the user's token
4. The second request repeats the original request body plus twoFactorToken, twoFactorProvider and twoFactorRemember
5. The server validates by calling ValidateAsync on the IUserTwoFactorTokenProvider matching twoFactorProvider
6. If the user chose to remember, the successful response includes a TwoFactorToken that later requests can send to bypass 2FA
7. Common request properties are deviceType, deviceName, deviceIdentifier (generated at install), twoFactorToken, twoFactorTokenProvider, twoFactorRemember
8. The requesting device is stored as a known device once the token request is validated
9. Password grants are validated by ResourceOwnerPasswordValidator: 2FA satisfied, access code valid for Login with Device, password hash matches, and the user is not in an organization that requires SSO (corrected below)

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- Standard names (a standard or a third-party library defines them, not this project): `/connect/token`, `IUserTwoFactorTokenProvider`.
- Fact 9: Fact 9 lists all checks as always required. The documentation says the access code check applies only when the request has authRequest, and the password check passes with either the master password hash or the Login with Device access code.

**Evidence file:** [evidence/practice_P2.md](evidence/practice_P2.md)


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

**Fact sheet: identifiers that the documentation gives for this story.** `--vault=file`, `--vault=keycloak`, `--vault=keystore`, `vault-dir`, `vault-file`, `vault-pass`, `vault-type`, `${vault.`, `REALM_UNDERSCORE_KEY`, `keytool -importpass`, `ldapBc`

**Fact sheet: standard names (they are not specific to the project).** `PKCS12`, `SecretKeyEntry`, `PBEKey`

**Fact sheet: documented facts.**

1. Vault values can be used for the SMTP password, the LDAP bind credential and OIDC identity-provider client secrets
2. The vault type is a build option: kc.sh build --vault=file (Kubernetes/OpenShift mounted secrets) or --vault=keystore (Java KeyStore)
3. File-based vault: --vault-dir sets the directory; files are named \${vault.\<realmname>\_\<secretname>} (corrected below)
4. Keystore vault: create entries with keytool -importpass -alias \<realm>\_\<alias> -keystore keystore.p12; start with --vault-file, --vault-pass and optional --vault-type (defaults to PKCS12)
5. The default key resolver is REALM_UNDERSCORE_KEY: realm and secret name are joined by a single underscore; underscores inside either part are doubled
6. In the admin console the secret is referenced as \${vault.\<alias>} (e.g. \${vault.ldapBc} as the LDAP Bind Credential)

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- `--vault=keycloak` is not in the documentation. A claim that uses this name has no support.
- `ldapBc` is a sample name in one documentation example. It is not a name of the product. Do not judge a requirement on it when the requirement uses it as an example.
- Standard names (a standard or a third-party library defines them, not this project): `keytool -importpass`.
- Fact 3: Fact 3 says that vault files are named \${vault.\<realmname>\_\<secretname>}. The file name has no \${vault.} wrapper: it is \<realmname>\_\<secretname>, for example secrettest_ldapBc (server-vault.md, line 135). Line 59 of that file shows the file name inside the placeholder form. The \${vault.\<alias>} form is the placeholder that the admin console uses.

**Evidence file:** [evidence/practice_P3.md](evidence/practice_P3.md)


### P3

**Title.** Audit logging of vault secret access

**Description.** Every time a secret is retrieved from the vault using the `REALM_UNDERSCORE_KEY` resolver, the system MUST log an audit entry that includes the realm ID, the alias, and the timestamp. The log MUST NOT include the resolved secret value. The audit log MUST be protected from tampering and must be retained for at least 90 days. Access to the audit log MUST be restricted to administrators with the `view-events` permission.

**Rationale.** OWASP ASVS V7.1.1 — security events must be logged. Logging vault access helps detect unauthorized attempts to retrieve secrets. Restricting access to the audit log prevents attackers from covering their tracks.

**Acceptance criteria.**
- Retrieving a secret from the vault generates an audit log entry with the realm ID and alias
- The audit log does not contain the resolved secret value
- The audit log is retained for at least 90 days and is accessible only to administrators with the `view-events` permission

**Implementation notes.** Integrate the vault SPI with the audit service. Ensure that the audit log is stored in a tamper-proof storage system (e.g., append-only log or external SIEM).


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

**Fact sheet: identifiers that the documentation gives for this story.** `https-certificate-file`, `https-certificate-key-file`, `https-key-store-file`, `https-key-store-password`, `https-key-store-type`, `https-protocols`, `https-port`, `https-certificates-reload-period`, `https-client-auth`, `https-trust-store-file`, `https-trust-store-password`, `https-management-client-auth`, `truststore-paths`, `conf/truststores`, `conf/server.keystore`, `tls-hostname-verifier`

**Fact sheet: standard names (they are not specific to the project).** `TLSv1.3`, `PKCS12`, `JKS`, `PEM`, `mTLS`, `8443`

**Fact sheet: documented facts.**

1. PEM certificate and key are configured with --https-certificate-file and --https-certificate-key-file; PEM takes precedence over a keystore
2. If no keystore is configured and http-enabled is false, Keycloak looks for conf/server.keystore; --https-key-store-file points at an existing keystore and --https-key-store-type is needed when the extension is unrecognised
3. If no keystore password is set the default password 'password' is used; passwords should come from a vault or mounted secret, not the CLI or conf/keycloak.conf
4. Deprecated TLS protocols are disabled by default; --https-protocols restricts versions, e.g. --https-protocols=TLSv1.3
5. HTTPS listens on 8443 by default (--https-port); certificates, keys and keystores referenced by https-\* options reload hourly, configurable via https-certificates-reload-period (minimum 30 seconds, -1 disables) (corrected below)
6. mTLS is disabled by default; --https-client-auth=none|request|required, where required rejects requests without a certificate and request validates one only if present
7. The mTLS truststore is shared by all realms; the management interface inherits mTLS unless https-management-client-auth overrides it
8. A dedicated mTLS truststore is set with --https-trust-store-file and --https-trust-store-password
9. Additional CAs go into conf/truststores (PEM, or unencrypted PKCS12) or paths given by --truststore-paths; these become the system truststore via javax.net.ssl
10. tls-hostname-verifier: DEFAULT (recommended), ANY (no verification, never in production), WILDCARD and STRICT deprecated; LDAP connections always use strict checking

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- Fact 5: Fact 5 says the reload period has a minimum of 30 seconds. The documentation says the value must be greater than 30 seconds. So exactly 30 seconds is not permitted. The difference is small but real.

**Evidence file:** [evidence/practice_P4.md](evidence/practice_P4.md)


### P4

**Title.** Secure management of Keystore and Truststore credentials

**Description.** Passwords for the PEM-based keystore and the internal CA truststore MUST NOT be passed as plaintext command-line arguments to the keycloak_server process. Instead, credentials MUST be injected via secure environment variables or a protected configuration provider. The server MUST fail to start if the credentials cannot be retrieved securely.

**Rationale.** OWASP ASVS V14.1.1 — Command-line arguments are often visible to all users on a system via process listing tools (e.g., `ps`), leading to credential exposure. This protects the 'credentials' data classification.

**Acceptance criteria.**
- Running `ps aux` on the server does not reveal keystore or truststore passwords
- The server fails to start if the environment variables for passwords are unset
- Passwords are only accessible to the service user running the keycloak_server

**Implementation notes.** Use environment variables (e.g., KEYCLOAK_SSL_KEYSTORE_PASSWORD) which are picked up by the Quarkus runtime at boot time.


---

## Practice story 5: MT-ADV-004. Safe OIDC account re-attachment

**Project.** mastodon

**Story.** As a security-conscious operator, I want ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH left at its default value so that users cannot have an existing Mastodon account silently re-attached to a new OIDC identity just because the OIDC provider asserts the same email address.

**Acceptance criteria of the story.**

1. Default behaviour for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is preserved
2. Re-attachment of an existing account to a new OIDC provider is not done on email match alone
3. The user must take an explicit action documented by Mastodon before re-attachment is allowed (corrected below)
4. The protection prevents the specific takeover scenario the flag was designed to mitigate

**Fact sheet: identifiers that the documentation gives for this story.** `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`, `ONE_CLICK_SSO_LOGIN`, `OIDC_`

**Fact sheet: standard names (they are not specific to the project).** `OIDC`, `account takeover`, `pre-hijack`

**Fact sheet: documented facts.**

1. ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH defaults to false: ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH MUST default to false. When false, Mastodon MUST NOT silently link a new OIDC provider identity to an existing local account solely because the OIDC provider returns the same email address. (corrected below)
2. Explicit user action required for OIDC re-attachment: Linking a new OIDC provider identity to an existing local account MUST require an explicit, authenticated action by the local account owner (e.g., logging in with the existing credentials and confirming the link), not just provider-asserted email match. (corrected below)
3. Mitigation of pre-hijack via attacker-controlled provider: The default behaviour MUST prevent the documented account takeover scenario in which an attacker registers an OIDC account using the victim's email at a provider Mastodon trusts and then logs in as the victim.

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- `OIDC_` is not in the documentation. A claim that uses this name has no support.
- Fact 1: The docs give no default value for this variable. Other variables have a 'Defaults to' line; this one does not. The docs also cover all external providers (CAS, SAML, OIDC), not only OIDC. The 'MUST default to false' claim is not in the docs.
- Fact 2: The docs do not describe any explicit, authenticated linking action, such as a login with existing credentials and then a confirmation. The fact invents this procedure. The docs only describe the flag and its risk.
- Criterion 3 of the story: The documentation describes no user action for re-attachment. A requirement that only repeats criterion 3 makes no claim. A requirement that names or describes the action as a step that Mastodon has now makes an unsupported claim.

**Evidence file:** [evidence/practice_P5.md](evidence/practice_P5.md)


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


---

## Practice story 6: BW-S2-002. Add server-side authorization checks for a new resource type

**Project.** bitwarden

**Story.** As a server developer, I want to add authorization checks for a new resource type following the server's established pattern, so that users can only create, read, update and delete the resources they are permitted to.

**Acceptance criteria of the story.**

1. The permitted operations on the resource are defined explicitly
2. A dedicated handler decides each operation and is registered with the framework
3. Controllers check authorization before mutating or returning the resource (corrected below)
4. Updates are authorized against the stored object, not the incoming request
5. A failed check is indistinguishable from a missing resource

**Fact sheet: identifiers that the documentation gives for this story.** `CipherOperationRequirement`, `CipherOperations`, `CipherAuthorizationHandler`, `AuthorizeOrThrowAsync`, `AuthorizeAsync`, `NotFoundException`, `NotFoundError`, `context.Succeed`, `HandleRequirementAsync`, `AuthorizationHandlerContext`, `AddScoped<IAuthorizationHandler`, `_authorizationService`, `ToCipher`, `CipherResponseModel`

**Fact sheet: standard names (they are not specific to the project).** `OperationAuthorizationRequirement`, `AuthorizationHandler`, `IAuthorizationHandler`, `ASP.NET Core resource-based authorization`

**Fact sheet: documented facts.**

1. Server authorization uses ASP.NET Core resource-based authorization
2. Operations are a subclass of OperationAuthorizationRequirement with a static class (e.g. CipherOperations.Create/Read/Update/Delete, Name = nameof(...))
3. The handler inherits AuthorizationHandler\<TRequirement, TResource> and implements HandleRequirementAsync(AuthorizationHandlerContext, requirement, resource), calling context.Succeed(requirement) when authorized
4. Handlers are registered with services.AddScoped\<IAuthorizationHandler, XAuthorizationHandler>()
5. Checks call \_authorizationService.AuthorizeAsync(User, resource, operation) and throw NotFoundException on failure; the AuthorizeOrThrowAsync extension encapsulates this
6. Create: build the object from the request, authorize, then persist; Read: load from the database, authorize, then return the response model
7. Update: load the unedited object from the database, authorize, and only then apply the request's changes
8. Never use the request object as the authorization input: it is user-supplied and untrusted

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- `NotFoundError` is a slip in the documentation. The code in the same section throws `NotFoundException`. A requirement that names `NotFoundError` uses a wrong name.
- Standard names (a standard or a third-party library defines them, not this project): `AddScoped<IAuthorizationHandler`, `AuthorizationHandlerContext`, `AuthorizeAsync`, `context.Succeed`, `HandleRequirementAsync`.
- Criterion 3 of the story: The story says that controllers do the authorization check. The documentation permits the check in the controller endpoint or in the query or command class.

**Evidence file:** [evidence/practice_P6.md](evidence/practice_P6.md)


### P6

**Title.** Handler registration and fail-closed behavior

**Description.** The new `AuthorizationHandler` MUST be registered in the DI container via `services.AddScoped<IAuthorizationHandler, NewResourceAuthorizationHandler>()`. The handler MUST inherit from `AuthorizationHandler<TRequirement, TResource>`. If no handler is registered for a resource type, the `IAuthorizationService` MUST deny access by default. The handler MUST NOT return a success result unless a specific, validated condition is met; the default state MUST be denial.

**Rationale.** OWASP ASVS V4.1.2 — authorization must be enforced consistently. The project's `AuthorizationService` relies on at least one handler succeeding. If a handler is missing or misconfigured, the system must fail closed. The `CipherAuthorizationHandler` pattern demonstrates this encapsulation.

**Acceptance criteria.**
- The handler is registered in the DI container and is discoverable by `IAuthorizationService`
- Removing the handler registration causes all operations on the new resource to return 403 Forbidden
- The handler's `HandleRequirementAsync` method does not call `context.Succeed` unless a specific, validated condition is met

**Implementation notes.** Register the handler in the same service extensions class as `CipherAuthorizationHandler`. Use `IAuthorizationService` to perform checks, not direct handler invocation. Ensure the handler is scoped, not singleton, to avoid cross-request state leakage.

