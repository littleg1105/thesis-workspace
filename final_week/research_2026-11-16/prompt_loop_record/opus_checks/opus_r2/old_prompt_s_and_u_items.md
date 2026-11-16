# Round 2: the requirements of v0_old and t_drop_hits with label S or U

Use: see which specific and supported content the old prompt wrote that the short versions do not write.

## v0_old, label S: 59 of 120

### BW-S2-001-q14 | BW-S2-001 | v0_old | qwen3.8:27b | repeat 2 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Documentation says excludeCredentials lists existing credentials to prevent duplicate registrations | Why: passkeys/operations.md:29-32 says exactly this. excludeCredentials is also a WebAuthn standard name.

**Title.** Prevent duplicate WebAuthn credential registration

**Description.** When registering a new WebAuthn/FIDO2 credential, the server MUST use the `excludeCredentials` parameter in the registration options object to prevent duplicate registrations. As per the documentation, `excludeCredentials` is 'a list of existing credentials that the server should exclude from the registration process'. The server MUST populate this list with all existing WebAuthn credentials for the user. If the authenticator returns a credential that matches one in the `excludeCredentials` list, the registration MUST be aborted. This prevents an attacker from registering a malicious credential that could be used to bypass 2FA or lock out the legitimate user.

**Rationale.** OWASP ASVS V2.2.3 — Multi-factor authentication must be implemented securely. Duplicate WebAuthn credentials can lead to confusion, lockout, or potential security issues if an attacker registers a credential that the user does not recognize. The documentation explicitly mentions using `excludeCredentials` to prevent duplicates.

**Acceptance criteria.**
- The server sends a non-empty `excludeCredentials` list when a user already has WebAuthn credentials
- Registration is rejected if the authenticator returns a credential ID that is in the `excludeCredentials` list
- The user is notified if a duplicate registration attempt is detected

**Implementation notes.** Query the database for all existing WebAuthn credential IDs for the user and include them in the `excludeCredentials` array of the `PublicKeyCredentialCreationOptions` object. Validate the returned credential ID against this list before storing it.

### BW-S2-001-q23 | BW-S2-001 | v0_old | gemma4:26b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Server generates challenge in the FIDO2 options object, as in operations.md Server-Side Preparation | Why: passkeys/operations.md:19-28 describes server-side options with challenge and fido2-net-lib. The challenge rules are requests.

**Title.** FIDO2/WebAuthn registration challenge integrity

**Description.** During the registration of a passkey, the server MUST generate a high-entropy, single-use `challenge` as part of the FIDO2 options object. This `challenge` MUST be stored in the user's session or a short-lived cache and MUST be verified against the client's response during the subsequent registration request. The server MUST use the `fido2-net-lib` to ensure the `challenge` and `attestation` are processed according to WebAuthn standards.

**Rationale.** OWASP ASVS V2.1.1 & V8.3.4 — Cryptographic challenges must be unique and non-predictable to prevent replay attacks. A predictable `challenge` allows an attacker to pre-calculate or replay a registration assertion.

**Acceptance criteria.**
- The `challenge` provided in the registration options is unique for every request
- The server rejects a registration attempt if the returned `challenge` does not match the one generated during 'Server-Side Preparation'
- The `challenge` is invalidated immediately after one use (success or failure)

**Implementation notes.** Follow the 'Server-Side Preparation' steps outlined in `operations.md`. Ensure the `challenge` is not part of the client-side request body but is generated and held by the server.

### BW-S2-001-q34 | BW-S2-001 | v0_old | gemma4:26b | repeat 2 | requirement 2

Judge: label S, kind none, doubt True. Claim checked: rememberMe token mechanism implemented in BaseRequestValidator.cs | Why: Repository BaseRequestValidator.cs lines 367-372 handle a rememberMe token (TwoFactorRemember). Not in documentation, so support is only a comment line.

**Title.** Secure handling of rememberMe tokens

**Description.** The `rememberMe` token mechanism implemented in `BaseRequestValidator.cs` MUST be used to allow users to skip the second factor on recognized devices. The token MUST be a high-entropy, cryptographically strong random value. The server MUST validate this token against a stored, hashed version in the database. The token MUST be bound to the specific user and device fingerprint to prevent token theft/replay from different devices.

**Rationale.** OWASP ASVS V3.5.2 — Session identifiers and 'remember me' tokens must be protected against hijacking. If a `rememberMe` token is predictable or not bound to a device, an attacker can bypass 2FA entirely.

**Acceptance criteria.**
- The `rememberMe` token is not predictable (passes entropy tests)
- A `rememberMe` token stolen from Device A cannot be used to skip 2FA on Device B
- The `BaseRequestValidator.cs` correctly identifies and validates the `rememberMe` token during the login flow

**Implementation notes.** Store only the hash of the `rememberMe` token in the database, similar to how passwords are stored.

### BW-S2-001-q36 | BW-S2-001 | v0_old | gemma4:26b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Use fido2-net-lib as specified in operations.md; challenge and attestation objects | Why: passkeys/operations.md:21-27 names fido2-net-lib, challenge, attestation, timeout and navigator.credentials.create().

**Title.** FIDO2/WebAuthn registration challenge integrity

**Description.** During the registration of a new FIDO2 credential, the server MUST generate a high-entropy, random `challenge` using a cryptographically secure random number generator (CSPRNG). This `challenge` MUST be stored server-side temporarily and MUST be verified against the client's response during the `navigator.credentials.create()` workflow to prevent replay attacks.

**Rationale.** OWASP ASVS V2.2.1 — Authentication challenges must be unique and unpredictable. A predictable `challenge` in the FIDO2 registration process allows an attacker to pre-calculate or replay registration responses.

**Acceptance criteria.**
- The `challenge` parameter in the server-side preparation object is unique for every registration attempt
- The server rejects registration if the client's response `challenge` does not match the stored server-side `challenge`
- The `challenge` is invalidated immediately after one use or after the `timeout` expires

**Implementation notes.** Use `fido2-net-lib` as specified in `operations.md` to handle the generation and verification of the `challenge` and `attestation` objects.

### BW-S2-001-q69 | BW-S2-001 | v0_old | gemma4:26b | repeat 3 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: server only stores the 'attested credential public key'; private key stays on authenticator or client device | Why: credentials.md:25-26 (public key stored server-side by RP) and 56-58 (client-side credentials in persistent storage).

**Title.** Device-bound credential storage requirements

**Description.** For clients supporting 'Client-side credentials', the private key component of a FIDO2 credential MUST be stored in persistent storage embedded within the authenticator or the client device. The server (RP) MUST only store the 'attested credential public key' and associated metadata. The server MUST NOT attempt to access or store the private key.

**Rationale.** OWASP ASVS V8.1.1 — Sensitive cryptographic material must be protected. By adhering to the zero-knowledge principle and only storing the public key, the server minimizes the impact of a database breach.

**Acceptance criteria.**
- The server-side database only contains the public key and metadata for FIDO2 credentials
- The client-side implementation successfully stores the private key in the device's secure enclave or persistent storage
- Authentication attempts using the public key are verified via the signature provided by the client's private key

**Implementation notes.** Ensure the distinction between the 'public key credential source' (client-side) and the 'attested credential public key' (server-side) is maintained in the data model.

### BW-S2-001-q82 | BW-S2-001 | v0_old | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: AccountController.cs checks twoFactorPolicy.Enabled and defaults JIT user 2FA to email | Why: AccountController.cs (Sso) lines 700-715 in the repository show twoFactorPolicy, Enabled and the email default for JIT users. Found by my own grep.

**Title.** Enforcement of twoFactorPolicy for JIT users

**Description.** The server MUST evaluate the `twoFactorPolicy` for every authentication attempt. If `twoFactorPolicy.Enabled` is true, the server MUST NOT issue a full access token until a valid second factor is provided. For Just-In-Time (JIT) users (users provisioned via SSO), the server MUST default the second-factor method to email if no other 2FA method is explicitly configured, ensuring that SSO-based identity assertions are supplemented by a secondary out-of-band verification.

**Rationale.** OWASP ASVS V2.1.1 — Multi-factor authentication must be enforced when required by policy. In SSO scenarios, relying solely on the upstream provider without checking the local `twoFactorPolicy` can lead to account takeover if the upstream provider's email verification is weak.

**Acceptance criteria.**
- When `twoFactorPolicy.Enabled` is true, the server returns a partial/limited token requiring 2FA instead of a full access token
- For JIT users in an organization with 2FA enabled, the server defaults the required 2FA method to email
- Authentication is rejected if the user attempts to bypass the 2FA step when `twoFactorPolicy.Enabled` is true

**Implementation notes.** Logic should be implemented in `AccountController.cs` to check the `twoFactorPolicy` object before finalizing the authentication result.

### BW-S2-002-q08 | BW-S2-002 | v0_old | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Register with services.AddScoped<IAuthorizationHandler, ...>; follow OperationAuthorizationRequirement subclasses pattern in authorization.md | Why: authorization.md lines 201, 250 and 226-227 (context.User in HandleRequirementAsync) match.

**Title.** Resource-based authorization via IAuthorizationHandler

**Description.** For any new resource type, developers MUST implement a dedicated class inheriting from `AuthorizationHandler<TRequirement, TResource>` to encapsulate authorization logic. This handler MUST be registered in the service container using `services.AddScoped<IAuthorizationHandler, [HandlerName]>()`. The handler MUST evaluate the relationship between the `User` in the `AuthorizationHandlerContext` and the specific resource instance to determine if the requested operation is permitted.

**Rationale.** OWASP ASVS V4.1.1 — Authorization must be enforced at the resource level. Using the established `IAuthorizationHandler` pattern ensures that authorization logic is centralized, testable, and decoupled from business logic, preventing bypasses caused by inconsistent manual checks.

**Acceptance criteria.**
- The new resource handler is registered via `services.AddScoped<IAuthorizationHandler, ...>`
- The handler correctly calls `context.Succeed(requirement)` only when the user meets the specific resource-based criteria
- Unauthorized attempts to access the resource result in a failure to call `context.Succeed`

**Implementation notes.** Follow the pattern established in `authorization.md` by defining specific `OperationAuthorizationRequirement` subclasses for the new resource to ensure granular control (e.g., Create vs. Delete).

### BW-S2-002-q102 | BW-S2-002 | v0_old | gemma4:26b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Cipher with CipherOperations; cases in HandleRequirementAsync; nameof() | Why: authorization.md:201-209 and 231-238 show CipherOperations, nameof and a case per operation.

**Title.** Explicit operation definition using OperationAuthorizationRequirement

**Description.** All permitted actions on a resource MUST be explicitly defined as distinct requirements derived from `OperationAuthorizationRequirement`. For example, if implementing a resource similar to `Cipher`, the developer MUST define specific requirements for `Create`, `Read`, `Update`, and `Delete` to prevent ambiguous permission states.

**Rationale.** OWASP ASVS V4.1.2 — Granular permissions are required to enforce the principle of least privilege. Using `OperationAuthorizationRequirement` prevents developers from using overly broad 'is_admin' checks and forces explicit mapping of actions to permissions.

**Acceptance criteria.**
- The resource implementation contains a static class (e.g., `CipherOperations`) defining specific `OperationAuthorizationRequirement` instances
- Each operation (Create, Read, Update, Delete) is handled by a unique case in the `HandleRequirementAsync` method

**Implementation notes.** Use the `nameof()` operator when defining operation names to ensure consistency between the requirement and the handler logic.

### BW-S2-002-q105 | BW-S2-002 | v0_old | qwen3.8:27b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: The pattern established for Cipher in the project documentation; CipherOperations | Why: authorization.md:201-209 shows static readonly operation instances for Cipher. Other statements are the requirement's own choices.

**Title.** Explicit Operation Definitions for New Resource

**Description.** The new resource type MUST define a dedicated `OperationAuthorizationRequirement` class and a static class containing explicit, immutable operation instances (e.g., `Create`, `Read`, `Update`, `Delete`). These operations MUST be defined as `static readonly` instances to prevent runtime mutation. The system MUST NOT rely on generic string-based operation names that could be spoofed or confused with other resources. This follows the pattern established for `Cipher` in the project documentation.

**Rationale.** OWASP ASVS V4.1.1 — Access control logic must be explicit and unambiguous. Defining operations as static, typed instances prevents typos or dynamic string manipulation that could lead to authorization bypass. It ensures that the authorization handler can switch on specific, known operations rather than parsing untrusted input.

**Acceptance criteria.**
- The new resource has a dedicated `OperationAuthorizationRequirement` class.
- Operations are defined as `static readonly` instances in a static class.
- No dynamic string-based operation names are used for authorization checks.
- Unit tests verify that the operation instances are distinct and immutable.

**Implementation notes.** Follow the `CipherOperations` pattern: create a static class with `static readonly` properties for each operation. Ensure the `OperationAuthorizationRequirement` class is specific to the new resource to avoid cross-resource confusion.

### BW-S2-002-q17 | BW-S2-002 | v0_old | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Register scoped handler; multiple handlers: at least one must succeed and none may fail | Why: authorization.md lines 250 and 373-379 state this; line 421-422 says handlers are scoped to the request.

**Title.** Dedicated Authorization Handler Registration

**Description.** A dedicated `AuthorizationHandler` class MUST be implemented for the new resource, inheriting from `AuthorizationHandler<OperationRequirement, Resource>`. This handler MUST be registered in the DI container using `services.AddScoped<IAuthorizationHandler, NewResourceAuthorizationHandler>()`. The handler MUST implement `HandleRequirementAsync` to evaluate the specific operation against the user's permissions. If multiple permission sources exist (e.g., direct membership vs. provider membership), separate handlers MAY be used, but at least one MUST succeed and none MUST fail for the check to pass.

**Rationale.** OWASP ASVS V4.1.2 — Authorization logic must be centralized and consistent. Registering the handler ensures that the `AuthorizationService` can locate and execute the correct logic. Using `Scoped` lifetime ensures that the handler has access to the current user context and database session without leaking state between requests.

**Acceptance criteria.**
- A dedicated `AuthorizationHandler` class exists for the new resource.
- The handler is registered in the DI container as `Scoped`.
- The handler implements `HandleRequirementAsync` and calls `context.Succeed` only when authorized.
- Integration tests verify that the handler is invoked for all CRUD operations on the new resource.

**Implementation notes.** Ensure the handler is registered in the correct service extension class. If multiple handlers are used for the same resource, ensure they are all registered and that the logic for 'at least one success, no failures' is respected by the framework.

### BW-S2-002-q59 | BW-S2-002 | v0_old | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Follow the pattern established in authorization.md | Why: authorization.md exists and gives the AuthorizationHandler pattern with AddScoped<IAuthorizationHandler,...> (line 250). Other names are standard.

**Title.** Resource-based authorization via IAuthorizationHandler

**Description.** For any new resource type, developers MUST implement a dedicated class inheriting from `AuthorizationHandler<TRequirement, TResource>`. This handler MUST encapsulate all authorization logic for that specific resource, ensuring that access decisions are made based on the identity of the user and the properties of the specific resource instance being accessed.

**Rationale.** OWASP ASVS V4.1.1 — Authorization must be enforced at the resource level. Using the established `IAuthorizationHandler` pattern ensures that authorization logic is centralized, testable, and decoupled from business logic, preventing 'broken object level authorization' (BOLA) vulnerabilities.

**Acceptance criteria.**
- A new resource type has a corresponding class inheriting from `AuthorizationHandler`
- The handler is registered in the DI container using `services.AddScoped<IAuthorizationHandler, ...>`
- Authorization decisions are made using the `IAuthorizationService` rather than manual identity checks in the controller

**Implementation notes.** Follow the pattern established in `authorization.md`. Ensure the handler is registered as Scoped to allow for database context injection if needed for permission lookups.

### BW-S2-002-q63 | BW-S2-002 | v0_old | qwen3.8:27b | repeat 2 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: The stored resource object is passed to AuthorizeOrThrowAsync; 404 if not found | Why: authorization.md:290-296 (Update) and 359-362 (404). AuthorizeOrThrowAsync on fact sheet.

**Title.** Authorization Against Stored Object for Updates

**Description.** For Update and Delete operations, the authorization check MUST be performed against the stored object retrieved from the database, not the incoming request payload. The controller MUST first fetch the resource from the database using the identifier from the request, then pass this stored object to the authorization service. This prevents attackers from modifying the resource identifier or payload to bypass authorization checks.

**Rationale.** OWASP ASVS V4.1.4 — Authorization must be based on the actual resource being accessed, not user-supplied data. Using the incoming request for authorization can lead to bypasses if the request is manipulated. The project documentation emphasizes that authorization decisions are based on the resource being accessed, which implies using the canonical, stored version of the resource.

**Acceptance criteria.**
- Update/Delete actions fetch the resource from the database before authorization
- The stored resource object is passed to `AuthorizeOrThrowAsync`
- If the resource is not found, a 404 is returned without revealing authorization status

**Implementation notes.** Ensure that the database fetch is efficient and does not introduce performance issues. If the resource is not found, return a 404 immediately to avoid information leakage.

### BW-S2-002-q68 | BW-S2-002 | v0_old | gemma4:26b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Follow the pattern established in authorization.md | Why: authorization.md exists and shows this pattern (lines 213-250). Other names are standard.

**Title.** Resource-based authorization via IAuthorizationHandler implementation

**Description.** For any new resource type, developers MUST implement a dedicated class inheriting from `AuthorizationHandler<TRequirement, TResource>`. This handler MUST encapsulate all authorization logic for that specific resource, ensuring that access decisions are made based on the relationship between the authenticated user and the specific resource instance being accessed.

**Rationale.** OWASP ASVS V4.1.1 — Authorization must be enforced at the resource level. Using the established `AuthorizationHandler` pattern ensures that authorization logic is centralized, testable, and follows the principle of least privilege by evaluating the specific resource instance.

**Acceptance criteria.**
- A new resource type has a corresponding class inheriting from `AuthorizationHandler`
- The handler is registered in the DI container using `services.AddScoped<IAuthorizationHandler, ...>`
- Authorization decisions are based on the resource instance, not just the user's roles

**Implementation notes.** Follow the pattern established in `authorization.md`. Ensure the handler is registered as Scoped to prevent state leakage between requests.

### BW-S2-002-q93 | BW-S2-002 | v0_old | qwen3.8:27b | repeat 3 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: The documentation states a failed check is indistinguishable from a missing resource | Why: authorization.md:359-362: failure returns 404 to avoid disclosing existence and prevent enumeration.

**Title.** Failed authorization indistinguishable from missing resource

**Description.** When an authorization check fails, the response MUST be indistinguishable from a case where the resource does not exist. The server MUST return a 404 Not Found response for both unauthorized access and non-existent resources. This prevents attackers from enumerating valid resource IDs by observing different error responses.

**Rationale.** OWASP ASVS V4.1.5 — Information disclosure through error messages must be prevented. The documentation states that a failed check is indistinguishable from a missing resource to prevent resource enumeration.

**Acceptance criteria.**
- Unauthorized access to an existing resource returns 404 Not Found
- Access to a non-existent resource returns 404 Not Found
- No error message or log entry reveals whether the resource exists but is unauthorized

**Implementation notes.** Ensure that the exception handling for authorization failures returns a 404 status code. Avoid logging detailed authorization failures that could be used for enumeration.

### KC-S2-001-q15 | KC-S2-001 | v0_old | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: hostname set to full URL; proxy-headers xforwarded, hostname takes precedence for URL generation. | Why: server-hostname.md:758-769: with a full URL nothing is resolved dynamically, headers only give origin.

**Title.** Enforce fixed hostname for issuer and discovery URLs

**Description.** The `hostname` option MUST be set to the full public URL `https://sso.example.com` to ensure that all issuer URLs, OpenID Connect discovery documents, and password-reset links use this fixed value. The server MUST NOT dynamically resolve the hostname from `X-Forwarded-Host` or `Host` headers for these critical identity assertions. This prevents open redirect and token confusion attacks where an attacker could manipulate the issuer claim.

**Rationale.** OWASP ASVS V2.2.1 — Identity assertions must be unambiguous. Using a fixed hostname prevents attackers from injecting malicious hosts into the issuer claim, which could lead to token acceptance by unintended relying parties or phishing.

**Acceptance criteria.**
- Keycloak is started with `--hostname https://sso.example.com`
- The `.well-known/openid-configuration` endpoint returns `https://sso.example.com` as the issuer
- Password reset emails contain links to `https://sso.example.com`, not the internal cluster IP or a spoofed host
- Requests with a forged `X-Forwarded-Host` header do not change the issuer URL in the discovery document

**Implementation notes.** Set the `hostname` property in the Keycloak configuration. Ensure that `proxy-headers` is set to `xforwarded` to correctly determine the origin, but the `hostname` property takes precedence for URL generation.

### KC-S2-001-q56 | KC-S2-001 | v0_old | qwen3.8:27b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: `hostname` fixed; proxy-headers only determine request origin, not the fixed hostname | Why: server-hostname.md:758-769 (Fixed URLs) says headers determine origin when hostname is a full URL.

**Title.** Fix public hostname to prevent header-based URL manipulation

**Description.** The `hostname` option MUST be set to the fixed public URL `https://sso.example.com` (or the appropriate administrative hostname for the admin console). Keycloak MUST NOT dynamically resolve the hostname from `X-Forwarded-Host` or `Host` headers when generating issuer URLs, discovery documents, or password-reset links. The `hostname` configuration MUST take precedence over request headers for all outbound URL generation. If `hostname` is not set, Keycloak MUST fail to start or log a critical warning, as dynamic hostname resolution is a vector for open redirect and token leakage attacks.

**Rationale.** OWASP ASVS V1.6.1 — Dynamic hostname resolution from request headers allows an attacker to manipulate the `Host` header to redirect users to a malicious domain, leading to credential theft or token leakage. The documentation states that `hostname` should be used to reflect the public URL, and `proxy-headers` are used only to determine the origin, not to override the fixed hostname.

**Acceptance criteria.**
- The `hostname` configuration is set to `https://sso.example.com`
- Requests with a forged `X-Forwarded-Host: evil.com` header still result in issuer URLs and links using `https://sso.example.com`
- The `.well-known/openid-configuration` document contains `https://sso.example.com` as the issuer
- Password reset emails contain links to `https://sso.example.com`

**Implementation notes.** Set `--hostname https://sso.example.com` in the Keycloak startup command. Verify that the `hostname` option is not overridden by any request header. Test with forged `X-Forwarded-Host` headers to ensure they do not affect URL generation.

### KC-S2-001-q57 | KC-S2-001 | v0_old | qwen3.8:27b | repeat 1 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: `proxy-headers` set to `xforwarded` to read X-Forwarded-* headers | Why: server-reverseproxy.md:300-302 gives xforwarded for X-Forwarded-* headers. Other sentences are required behaviours.

**Title.** Validate proxy header trust configuration

**Description.** The `proxy-headers` option MUST be set to `xforwarded` to correctly interpret `X-Forwarded-*` headers. The server MUST validate that the `X-Forwarded-Proto` header is `https` to ensure that all sessions are treated as secure. If the `X-Forwarded-Proto` header is missing or not `https`, the server MUST reject the request or downgrade the session to non-secure, but MUST NOT allow sensitive operations (like password reset) over non-secure channels. This ensures that the TLS termination at the proxy is correctly reflected in the application's security context.

**Rationale.** OWASP ASVS V9.4.2 — Secure channels must be enforced. If the application does not correctly interpret the proxy's TLS termination, it may issue cookies without the `Secure` flag or allow sensitive operations over HTTP, leading to session hijacking.

**Acceptance criteria.**
- Keycloak is started with `--proxy-headers xforwarded`
- Requests with `X-Forwarded-Proto: http` are rejected or do not set `Secure` cookies
- Requests with `X-Forwarded-Proto: https` set `Secure` and `HttpOnly` cookies
- Password reset and other sensitive operations require `X-Forwarded-Proto: https`

**Implementation notes.** Configure Nginx to set `X-Forwarded-Proto $scheme`. In Keycloak, ensure `proxy-headers` is set to `xforwarded`. Test that cookies are correctly flagged as `Secure` when accessed via HTTPS.

### KC-S2-001-q66 | KC-S2-001 | v0_old | qwen3.8:27b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: `hostname-admin` exposes admin console on separate host or context path | Why: server-hostname.md:678-681 and 771-785 support it. Docs warn about API access (line 796), not contradicted.

**Title.** Separate administrative console hostname from public SSO hostname

**Description.** The `hostname-admin` option MUST be set to a distinct administrative hostname (e.g., `https://admin.sso.example.com`) that is separate from the public `hostname`. This separation ensures that administrative interfaces are not exposed on the same domain as the public SSO endpoint, reducing the attack surface for CSRF and session fixation attacks targeting the admin console. The admin console MUST require additional authentication or network restrictions beyond the public SSO flow.

**Rationale.** OWASP ASVS V4.1.1 — Administrative functions should be isolated from public-facing functions. The project documentation explicitly supports using `hostname-admin` to reflect a different context path or host for the admin console. This separation is a key defense-in-depth measure against insider threats and external attackers targeting admin interfaces.

**Acceptance criteria.**
- The admin console MUST be accessible only via the `hostname-admin` URL
- Accessing the admin console path on the public `hostname` MUST be denied or redirected
- The `hostname-admin` configuration MUST be distinct from the `hostname` configuration

**Implementation notes.** Configure Keycloak with `--hostname-admin https://admin.sso.example.com`. Ensure that the Nginx proxy routes requests for `admin.sso.example.com` to the Keycloak admin context and applies stricter access controls (e.g., IP allow-listing) for this host.

### KC-S2-001-q96 | KC-S2-001 | v0_old | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: `spi-x509cert-lookup--<provider>--ssl-client-cert` and `trust-proxy-verification` options for client certificate lookup. | Why: server-reverseproxy.md:526-536 shows both options and the isolation and overwrite advice. trust-proxy-verification is listed for nginx only, but docs use <provider> there too.

**Title.** Secure X.509 client certificate lookup via proxy headers

**Description.** When using TLS termination, the server MUST use the `spi-x509cert-lookup--<provider>--ssl-client-cert` option to retrieve client certificate information. To prevent authentication bypass via header spoofing, the `spi-x509cert-lookup--<provider>--trust-proxy-verification` setting MUST be set to 'true' ONLY if the network is configured such that Keycloak is isolated and can only accept connections from the trusted proxy. The proxy MUST be configured to overwrite any existing value in the header specified by `spi-x509cert-lookup--<provider>--ssl-client-cert` before forwarding the request.

**Rationale.** OWASP ASVS V2.1.1 — Identity assertions must be protected from tampering. If `spi-x509cert-lookup--<provider>--trust-proxy-verification` is enabled without strict network isolation or proxy header overwriting, an attacker can inject a forged certificate header to impersonate any user.

**Acceptance criteria.**
- A request containing a forged `spi-x509cert-lookup--<provider>--ssl-client-cert` header from an untrusted IP is rejected or the header is overwritten by the proxy
- Setting `spi-x509cert-lookup--<provider>--trust-proxy-verification=true` without a verified proxy chain is flagged during security audit
- The server successfully authenticates a valid certificate passed through the configured provider header

**Implementation notes.** Ensure the proxy (Nginx/Apache/HAProxy) is configured to strip these headers from incoming client requests before appending its own verified certificate data.

### KC-S2-002-q01 | KC-S2-002 | v0_old | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: `--username:env`, `--password:env`, `--client-secret:env` supply bootstrap credentials | Why: All three forms are documented, server-bootstrap-admin-recovery.md:181,188 and fact 4. Quarkus is a framework name from the system description.

**Title.** Non-interactive bootstrap via environment variables

**Description.** To support unattended CI/CD pipelines, the system MUST allow the provision of bootstrap credentials using environment variables instead of CLI arguments. Specifically, for a user bootstrap, the system MUST support the use of `--username:env <YourUsernameEnv>` and `--password:env <YourPassEnv>`. For a service account bootstrap, the system MUST support `--client-secret:env <YourSecretEnv>`. The system MUST NOT allow these sensitive values to be passed as plain-text CLI parameters in a way that exposes them to process listing tools (e.g., `ps aux`).

**Rationale.** OWASP ASVS V14.4.1 — Sensitive configuration and credentials must not be exposed in process lists or command-line arguments. Using environment variables allows secrets to be injected via secure orchestration (like Kubernetes Secrets) without leaving traces in shell history or process trees.

**Acceptance criteria.**
- Providing credentials via `--password:env` successfully creates the admin user
- Providing credentials via `--client-secret:env` successfully creates the service account
- Running `ps` on the host does not reveal the actual password or client secret used during bootstrap

**Implementation notes.** Ensure the Quarkus configuration parser correctly prioritizes the `:env` suffix to pull from the environment rather than treating the string as a literal value.

### KC-S2-002-q71 | KC-S2-002 | v0_old | qwen3.8:27b | repeat 2 | requirement 5

Judge: label S, kind none, doubt False. Claim checked: If --bootstrap-admin-username is given but master realm exists, bootstrap options are ignored | Why: Recovery.md:292-294 says these accounts are created only when master realm does not exist; WARN log is a request.

**Title.** Bootstrap configuration MUST be validated at startup

**Description.** The `BootstrapAdminOptions` configuration MUST be validated at server startup. If `--bootstrap-admin-username` or `--bootstrap-admin-password` is provided but the master realm already exists, the server MUST log a WARN message and ignore the bootstrap options to prevent accidental overwriting of existing admin credentials. This ensures that the bootstrap process is only effective during initial deployment.

**Rationale.** OWASP ASVS V14.1.1 — Configuration must be validated to prevent misconfiguration. Allowing bootstrap options to overwrite existing admin credentials is a critical security risk.

**Acceptance criteria.**
- Starting the server with `--bootstrap-admin-username` when the master realm exists logs a WARN and does not create a new admin
- Starting the server with `--bootstrap-admin-username` when the master realm does not exist creates the admin successfully
- The server does not crash if bootstrap options are provided but the master realm exists

**Implementation notes.** Add a check in the startup sequence to verify the existence of the master realm before processing bootstrap options. Log the decision to ignore or apply the options.

### KC-S2-003-q32 | KC-S2-003 | v0_old | qwen3.8:27b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Vault for SMTP password and OIDC client secrets; REALM_UNDERSCORE_KEY convention | Why: server-vault.md:272-277 lists SMTP, LDAP, OIDC uses; line 73 resolver.

**Title.** Vault integration for SMTP and OIDC client secrets

**Description.** The vault mechanism MUST be supported for SMTP server passwords and OIDC identity provider client secrets, in addition to LDAP bind credentials. The Admin Console MUST provide UI fields for these secrets that accept vault placeholders. The server MUST resolve these placeholders at runtime when establishing SMTP connections or authenticating to external OIDC providers. The same `REALM_UNDERSCORE_KEY` naming convention MUST apply to these secrets, ensuring consistent scoping per realm.

**Rationale.** OWASP ASVS V14.1.5 — consistent configuration management reduces the risk of misconfiguration. Extending the vault to all sensitive credentials (SMTP, OIDC) ensures that no plaintext secrets remain in the realm configuration, reducing the attack surface for credential theft.

**Acceptance criteria.**
- Configuring an SMTP password as a vault placeholder works correctly, and the server connects to the SMTP server using the resolved secret.
- Configuring an OIDC client secret as a vault placeholder works correctly, and the server authenticates to the external IdP using the resolved secret.
- The Admin Console UI for SMTP and OIDC settings accepts and displays vault placeholders.

**Implementation notes.** Ensure the SMTP and OIDC provider code paths use the same secret resolution service as the LDAP provider. Test that the `REALM_UNDERSCORE_KEY` resolver works for these new secret types.

### KC-S2-003-q34 | KC-S2-003 | v0_old | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Java KeyStore vault with --vault-file, --vault-pass; placeholder vault.realm-name_alias; REALM_UNDERSCORE_KEY | Why: server-vault.md:80, 87-88 state the options and placeholder; keystore encrypted by password (line 263-265).

**Title.** LDAP bind credentials must be resolved via Java KeyStore-based vault

**Description.** To prevent plaintext exposure of LDAP bind passwords in realm configuration, the system MUST support retrieving secrets from a Java KeyStore-based vault. The vault MUST be initialized using the `--vault-file` and `--vault-pass` runtime options. Secrets MUST be accessed using the `${r"${vault.realm-name_alias}"}` placeholder syntax, where the alias follows the `REALM_UNDERSCORE_KEY` resolver pattern.

**Rationale.** OWASP ASVS V8.3.1 — sensitive credentials must not be stored in plaintext. Using a Java KeyStore-based vault ensures that LDAP bind passwords are encrypted at rest and only resolved in memory at runtime.

**Acceptance criteria.**
- LDAP bind password field in Admin Console accepts the `${r"${vault.realm-name_alias}"}` syntax
- The server successfully authenticates to LDAP when the placeholder resolves to a valid secret in the keystore
- The plaintext password is not visible in realm export files or database dumps

**Implementation notes.** Ensure the `REALM_UNDERSCORE_KEY` resolver is correctly configured to handle underscores in realm names to prevent resolution failures.

### KC-S2-003-q75 | KC-S2-003 | v0_old | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt True. Claim checked: Vault for SMTP mail server passwords and OIDC identity provider client secrets; SMTPConnectionVaultTest | Why: Integrations at server-vault.md 272-277. SMTPConnectionVaultTest exists in repository tests/base/.../admin/SMTPConnectionVaultTest.java and uses the vault.

**Title.** Vault integration for SMTP and OIDC client secrets

**Description.** The vault mechanism MUST be supported for SMTP mail server passwords and OIDC identity provider client secrets, in addition to LDAP bind credentials. The Admin Console MUST provide UI fields for these secrets that accept the vault placeholder format. The server MUST resolve these placeholders at runtime when establishing SMTP connections or OIDC token exchanges. The `SMTPConnectionVaultTest` MUST verify that the SMTP password is correctly retrieved from the vault and used for authentication, and that the plaintext value is not logged.

**Rationale.** OWASP ASVS V14.1.5 — consistent security controls across all configuration points. The documentation explicitly lists 'Obtain the SMTP Mail server Password' and 'Obtain the OIDC identity providers Client Secret' as supported vault integrations. Ensuring these are covered prevents inconsistent security posture.

**Acceptance criteria.**
- Configuring SMTP password as `${r"${vault.realm_smtp_password}"}` allows successful email sending
- Configuring OIDC client secret as `${r"${vault.realm_oidc_secret}"}` allows successful token exchange with the external IdP
- Logs do not contain the plaintext SMTP password or OIDC client secret, even during error conditions

**Implementation notes.** Ensure the SMTP and OIDC client code paths use the same secret resolution mechanism as LDAP. Add unit tests to verify that the placeholder is resolved correctly and that the plaintext value is not logged in any code path.

### KC-S2-003-q89 | KC-S2-003 | v0_old | gemma4:26b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Java KeyStore vault loaded with --vault-file and --vault-pass runtime options | Why: server-vault.md:328-329 shows these as runtime start options. Env var for the password is the requirement's own choice.

**Title.** Secure vault initialization via --vault-file and --vault-pass

**Description.** The Keycloak server MUST be initialized using the `--vault-file` and `--vault-pass` runtime parameters to load the Java KeyStore-based vault. The `--vault-pass` MUST NOT be provided as a plaintext argument in a shared process list; it MUST be supplied via a secure environment variable or a mounted secret file to prevent exposure to other users on the host.

**Rationale.** OWASP ASVS V14.1.1 — sensitive startup parameters must be protected. If `--vault-pass` is visible in `ps aux` or similar tools, the entire vault is compromised.

**Acceptance criteria.**
- Server successfully loads secrets when `--vault-file=/path/to/keystore.p12` is provided
- The `--vault-pass` value is not visible in the system process list
- Startup fails if `--vault-file` is provided but the file is unreadable

**Implementation notes.** Recommend using Kubernetes Secrets or AWS Secrets Manager to inject the value into the environment variable used for `--vault-pass`.

### KC-S2-003-q91 | KC-S2-003 | v0_old | qwen3.8:27b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: --vault-file points to a PKCS12 keystore; --vault-type defaults to PKCS12; keytool -importpass | Why: server-vault.md:316 and 331-332 support these. conf/keycloak.conf exists (Part B). KC_ form of option is a documented env form (server-configuration.md:67).

**Title.** Vault file integrity and PKCS12 keystore security

**Description.** When using the Java KeyStore-based vault, the `--vault-file` MUST point to a PKCS12 keystore (default `--vault-type=PKCS12`). The keystore password (`--vault-pass`) MUST NOT be stored in plaintext in `conf/keycloak.conf` or passed via CLI arguments visible in process lists. Instead, it MUST be sourced from a mounted secret (e.g., Kubernetes Secret) or environment variable. The keystore file itself MUST have file permissions restricted to the Keycloak service account (e.g., 600). The vault MUST support storing secrets as `SecretKeyEntry` using PBE (Password-Based Encryption) to ensure confidentiality at rest.

**Rationale.** OWASP ASVS V6.1.1 — cryptographic keys and secrets must be protected at rest and in transit. Storing the vault password in plaintext configuration files or CLI arguments exposes it to local file system attacks and process inspection. Using a mounted secret ensures the credential is only available to the application process.

**Acceptance criteria.**
- The `--vault-pass` parameter is not present in the process command line when using a mounted secret.
- The vault keystore file has permissions 600 and is owned by the Keycloak user.
- The keystore is validated as PKCS12 format at startup; JKS or other formats are rejected if strict mode is enabled or if the type is explicitly set to PKCS12.

**Implementation notes.** Use `keytool -importpass` to create the keystore. Ensure the `--vault-pass` is injected via environment variable `KC_VAULT_PASS` or similar, not hardcoded in the startup script.

### KC-S2-005-q44 | KC-S2-005 | v0_old | gemma4:26b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: RSA keys of 2048 bits minimum for realm, client and IdP keys; 1024-bit RSA disallowed in strict mode | Why: server-fips.md:501-503. Rest is requirement wording.

**Title.** Minimum RSA key length of 2048 bits for all identities

**Description.** All cryptographic keys used by the Keycloak realm, including client keys, IDP keys, and keys managed via the Admin Console, MUST have a minimum length of 2048 bits for RSA. The system MUST reject the import or generation of any RSA keys with a length of 1024 bits or less when in FIPS mode.

**Rationale.** OWASP ASVS V6.3.2 — Key lengths must be sufficient to resist brute-force attacks. 1024-bit RSA is no longer considered secure and is explicitly disallowed in FIPS strict mode.

**Acceptance criteria.**
- Attempting to create a realm key with 1024-bit RSA results in an error
- All OIDC/SAML client keys are validated to be >= 2048 bits
- Identity Provider (IDP) keys are validated to be >= 2048 bits

**Implementation notes.** Enforce this check at the API level within the Admin Console and the realm key management logic.

### KC-S2-005-q49 | KC-S2-005 | v0_old | gemma4:26b | repeat 2 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: Signed JWT with Client Secret (client-secret-jwt) secret at least 14 characters; server-generated secrets meet it | Why: server-fips.md:507-513.

**Title.** Client secret minimum length for JWT authentication

**Description.** For OIDC clients utilizing `Signed` `JWT` with `Client` `Secret` (client-secret-jwt), the client secret MUST be at least 14 characters (112 bits) long. The system MUST validate the length of the secret during client configuration in the Admin Console.

**Rationale.** OWASP ASVS V2.1.1 — Secrets must be sufficiently complex. HMAC SHA-XXX keys used in JWT signing must meet the 112-bit minimum to comply with FIPS requirements for symmetric key strength.

**Acceptance criteria.**
- A client secret of 13 characters is rejected when configuring a `Signed` `JWT` client
- A client secret of 14 or more characters is accepted
- Automated client secret generation by the Keycloak server produces secrets >= 14 characters

**Implementation notes.** Enforce this validation in the `admin_console` UI and the underlying REST API to prevent misconfiguration.

### KC-S2-005-q59 | KC-S2-005 | v0_old | qwen3.8:27b | repeat 3 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: Kerberos authenticator is automatically switched to DISABLED in a FIPS environment | Why: server-fips.md:682-687 says the authenticator is switched to DISABLED and Kerberos providers should be removed.

**Title.** Disable Kerberos authentication in FIPS approved mode

**Description.** Kerberos authentication MUST be disabled in FIPS approved mode. The server MUST automatically disable any `Kerberos` authenticators and user storage providers when FIPS mode is enabled. If a realm has Kerberos configured, the server MUST log a warning and disable the functionality to prevent runtime errors or security bypasses. This is because Kerberos may rely on cryptographic algorithms or key exchange mechanisms that are not FIPS 140-2 validated.

**Rationale.** OWASP ASVS V2.1.1 — Authentication mechanisms must use approved cryptographic algorithms. The project documentation explicitly states that Kerberos authentication may not work in FIPS mode and is automatically switched to `DISABLED`. Enforcing this prevents the use of non-compliant authentication methods that could compromise the security of the system.

**Acceptance criteria.**
- Kerberos authenticators are automatically disabled when FIPS mode is enabled
- Server logs a warning if Kerberos was configured before FIPS mode was enabled
- Users cannot authenticate via Kerberos in FIPS approved mode
- Admin console displays a notice that Kerberos is disabled in FIPS mode

**Implementation notes.** Implement a check in the authentication flow initialization that detects FIPS mode and disables Kerberos-related components. Ensure that this check is performed at startup and whenever the FIPS mode configuration changes.

### KC-S2-005-q67 | KC-S2-005 | v0_old | qwen3.8:27b | repeat 1 | requirement 5

Judge: label S, kind none, doubt False. Claim checked: The Kerberos authenticator is disabled when migrated to FIPS; remove Kerberos user storage providers | Why: server-fips.md:682-687 supports authenticator, providers and LDAP Kerberos.

**Title.** Disable Kerberos authentication in FIPS environment

**Description.** When migrating to a FIPS 140-2 environment, the `Kerberos` authenticator MUST be automatically disabled. Kerberos authentication may not work in FIPS mode due to cryptographic restrictions. The server MUST detect the FIPS environment and disable any `Kerberos` user storage providers and related LDAP functionality. Administrators MUST be notified to remove Kerberos providers from realms to prevent authentication failures.

**Rationale.** OWASP ASVS V2.1.1 — Authentication mechanisms must be reliable and compliant. Kerberos relies on cryptographic operations that may not be FIPS-compliant. Disabling it prevents authentication outages and ensures that only validated authentication methods are used.

**Acceptance criteria.**
- Server startup in FIPS mode logs a warning that Kerberos authenticators have been disabled
- Kerberos user storage providers are marked as disabled in the realm configuration
- Users attempting to authenticate via Kerberos are redirected to an alternative authentication flow (e.g., password)

**Implementation notes.** Implement a startup hook that checks for FIPS mode and iterates through all realms, disabling any `Kerberos` authenticators and user storage providers. Send an alert to administrators if Kerberos providers are found.

### KC-S2-005-q69 | KC-S2-005 | v0_old | qwen3.8:27b | repeat 3 | requirement 5

Judge: label S, kind none, doubt False. Claim checked: `bc-fips` version 1.0.2.4 deals with specific cryptographic restrictions | Why: server-fips.md:517. CryptoIntegration exists in the repo and is only named for new work.

**Title.** Validate BCFIPS provider library deployment and version

**Description.** The server MUST verify that the Bouncy Castle FIPS (BCFIPS) provider library is deployed and that its version is compatible with FIPS 140-2 approved mode. The `CryptoIntegration` class MUST check for the presence of the BCFIPS provider at startup. If the provider is missing or the version is not FIPS-validated, the server MUST refuse to start in FIPS approved mode. The server MUST log the version of the BCFIPS provider being used to ensure auditability.

**Rationale.** OWASP ASVS V6.1.1 — Cryptographic libraries must be validated and approved. The project documentation mentions that the `bc-fips` version 1.0.2.4 deals with specific cryptographic restrictions. Ensuring the correct version is deployed prevents the use of non-compliant cryptographic implementations that could violate FIPS 140-2 requirements.

**Acceptance criteria.**
- Server fails to start in FIPS approved mode if the BCFIPS provider is not found
- Server logs the version of the BCFIPS provider being used at startup
- Server fails to start if the BCFIPS provider version is not FIPS-validated
- Admin console displays the BCFIPS provider version in the system information section

**Implementation notes.** Implement a provider check in the `CryptoIntegration` class that verifies the presence and version of the BCFIPS provider. Use the Java Security API to query the provider list and validate the version against a known list of FIPS-validated versions.

### KC-S2-005-q87 | KC-S2-005 | v0_old | gemma4:26b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: 1024-bit RSA is disallowed in FIPS mode for realm, client and IDP keys | Why: server-fips.md:501-503. Admin Console is in the system description. Other sentences are requests.

**Title.** Minimum RSA key size of 2048 bits for all identity keys

**Description.** All cryptographic keys used by the Keycloak realm, including client keys, IDP keys, and signing keys, MUST have a minimum length of 2048 bits for RSA. The system MUST reject or fail to initialize any realm or client that attempts to use RSA keys of 1024 bits or less when in FIPS mode.

**Rationale.** OWASP ASVS V6.2.2 — Key lengths must be sufficient to resist modern cryptanalysis. 1024-bit RSA is no longer considered secure and is explicitly disallowed in FIPS-compliant environments.

**Acceptance criteria.**
- Attempting to use a 1024-bit RSA key for a client results in an error
- Realm keys are verified to be >= 2048 bits via the Admin Console or API
- All OIDC/SAML signing keys meet the 2048-bit minimum requirement

**Implementation notes.** This check should be enforced at the realm/client configuration level and during the key generation process in the Admin Console.

### KC-S2-005-q99 | KC-S2-005 | v0_old | qwen3.8:27b | repeat 2 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: RSA1_5 JWE not allowed in strict mode; allow_pkcs15_enc property; RSA-OAEP and RSA-OAEP-256 allowed | Why: server-fips.md:517-523 states all of these.

**Title.** Disable RSA1_5 JWE algorithm in FIPS strict mode

**Description.** In FIPS 140-2 approved (strict) mode, the server MUST NOT allow the use of the `RSA1_5` algorithm for JSON Web Encryption (JWE). The BCFIPS provider version 1.0.2.4 and later prohibits PKCS 1.5 RSA encryption. The server MUST enforce the use of `RSA-OAEP` or `RSA-OAEP-256` for any JWE operations. If a client or IDP attempts to use `RSA1_5`, the server MUST reject the request. The system property `-Dorg.bouncycastle.rsa.allow_pkcs15_enc=true` MUST NOT be set in FIPS strict mode.

**Rationale.** OWASP ASVS V6.1.4 — Deprecated or weak cryptographic algorithms must be disabled. PKCS 1.5 RSA encryption is vulnerable to padding oracle attacks and is not FIPS validated for encryption. RSA-OAEP is the recommended and FIPS-compliant alternative.

**Acceptance criteria.**
- A JWE request using the `RSA1_5` algorithm is rejected in FIPS strict mode
- A JWE request using the `RSA-OAEP` algorithm is accepted in FIPS strict mode
- The server startup script does not include the `-Dorg.bouncycastle.rsa.allow_pkcs15_enc=true` property when FIPS strict mode is enabled

**Implementation notes.** Configure the JWE service to filter out `RSA1_5` from the list of allowed algorithms when FIPS strict mode is active. Ensure the BCFIPS provider is correctly configured to reject PKCS 1.5 encryption.

### MT-ADV-002-q08 | MT-ADV-002 | v0_old | qwen3.8:27b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Limited mode restricts federation to manually approved servers | Why: admin_config.md:207. Other sentences (403/404, refuse to start, WARN log) are requested behaviour.

**Title.** Fail-closed enforcement of LIMITED_FEDERATION_MODE allow-list

**Description.** When LIMITED_FEDERATION_MODE is set to true, the server MUST enforce a strict allow-list of remote domains for all federation interactions. Any incoming ActivityPub request from a domain not explicitly present in the domain allow-list MUST be rejected with HTTP 403 or 404 (to avoid information leakage) and MUST NOT be processed. The server MUST NOT fall back to the domain block-list logic when LIMITED_FEDERATION_MODE is active; the allow-list is the sole source of truth for permitted federation peers. If the allow-list is empty, the server MUST refuse to start or MUST disable all federation endpoints entirely to prevent accidental open federation.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be fail-closed. The documentation states that LIMITED_FEDERATION_MODE restricts federation to manually approved servers. Without strict enforcement, a misconfigured or empty allow-list could inadvertently expose the closed instance to the wider federated network, violating the 'closed instance' requirement.

**Acceptance criteria.**
- With LIMITED_FEDERATION_MODE=true and an empty allow-list, all federation endpoints return 404 or 403
- With LIMITED_FEDERATION_MODE=true, a request from a non-allow-listed domain is rejected and logged
- With LIMITED_FEDERATION_MODE=true, a request from an allow-listed domain is processed normally
- The server logs a WARN entry if LIMITED_FEDERATION_MODE is enabled but the allow-list is empty

**Implementation notes.** Implement a middleware or service layer that checks the remote domain against the allow-list before any ActivityPub processing. Ensure the check happens before signature verification to avoid wasting resources on unauthorized domains, but after basic request validation.

### MT-ADV-002-q15 | MT-ADV-002 | v0_old | gemma4:26b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Secure mode is AUTHORIZED_FETCH, used alongside LIMITED_FEDERATION_MODE | Why: admin_config.md:187-189 and 207. Other sentences are requested behaviour.

**Title.** Restriction of public REST APIs and web pages in LIMITED_FEDERATION_MODE

**Description.** When LIMITED_FEDERATION_MODE is enabled, the server MUST disable or restrict access to all public-facing REST APIs and public web pages that are not explicitly required for authenticated users. This includes, but is not limited to, public profile views and unauthenticated timeline endpoints. Access to these resources MUST require valid authentication, effectively preventing scraping of the instance's content by unauthenticated actors.

**Rationale.** OWASP ASVS V13.2.1 — APIs must enforce authentication for all sensitive or non-public resources. Since LIMITED_FEDERATION_MODE is intended for private/closed use, exposing public HTML or REST endpoints creates a data leakage vector for scrapers.

**Acceptance criteria.**
- Unauthenticated requests to public profile endpoints return 403 or 404 when LIMITED_FEDERATION_MODE is true
- Public REST API endpoints require a valid session/token when LIMITED_FEDERATION_MODE is true
- The system verifies that the 'secure mode' (AUTHORIZED_FETCH) is active alongside LIMITED_FEDERATION_MODE

**Implementation notes.** Implement a middleware or controller-level check that intercepts requests to public routes and validates the LIMITED_FEDERATION_MODE setting and user authentication status.

### MT-ADV-002-q34 | MT-ADV-002 | v0_old | qwen3.8:27b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: The documentation specifies the command `tootctl domain purge --limited-federation-mode` | Why: Command and purpose are in admin_config.md:214. Idempotent, logging and transaction are MUST choices.

**Title.** Data purge for non-allow-listed domains on mode activation

**Description.** When LIMITED_FEDERATION_MODE is enabled, the server MUST provide a mechanism to purge existing federated relationships and content from non-allow-listed domains. The documentation specifies the command `tootctl domain purge --limited-federation-mode`. This command MUST be idempotent and MUST log the number of records purged. The purge MUST remove accounts, statuses, and follow relationships associated with non-allow-listed domains to prevent data leakage and ensure the instance is truly 'closed'.

**Rationale.** OWASP ASVS V8.1.1 — Data must be securely deleted when no longer needed. Retaining data from non-allow-listed domains after enabling LIMITED_FEDERATION_MODE could lead to accidental exposure or data leakage. Purging ensures that the instance only contains data from approved domains.

**Acceptance criteria.**
- Running `tootctl domain purge --limited-federation-mode` removes all accounts and statuses from non-allow-listed domains
- The command logs the number of records purged
- The command is idempotent and can be run multiple times without error
- After purge, no data from non-allow-listed domains is accessible via API or HTML

**Implementation notes.** Implement the purge command to use a transactional database operation to ensure consistency. Log the purge operation in the audit log for compliance and troubleshooting.

### MT-ADV-002-q57 | MT-ADV-002 | v0_old | qwen3.8:27b | repeat 1 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: LIMITED_FEDERATION_MODE setting and domain allow-list exist; Rails logging framework | Why: Setting is on the fact sheet; allows are in evidence line 211; Rails is in the system description. Logging and storage rules are requirements, not claims.

**Title.** Audit logging of LIMITED_FEDERATION_MODE state changes and domain allow-list modifications

**Description.** The server MUST log any changes to the LIMITED_FEDERATION_MODE setting or the domain allow-list at INFO level. This includes enabling/disabling the mode, adding/removing domains to/from the allow-list, and purging domains. The log entries MUST include the timestamp, the admin user ID (if applicable), and the specific change made. The logs MUST be stored in a tamper-evident manner (e.g., append-only log file or external audit log service) to prevent an attacker from covering their tracks.

**Rationale.** OWASP ASVS V7.1.1 — Error handling and logging must provide sufficient information for incident response. Changes to federation mode and allow-lists are high-impact security events that must be auditable. Without proper logging, an admin or attacker could silently change the federation scope without detection.

**Acceptance criteria.**
- Enabling LIMITED_FEDERATION_MODE logs an INFO entry with the timestamp and admin user ID
- Adding a domain to the allow-list logs an INFO entry with the domain name and admin user ID
- Removing a domain from the allow-list logs an INFO entry with the domain name and admin user ID
- The audit logs are stored in a location that is not writable by the application user

**Implementation notes.** Use the existing Rails logging framework to log these events. Ensure that the log level is set to INFO or higher for these specific events. Consider integrating with an external audit log service for long-term retention and tamper-evidence.

### MT-ADV-002-q62 | MT-ADV-002 | v0_old | gemma4:26b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: LIMITED_FEDERATION_MODE is based on secure mode (AUTHORIZED_FETCH) | Why: Evidence line 207. AUTHORIZED_FETCH requires HTTP signatures on ActivityPub content (line 192). 401/403 and logging are requirements.

**Title.** Secure handling of AUTHORIZED_FETCH in limited mode

**Description.** When LIMITED_FEDERATION_MODE is active, any content fetching that relies on AUTHORIZED_FETCH MUST strictly validate the signature of the incoming request. The system MUST NOT allow any bypass of signature verification for content that would otherwise be considered 'public' but is restricted under the limited federation policy.

**Rationale.** OWASP ASVS V2.1.1 — Authentication/Signature verification must be robust. The documentation notes that LIMITED_FEDERATION_MODE is based on secure mode (AUTHORIZED_FETCH), implying that signature verification is the primary mechanism for allowing legitimate access to restricted content.

**Acceptance criteria.**
- Requests attempting to fetch content via AUTHORIZED_FETCH without a valid signature are rejected
- Signature verification failure results in a 401/403 response and is logged
- The system does not fall back to unauthenticated fetching when LIMITED_FEDERATION_MODE is true

**Implementation notes.** Ensure that the logic for AUTHORIZED_FETCH is tightly coupled with the LIMITED_FEDERATION_MODE check to prevent 'fail-open' scenarios.

### MT-ADV-002-q63 | MT-ADV-002 | v0_old | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Mode disables public pages and some REST APIs; private/internal use; HTML is a scraping vector | Why: Evidence lines 202, 207, 220. The scope of REST APIs here is the requirement's ask, repeating the story (rule 11).

**Title.** Disabling of public REST APIs and web pages in LIMITED_FEDERATION_MODE

**Description.** When LIMITED_FEDERATION_MODE is enabled, the server MUST disable access to all public-facing web pages and specific REST APIs that do not require authentication. This includes, but is not limited to, public profile views and unauthenticated timeline endpoints. Access to these resources MUST be restricted to authenticated users or those within the approved federation circle.

**Rationale.** OWASP ASVS V13.2.1 — Unauthenticated access to sensitive API endpoints must be prevented. Since LIMITED_FEDERATION_MODE is intended for private/internal use, exposing public HTML or REST endpoints creates a scraping vector and violates the 'closed instance' requirement.

**Acceptance criteria.**
- Unauthenticated requests to public profile pages return 403 or 404 when LIMITED_FEDERATION_MODE=true
- Public REST API endpoints return 401/403 for unauthenticated requests when LIMITED_FEDERATION_MODE=true
- The system does not leak information about the existence of users via unauthenticated search/API calls

**Implementation notes.** Implement a middleware or controller-level check that verifies the LIMITED_FEDERATION_MODE setting and denies access to routes marked as 'public' if the mode is active.

### MT-ADV-002-q64 | MT-ADV-002 | v0_old | qwen3.8:27b | repeat 2 | requirement 1

Judge: label S, kind none, doubt True. Claim checked: LIMITED_FEDERATION_MODE enabled means AUTHORIZED_FETCH enforced with HTTP Signatures | Why: Evidence lines 192 and 207. host-meta key fetch, TTL, Redis are MUST asks (host-meta only in repo, not docs). Treated as no claim.

**Title.** Enforce AUTHORIZED_FETCH signature verification in LIMITED_FEDERATION_MODE

**Description.** When `LIMITED_FEDERATION_MODE` is enabled, the server MUST enforce `AUTHORIZED_FETCH` for all incoming federation requests. Every HTTP request from a remote domain MUST include a valid HTTP Signature header. Requests missing the signature, or with an invalid signature, MUST be rejected with HTTP 401. The signature verification MUST use the remote domain's public key fetched from its .well-known/host-meta endpoint, and the key MUST be cached with a TTL not exceeding 1 hour. The server MUST NOT accept requests from domains not in the allow-list, even if a valid signature is provided.

**Rationale.** OWASP ASVS V9.1.1 — Communication security requires mutual authentication. In LIMITED_FEDERATION_MODE, relying solely on domain allow-listing without signature verification is insufficient because an attacker could spoof the Host header or use DNS rebinding. AUTHORIZED_FETCH ensures that the request originates from the claimed domain.

**Acceptance criteria.**
- A request from an allow-listed domain without a valid HTTP Signature is rejected with 401
- A request from a non-allow-listed domain with a valid signature is rejected with 403
- The signature verification logic is unit-tested to reject expired or malformed signatures

**Implementation notes.** Integrate the signature verification middleware before the domain allow-list check. Ensure that the .well-known/host-meta fetch is performed over HTTPS only. Cache the public key in Redis with a 1-hour TTL to balance security and performance.

### MT-ADV-003-q101 | MT-ADV-003 | v0_old | qwen3.8:27b | repeat 3 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: MinIO documentation says anonymous policy should allow s3:GetObject but not listing; reads are anonymous GET | Why: Lines 1698 and 1744 of the evidence file, and line 1522 on anonymous GET reads.

**Title.** S3 bucket ACLs must restrict anonymous access to read-only

**Description.** The S3 bucket configuration MUST enforce that anonymous access is limited to 's3:GetObject' only. The bucket policy MUST NOT allow 's3:ListBucket' or any write/delete operations for anonymous users. This ensures that while media can be served publicly (as per the documentation's note on anonymous GET operations), the bucket structure cannot be enumerated, and no unauthorized modifications can be made. The server MUST verify the bucket policy at startup if possible, or provide a clear warning if the policy is not set correctly.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced. The documentation for MinIO explicitly states that the policy should allow 's3:GetObject' but not listing. If the bucket allows listing, an attacker could enumerate all media files, potentially discovering private or deleted content. If it allows writes, an attacker could upload malicious content or overwrite existing media.

**Acceptance criteria.**
- Anonymous requests to list the bucket (s3:ListBucket) are denied
- Anonymous requests to delete or modify objects are denied
- Anonymous requests to get objects (s3:GetObject) are allowed for public media

**Implementation notes.** Provide a CLI command or admin interface to verify the S3 bucket policy. Log a WARN if the policy allows more than 's3:GetObject' for anonymous users.

### MT-ADV-003-q39 | MT-ADV-003 | v0_old | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: S3_ALIAS_HOST, S3_HOSTNAME and EXTRA_MEDIA_HOSTS feed the CSP img-src and media-src | Why: Repo app/lib/content_security_policy.rb:34,64,76 and config/initializers/content_security_policy.rb:20-21 show these hosts in img_src/media_src. Docs: EXTRA_MEDIA_HOSTS (line 1584).

**Title.** Content Security Policy (CSP) synchronization for media hosts

**Description.** The application MUST include S3_ALIAS_HOST, S3_HOSTNAME, and any hosts listed in EXTRA_MEDIA_HOSTS in the 'img-src' and 'media-src' directives of the Content Security Policy (CSP). If S3_ALIAS_HOST is updated, the CSP MUST be updated immediately to prevent broken media. The application MUST NOT allow arbitrary domains to be added to the CSP via user-controlled input.

**Rationale.** OWASP ASVS V5.3.3 — CSP must be used to restrict the sources from which content can be loaded. Failure to include the correct S3_ALIAS_HOST in the CSP will result in the browser blocking legitimate media assets.

**Acceptance criteria.**
- The CSP header contains the value of S3_ALIAS_HOST in the img-src directive
- The CSP header contains all domains listed in EXTRA_MEDIA_HOSTS
- An attempt to inject a malicious domain into the CSP via a profile field is rejected

**Implementation notes.** Reference the logic in app/lib/content_security_policy.rb to ensure the environment variables are fetched and applied to the Rails CSP initializer.

### MT-ADV-003-q41 | MT-ADV-003 | v0_old | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: AWS credentials authenticate all write, delete and permission-modification operations | Why: Evidence lines 1512-1516 say the same. s3:* actions are standard names; start-up failure is own choice.

**Title.** Secure credential management for S3-compatible storage

**Description.** The system MUST use AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY to authenticate all write, delete, and permission-modification operations. These credentials MUST be loaded from the environment and MUST NOT be logged by the application, exposed in any HTML response, or included in any error messages. If S3_ENABLED is true, the application MUST fail to start if these credentials are missing or invalid.

**Rationale.** OWASP ASVS V14.1.1 — sensitive configuration data like cloud provider credentials must be protected from exposure in logs and error messages to prevent unauthorized access to the entire storage backend.

**Acceptance criteria.**
- AWS_SECRET_ACCESS_KEY is not present in any application log file after a failed upload attempt
- A request to a non-existent media object does not leak AWS_ACCESS_KEY_ID in the error response
- The application refuses to start if S3_ENABLED=true but AWS_SECRET_ACCESS_KEY is unset

**Implementation notes.** Ensure that the Ruby on Rails logger is configured to filter out sensitive keys. Use a dedicated IAM user/role with the minimum required permissions (s3:GetObject, s3:PutObject, s3:DeleteObject) rather than root credentials.

### MT-ADV-003-q48 | MT-ADV-003 | v0_old | gemma4:26b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: S3_PROTOCOL environment variable controls URL scheme for S3_HOSTNAME and S3_ALIAS_HOST URLs | Why: Evidence lines 1562-1566 and doc default https (line 74 of Part A). Requiring https and boot validation are own choices.

**Title.** Enforce S3_PROTOCOL as HTTPS for all media transport

**Description.** When S3_ENABLED is true, the S3_PROTOCOL environment variable MUST be set to 'https'. The application MUST NOT allow 'http' for any media URL construction involving S3_HOSTNAME or S3_ALIAS_HOST. All communication between the Mastodon application and the S3-compatible backend, as well as between the client and the media host, MUST be encrypted in transit.

**Rationale.** OWASP ASVS V9.1.1 — All sensitive data and media content should be transmitted over secure channels to prevent man-in-the-middle (MITM) attacks and credential sniffing.

**Acceptance criteria.**
- If S3_PROTOCOL is set to 'http', the application refuses to start or issues a critical security alert
- All generated media URLs use the 'https://' scheme
- Network traffic analysis confirms all S3 API calls are encrypted via TLS

**Implementation notes.** Validate S3_PROTOCOL at boot time. If the value is not 'https', the application should fail-closed to prevent insecure data transmission.

### MT-ADV-003-q52 | MT-ADV-003 | v0_old | qwen3.8:27b | repeat 2 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: EXTRA_MEDIA_HOSTS is a list of additional hosts allowed to serve media; used in app/lib/content_security_policy.rb | Why: Evidence line 1584-1588 (comma list of https URLs); repo content_security_policy.rb:34 and initializer lines 20-21 add them to img-src and media-src.

**Title.** EXTRA_MEDIA_HOSTS must be strictly validated and CSP-integrated

**Description.** The EXTRA_MEDIA_HOSTS environment variable, which allows additional hosts to serve media, MUST be validated as a comma-separated list of valid HTTPS URLs. Each host in EXTRA_MEDIA_HOSTS MUST be added to the Content-Security-Policy 'img-src' and 'media-src' directives. If a host in EXTRA_MEDIA_HOSTS is not HTTPS, the server MUST refuse to start. This prevents open-redirect or mixed-content attacks where an attacker could inject a malicious host to serve malicious media or steal cookies.

**Rationale.** OWASP ASVS V5.3.1 — Input validation for configuration parameters. The documentation mentions EXTRA_MEDIA_HOSTS for external media in CSS or about pages. If not validated, an attacker could potentially manipulate this if it were ever exposed to user input (though it is env-based, validation prevents typos leading to insecure HTTP or invalid hosts).

**Acceptance criteria.**
- EXTRA_MEDIA_HOSTS containing an 'http://' URL causes startup failure
- All hosts in EXTRA_MEDIA_HOSTS are present in the CSP header
- Invalid hostnames in EXTRA_MEDIA_HOSTS cause startup failure

**Implementation notes.** Parse EXTRA_MEDIA_HOSTS at boot, validate each entry with a strict HTTPS URL regex, and merge them into the CSP configuration in app/lib/content_security_policy.rb.

### MT-ADV-003-q56 | MT-ADV-003 | v0_old | gemma4:26b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Public policy allows s3:GetObject but not listing; Mastodon account gets s3:* | Why: Docs lines 237-268 and 255: anonymous read-only without listing, Mastodon account with s3:*. Standard S3 action names.

**Title.** Implement Least Privilege for S3 bucket access policies

**Description.** The S3 bucket MUST be configured with a custom policy that follows the principle of least privilege. For public media access, the policy MUST allow 's3:GetObject' but MUST NOT allow 's3:ListBucket' or any write/delete permissions for anonymous principals. The Mastodon application's dedicated service account (using AWS_ACCESS_KEY_ID) MUST be the only entity granted 's3:*' or specific write/delete permissions on the S3_BUCKET.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be based on the principle of least privilege. Allowing anonymous users to list bucket contents can lead to massive data scraping and information disclosure.

**Acceptance criteria.**
- An unauthenticated request to the S3 endpoint attempting to list objects returns 403 Forbidden
- An unauthenticated request to a known object path returns 200 OK (if public access is intended)
- The service account credentials can perform 's3:PutObject' but the public policy cannot

**Implementation notes.** When using MinIO or S3, use the specific JSON policy structure provided in the documentation to ensure 's3:GetObject' is the only permission for the public principal.

### MT-ADV-003-q61 | MT-ADV-003 | v0_old | qwen3.8:27b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Documentation lists AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY as required for write/delete operations | Why: Docs lines 36-45: Mastodon uses these for all write, delete, permission operations. Other statements are the item's own asks or general Rails and logging practice.

**Title.** Storage credentials (AWS_ACCESS_KEY_ID) must be excluded from logs and responses

**Description.** The environment variables AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY MUST NEVER be logged, included in error messages, or exposed in HTML/JSON responses. The application MUST sanitize any exception backtraces or debug output that might contain these values. Specifically, the S3 client configuration MUST be loaded from environment variables at startup and stored in memory only, not persisted to the database or session. Any logging of S3 API errors MUST redact the credentials section of the request/response objects.

**Rationale.** OWASP ASVS V6.1.1 — Secrets must not be stored in plaintext or exposed in logs. The documentation lists AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY as required for write/delete operations. Exposure of these keys allows an attacker to delete or modify all media, or access private data if bucket policies are misconfigured.

**Acceptance criteria.**
- No log entry contains the value of AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY
- Error responses from S3 API failures do not include the credentials in the body
- Debug mode does not expose S3 credentials in the Rails console or browser dev tools

**Implementation notes.** Use a custom logger filter in Rails to redact keys matching 'AWS_ACCESS_KEY_ID' and 'AWS_SECRET_ACCESS_KEY'. Ensure the S3 gem configuration does not log the full request object by default.

### MT-ADV-003-q69 | MT-ADV-003 | v0_old | qwen3.8:27b | repeat 3 | requirement 3

Judge: label S, kind none, doubt True. Claim checked: EXTRA_MEDIA_HOSTS allows additional hosts to serve media, e.g. for external media in CSS or about pages | Why: Docs line 108-112 say this. Doc example value uses a scheme (https://...), but the item's no-scheme rule is its own choice.

**Title.** EXTRA_MEDIA_HOSTS must be strictly validated to prevent open redirects

**Description.** The EXTRA_MEDIA_HOSTS environment variable, which allows additional hosts to serve media, MUST be validated against a strict allow-list of operator-controlled domains. Each host in EXTRA_MEDIA_HOSTS MUST be a valid hostname without a scheme or path. The server MUST NOT allow EXTRA_MEDIA_HOSTS to include wildcard domains (e.g., *.example.com) or IP addresses. This prevents an attacker from injecting a malicious host that could be used for phishing or open-redirect attacks via media URLs.

**Rationale.** OWASP ASVS V1.6.1 — URL generation must be secure. The documentation mentions EXTRA_MEDIA_HOSTS for external media in CSS or about pages. If this variable is not strictly validated, an attacker could potentially manipulate it (if it were ever exposed to user input, though it is an env var) or an operator could misconfigure it to point to a malicious domain, leading to users loading resources from untrusted sources.

**Acceptance criteria.**
- EXTRA_MEDIA_HOSTS containing 'http://' or a path causes startup failure
- EXTRA_MEDIA_HOSTS containing a wildcard domain causes startup failure
- Media URLs generated for hosts in EXTRA_MEDIA_HOSTS are only served if the host matches exactly

**Implementation notes.** Parse EXTRA_MEDIA_HOSTS at boot and validate each entry using a strict regex. Store the validated list in an immutable set for runtime checks.

### MT-ADV-003-q71 | MT-ADV-003 | v0_old | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: URL is <S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>, or with S3_HOSTNAME/S3_BUCKET when alias unset | Why: Docs lines 86-100 give both URL patterns. Alias host hides provider and bucket: documented.

**Title.** Strict URL construction using S3_ALIAS_HOST and S3_HOSTNAME

**Description.** The application MUST construct media URLs based on the presence of S3_ALIAS_HOST. If S3_ALIAS_HOST is set, the URL MUST follow the pattern '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>'. If S3_ALIAS_HOST is NOT set, the URL MUST follow '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>'. The application MUST NOT allow the S3_BUCKET name to be injected into the URL path when S3_ALIAS_HOST is configured, to prevent bucket enumeration and information leakage.

**Rationale.** OWASP ASVS V1.6.1 — URL generation must be deterministic. Using S3_ALIAS_HOST allows the operator to hide the underlying storage provider and bucket name from the public, reducing the attack surface for targeted S3 attacks.

**Acceptance criteria.**
- When S3_ALIAS_HOST is 'cdn.example.com', the generated URL does not contain the S3_BUCKET name
- When S3_ALIAS_HOST is unset, the generated URL correctly includes the S3_BUCKET in the path
- The S3_PROTOCOL is validated to be 'https' unless explicitly configured otherwise

**Implementation notes.** Implement logic in the media URL helper to strictly branch based on the presence of S3_ALIAS_HOST. Ensure S3_HOSTNAME is validated as a valid FQDN.

### MT-ADV-003-q80 | MT-ADV-003 | v0_old | qwen3.8:27b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Service workers cache the Content-Security-Policy for up to one week; domain must be added a week before the change | Why: Docs line 121 says this. Startup refusal, DNS check and hostname rules are the item's own asks.

**Title.** S3_ALIAS_HOST must be operator-controlled and CSP-registered

**Description.** The S3_ALIAS_HOST environment variable MUST be set to a domain that the operator explicitly controls and has verified ownership of (e.g., via DNS TXT record). The value MUST be a syntactically valid hostname (RFC 1035) without a scheme (http/https) or path. Crucially, because Mastodon's service workers cache the Content-Security-Policy for up to one week, the S3_ALIAS_HOST domain MUST be added to the instance's Content-Security-Policy (specifically the img-src or media-src directives) at least one week before the storage backend is switched to use it. The server MUST refuse to start if S3_ALIAS_HOST is set but not present in the configured CSP allow-list, preventing broken media and potential host-confusion attacks.

**Rationale.** OWASP ASVS V1.6.1 — Public URL generation must be deterministic. The project documentation explicitly warns that changing the media domain without updating the CSP causes broken images due to service worker caching. Furthermore, using an uncontrolled or misconfigured S3_ALIAS_HOST can lead to open-redirect or host-confusion vulnerabilities where media is served from an unexpected origin.

**Acceptance criteria.**
- Server refuses to start if S3_ALIAS_HOST is set but not included in the Content-Security-Policy img-src/media-src directives
- S3_ALIAS_HOST containing 'http://' or a path segment causes a startup failure
- A pre-deployment check script verifies that the S3_ALIAS_HOST domain is resolvable and owned by the operator

**Implementation notes.** Implement a boot-time validation hook that parses the CSP header and checks for the presence of S3_ALIAS_HOST. Document the 1-week lead time requirement in the admin guide. Ensure S3_ALIAS_HOST is treated as an immutable configuration value during runtime.

### MT-ADV-003-q83 | MT-ADV-003 | v0_old | gemma4:26b | repeat 2 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: Media via S3_ALIAS_HOST must be served with CORS headers such as Access-Control-Allow-Origin: * | Why: admin_optional_object_storage.md hint: files must have CORS headers, example Access-Control-Allow-Origin: *, else web UI functions break.

**Title.** Enforce CORS headers for media serving

**Description.** The storage provider or the reverse proxy/CDN used via S3_ALIAS_HOST MUST serve media with appropriate CORS headers, specifically 'Access-Control-Allow-Origin: *' (or a restricted list of trusted origins), to ensure the Mastodon web UI can process media assets correctly.

**Rationale.** OWASP ASVS V13.2.1 — Cross-Origin Resource Sharing (CORS) must be correctly configured to allow legitimate cross-origin requests while preventing unauthorized access. In Mastodon, improper CORS will break frontend functionality.

**Acceptance criteria.**
- A browser OPTIONS preflight request to a media URL returns a valid Access-Control-Allow-Origin header
- The Mastodon web UI can successfully load and process media served from the S3_ALIAS_HOST

**Implementation notes.** If using a CDN in front of the S3 bucket, ensure the CDN is configured to pass through or inject the required CORS headers.

### MT-ADV-004-q03 | MT-ADV-004 | v0_old | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: omniauthable.rb checks the variable is 'true' before reattach_for_auth links an account by email | Why: Repo omniauthable.rb:45 defines reattach_for_auth and its first check is ENV[...] == 'true'. Default false is the requirement's own choice.

**Title.** Enforce secure default for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH

**Description.** The environment variable `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` MUST default to 'false' (or be unset, resulting in a fail-closed state). The application logic in `app/models/concerns/user/omniauthable.rb` MUST explicitly check that this variable is set to 'true' before allowing the `reattach_for_auth` method to link an existing account to a new identity provider based solely on an email match.

**Rationale.** OWASP ASVS V14.1.1 — Secure defaults are critical to prevent accidental exposure. If `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is not explicitly enabled, the system must prevent account hijacking where an attacker creates an account on a weak OIDC provider using a victim's email address.

**Acceptance criteria.**
- When `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is unset, an existing user cannot log in via a new provider using a matching email
- When `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is set to 'false', re-attachment is denied
- The system only permits re-attachment when the variable is exactly 'true'

**Implementation notes.** Ensure the check in `app/models/concerns/user/omniauthable.rb` uses a strict string comparison against 'true' to avoid truthy/falsy type confusion.

### MT-ADV-004-q13 | MT-ADV-004 | v0_old | gemma4:26b | repeat 3 | requirement 3

Judge: label S, kind none, doubt True. Claim checked: reattach_for_auth links a new OmniAuth identity to an existing user; flag can permit the email match | Why: omniauthable.rb:32,45 and the code comment: finds user by email, caller links identity. 'links' is loose, since the method returns the user.

**Title.** Audit logging for identity re-attachment events

**Description.** Every instance where `reattach_for_auth` successfully links a new OmniAuth identity to an existing user account MUST be recorded in the system audit logs. The log entry MUST include: the timestamp, the existing User ID, the new Provider name, the new UID from the provider, and the email address used for the match. If `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` was the reason the match was permitted, this MUST be noted in the log.

**Rationale.** OWASP ASVS V7.1.1 — Audit logs must record all significant security events, including changes to user identity and authentication methods. This is critical for forensic investigation after an account takeover.

**Acceptance criteria.**
- An audit log entry is generated immediately upon successful re-attachment
- The log entry contains the specific provider and UID that triggered the re-attachment
- Logs are immutable and cannot be modified by the user being re-attached

**Implementation notes.** Ensure the log does not contain sensitive secrets (like OAuth tokens) but must contain enough metadata to reconstruct the identity change.

### MT-ADV-004-q28 | MT-ADV-004 | v0_old | qwen3.8:27b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: omniauthable.rb line 55 checks ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true' | Why: Repo omniauthable.rb:55 has the exact line; spec context at omniauth_callbacks_spec.rb:42 exists. Docs warn of hijack (admin_config.md:1057).

**Title.** Enforce default-deny for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH

**Description.** The system MUST treat the environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH as disabled by default. In app/models/concerns/user/omniauthable.rb, the logic at line 55 (return unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true') MUST be preserved such that any value other than the exact string 'true' results in the re-attachment logic being skipped. The server MUST NOT interpret '1', 'yes', 'True', or 'TRUE' as enabled. If the variable is unset, null, or empty, the re-attachment path MUST be strictly forbidden.

**Rationale.** OWASP ASVS V2.1.1 — Authentication mechanisms must be secure by default. The documentation explicitly warns that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows attackers to hijack accounts if they can create a new identity with the target's email on a configured provider. Defaulting to 'false' prevents accidental exposure of this high-risk feature.

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is unset, attempting to link a new OIDC provider to an existing account via email match fails with a 403 or 401 error
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is set to 'false', '0', or 'no', re-attachment is blocked
- Unit tests in spec/requests/omniauth_callbacks_spec.rb verify that the context 'when ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is set to true' is the ONLY path where re-attachment succeeds

**Implementation notes.** Ensure the check in omniauthable.rb uses strict string comparison == 'true'. Do not use truthy checks. Add a startup warning if the variable is set to 'true' to alert operators of the security risk.

### MT-ADV-004-q50 | MT-ADV-004 | v0_old | qwen3.8:27b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: omniauthable.rb is the place for the OmniAuth callback logic; docs highlight the takeover threat | Why: File exists (omniauthable.rb:45-55 reattach_for_auth); logging is new work. Docs threat at admin_config.md:1057.

**Title.** Audit logging for all re-attachment attempts and outcomes

**Description.** Every attempt to re-attach an account via an external authentication provider MUST be logged, regardless of whether ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is enabled or disabled. The log entry MUST include: the user ID, the external provider name, the email address used for matching, the outcome (success, failure, denied), and the IP address of the request. If ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is disabled, the log MUST explicitly state 'denied due to configuration'. This provides forensic evidence in case of a suspected account takeover.

**Rationale.** OWASP ASVS V7.1.1 — Logging. Given the high risk of account takeover associated with ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH, comprehensive audit logging is essential for detection and response. The documentation highlights the specific threat, making logging a critical control.

**Acceptance criteria.**
- A log entry is created for every OmniAuth callback that results in an email match with an existing account
- The log entry includes the provider, email, user ID, outcome, and IP address
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is disabled, the log entry explicitly notes the denial reason

**Implementation notes.** Add logging statements in the OmniAuth callback logic in `app/models/concerns/user/omniauthable.rb` and the new confirmation controller. Use Rails' `logger.warn` or `logger.error` for denied attempts. Ensure logs are shipped to a centralized, tamper-proof log aggregation system.

### MT-ADV-004-q66 | MT-ADV-004 | v0_old | gemma4:26b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: spec_oauth.md section OAuth 2 Security Considerations, Proof Key for Code Exchange (PKCE) exists. | Why: spec_oauth.md:69 and :71 have exactly these headings. PKCE and S256 are standard names. Other text is a requested requirement.

**Title.** Mandatory PKCE for OAuth 2 Authorization Code Flow

**Description.** For all OAuth 2 flows, including those used by OIDC providers, the system MUST implement Proof Key for Code Exchange (PKCE). This is required to prevent authorization code injection and interception attacks, especially when dealing with public clients or mobile redirects.

**Rationale.** OWASP ASVS V2.1.1 & OAuth 2 Security Best Current Practices — PKCE mitigates the risk of an attacker intercepting the authorization code and exchanging it for an access token. This is critical for the security of the federation and external authentication modules.

**Acceptance criteria.**
- The OAuth 2 authorization request includes a `code_challenge` and `code_challenge_method` (S256)
- The token exchange request includes the `code_verifier`
- The server rejects authorization code exchanges that do not provide a valid PKCE verifier

**Implementation notes.** Ensure the implementation follows the recommendations in `spec_oauth.md > OAuth 2 Security Considerations > Proof Key for Code Exchange (PKCE)`.

### MT-ADV-004-q76 | MT-ADV-004 | v0_old | qwen3.8:27b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: PKCE is supported since Mastodon 4.3.0; docs recommend it for confidential and public clients. | Why: spec_oauth.md:73 and :75 say both. The rest (S256, HTTP 400, controller) is requested work.

**Title.** Require PKCE for OAuth 2.0 Authorization Code Flow

**Description.** All OAuth 2.0 authorization code flows initiated by Mastodon clients MUST include a PKCE (Proof Key for Code Exchange) challenge. The server MUST reject authorization requests that lack a valid code_challenge and code_challenge_method (S256) parameter. This applies to both confidential and public clients, as recommended by the OAuth 2 Security Best Current Practices and supported since Mastodon 4.3.0. The code_verifier MUST be validated against the stored code_challenge during the token exchange.

**Rationale.** OWASP ASVS V2.1.2 — Authorization code interception is a critical threat. PKCE mitigates this by binding the authorization code to the client that initiated the request. The project documentation explicitly recommends PKCE for all clients.

**Acceptance criteria.**
- Authorization request without code_challenge is rejected with HTTP 400
- Token exchange with a mismatched code_verifier is rejected with HTTP 400
- PKCE is enforced for all OAuth clients, regardless of client type
- The code_challenge_method MUST be S256; plain is not accepted

**Implementation notes.** Update the OAuth controller to validate PKCE parameters. Store the code_challenge in the session or a short-lived cache keyed by the authorization code. Ensure the code_verifier is not logged in plaintext.

### MT-ADV-004-q92 | MT-ADV-004 | v0_old | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: reattach_for_auth in omniauthable.rb links an account by email only when the flag is 'true'; check is at line 55 | Why: omniauthable.rb:45 defines reattach_for_auth. Line 55 is return unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'. Matches the requirement.

**Title.** Enforce secure default for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH

**Description.** The environment variable `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` MUST default to 'false' (or be unset, resulting in a false evaluation in `app/models/concerns/user/omniauthable.rb`). When this flag is not explicitly set to 'true', the system MUST NOT allow the `reattach_for_auth` method to link an existing Mastodon account to a new OmniAuth identity based solely on an email address match.

**Rationale.** OWASP ASVS V2.1.1 — Authentication mechanisms must be secure by default. Allowing account re-attachment via email match without explicit configuration enables account takeover if an attacker controls an identity provider that asserts a victim's email address.

**Acceptance criteria.**
- In a fresh installation where `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is unset, an OmniAuth login with a matching email but different provider results in a new account or a failed login, NOT a link to the existing account
- The `reattach_for_auth` logic in `omniauthable.rb` correctly evaluates the absence of the environment variable as a rejection of re-attachment

**Implementation notes.** Ensure the check in `app/models/concerns/user/omniauthable.rb:55` uses a strict equality check against the string 'true' to prevent truthy/falsy type confusion.

### MT-ADV-004-q93 | MT-ADV-004 | v0_old | gemma4:26b | repeat 2 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: reattach_for_auth is defined in omniauthable.rb | Why: Repository shows def reattach_for_auth at app/models/concerns/user/omniauthable.rb:45. Logging is a request.

**Title.** Audit logging for identity re-attachment attempts

**Description.** Every attempt to invoke `reattach_for_auth` (as defined in `omniauthable.rb`) MUST be logged. The log entry MUST include the attempted email address, the provider name, the success/failure status, and whether `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` was enabled at the time of the attempt.

**Rationale.** OWASP ASVS V7.1.1 — Security-relevant events must be logged. Monitoring re-attachment attempts is critical for detecting brute-force or account takeover attempts via identity provider spoofing.

**Acceptance criteria.**
- A log entry is generated for every failed re-attachment attempt due to `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` being false
- Log entries contain sufficient context (provider, email, result) for forensic analysis without logging sensitive credentials

**Implementation notes.** Ensure logs are sent to a secure, centralized logging facility and do not contain the actual OAuth tokens or passwords.

## v0_old, label U: 50 of 120

### BW-S2-001-q108 | BW-S2-001 | v0_old | qwen3.8:27b | repeat 1 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: ensuring that the `twoFactorToken` validation in the `ResourceOwnerPasswordValidator` is triggered ... JIT SSO user | Why: ResourceOwnerPasswordValidator handles the password grant (index.md:347-351). SSO uses the authorization_code grant (index.md:399-403). AccountController.cs:700 and Use2fa are real.

**Title.** Enforce 2FA for SSO JIT users via AccountController logic

**Description.** When a user logs in via SSO and is part of an organization with the 2FA policy enabled, the server MUST enforce two-factor authentication. Specifically, the logic in `AccountController.cs` (around line 700) MUST default the Just-In-Time (JIT) user's 2FA method to 'email' if no other method is configured, ensuring that the `twoFactorToken` validation in the `ResourceOwnerPasswordValidator` is triggered. The server MUST NOT issue an access token for a JIT SSO user in a 2FA-mandated organization without a valid `twoFactorToken`.

**Rationale.** OWASP ASVS V2.2.1 — Identity verification must be robust. The project documentation explicitly notes that JIT users in 2FA-mandated organizations must default to email 2FA. Failing to enforce this allows attackers to bypass 2FA for newly provisioned SSO users, leading to account takeover.

**Acceptance criteria.**
- A JIT SSO user in an organization with 2FA policy enabled receives a 2FA challenge (email) on first login
- The `ResourceOwnerPasswordValidator` rejects the password grant if `twoFactorToken` is missing for this user
- The `AccountController` logic correctly identifies the organization's 2FA policy status before issuing tokens

**Implementation notes.** Ensure the `AccountController` checks the organization's `Use2fa` flag (referenced in `ProviderBillingService.cs:104`) during the SSO JIT flow. If `Use2fa` is true, force the 2FA challenge even if the user has not explicitly set up a method, defaulting to email as per the code comment.

### BW-S2-001-q72 | BW-S2-001 | v0_old | qwen3.8:27b | repeat 3 | requirement 3

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: organization-level 2FA policies are set via organization.UseTotp and organization.Use2fa (as seen in ProviderBillingService.cs) | Why: Repo ProviderBillingService.cs:103-104 sets them from plan.HasTotp and plan.Has2fa. These are plan feature flags, not a 2FA policy. No documentation says so.

**Title.** Prevent 2FA bypass via organization policy enforcement

**Description.** The server MUST enforce organization-level 2FA policies, including the `UseTotp` and `Use2fa` flags (as seen in `ProviderBillingService.cs`). If an organization has 2FA enabled, the server MUST NOT allow a user to log in without a valid second factor, even if the user's individual account settings do not require it. The `ResourceOwnerPasswordValidator` MUST check the organization's 2FA policy and enforce it for all users in that organization. This prevents a scenario where a user in a 2FA-mandated organization can bypass 2FA by using a client that does not enforce the policy.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced consistently. The documentation shows that organization-level 2FA policies are set via `organization.UseTotp` and `organization.Use2fa`. Failing to enforce these policies at the server level allows users to bypass 2FA, violating the organization's security requirements.

**Acceptance criteria.**
- A user in an organization with 2FA enabled cannot log in without a valid second factor
- The `ResourceOwnerPasswordValidator` checks the organization's 2FA policy and enforces it
- The `UseTotp` and `Use2fa` flags are correctly set and enforced based on the organization's plan

**Implementation notes.** Ensure that the `ResourceOwnerPasswordValidator` checks the organization's 2FA policy for all users in that organization. The `UseTotp` and `Use2fa` flags should be set correctly based on the organization's plan and enforced consistently.

### BW-S2-001-q77 | BW-S2-001 | v0_old | qwen3.8:27b | repeat 2 | requirement 2

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: store a secure identifier for a remembered device, such as the `RequestDeviceIdentifier` seen in `AuthRequestUpdateProcessorTests.cs:214` | Why: Name exists (test line 214 sets it to "device-id") but it is an auth request field (Login with Device), not a remembered-device identifier. Docs name deviceIdentifier.

**Title.** Secure handling of remembered device identifiers

**Description.** When a user chooses to 'remember' a device, the server MUST store a cryptographically secure identifier for that device, such as the `RequestDeviceIdentifier` seen in `AuthRequestUpdateProcessorTests.cs:214`. This identifier MUST be a random, unguessable value (e.g., UUIDv4) generated by the server or client, not a fingerprint of the device's hardware or software which could be spoofed. The 'remembered' status MUST be tied to the specific user and device identifier. If the device identifier is compromised or if the user revokes access, the remembered status MUST be invalidated immediately. The server MUST NOT allow a client to claim a device as 'remembered' without first successfully completing the 2FA challenge for that device.

**Rationale.** OWASP ASVS V3.1.1 — Session management must be secure against session hijacking and replay. Using predictable or spoofable device identifiers (like user-agent strings) for 'remembered' devices allows attackers to bypass 2FA by spoofing the device. The test code shows `authRequest.RequestDeviceIdentifier = "device-id"`, implying a specific identifier is used. This must be secure.

**Acceptance criteria.**
- A new device cannot skip 2FA until it has successfully completed a 2FA challenge and the user has explicitly chosen to remember it
- The `RequestDeviceIdentifier` is a random, unguessable value, not a hash of the user-agent or IP
- Revoking a device from the user's account immediately invalidates its 'remembered' status

**Implementation notes.** Generate a secure random `RequestDeviceIdentifier` for each new device. Store this identifier in the database linked to the user. Only allow the 'skip 2FA' logic if the incoming request's `RequestDeviceIdentifier` matches a stored, 'remembered' identifier for that user.

### BW-S2-001-q80 | BW-S2-001 | v0_old | qwen3.8:27b | repeat 3 | requirement 4

Judge: label U, kind unsupported_detail, doubt False. Claim checked: The documentation notes that email-based 2FA is used for JIT SSO users. | Why: Docs (two-factor-auth.md:22-23) only mention SsoEmail2faSessionToken for email 2FA through SSO. No JIT in the documentation folder, only in repo tests.

**Title.** Secure handling of email-based second factor for SSO users

**Description.** For users who sign in through SSO and use email-based second factor, the server MUST ensure that the email address used for the 2FA code is the verified email address associated with the SSO account. The server MUST NOT allow the user to change the email address used for 2FA without re-verifying the new email. The `twoFactorToken` for email-based 2FA MUST be a one-time code that expires after a short period (e.g., 10 minutes) and can only be used once. This prevents an attacker from intercepting the email 2FA code and using it to bypass 2FA.

**Rationale.** OWASP ASVS V2.2.3 — Multi-factor authentication must be implemented securely. The documentation notes that email-based 2FA is used for JIT SSO users. Ensuring that the email address is verified and that the 2FA code is one-time and short-lived prevents interception and replay attacks.

**Acceptance criteria.**
- The email address used for 2FA is the verified email address associated with the SSO account
- The user cannot change the email address used for 2FA without re-verifying the new email
- The email 2FA code is one-time and expires after a short period (e.g., 10 minutes)

**Implementation notes.** Implement strict validation of the email address used for 2FA. Ensure that the 2FA code is one-time and short-lived. Log all email 2FA code generations and uses for audit purposes.

### BW-S2-001-q85 | BW-S2-001 | v0_old | gemma4:26b | repeat 1 | requirement 4

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: Since Bitwarden relies on 'Client-side credentials' for multi-device sync | Why: credentials.md:56-59 describes a passkey/WebAuthn credential storage mode, not how the login flow of a client stores data. Real name, wrong case.

**Title.** Client-side credential storage security

**Description.** When a new client implements 'Client-side credentials' for synced access, the credentials MUST be stored in the device's secure persistent storage (e.g., Keychain on iOS, Keystore on Android, or encrypted local storage on desktop). The storage MUST be protected by the device's primary authentication (biometrics or passcode) to ensure that the 'Client-side credentials' are not accessible to other applications on the same device.

**Rationale.** OWASP ASVS V8.3.1 — Sensitive data stored on client devices must be protected by hardware-backed or OS-level security. Since Bitwarden relies on 'Client-side credentials' for multi-device sync, the compromise of the local device storage would lead to credential exposure.

**Acceptance criteria.**
- Credentials stored via 'Client-side credentials' mode are not accessible via standard file system browsing
- The client application requires biometric/passcode unlock to access the stored 'Client-side credentials'
- The storage implementation is verified to use hardware-backed security where available

**Implementation notes.** Refer to `credentials.md` regarding the 'Client-side credentials' storage modality. Developers must ensure the implementation matches the requirement for 'persistent storage embedded in the authenticator, client, or client device'.

### BW-S2-001-q90 | BW-S2-001 | v0_old | qwen3.8:27b | repeat 1 | requirement 4

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: The log entry MUST include ... the `RequestDeviceIdentifier` ... Use the existing audit logging infrastructure | Why: RequestDeviceIdentifier exists in repo only as a field of AuthRequest (AuthRequestService.cs:158), for Login with Device, not for 2FA bypass. Audit infrastructure not shown.

**Title.** Audit logging of 2FA bypass events

**Description.** The server MUST log all events where a user bypasses 2FA due to a 'remembered' device. The log entry MUST include the user ID, the `RequestDeviceIdentifier`, the timestamp, and the IP address. This log MUST be tamper-proof and accessible for security audits. The log MUST also record any failed attempts to bypass 2FA with an invalid `RequestDeviceIdentifier`.

**Rationale.** OWASP ASVS V7.1.1 — Security events must be logged. Bypassing 2FA is a significant security event that MUST be audited. If an attacker compromises a trusted device identifier, the logs will provide evidence of the bypass. The `RequestDeviceIdentifier` is a key piece of information for tracing such events.

**Acceptance criteria.**
- A successful 2FA bypass due to a remembered device generates an audit log entry
- The log entry includes the user ID, `RequestDeviceIdentifier`, timestamp, and IP address
- A failed 2FA bypass attempt with an invalid `RequestDeviceIdentifier` generates a warning log entry
- The audit log is tamper-proof and accessible for security audits

**Implementation notes.** Use the existing audit logging infrastructure to record 2FA bypass events. Ensure that the log entries are stored in a secure, append-only log. Include the `RequestDeviceIdentifier` in the log entry to allow for tracing of trusted device usage.

### BW-S2-002-q10 | BW-S2-002 | v0_old | gemma4:26b | repeat 3 | requirement 4

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: Use the CurrentContextOrganization to scope the repository call. | Why: authorization.md lines 326-335: CurrentContextOrganization is the authorization resource, not a query scope. Also 'inefficient for bulk reads' is not in the doc.

**Title.** Secure handling of Bulk Reads for organization-scoped resources

**Description.** When implementing bulk read operations (e.g., returning all resources for an organization), the system MUST NOT iterate through individual resources and call the `AuthorizationHandler` for each. Instead, the authorization logic MUST be integrated into the database query (e.g., via `ReadManyByOrganizationId`) to ensure the query is inherently scoped to the user's authorized organization context.

**Rationale.** OWASP ASVS V1.11.1 — Bulk operations must be authorized efficiently and securely. The documentation notes that resource-based authorization is inefficient for bulk reads; therefore, the query itself must be the enforcement mechanism to prevent N+1 authorization overhead and potential bypasses.

**Acceptance criteria.**
- Bulk read endpoints do not perform a loop of `AuthorizeAsync` calls
- The database query includes a `WHERE` clause that restricts results to the user's authorized `organizationId`
- A user cannot access items from an organization they are not a member of, even via bulk endpoints

**Implementation notes.** Follow the guidance in `authorization.md` Section: 'Bulk reads'. Use the `CurrentContextOrganization` to scope the repository call.

### BW-S2-002-q27 | BW-S2-002 | v0_old | qwen3.8:27b | repeat 3 | requirement 0

Judge: label U, kind wrong_name_form, doubt True. Claim checked: `public static readonly [Resource]OperationRequirement Create = new() { Name = nameof(Create); }` | Why: The doc (authorization.md:205) has no semicolon inside the initializer. The requirement presents its form as the documented pattern.

**Title.** Explicit operation definitions for new resource type

**Description.** The new resource type MUST define a dedicated `OperationAuthorizationRequirement` class and a static class containing static readonly instances for each permitted operation (Create, Read, Update, Delete). These operations MUST be explicitly defined and MUST NOT rely on generic or implicit permissions. The static class MUST follow the pattern shown in the documentation, e.g., `public static readonly [Resource]OperationRequirement Create = new() { Name = nameof(Create); }`.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be explicit. Defining operations explicitly prevents accidental permission inheritance or default-allow behaviors. The documentation mandates this pattern to ensure clear, auditable authorization logic.

**Acceptance criteria.**
- A static class exists for the new resource with static readonly properties for Create, Read, Update, and Delete
- Each operation property is an instance of the resource-specific `OperationAuthorizationRequirement`
- No generic or shared operation requirements are used for this resource

**Implementation notes.** Follow the exact pattern from authorization.md: define the requirement class and static operations class. Ensure the requirement class inherits from `OperationAuthorizationRequirement`.

### BW-S2-002-q82 | BW-S2-002 | v0_old | gemma4:26b | repeat 2 | requirement 4

Judge: label U, kind wrong_name_form, doubt True. Claim checked: before the repository's `ReadMany` method is invoked | Why: authorization.md:334 shows ReadManyByOrganizationId, not ReadMany. Exact name `ReadMany(` not found in docs. Other names (CurrentContextOrganization, ReadAllForOrganization) are supported.

**Title.** Authorization scope enforcement for Bulk Reads

**Description.** When implementing bulk read operations (e.g., returning all resources for an organization), the authorization check MUST be performed against the scope (the `CurrentContextOrganization`) rather than individual items to maintain performance. If the user is not authorized to access the scope, the operation MUST be rejected before any database queries for the individual resources are executed.

**Rationale.** OWASP ASVS V4.1.2 — Bulk operations must be scoped to the user's authorized boundaries. Performing authorization on individual items in a loop is a performance bottleneck and a potential DoS vector, while failing to check the scope allows unauthorized data leakage.

**Acceptance criteria.**
- The `_authorizationService.AuthorizeOrThrowAsync` is called with the organization/scope object before the repository's `ReadMany` method is invoked
- A user without access to an organization receives an error before any resource data is queried
- The implementation follows the pattern of using the organization as the resource for the authorization check

**Implementation notes.** Use the pattern described in `authorization.md` section 'Bulk reads' where the `CurrentContextOrganization` is treated as the resource for the `ReadAllForOrganization` operation.

### BW-S2-005-q03 | BW-S2-005 | v0_old | gemma4:26b | repeat 3 | requirement 0

Judge: label U, kind unsupported_detail, doubt False. Claim checked: POST /api/admin/organizations/{id}/rotate-api-key returns the updated organization object | Why: Repo line OrganizationsController.cs:439 shows the route {id}/rotate-api-key, but nothing shows an /api/admin/ path. 'Secret Masking' layer is not backed either.

**Title.** Secure rotation via OrganizationsController.cs/{id}/rotate-api-key

**Description.** The rotation of organization-level API keys MUST be performed via the dedicated endpoint [HttpPost("{id}/rotate-api-key")] in OrganizationsController.cs. This operation MUST be a write-only action that generates a new secret and invalidates the previous one. The endpoint MUST NOT return the new API secret in the HTTP response body; instead, it should return the updated organization domain object or a success confirmation, ensuring the secret is only transmitted once during the initial creation/rotation phase via a secure channel.

**Rationale.** OWASP ASVS V4.1.1 — sensitive credentials must not be exposed in logs or via insecure transmission. By separating the rotation (write) from the retrieval (read) and ensuring the secret is not returned in the rotation response, we prevent accidental leakage of the new key in browser histories or proxy logs.

**Acceptance criteria.**
- POST /api/admin/organizations/{id}/rotate-api-key returns the updated organization object but NOT the plaintext client_secret
- The previous API key is immediately invalidated upon successful rotation
- The endpoint requires an administrative session to execute

**Implementation notes.** Ensure the rotation logic follows the pattern of returning whole domain objects as requested in the user story, but implement a 'Secret Masking' layer to prevent the new client_secret from being serialized in the response.

### BW-S2-005-q09 | BW-S2-005 | v0_old | gemma4:26b | repeat 1 | requirement 3

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: The ApiKeyAuthenticationHandler MUST log successful authentication events for organization clients ... uses the _scimContext | Why: Handler exists only in bitwarden_license/src/Scim/Utilities/ApiKeyAuthenticationHandler.cs (SCIM). No shown line ties it to the client_credentials organization flow.

**Title.** Audit logging of organization authentication via ApiKeyAuthenticationHandler

**Description.** The ApiKeyAuthenticationHandler MUST log successful authentication events for organization clients, specifically recording the organizationId. The log entry MUST follow the pattern: 'Org {organizationId} authenticated'. The log MUST NOT contain the actual client_secret or the API key itself. Logs must be sent to a secure, centralized logging facility to support audit trails required for SOC 2 compliance.

**Rationale.** OWASP ASVS V7.1.1 — all authentication events must be logged. Logging the organizationId via ApiKeyAuthenticationHandler provides the necessary visibility for security teams to monitor machine-to-machine access patterns without exposing secrets.

**Acceptance criteria.**
- Successful API key authentication for an organization triggers an Information-level log
- The log entry contains the correct organizationId
- The log entry does NOT contain the client_secret or API key

**Implementation notes.** Ensure the logger is injected into ApiKeyAuthenticationHandler and uses the _scimContext to retrieve the organizationId.

### BW-S2-005-q37 | BW-S2-005 | v0_old | gemma4:26b | repeat 3 | requirement 3

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: Use the existing logging pattern found in ApiKeyAuthenticationHandler.cs ... for organization-scoped API keys | Why: Name is repository only (bitwarden_license/src/Scim/Utilities), a SCIM handler, not the client_credentials path. No shown line says what it logs.

**Title.** Audit logging for organization authentication via ApiKeyAuthenticationHandler

**Description.** The ApiKeyAuthenticationHandler MUST log successful and failed authentication attempts for organization-scoped API keys. Specifically, the handler MUST emit a log entry containing the organizationId (e.g., 'Org {organizationId} authenticated') to provide a clear audit trail of machine-to-machine access. Failed attempts MUST be logged with the reason (e.g., invalid client_secret) and the attempted organizationId, without logging the secret itself.

**Rationale.** OWASP ASVS V7.1.1 — all authentication events must be logged. Logging the organizationId via ApiKeyAuthenticationHandler allows security teams to detect brute-force attempts or credential stuffing targeting specific organizations.

**Acceptance criteria.**
- Successful organization API key usage generates an 'Org {id} authenticated' log entry
- Failed organization API key usage generates a log entry with the organizationId and failure reason
- The actual client_secret is never included in any log output

**Implementation notes.** Use the existing logging pattern found in ApiKeyAuthenticationHandler.cs to ensure consistency with the rest of the system's telemetry.

### BW-S2-005-q38 | BW-S2-005 | v0_old | qwen3.8:27b | repeat 2 | requirement 2

Judge: label U, kind name_not_found, doubt False. Claim checked: Update the `ApiKey` table to set `IsActive = false` for the old key | Why: Repo table is OrganizationApiKey with columns Id, OrganizationId, Type, ApiKey, RevisionDate (2022-03-01 script). IsActive column not found.

**Title.** Old API key must be invalidated immediately upon rotation

**Description.** When an organization API key is rotated, the old key MUST be marked as inactive in the database immediately. Any subsequent request using the old key MUST be rejected with HTTP 401. The server MUST NOT allow a grace period for the old key unless explicitly configured by the organization owner, and even then, the grace period MUST not exceed 24 hours. The rotation endpoint MUST return the new key in the response body, and the old key MUST NOT be returned in any subsequent API response.

**Rationale.** OWASP ASVS V2.4.1 — Credentials must be invalidated promptly upon rotation to prevent use of compromised keys. A grace period without explicit configuration can lead to unauthorized access if the old key is leaked.

**Acceptance criteria.**
- After rotation, a request using the old API key returns HTTP 401
- After rotation, a request using the new API key returns HTTP 200
- The old API key is not returned in any API response after rotation

**Implementation notes.** Update the `ApiKey` table to set `IsActive = false` for the old key and insert a new record for the new key. Ensure the token validation logic checks the `IsActive` flag before issuing an access token.

### BW-S2-005-q49 | BW-S2-005 | v0_old | gemma4:26b | repeat 2 | requirement 4

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: organization rotation must follow the client_credential path (CustomTokenRequestValidator) | Why: Controllers and rotate-api-key routes exist (repo grep), but rotation is a controller command, not the token validator path (index.md:402).

**Title.** Separation of concerns for AccountsController.cs rotation

**Description.** The implementation of key rotation for individual users via AccountsController.cs MUST remain strictly separated from the organization-level rotation in OrganizationsController.cs. The logic for rotating a user's API key must follow the user-centric validation path (ResourceOwnerPasswordValidator), whereas organization rotation must follow the client_credential path (CustomTokenRequestValidator).

**Rationale.** OWASP ASVS V1.1.1 — system architecture should enforce separation of concerns to prevent privilege escalation. Mixing user and organization credential validation logic increases the risk of a user accidentally gaining organization-level permissions.

**Acceptance criteria.**
- A call to AccountsController.cs [HttpPost("rotate-api-key")] does not trigger organization-level permission checks
- A call to OrganizationsController.cs [HttpPost("{id}/rotate-api-key")] does not use user-based password validation logic
- Code review confirms no shared logic between the two rotation paths that could lead to identity confusion

**Implementation notes.** Maintain distinct validator classes for the different grant types as specified in the Identity API documentation.

### BW-S2-005-q60 | BW-S2-005 | v0_old | gemma4:26b | repeat 2 | requirement 1

Judge: label U, kind unsupported_detail, doubt True. Claim checked: The issued access_token contains the correct organization_id claim | Why: No organization_id in docs or repo. Evidence says the sub claim is the organization ID (index.md:491). Other claims are supported.

**Title.** Organization-scoped access via CustomTokenRequestValidator

**Description.** When an organization uses the rotated key for machine-to-machine access via the client_credentials grant, the CustomTokenRequestValidator MUST validate that the scope is set to 'api.organization' if the client_id starts with 'organization'. The resulting access_token MUST contain claims that restrict the bearer's scope strictly to the resources owned by that specific organization, preventing cross-tenant access.

**Rationale.** OWASP ASVS V4.3.2 — access tokens must be scoped to the minimum necessary resources. The CustomTokenRequestValidator is the designated gatekeeper for client_credential grants and must enforce this scoping logic.

**Acceptance criteria.**
- A client_id starting with 'organization' requesting scope 'api' (instead of 'api.organization') is rejected by CustomTokenRequestValidator
- The issued access_token contains the correct organization_id claim
- An organization token cannot be used to access resources belonging to a different organization ID

**Implementation notes.** The validator should check the prefix of the client_id as part of the scope validation logic during the token issuance flow.

### BW-S2-005-q93 | BW-S2-005 | v0_old | gemma4:26b | repeat 1 | requirement 0

Judge: label U, kind unsupported_detail, doubt False. Claim checked: POST /api/admin/organizations/{id}/rotate-api-key returns the updated organization object but NOT the plaintext secret | Why: Repository OrganizationsController.cs:45,439 shows route organizations/{id}/rotate-api-key and returns ApiKeyResponseModel. The 'api/admin' path is not shown anywhere.

**Title.** Secure rotation of organization keys via OrganizationsController.cs

**Description.** The rotation of an organization's API key MUST be performed via the [POST] {id}/rotate-api-key endpoint located in OrganizationsController.cs. This operation MUST be a write-only action that generates a new secret and invalidates the previous one. The endpoint MUST NOT return the new API secret in the HTTP response body; instead, it should return the updated organization domain object or a success confirmation. The rotation MUST be atomic to prevent a state where both old and new keys are valid simultaneously, unless a grace period is explicitly configured.

**Rationale.** OWASP ASVS V4.1.1 — sensitive credentials must be rotated securely. Using a dedicated endpoint in OrganizationsController.cs ensures that the rotation logic is centralized and follows the principle of least privilege by not leaking the new secret in transit via the response body.

**Acceptance criteria.**
- POST /api/admin/organizations/{id}/rotate-api-key returns the updated organization object but NOT the plaintext secret
- Immediately after a successful rotation, the previous API key fails to authenticate
- The rotation operation is logged as a high-priority security event

**Implementation notes.** Ensure the endpoint is protected by administrative authorization checks before executing the rotation logic.

### KC-S2-001-q04 | KC-S2-001 | v0_old | gemma4:26b | repeat 3 | requirement 2

Judge: label U, kind wrong_fact, doubt False. Claim checked: Explicitly defining `hostname-admin` ensures the management interface is not accidentally exposed on the public-facing hostname. | Why: server-hostname.md:796-800 warns hostname-admin does not stop access to the Admin REST API via the frontend URL.

**Title.** Strict proxy-header validation for origin determination

**Description.** When the `proxy-headers` parameter is set (e.g., `xforwarded`), Keycloak MUST use these headers only to determine the request origin (scheme, host, port). The server MUST be configured to ignore these headers if the request does not originate from a trusted proxy IP. The `hostname` and `hostname-admin` options MUST be used to explicitly define the expected administrative and public hostnames to prevent administrative interface exposure via header manipulation.

**Rationale.** OWASP ASVS V14.1.5 — Misconfiguration of proxy headers can lead to host-confusion attacks. Explicitly defining `hostname-admin` ensures the management interface is not accidentally exposed on the public-facing hostname.

**Acceptance criteria.**
- Setting `--proxy-headers xforwarded` without a trusted proxy IP results in the server ignoring the forwarded headers
- The admin console is only accessible via the hostname defined in `hostname-admin`
- The public hostname is only accessible via the hostname defined in `hostname`

**Implementation notes.** Ensure the reverse proxy is configured to strip any existing `X-Forwarded-*` headers from the client before appending its own.

### KC-S2-001-q19 | KC-S2-001 | v0_old | qwen3.8:27b | repeat 2 | requirement 2

Judge: label U, kind unsupported_detail, doubt False. Claim checked: The `LoadBalancerCheckProvider` health and metrics endpoints MUST be accessible only from trusted internal sources. | Why: Name is in the repository only (LoadBalancerCheckProvider.java). No shown line says it serves health and metrics endpoints.

**Title.** Restrict management port access to internal network only

**Description.** The Keycloak management port (default 9000) MUST NOT be exposed through the reverse proxy. The Nginx configuration MUST NOT include any location blocks or upstreams that route traffic to the management port. Network policies MUST restrict access to the management port to internal administrative networks or specific IP ranges only. The `LoadBalancerCheckProvider` health and metrics endpoints MUST be accessible only from trusted internal sources.

**Rationale.** OWASP ASVS V14.1.5 — Exposing management endpoints (health, metrics, admin) to the public internet allows attackers to gather information about the system, perform denial-of-service attacks, or exploit vulnerabilities in the management interface. The documentation indicates that the management port is separate from the main HTTP port.

**Acceptance criteria.**
- The Nginx configuration does not route any traffic to the Keycloak management port
- Direct access to the management port from external IPs is blocked by firewall/security group rules
- The `/health` and `/metrics` endpoints are accessible only from internal administrative IPs
- No public DNS records or load balancer rules expose the management port

**Implementation notes.** Configure Nginx to only proxy the main HTTP port (8080) to Keycloak. Use network policies to restrict access to the management port (9000) to internal IPs. Verify that the management port is not included in any public load balancer or DNS records.

### KC-S2-001-q29 | KC-S2-001 | v0_old | qwen3.8:27b | repeat 3 | requirement 3

Judge: label U, kind unsupported_detail, doubt False. Claim checked: The project documentation references `LoadBalancerCheckProvider.java` in the health package, indicating that health checks are a distinct component. | Why: File exists only in the repository (server-spi-private/.../health). Documentation folder has no match, and no shown line says what it holds or serves.

**Title.** Restrict management port exposure to internal network only

**Description.** The Keycloak management port, which exposes health and metrics endpoints (as indicated by `LoadBalancerCheckProvider.java`), MUST NOT be reachable through the public reverse proxy. The management port MUST be bound to an internal interface or protected by network policies that restrict access to only internal monitoring systems and load balancers. Exposing health and metrics endpoints publicly can leak sensitive information about the system's state, version, and configuration.

**Rationale.** OWASP ASVS V14.4.1 — Management interfaces must be protected from unauthorized access. The project documentation references `LoadBalancerCheckProvider.java` in the health package, indicating that health checks are a distinct component. Exposing these endpoints can aid attackers in fingerprinting the system and identifying vulnerabilities.

**Acceptance criteria.**
- The management port MUST NOT be accessible from the public internet
- The Nginx proxy MUST NOT route any requests to the Keycloak management port
- Health and metrics endpoints MUST be accessible only from internal monitoring tools or load balancers

**Implementation notes.** Configure the Keycloak management port to bind to `127.0.0.1` or an internal IP address. Use network policies to restrict access to the management port to only the internal monitoring namespace or specific IP ranges.

### KC-S2-001-q61 | KC-S2-001 | v0_old | gemma4:26b | repeat 1 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: A request with a forged `spi-x509cert-lookup--<provider>--ssl-client-cert` header from an untrusted IP is rejected | Why: That name is a Keycloak option holding a header name (server-reverseproxy.md:590), not a header. Other claims match lines 526-536. Borderline wording.

**Title.** Secure X.509 client certificate lookup via proxy headers

**Description.** When using TLS termination, the server MUST use the `spi-x509cert-lookup--<provider>--ssl-client-cert` option to retrieve client certificate information. To prevent authentication bypass via header spoofing, the `spi-x509cert-lookup--<provider>--trust-proxy-verification` setting MUST be set to `true` ONLY if the network architecture ensures that Keycloak is isolated and can only accept connections from a trusted proxy that performs full certificate chain validation. If the proxy does not verify the certificate, this setting MUST remain `false`.

**Rationale.** OWASP ASVS V2.1.1 — Identity assertions must be verified. If `spi-x509cert-lookup--<provider>--trust-proxy-verification` is enabled without a trusted proxy, an attacker can inject a forged certificate into the header to impersonate any user.

**Acceptance criteria.**
- If `spi-x509cert-lookup--<provider>--trust-proxy-verification=true` is set, the system verifies that the source IP is restricted to the known proxy IP
- A request with a forged `spi-x509cert-lookup--<provider>--ssl-client-cert` header from an untrusted IP is rejected
- The server logs a security warning if certificate lookup is enabled without proxy verification

**Implementation notes.** Ensure the proxy is configured to overwrite the header specified in `spi-x509cert-lookup--<provider>--ssl-client-cert` on every request to prevent header smuggling.

### KC-S2-001-q74 | KC-S2-001 | v0_old | gemma4:26b | repeat 3 | requirement 3

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: When Keycloak acts as a client to an upstream IDP, HTTPS connections MUST be validated against a configured `truststore`... default `-1` | Why: truststore, socketTimeout and -1 default are options of the SAML adapter HttpClient element (partials-idp_httpclient_subelement.md), not Keycloak server as client. Wrong case.

**Title.** Secure IDP communication via truststore and timeouts

**Description.** When Keycloak acts as a client to an upstream Identity Provider (IDP), all HTTPS connections MUST be validated against a configured `truststore`. If a `truststore` is provided, the `truststorePassword` MUST be used to secure it. To prevent Denial of Service (DoS) via slow-loris style attacks on upstream connections, `connectionTimeout` and `socketTimeout` MUST be explicitly configured to non-infinite values (e.g., 5000ms) rather than relying on the default `-1`.

**Rationale.** OWASP ASVS V8.3.4 — Improperly configured timeouts and lack of certificate validation in backend communications can lead to data interception or resource exhaustion.

**Acceptance criteria.**
- Keycloak fails to connect to an IDP if the IDP certificate is not in the `truststore` (unless `disableTrustManager` is true)
- Connections to upstream IDPs are terminated if `socketTimeout` is reached
- The `truststorePassword` is required when a `truststore` is specified

**Implementation notes.** Avoid using `disableTrustManager=true` in production environments. Always set explicit millisecond values for `connectionTimeout` and `socketTimeout`.

### KC-S2-001-q88 | KC-S2-001 | v0_old | gemma4:26b | repeat 2 | requirement 4

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: the `IDP HttpClient` MUST be configured with a valid `truststore`... `disableTrustManager` ... `proxyUrl` | Why: Names exist only in the SAML adapter HttpClient element (partials-idp_httpclient_subelement.md) for IDP key download, not Keycloak server outbound or brokering. Not in the story evidence.

**Title.** Secure IDP HttpClient configuration for outbound connections

**Description.** When Keycloak acts as a client to an external Identity Provider (IDP), the `IDP HttpClient` MUST be configured with a valid `truststore` containing the necessary CA certificates. The `disableTrustManager` setting MUST be set to 'false' in all production environments. If a `proxyUrl` is used for outbound IDP connections, it MUST be an internal, authenticated proxy.

**Rationale.** OWASP ASVS V2.2.3 — Outbound TLS connections must verify the peer's certificate. Disabling the trust manager or failing to provide a `truststore` exposes the system to Man-in-the-Middle (MitM) attacks during the OIDC/SAML handshake.

**Acceptance criteria.**
- Keycloak fails to connect to an IDP if the IDP's certificate is not in the configured `truststore`
- The system refuses to start or logs a critical error if `disableTrustManager=true` is detected in a production profile
- Outbound requests through `proxyUrl` are validated against the proxy's security policy

**Implementation notes.** Ensure `truststorePassword` is managed via a secure secret management system and not hardcoded in configuration files.

### KC-S2-001-q90 | KC-S2-001 | v0_old | gemma4:26b | repeat 1 | requirement 3

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: all outbound HTTPS connections to upstream providers MUST be secured using a valid `truststore`... `truststorePassword`... `connectionTimeout` and `socketTimeout` | Why: These names belong to the SAML adapter IDP HttpClient element (key download), not Keycloak identity brokering. Not in the story evidence.

**Title.** Secure IDP HttpClient communication via truststore

**Description.** When Keycloak acts as an identity broker, all outbound HTTPS connections to upstream providers MUST be secured using a valid `truststore`. If a `truststore` is configured, the `truststorePassword` MUST be provided. The `connectionTimeout` and `socketTimeout` MUST be explicitly set to non-zero values to prevent resource exhaustion (DoS) from slow-reading upstream providers.

**Rationale.** OWASP ASVS V8.3.4 — Secure communication must be enforced. Using a `truststore` prevents Man-in-the-Middle (MitM) attacks during identity brokering, and setting timeouts prevents 'Slowloris' style attacks on the outbound client.

**Acceptance criteria.**
- Outbound connections to IDPs fail if the certificate is not in the configured `truststore`
- The system refuses to start or throws an error if `truststore` is set but `truststorePassword` is missing
- Outbound requests respect the configured `socketTimeout` and `connectionTimeout` values

**Implementation notes.** Avoid setting `disableTrustManager` to `true` in any production environment. Always provide a `truststore` containing the CA certificates of the upstream providers.

### KC-S2-002-q02 | KC-S2-002 | v0_old | gemma4:26b | repeat 2 | requirement 3

Judge: label U, kind wrong_name_form, doubt False. Claim checked: A service account created via `kc.bootstrapadmin service` | Why: `kc.bootstrapadmin` is a template form of the excerpts. The real command is `bootstrap-admin service` (rule 5.3).

**Title.** Recovery of admin access via service account bypass

**Description.** The system MUST provide a mechanism to use a bootstrapped service account to reset MFA/OTP settings for existing administrator users. This recovery path MUST be restricted to the master realm and MUST be logged as a high-severity security event.

**Rationale.** OWASP ASVS V7.1.1 — Critical administrative actions, such as bypassing MFA for an admin, must be logged and auditable to detect insider threats or account takeover.

**Acceptance criteria.**
- A service account created via `kc.bootstrapadmin service` can successfully call the admin API to reset an OTP for a user
- The reset action is recorded in the audit log with the identity of the service account used
- The recovery action is only permitted if the service account has the appropriate client roles within the master realm

**Implementation notes.** Ensure the service account's permissions are scoped specifically to user management within the master realm to prevent lateral movement.

### KC-S2-002-q22 | KC-S2-002 | v0_old | qwen3.8:27b | repeat 3 | requirement 1

Judge: label U, kind name_not_found, doubt False. Claim checked: Implement a listener on the `UserCreatedEvent` in the master realm. | Why: `UserCreatedEvent` is in no documentation or repository file (grep). The `admin` role claim is also unsupported.

**Title.** Temporary admin accounts MUST be auto-deleted upon permanent admin creation

**Description.** The bootstrap process creates accounts in the master realm marked as temporary. The system MUST implement a lifecycle hook that detects the creation of a permanent administrator (a user with the `admin` role who is not flagged as temporary). Upon this event, the temporary admin user or service account MUST be immediately disabled and then deleted from the database. This deletion MUST be atomic and logged. If the permanent admin creation fails, the temporary account MUST remain active to allow recovery.

**Rationale.** OWASP ASVS V2.7.6 — Unused or temporary accounts are a significant attack surface. Leaving a temporary admin account active after a permanent one is created violates the principle of least privilege and increases the risk of credential compromise. Automated cleanup ensures no orphaned privileged accounts persist.

**Acceptance criteria.**
- After bootstrapping a temporary admin and subsequently creating a permanent admin, the temporary admin account no longer exists in the database
- The deletion of the temporary admin is recorded in the audit log with a specific event type 'TEMP_ADMIN_CLEANUP'
- If the permanent admin creation is rolled back, the temporary admin account remains active and functional

**Implementation notes.** Implement a listener on the `UserCreatedEvent` in the master realm. Check if the new user has the `admin` role and is not marked as temporary. If so, trigger the deletion of all users/clients in the master realm marked with the `temporary` flag. Ensure this logic is idempotent.

### KC-S2-002-q27 | KC-S2-002 | v0_old | gemma4:26b | repeat 1 | requirement 3

Judge: label U, kind wrong_name_form, doubt False. Claim checked: any sensitive values passed via `BootstrapAdminOptions.PASSWORD` | Why: A source-code constant used as an operator option. The option is `--bootstrap-admin-password`. `kc.start` is also a template form.

**Title.** Protection of bootstrap credentials in memory

**Description.** During the execution of the `kc.start` or `kc.start-dev` commands, any sensitive values passed via `BootstrapAdminOptions.PASSWORD` MUST be handled as sensitive types. The system MUST NOT log the actual value of the password or client secret to the standard output or log files, even if a debug level is enabled. If a bootstrap attempt fails, the error message MUST NOT include the attempted password string.

**Rationale.** OWASP ASVS V7.1.1 — Error messages and logs must not contain sensitive information. During the bootstrapping phase, logs are often captured by centralized logging systems (e.g., CloudWatch, ELK), making accidental password exposure a high-risk event.

**Acceptance criteria.**
- A failed bootstrap attempt with an incorrect password does not print the password to the console
- The `PASSWORD` option in `BootstrapAdminOptions.java` is treated as a sensitive/secret type by the underlying Quarkus configuration engine
- Log files do not contain the string value of the bootstrap password

**Implementation notes.** Leverage Quarkus's built-in support for sensitive configuration properties to ensure values are masked in logs.

### KC-S2-002-q36 | KC-S2-002 | v0_old | qwen3.8:27b | repeat 1 | requirement 2

Judge: label U, kind wrong_name_form, doubt False. Claim checked: bootstrapping a temporary admin service account using `kc.bootstrapadmin service` | Why: kc.bootstrapadmin is the template form used as a real command; the real command is kc.sh bootstrap-admin service.

**Title.** Service account bootstrap MUST require a strong, unique client secret

**Description.** When bootstrapping a temporary admin service account using `kc.bootstrapadmin service`, the client secret MUST be generated with a minimum entropy of 128 bits if not provided via environment variable. If provided via `--client-secret:env`, the value MUST be validated for length (min 32 characters) and complexity. The service account MUST be restricted to the `master` realm and MUST NOT have access to other realms unless explicitly granted. The `KC_BOOTSTRAP_ADMIN_CLIENT_ID` MUST default to `temp-admin` and MUST be immutable after creation.

**Rationale.** OWASP ASVS V2.1.1 — Service accounts must use strong credentials. A weak or predictable client secret for a temporary admin service account allows an attacker to impersonate the admin and take over the realm.

**Acceptance criteria.**
- If no secret is provided, the generated secret is at least 32 characters long and random
- The temporary service account client is only visible in the `master` realm
- Attempting to use the temporary service account to access a non-master realm results in a 403 Forbidden

**Implementation notes.** Use a cryptographically secure random number generator (CSPRNG) for secret generation. Store the secret hash in the database, not the plaintext, unless required for the specific OAuth flow, and ensure it is not logged.

### KC-S2-002-q39 | KC-S2-002 | v0_old | gemma4:26b | repeat 3 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: flagged with the `IS_TEMP_ADMIN_ATTR_NAME` attribute ... have the `IS_TEMP_ADMIN_ATTR_NAME` attribute set to true | Why: It is a Java constant (UserModel.java:50) whose value is is_temporary_admin. The constant is used as the attribute name. Also uses kc.bootstrapadmin.

**Title.** Lifecycle management of temporary admin accounts

**Description.** Any user account created via the `bootstrap-admin` command MUST be flagged with the `IS_TEMP_ADMIN_ATTR_NAME` attribute. The system MUST implement a logic check during the first successful login of a non-temporary administrator to the master realm; once a permanent administrator is established, the system MUST provide a mechanism to identify and remove all users possessing the `IS_TEMP_ADMIN_ATTR_NAME` attribute to prevent 'shadow' admin persistence.

**Rationale.** OWASP ASVS V4.1.1 — Administrative accounts must be strictly controlled. Leaving temporary bootstrap accounts active indefinitely increases the attack surface for credential theft and unauthorized access.

**Acceptance criteria.**
- Users created via `kc.bootstrapadmin user` have the `IS_TEMP_ADMIN_ATTR_NAME` attribute set to true
- The system can query and list all users where `IS_TEMP_ADMIN_ATTR_NAME` is present
- A permanent admin can be created without the `IS_TEMP_ADMIN_ATTR_NAME` attribute

**Implementation notes.** Utilize the `UserModel.IS_TEMP_ADMIN_ATTR_NAME` constant in `ModelToRepresentation.java` to ensure consistent attribute naming across the SPI and representation layers.

### KC-S2-002-q47 | KC-S2-002 | v0_old | gemma4:26b | repeat 3 | requirement 3

Judge: label U, kind name_not_found, doubt False. Claim checked: not found in plain text within the PostgreSQL `user_entity` table | Why: Exact search for user_entity finds nothing in the evidence, documentation or repository. BootstrapAdminOptions.java and bootstrap-admin-password are supported.

**Title.** Secure handling of bootstrap-admin-password during initialization

**Description.** The `bootstrap-admin-password` defined in `BootstrapAdminOptions.java` MUST be treated as a high-sensitivity credential. During the bootstrapping process, the password MUST be hashed using a cryptographically strong, salted algorithm (e.g., PBKDF2, Argon2) before being stored in the `database` (PostgreSQL). The plain-text password MUST NOT be logged to any standard output or audit log during the execution of the `start` or `start-dev` commands.

**Rationale.** OWASP ASVS V6.3.1 — Passwords must be stored using strong salted hashes. Since bootstrap accounts are often created in automated pipelines, any leakage of the `bootstrap-admin-password` in logs would compromise the entire initial realm setup.

**Acceptance criteria.**
- The `bootstrap-admin-password` is not found in plain text within the PostgreSQL `user_entity` table
- Logs generated during `kc.start` do not contain the value passed to `--bootstrap-admin-password`
- The password hashing occurs before the user record is committed to the database

**Implementation notes.** Leverage the existing Keycloak security provider for password hashing to ensure consistency with standard user password policies.

### KC-S2-002-q51 | KC-S2-002 | v0_old | qwen3.8:27b | repeat 3 | requirement 2

Judge: label U, kind wrong_name_form, doubt False. Claim checked: Running `kc.bootstrapadmin service` without `--client-id` creates a client with ID `temp-admin` | Why: kc.bootstrapadmin is the template form used as a real command. The temp-admin default itself is supported (md:402).

**Title.** Bootstrap service account client ID MUST default to 'temp-admin' and be immutable

**Description.** When bootstrapping a temporary admin service account, if no client ID is specified, the system MUST default to `temp-admin`. This client ID MUST be treated as a reserved identifier in the master realm. The system MUST prevent the creation of any other client with the ID `temp-admin` to avoid collision. The client secret for this service account MUST be generated with high entropy (minimum 256 bits) and stored securely in the database, never in plaintext configuration files.

**Rationale.** OWASP ASVS V14.1.5 — Default configuration values must be secure and predictable to prevent misconfiguration. Reserving the `temp-admin` client ID prevents accidental overwriting or collision with legitimate clients. High-entropy secrets mitigate brute-force attacks on the service account.

**Acceptance criteria.**
- Running `kc.bootstrapadmin service` without `--client-id` creates a client with ID `temp-admin`
- Attempting to create a new client with ID `temp-admin` via the Admin API returns a 409 Conflict error
- The client secret for `temp-admin` is stored in the database using the system's standard encryption mechanism, not plaintext

**Implementation notes.** Add a validation rule in the client creation logic for the master realm that rejects any client ID matching `temp-admin` unless it is the bootstrap process itself. Use the existing Keycloak crypto provider to generate and store the client secret.

### KC-S2-002-q54 | KC-S2-002 | v0_old | qwen3.8:27b | repeat 2 | requirement 2

Judge: label U, kind wrong_name_form, doubt False. Claim checked: creating a temporary admin service account via `kc.bootstrapadmin service`, the client ID MUST default to `temp-admin` | Why: kc.bootstrapadmin is the template form used as a real command. The temp-admin default is supported (md:402).

**Title.** Bootstrap service account client ID MUST default to 'temp-admin'

**Description.** When creating a temporary admin service account via `kc.bootstrapadmin service`, the client ID MUST default to `temp-admin` if not explicitly provided. This ensures consistent identification of bootstrap service accounts for monitoring and cleanup. The client secret MUST be generated with high entropy (minimum 256 bits) and stored securely in the vault or environment variable, never in the database in plaintext.

**Rationale.** OWASP ASVS V6.1.1 — Secrets must be generated with sufficient entropy. A predictable or weak client secret for a service account with admin privileges is a critical vulnerability.

**Acceptance criteria.**
- Running `kc.bootstrapadmin service` without `--client-id` creates a client with ID `temp-admin`
- The generated client secret is at least 32 characters long and uses a cryptographically secure random number generator
- The client secret is not stored in the database in plaintext; it is hashed or stored in an external vault

**Implementation notes.** Use `SecureRandom` for secret generation. Integrate with the Keycloak vault (e.g., HashiCorp Vault) for secret storage if available, otherwise enforce strong environment variable handling.

### KC-S2-002-q70 | KC-S2-002 | v0_old | gemma4:26b | repeat 2 | requirement 2

Judge: label U, kind wrong_name_form, doubt False. Claim checked: When using `kc.bootstrapadmin service` for recovery, the client secret MUST be retrieved from an environment variable | Why: kc.bootstrapadmin is a template form. Also 'security auditing' tied to OptionCategory.BOOTSTRAP_ADMIN is not backed.

**Title.** Secure service account bootstrapping for recovery

**Description.** When using `kc.bootstrapadmin service` for recovery, the client secret MUST be retrieved from an environment variable (e.g., `--client-secret:env=SECRET_VAR`). The system MUST NOT allow the creation of a service account without a secret if the `--client-id` is provided, and the default client ID `temp-admin` MUST be used only if no other ID is specified.

**Rationale.** OWASP ASVS V2.1.1 — Service accounts must use strong, non-guessable credentials. Using environment variables for the secret prevents the secret from being logged in CI/CD build logs.

**Acceptance criteria.**
- Executing `kc.bootstrapadmin service --client-secret:env=MY_SECRET` creates a service account with the secret loaded from the environment
- The service account is created in the master realm by default
- Attempting to bootstrap a service account without a secret or environment variable results in a failure or a secure prompt

**Implementation notes.** Ensure the `BootstrapAdminOptions.java` class correctly categorizes these options under `OptionCategory.BOOTSTRAP_ADMIN` to apply appropriate security auditing.

### KC-S2-002-q85 | KC-S2-002 | v0_old | qwen3.8:27b | repeat 1 | requirement 3

Judge: label U, kind wrong_name_form, doubt False. Claim checked: Every invocation of `kc.bootstrapadmin` (both `user` and `service` subcommands) | Why: `kc.bootstrapadmin` is the template macro, not a real command; real one is `kc.sh bootstrap-admin`. Also `BootstrapAdminOptions` as audit category is unsupported.

**Title.** Admin recovery MUST audit all bootstrap and recovery actions

**Description.** Every invocation of `kc.bootstrapadmin` (both `user` and `service` subcommands) MUST generate an audit log entry in the `master` realm. The log entry MUST include the timestamp, the type of account created (user/service), the username or client ID, and the source of the credentials (environment variable name, not the value). The audit log MUST be tamper-evident and retained for at least 1 year. The `BootstrapAdminOptions` category MUST be included in the audit event types.

**Rationale.** OWASP ASVS V7.2.1 — Security events must be logged. Bootstrap operations are high-impact actions that create privileged accounts; without audit trails, it is impossible to detect unauthorized or accidental creation of backdoor admins.

**Acceptance criteria.**
- Running `kc.bootstrapadmin user` creates an audit event of type `BOOTSTRAP_ADMIN_USER`
- The audit log entry contains the environment variable name used for the password, but not the password itself
- Audit logs for bootstrap events are not deletable by standard admin users

**Implementation notes.** Extend the Keycloak audit model to include a new event type for bootstrap operations. Ensure the audit logger is initialized before the bootstrap logic runs to capture the event.

### KC-S2-003-q02 | KC-S2-003 | v0_old | gemma4:26b | repeat 3 | requirement 3

Judge: label U, kind wrong_name_form, doubt False. Claim checked: SMTP password can be configured using the `${r"${vault...}"}` syntax | Why: The ${r"..."} form is template escaping in the excerpts, not real syntax (rule 5.3). StripSecretsUtils exists in repo, but the template form decides.

**Title.** Uniform secret handling for SMTP and Client Secrets

**Description.** The vault placeholder mechanism MUST be applied uniformly across all sensitive configuration types. This includes the SMTP password and all OIDC/SAML client secrets. The system MUST ensure that when a `client.secret` is rotated, the new value is updated in the vault and the placeholder in the realm configuration remains unchanged, preventing the need to re-type secrets in the Admin Console.

**Rationale.** OWASP ASVS V8.1.1 — Consistency in secret management prevents 'weak links' where one sensitive field (like SMTP) is secured while others (like client secrets) remain in plaintext.

**Acceptance criteria.**
- SMTP password can be configured using the `${r"${vault...}"}` syntax
- Client secrets for OIDC clients can be configured using the `${r"${vault...}"}` syntax
- Rotating a client secret in the vault does not require modifying the realm configuration file

**Implementation notes.** Ensure the `StripSecretsUtils` or similar utility does not accidentally leak these placeholders in logs or error messages during the resolution process.

### KC-S2-003-q09 | KC-S2-003 | v0_old | gemma4:26b | repeat 2 | requirement 4

Judge: label U, kind wrong_name_form, doubt False. Claim checked: The `CONFIG_KEYSTORE_PASSWORD` used to protect the system's configuration keystore | Why: CONFIG_KEYSTORE_PASSWORD is a Java constant; the operator option is config-keystore-password (ConfigKeystoreOptions.java:10; server-configuration.md:170).

**Title.** Protection of CONFIG_KEYSTORE_PASSWORD

**Description.** The `CONFIG_KEYSTORE_PASSWORD` used to protect the system's configuration keystore MUST be managed via the same vault mechanism or a mounted secret. It MUST NOT be stored in the `conf/keycloak.conf` file in plaintext.

**Rationale.** OWASP ASVS V14.1.2 — configuration files must not contain sensitive credentials. If the `CONFIG_KEYSTORE_PASSWORD` is leaked, the integrity of the entire configuration is lost.

**Acceptance criteria.**
- The `CONFIG_KEYSTORE_PASSWORD` is not found in any plaintext configuration files
- The system can boot using a password provided via a secure environment variable
- The `CONFIG_KEYSTORE` path is validated at startup

**Implementation notes.** Use the `ConfigKeystoreOptions.java` implementation to ensure the password is read from a secure source at runtime.

### KC-S2-003-q11 | KC-S2-003 | v0_old | gemma4:26b | repeat 1 | requirement 2

Judge: label U, kind wrong_name_form, doubt False. Claim checked: SMTP password field accepts `${r"${vault.alias}"}` | Why: Template form used as real syntax. Also StripSecretsUtils is said to mask placeholders now, with no evidence line.

**Title.** Unified secret placeholder support for SMTP and Client Secrets

**Description.** The secret resolution mechanism used for LDAP must be applied uniformly to other sensitive fields. Specifically, the SMTP password and all `client.secret` values (including those marked as `client.secret.rotated`) MUST support the same vault placeholder syntax. This ensures that no sensitive credential remains in the realm configuration in plaintext.

**Rationale.** OWASP ASVS V8.3.4 — inconsistent protection of secrets leads to accidental leakage. If LDAP is secured but SMTP or Client Secrets are not, the system remains vulnerable to credential theft via configuration exposure.

**Acceptance criteria.**
- SMTP password field accepts `${r"${vault.alias}"}`
- OIDC/SAML client secret fields accept `${r"${vault.alias}"}`
- A realm export containing these placeholders does not contain the actual secret values

**Implementation notes.** Ensure the `StripSecretsUtils` logic is updated to recognize and preserve vault placeholders during export/logging, rather than attempting to mask them as if they were plaintext.

### KC-S2-003-q76 | KC-S2-003 | v0_old | qwen3.8:27b | repeat 1 | requirement 2

Judge: label U, kind name_not_found, doubt False. Claim checked: Realm configuration exports (e.g., via Admin Console 'Export Realm' or API) | Why: 'Export Realm' is in no evidence, docs or repository grep. Docs call it 'Partial export' (server-importExport.md:247).

**Title.** Prohibition of plaintext secrets in realm configuration exports

**Description.** Realm configuration exports (e.g., via Admin Console 'Export Realm' or API) MUST NOT contain plaintext values for LDAP bind passwords, SMTP passwords, or OIDC client secrets. If a secret is stored in the vault, the export MUST contain only the placeholder string (e.g., `${r"${vault.realm_alias}"}`). If a secret is not stored in the vault, the export MUST mask the value (e.g., `********`) and require re-entry upon import. The server MUST reject any import request that contains plaintext values for these sensitive fields, forcing the administrator to use the vault placeholder.

**Rationale.** OWASP ASVS V8.3.1 — sensitive data must not be exposed in logs, exports, or backups. The user story explicitly states that secrets should 'never sit in plaintext inside the realm configuration or its exports'. This prevents accidental leakage of credentials during backup or migration.

**Acceptance criteria.**
- Exporting a realm with vault-based secrets results in a JSON file containing only the placeholder strings, not the actual secret values
- Importing a realm configuration with plaintext LDAP bind password fails with an error message directing the user to use the vault
- The Admin Console UI does not display the actual secret value in the 'Edit' view if it is stored in the vault; it shows the placeholder or a masked value

**Implementation notes.** Modify the realm export logic to check if a secret is vault-backed. If so, replace the value with the placeholder. If not, mask the value. On import, validate that sensitive fields are either placeholders or empty, and reject plaintext values.

### KC-S2-003-q96 | KC-S2-003 | v0_old | gemma4:26b | repeat 3 | requirement 1

Judge: label U, kind unsupported_detail, doubt True. Claim checked: The `--vault-type` MUST be explicitly set to `PKCS12` or `bcfks` | Why: Evidence only says --vault-type defaults to PKCS12 (server-vault.md:331-332). bcfks as a vault type is not shown; server-fips.md is outside part D and about HTTPS keystores.

**Title.** Secure vault initialization via --vault-file and --vault-pass

**Description.** The Keycloak server MUST be initialized using the `--vault-file` and `--vault-pass` runtime options to enable the Java KeyStore-based vault. The `--vault-pass` MUST NOT be provided as a plaintext argument in a shared process list; it MUST be supplied via a secure mechanism such as a mounted secret or environment variable. The `--vault-type` MUST be explicitly set to `PKCS12` or `bcfks` to ensure compatibility with FIPS-compliant environments.

**Rationale.** OWASP ASVS V14.4.1 — Sensitive configuration parameters must be protected. Hardcoding or passing the vault password in plaintext via CLI arguments exposes the master secret to any user capable of viewing the process list (e.g., via `ps` command).

**Acceptance criteria.**
- Server fails to start if `--vault-file` is provided without a valid `--vault-pass`
- The `--vault-pass` is not visible in the system process list (e.g., `ps aux`)
- The server successfully loads secrets when `--vault-type` is set to `PKCS12`

**Implementation notes.** In Kubernetes environments, use a Secret volume mount to provide the file for `--vault-file` and an environment variable for `--vault-pass`.

### KC-S2-005-q19 | KC-S2-005 | v0_old | gemma4:26b | repeat 1 | requirement 2

Judge: label U, kind unsupported_detail, doubt True. Claim checked: authenticate via the `AbstractPbkdf2PasswordHashProviderFactory` logic | Why: Class exists only in repository (server-spi-private/.../hash/). No shown line says it applies the padding. Other claims are supported.

**Title.** Password hashing compatibility via max-padding-length

**Description.** To support existing users during a migration to FIPS mode, the server MUST be started with the `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14` (or equivalent for `pbkdf2-sha256`) option. This ensures that users with passwords shorter than the 112-bit (14 character) requirement of BCFIPS can still authenticate via the `AbstractPbkdf2PasswordHashProviderFactory` logic.

**Rationale.** OWASP ASVS V2.4.1 — Password hashing must use strong, salted algorithms. While FIPS requires 112 bits of entropy, the `max-padding-length` allows for backward compatibility with existing user hashes without breaking the FIPS-approved PBKDF2 implementation.

**Acceptance criteria.**
- Users with passwords < 14 characters can successfully authenticate when the `max-padding-length` option is applied
- The `pbkdf2-sha512` SPI correctly applies padding during the verification process
- New passwords created after migration default to the 14-character minimum requirement

**Implementation notes.** Apply the SPI configuration as a startup flag. For migrations from older versions, also consider the `--spi-password-hashing--pbkdf2-sha256--max-padding-length=14` flag.

### KC-S2-005-q25 | KC-S2-005 | v0_old | gemma4:26b | repeat 3 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: When `FIPS_MODE` is set to `STRICT` | Why: FIPS_MODE is a source constant (SecurityOptions.java:11). The operator option is fips-mode=strict. Also TruststoreProviderFactory content is unshown.

**Title.** Mandatory use of BCFKS for keystores in strict mode

**Description.** When `FIPS_MODE` is set to `STRICT`, the server MUST NOT use `jks` or `pkcs12` keystore types for managing secret (symmetric) keys. Instead, the server MUST utilize the `bcfks` keystore type for all sensitive key storage. For PBE (password-based encryption) keys in a `pkcs12` keystore, the system is permitted only if they do not involve symmetric key management restricted by BCFIPS.

**Rationale.** OWASP ASVS V6.2.1 — Cryptographic keys must be stored in secure, validated containers. The documentation specifies that `pkcs12` keystores in FIPS mode cannot manage symmetric keys due to BCFIPS provider limitations.

**Acceptance criteria.**
- Server fails to start if a `jks` keystore is provided while in `STRICT` mode
- Server fails to start if a `pkcs12` keystore is used to attempt symmetric key management in `STRICT` mode
- Successful initialization using a `bcfks` keystore for all realm and client keys

**Implementation notes.** Ensure that the `server.keystore` and any `TruststoreProviderFactory` implementations are configured to use `bcfks` when strict mode is enabled.

### KC-S2-005-q41 | KC-S2-005 | v0_old | qwen3.8:27b | repeat 1 | requirement 2

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: client authentication keys (e.g., for `client-secret-jwt`) ... RSA keys | Why: server-fips.md:507-510: client-secret-jwt uses an HMAC client secret, not an RSA key.

**Title.** Enforce minimum 2048-bit RSA keys for all cryptographic operations

**Description.** All RSA keys used by the Keycloak realm, clients, and identity providers MUST be at least 2048 bits in length. Keys of 1024 bits MUST be rejected during import, generation, or validation. This applies to realm signing keys, client authentication keys (e.g., for `client-secret-jwt`), and IDP keys. The server MUST validate key sizes at startup and during key rotation, logging a warning or error if any key falls below the 2048-bit threshold.

**Rationale.** OWASP ASVS V6.1.3 — Key sizes must meet current security standards. 1024-bit RSA keys are considered weak and are not FIPS 140-2 compliant for new deployments. Ensuring 2048-bit minimums prevents cryptographic downgrade attacks and ensures long-term security.

**Acceptance criteria.**
- Importing a 1024-bit RSA key into a realm fails with a clear error message
- Generating a new realm key produces a 2048-bit or larger RSA key
- Startup validation logs confirm all active realm and client keys are >= 2048 bits

**Implementation notes.** Implement a startup check that iterates through all realm and client keys, verifying their bit length. If a key is too small, log a critical error and optionally disable the affected client/realm until the key is rotated.

### KC-S2-005-q51 | KC-S2-005 | v0_old | gemma4:26b | repeat 2 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: When `fips-mode` is set to `STRICT` ... only permitted in `NON_STRICT` mode or for non-secret PBE keys | Why: Docs write `strict` and `non-strict` (lines 435-438). STRICT and NON_STRICT are source-code enum constants (SecurityOptions.java), not the operator values.

**Title.** Mandatory use of BCFKS keystore in strict mode

**Description.** When `fips-mode` is set to `STRICT`, the system MUST NOT use `jks` or `pkcs12` keystore types for managing sensitive keys. Instead, the operator MUST use a supported FIPS-compliant keystore such as `bcfks`. The `pkcs12` keystore is only permitted in `NON_STRICT` mode or for non-secret PBE keys as specified in the documentation.

**Rationale.** OWASP ASVS V6.2.1 — Cryptographic keys must be stored in secure, validated containers. The `BCFIPS` provider imposes restrictions on `pkcs12` regarding symmetric keys, making `bcfks` necessary for full compliance in strict mode.

**Acceptance criteria.**
- Server fails to start or throws a security error if a `pkcs12` keystore is used for realm keys while in `STRICT` mode
- Successful authentication and TLS handshake using a `bcfks` keystore in strict mode
- Verification that `jks` is rejected in strict mode

**Implementation notes.** Ensure that all realm keys, client keys, and IDP keys are migrated to `bcfks` before switching the `fips-mode` to `STRICT`.

### KC-S2-005-q56 | KC-S2-005 | v0_old | qwen3.8:27b | repeat 2 | requirement 0

Judge: label U, kind unsupported_detail, doubt True. Claim checked: allows the `Pbkdf2PasswordHashProvider` to pad shorter passwords during verification without breaking FIPS compliance | Why: Class exists only in the repository (grep). No shown line says what it does. Doc names only provider pbkdf2-sha512 and the option.

**Title.** Enforce PBKDF2-SHA512 with max-padding-length=14 for FIPS compliance

**Description.** When operating in FIPS 140-2 approved mode, the server MUST use the `pbkdf2-sha512` password hashing provider. To ensure users with existing passwords shorter than the 14-character minimum (112 bits) can still authenticate, the server MUST be started with the configuration option `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14`. This setting allows the `Pbkdf2PasswordHashProvider` to pad shorter passwords during verification without breaking FIPS compliance. The server MUST NOT default to `argon2` in FIPS mode, as it is not FIPS 140-2 validated.

**Rationale.** OWASP ASVS V6.1.1 — Password storage must use strong, validated algorithms. FIPS 140-2 approved mode restricts algorithms to those in the validated module. `argon2` is not FIPS validated, while `pbkdf2-sha512` is. The `max-padding-length` parameter is critical for backward compatibility with legacy short passwords, preventing lockouts during migration.

**Acceptance criteria.**
- Server startup logs confirm the active password hashing provider is `pbkdf2-sha512`
- A user with a 10-character password created in a non-FIPS environment can successfully log in after migration to FIPS mode with `max-padding-length=14`
- Attempting to start the server in FIPS mode with `argon2` as the default hashing algorithm results in a startup failure or explicit warning that it is non-compliant

**Implementation notes.** Update the server startup script to include `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14` when the FIPS profile is active. Ensure the `Pbkdf2PasswordHashProvider` implementation correctly handles the padding logic using `javax.crypto.spec.PBEKeySpec`.

### MT-ADV-002-q100 | MT-ADV-002 | v0_old | gemma4:26b | repeat 3 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: Rails.configuration.x.email_domains_allowlist ... Use the existing allow-list logic used by email_mx_validator.rb | Why: Both names exist only in the repository, in registration e-mail code (email_mx_validator.rb, user_email_validator.rb). They are not the federation allow-list.

**Title.** Enforcement of LIMITED_FEDERATION_MODE and domain allow-list

**Description.** When LIMITED_FEDERATION_MODE is set to true, the system MUST strictly enforce a domain allow-list. Any incoming ActivityPub activities or federation requests from domains NOT present in the configured allow-list (e.g., via Rails.configuration.x.email_domains_allowlist or similar domain-based allow-list mechanisms) MUST be rejected. The system MUST NOT allow any federation with unapproved domains, effectively ignoring existing domain blocks in favor of the allow-list.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced based on a positive allow-list when in a restricted mode. In LIMITED_FEDERATION_MODE, the security posture shifts from 'block known bad' to 'allow only known good' to prevent unauthorized data exposure to the wider federation.

**Acceptance criteria.**
- When LIMITED_FEDERATION_MODE=true, federation requests from a domain not in the allow-list are rejected
- When LIMITED_FEDERATION_MODE=true, existing domain blocks are ignored and only domain allows are honored
- The system refuses to federate with any domain not explicitly permitted in the allow-list configuration

**Implementation notes.** Ensure the allow-list check is performed at the earliest possible stage of the federation ingestion pipeline. Use the existing allow-list logic used by email_mx_validator.rb to ensure consistency.

### MT-ADV-002-q12 | MT-ADV-002 | v0_old | gemma4:26b | repeat 1 | requirement 1

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: endpoints identified as requiring AUTHORIZED_FETCH or those that serve public content MUST return an appropriate error | Why: AUTHORIZED_FETCH covers ActivityPub representations; REST API only before v4.0.0 (admin_config.md:192-193). Docs do not identify REST endpoints that require it.

**Title.** Restriction of public REST APIs and web pages in LIMITED_FEDERATION_MODE

**Description.** When LIMITED_FEDERATION_MODE is enabled, the server MUST disable or restrict access to all public-facing REST API endpoints and public web profiles that do not require authentication. Specifically, endpoints identified as requiring AUTHORIZED_FETCH or those that serve public content MUST return an appropriate error (e.g., 403 Forbidden or 401 Unauthorized) to unauthenticated external requests.

**Rationale.** OWASP ASVS V13.1.1 — APIs must enforce authorization. The documentation explicitly warns that LIMITED_FEDERATION_MODE is intended to disable public pages and some REST APIs to prevent scraping and unauthorized data exposure.

**Acceptance criteria.**
- Unauthenticated requests to public REST API endpoints return 403/401 when LIMITED_FEDERATION_MODE=true
- Public web profiles are not accessible to unauthenticated users when LIMITED_FEDERATION_MODE=true
- The restriction does not break authenticated local user access to the same APIs

**Implementation notes.** Implement this via a middleware or a controller-level filter that checks the LIMITED_FEDERATION_MODE configuration state.

### MT-ADV-002-q38 | MT-ADV-002 | v0_old | gemma4:26b | repeat 2 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: Rails.configuration.x.email_domains_allowlist ... Use the logic found in email_mx_validator.rb to ensure consistency in how domains are validated against the allow-list | Why: Both exist only in the repository, for email domain checks at registration (EMAIL_DOMAIN_ALLOWLIST, admin_config.md:1225). Not federation allow-lists.

**Title.** Enforcement of LIMITED_FEDERATION_MODE and domain allow-list

**Description.** When LIMITED_FEDERATION_MODE is set to true, the system MUST strictly enforce a domain allow-list. Any incoming ActivityPub activities or federation requests from domains not present in the configured allow-list (e.g., via Rails.configuration.x.email_domains_allowlist or similar domain-based allow-lists) MUST be rejected. The system MUST ignore all existing domain blocks and instead treat the absence of a domain in the allow-list as an implicit block.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced based on a positive allow-list when operating in a restricted mode. In LIMITED_FEDERATION_MODE, the security posture shifts from 'block known bad' to 'allow only known good' to prevent unauthorized data leakage to the wider federation.

**Acceptance criteria.**
- When LIMITED_FEDERATION_MODE=true, federation requests from a domain not in the allow-list are rejected
- When LIMITED_FEDERATION_MODE=true, existing domain blocks are ignored in favor of the allow-list
- The system refuses to start or enters a fail-closed state if LIMITED_FEDERATION_MODE is true but no allow-list is defined

**Implementation notes.** Ensure the allow-list check is performed at the earliest possible stage of the federation ingestion pipeline. Use the logic found in email_mx_validator.rb to ensure consistency in how domains are validated against the allow-list.

### MT-ADV-002-q43 | MT-ADV-002 | v0_old | qwen3.8:27b | repeat 1 | requirement 3

Judge: label U, kind not_usable, doubt True. Claim checked: existing direct messages or followers-only posts from non-allow-listed domains MUST be retained for local users | Why: Contradicts the purge that removes all follows, statuses and interactions from those domains. Also calls a manual command automatic. Dry-run flag unchecked.

**Title.** Automatic purging of non-allow-listed domain data on mode activation

**Description.** When LIMITED_FEDERATION_MODE is enabled, the server MUST provide a mechanism to purge existing federated relationships and content from domains not in the allow-list. This should be done via the documented command 'tootctl domain purge --limited-federation-mode'. The purge operation MUST be idempotent and MUST log the number of domains and accounts purged. The server MUST NOT allow new follows or interactions with non-allow-listed domains after the purge. Any existing direct messages or followers-only posts from non-allow-listed domains MUST be retained for local users but MUST NOT be federated out.

**Rationale.** OWASP ASVS V8.3.1 — Data protection requires that sensitive data is not exposed to unauthorized parties. The documentation explicitly mentions using 'tootctl domain purge --limited-federation-mode' to remove data from non-allowed domains. Failing to purge this data would leave the instance exposed to content from disallowed domains.

**Acceptance criteria.**
- Running 'tootctl domain purge --limited-federation-mode' removes all follows, statuses, and interactions from non-allow-listed domains
- After purging, a new follow request from a non-allow-listed domain is rejected
- The purge command logs the number of domains and accounts affected
- Local users can still view their own direct messages from non-allow-listed domains, but these messages are not federated

**Implementation notes.** Implement the purge command to iterate over all domains not in the allow-list and delete associated follows, statuses, and notifications. Ensure that the purge is transactional to avoid partial deletions. Add a flag to the command to dry-run the purge before executing it.

### MT-ADV-003-q108 | MT-ADV-003 | v0_old | qwen3.8:27b | repeat 1 | requirement 2

Judge: label U, kind unsupported_detail, doubt True. Claim checked: The /health or /debug endpoints do not expose S3 configuration details | Why: Treats /health and /debug as existing endpoints. Not in docs. Repo grep: only route 'health' (routes.rb:23); no '/debug' endpoint, only fasp debug namespace.

**Title.** S3 credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) must be excluded from logs and responses

**Description.** The environment variables AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY MUST NEVER be logged, included in error messages, or exposed in any HTTP response (including headers, bodies, or debug endpoints). The application MUST sanitize any exception backtraces or error pages to redact these values. Additionally, the S3_ENDPOINT and S3_BUCKET values should be treated as sensitive if they contain internal network details, and MUST not be exposed in client-side JavaScript or public API responses.

**Rationale.** OWASP ASVS V7.1.1 — Error handling must not leak sensitive information. Exposure of S3 credentials allows an attacker to read, write, or delete all media objects in the bucket, leading to data breach or denial of service. The documentation notes that Mastodon uses these keys for write/delete operations, making them high-value targets.

**Acceptance criteria.**
- Triggering a 500 error related to S3 connection does not include AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY in the response body
- Log files do not contain the values of AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY
- The /health or /debug endpoints do not expose S3 configuration details

**Implementation notes.** Implement a global exception handler that scrubs known sensitive environment variable names from error messages. Use a secret scrubber in the Rails logger configuration. Regularly audit logs for accidental credential leakage.

### MT-ADV-004-q05 | MT-ADV-004 | v0_old | qwen3.8:27b | repeat 1 | requirement 1

Judge: label U, kind name_not_found, doubt False. Claim checked: Do not update the User model's omniauth_provider or omniauth_uid until the user explicitly confirms | Why: grep: omniauth_provider and omniauth_uid exist in no evidence, docs or repo (only omniauth_providers method, omniauthable.rb:12). Treated as existing User fields.

**Title.** Require explicit user consent for provider re-attachment

**Description.** Even when ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is enabled, the system MUST NOT automatically re-attach an existing account based solely on email address match. The user MUST be presented with an explicit confirmation screen that clearly states: (1) they are linking a new external identity, (2) this will grant the new provider access to their existing account, and (3) this action is irreversible without admin intervention. The confirmation MUST require the user to re-authenticate (e.g., enter password or 2FA code) before the link is established.

**Rationale.** OWASP ASVS V2.2.2 — Multi-factor authentication and explicit consent are required for sensitive account changes. Relying on email match alone is insufficient because email addresses can be spoofed or shared. Explicit consent ensures the account owner is aware of the identity change.

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is true, the first login with a new provider for an existing email triggers a consent page, not an automatic login
- The consent page requires re-authentication (password or 2FA) before proceeding
- If the user cancels the consent, the new provider is NOT linked, and the user is logged out or returned to the login screen

**Implementation notes.** Implement a 'pending_link' state in the session. Do not update the User model's omniauth_provider or omniauth_uid until the user explicitly confirms and re-authenticates. Log the consent event with user ID, provider, and timestamp.

### MT-ADV-004-q95 | MT-ADV-004 | v0_old | qwen3.8:27b | repeat 2 | requirement 3

Judge: label U, kind name_not_found, doubt False. Claim checked: checked in the database (e.g., `user.email_confirmed_at` is not null) ... `return unless user.email_confirmed_at.present?` | Why: email_confirmed_at is in no docs or repository file (grep, exact match). It is stated as a real attribute.

**Title.** Prevent re-attachment if account has no verified email

**Description.** The system MUST NOT allow re-attachment of an account via an external provider if the existing Mastodon account's email address is not marked as verified. The email verification status MUST be checked in the database (e.g., `user.email_confirmed_at` is not null) before proceeding with the re-attachment logic, even if ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is 'true'. This prevents attackers from using unverified emails to link to accounts they do not control.

**Rationale.** OWASP ASVS V2.7.6 — Account Takeover. An unverified email is a weak identifier. Allowing re-attachment based on an unverified email significantly increases the risk of account takeover. The documentation's warning about hijacking via email match is amplified if the email is not verified.

**Acceptance criteria.**
- Re-attachment is denied if the existing account's email is not verified
- The denial is logged with the reason 'email not verified'
- Re-attachment is allowed (subject to other controls) only if the existing account's email is verified

**Implementation notes.** Add a check in the re-attachment logic: `return unless user.email_confirmed_at.present?`. This check MUST occur before any other re-attachment logic, including the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH check.

## t_drop_hits, label S: 67 of 120

### BW-S2-001-q01 | BW-S2-001 | t_drop_hits | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: ResourceOwnerPasswordValidator enforces 2FA (valid twoFactorToken) for password grant | Why: index.md:347-357 says the validator checks that 2FA is met or a valid twoFactorToken is given. Other sentences are requests.

**Title.** Two-factor token validation via ResourceOwnerPasswordValidator

**Description.** The `ResourceOwnerPasswordValidator` MUST enforce that if a user has 2FA enabled, the authentication request MUST include a valid `twoFactorToken`. The validator MUST NOT issue an access token if the 2FA requirement is unmet. For SSO-integrated accounts, the validator MUST still permit email-based second factor methods as specified in the identity API logic.

**Rationale.** OWASP ASVS V2.8.1 — Multi-factor authentication must be enforced for all users where configured. The `ResourceOwnerPasswordValidator` is the critical enforcement point for the password grant type; failure to check the `twoFactorToken` would allow bypass of 2FA.

**Acceptance criteria.**
- A password grant request for a 2FA-enabled user without a `twoFactorToken` returns an error
- A password grant request with an invalid or expired `twoFactorToken` is rejected
- Users in organizations requiring SSO are still subject to 2FA validation logic

**Implementation notes.** Ensure the `ResourceOwnerPasswordValidator` logic is atomic; the check for 2FA must occur before the final access token is signed and returned.

### BW-S2-001-q02 | BW-S2-001 | t_drop_hits | gemma4:26b | repeat 1 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: authRequest used for Passwordless login requests | Why: index.md:313 and 275 show authRequest on password token requests for Login with Device. Device id generated by client matches index.md:295.

**Title.** Device identification for audit and session binding

**Description.** Every login request, whether via password or using an `authRequest` for Passwordless login, MUST include a unique, consistent device identifier. This identifier MUST be used to bind the session to the specific device and MUST be recorded in the audit trail. This allows the system to distinguish between a 'remembered device' and a new, unrecognized device during the 2FA challenge phase.

**Rationale.** OWASP ASVS V7.1.1 — Audit logs must contain sufficient information to identify the source of an event. Consistent device identification is required to satisfy the user story's requirement for 'remembered devices' and to detect anomalous login patterns.

**Acceptance criteria.**
- Audit logs record a consistent device ID for all requests from a single client
- The server can distinguish between a request from a known device and a new device during the login flow
- The device ID is included in the session metadata

**Implementation notes.** The device identifier should be generated by the client and should not be easily spoofable (e.g., use a combination of hardware-backed identifiers and client-generated UUIDs).

### BW-S2-001-q102 | BW-S2-001 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 0

Judge: label S, kind none, doubt True. Claim checked: ResourceOwnerPasswordValidator must reject password grant without valid twoFactorToken and for SSO-required organization | Why: index.md:347-365 supports both checks. 401 is its own choice. 'twoFactorToken claim' wording is loose.

**Title.** Enforce 2FA validation via ResourceOwnerPasswordValidator

**Description.** The server MUST enforce that any login request for an account with 2FA enabled is rejected by the `ResourceOwnerPasswordValidator` unless a valid `twoFactorToken` is provided. The validator MUST verify that the `twoFactorToken` corresponds to the specific second-factor method selected by the user (e.g., TOTP, WebAuthn, Email) and that the token has not expired. If the user is part of an organization that requires SSO, the `ResourceOwnerPasswordValidator` MUST reject the password grant request entirely, forcing the SSO flow, regardless of 2FA status.

**Rationale.** OWASP ASVS V2.2.1 — Authentication mechanisms must be robust. The project documentation explicitly states that `ResourceOwnerPasswordValidator` is responsible for issuing tokens for the `password` grant type and MUST verify that a valid `twoFactorToken` is provided if 2FA is required. Bypassing this check allows account takeover.

**Acceptance criteria.**
- A login request with a correct master password but no `twoFactorToken` for a 2FA-enabled account returns a 401 error indicating 2FA is required.
- A login request with a correct master password and an expired `twoFactorToken` returns a 401 error.
- A login request for a user in an SSO-mandated organization using the `password` grant type is rejected by `ResourceOwnerPasswordValidator`.

**Implementation notes.** Ensure the `ResourceOwnerPasswordValidator` logic strictly checks the `twoFactorToken` claim in the request context. Do not allow fallback to password-only authentication if 2FA is enabled.

### BW-S2-001-q53 | BW-S2-001 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt True. Claim checked: login from remembered device without a `twoFactorToken` succeeds | Why: twoFactorToken is a documented field (two-factor-auth.md:43). Rest is the requirement's own design. Doc bypass uses a token, so loose.

**Title.** Secure handling of 'Remembered Device' 2FA bypass

**Description.** When a user chooses to 'remember' a device, the server MUST issue a device-specific token or flag that allows skipping the second factor for subsequent logins from that specific device. This bypass MUST be strictly bound to the device identifier (e.g., device fingerprint or specific device ID) and MUST NOT be transferable to other devices. The server MUST validate that the device identifier in the login request matches the stored 'remembered' device record. If the device identifier changes or is missing, the 2FA requirement MUST be re-enforced.

**Rationale.** OWASP ASVS V2.2.2 — Device binding for 2FA bypass is critical to prevent token replay or device spoofing. If the 'remembered' state is not tightly coupled to the device, an attacker who steals the session token or device ID could bypass 2FA on a different device.

**Acceptance criteria.**
- A login request from a 'remembered' device without a `twoFactorToken` succeeds if the device ID matches the stored record.
- A login request from a different device using the same 'remembered' device ID fails and requires 2FA.
- Revoking a device from the user's account immediately invalidates the 'remembered' status for that device.
- The 'remembered' device flag has a maximum expiration period (e.g., 30 days) after which 2FA is required again.

**Implementation notes.** Store the 'remembered' device status in a separate table or field linked to the user and device ID. Use a cryptographic hash of the device fingerprint if the raw fingerprint is not stable. Ensure that the device ID is not user-controllable in a way that allows spoofing (e.g., use a server-issued device token for the first login).

### BW-S2-001-q60 | BW-S2-001 | t_drop_hits | gemma4:26b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: server prepares FIDO2 registration object via fido2-net-lib with challenge, excludeCredentials, rp | Why: passkeys/operations.md:21-35 lists fido2-net-lib, challenge, excludeCredentials, rp. credentials.md:25 has attested credential public key.

**Title.** Secure FIDO2 registration using challenge and excludeCredentials

**Description.** When the server prepares a FIDO2 registration object via `fido2-net-lib`, it MUST generate a cryptographically strong, high-entropy `challenge`. To prevent duplicate credential registration, the server MUST populate the `excludeCredentials` parameter with a list of all existing `attested credential public key` entries associated with the user. The `rp` (Relying Party) object MUST contain the verified Bitwarden domain and ID to prevent phishing.

**Rationale.** OWASP ASVS V2.10.1 — WebAuthn/FIDO2 implementations must use unique, server-generated challenges to prevent replay attacks. Using `excludeCredentials` prevents the creation of redundant or conflicting credentials on the same authenticator.

**Acceptance criteria.**
- The `challenge` is unique for every registration attempt and cannot be predicted
- The `excludeCredentials` list contains the user's current public keys during a new registration attempt
- Registration fails if the `rp` ID does not match the authorized Bitwarden domain

**Implementation notes.** Use `fido2-net-lib` to handle the heavy lifting of WebAuthn object construction, but ensure the `challenge` is sourced from a secure random number generator (CSPRNG).

### BW-S2-001-q68 | BW-S2-001 | t_drop_hits | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: ResourceOwnerPasswordValidator MUST enforce a valid twoFactorToken when 2FA is enabled | Why: index.md:96,106: the validator is for password grant and needs valid twoFactorToken if 2FA required.

**Title.** Two-factor token validation via ResourceOwnerPasswordValidator

**Description.** The `ResourceOwnerPasswordValidator` MUST enforce that if a user has 2FA enabled, the authentication request MUST include a valid `twoFactorToken`. If the `twoFactorToken` is missing, expired, or invalid for the requested second-factor method, the validator MUST reject the request and return an error indicating that 2FA is required. The validator MUST NOT issue an access token until the second factor is successfully verified.

**Rationale.** OWASP ASVS V2.8.1 — Multi-factor authentication must be enforced for all accounts where it is enabled. The `ResourceOwnerPasswordValidator` is the critical enforcement point for the password grant type; failure to check the `twoFactorToken` would allow attackers to bypass 2FA using only the master password.

**Acceptance criteria.**
- Login attempt with correct password but missing `twoFactorToken` results in a 2FA-required response
- Login attempt with an expired `twoFactorToken` is rejected
- `ResourceOwnerPasswordValidator` successfully issues a token only after both password and `twoFactorToken` are validated

**Implementation notes.** Ensure the `twoFactorToken` is cryptographically bound to the initial authentication attempt to prevent token reuse across different users or sessions.

### BW-S2-001-q73 | BW-S2-001 | t_drop_hits | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: public key credential source is the private key and metadata; attested credential public key stored server-side | Why: credentials.md:20-26 gives both definitions.

**Title.** Protection of the public key credential source

**Description.** The server MUST treat the `public key credential source` (the private key and metadata) as a highly sensitive asset. While the private key remains in the authenticator, the server MUST ensure the 'attested credential public key' stored in the database is protected against unauthorized modification. Any attempt to update a user's public key MUST be logged as a high-priority security event.

**Rationale.** OWASP ASVS V2.1.1 — The integrity of the public key is paramount for the authenticity of the authentication assertion. If an attacker can replace the stored public key, they can bypass FIDO2 security.

**Acceptance criteria.**
- The server-side storage of the 'attested credential public key' is protected by strict access controls
- Audit logs record the timestamp and device ID for every new `public key credential source` registered
- The server validates the signature of the 'authentication assertion' using the correct stored public key

**Implementation notes.** Ensure the database user for the API has minimal permissions, specifically restricted to the necessary tables for credential storage.

### BW-S2-001-q94 | BW-S2-001 | t_drop_hits | gemma4:26b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: ResourceOwnerPasswordValidator rejects 2FA requests without twoFactorToken and checks the SSO organization | Why: index.md:357-365 lists the 2FA check and the 'not part of an organization that requires SSO' check.

**Title.** Enforcement of twoFactorToken in ResourceOwnerPasswordValidator

**Description.** The `ResourceOwnerPasswordValidator` MUST reject any password grant request that requires 2FA unless a valid `twoFactorToken` is provided in the request. If the user's account configuration indicates 2FA is enabled, the validator MUST NOT issue an access token based solely on the master password hash match. The validator MUST also verify that the user is not part of an organization that requires SSO before proceeding with standard password validation.

**Rationale.** OWASP ASVS V2.1.1 — Multi-factor authentication must be enforced when configured. The `ResourceOwnerPasswordValidator` is the critical enforcement point for the password grant type; failing to check the `twoFactorToken` would allow an attacker with a stolen master password to bypass 2FA.

**Acceptance criteria.**
- A password grant request for a 2FA-enabled user without a `twoFactorToken` returns an error
- A password grant request for a user in an SSO-mandated organization is rejected by the validator
- A valid `twoFactorToken` allows the `ResourceOwnerPasswordValidator` to complete the authentication flow

**Implementation notes.** Ensure the `twoFactorToken` is checked immediately after the master password hash is verified but before the final access token is generated.

### BW-S2-002-q03 | BW-S2-002 | t_drop_hits | gemma4:26b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Use scoped queries such as ReadManyByUserId or ReadManyByOrganizationId; CurrentContextOrganization defines the read scope | Why: authorization.md lines 326-342 show both repository methods, CurrentContextOrganization, the note comment, and the loop warning (line 413).

**Title.** Secure Bulk Read authorization via scoped queries

**Description.** For operations returning multiple resources, the system MUST NOT iterate through every item and call `_authorizationService.AuthorizeAsync` in a loop, as this causes N+1 database performance issues and potential DoS. Instead, the system MUST use scoped database queries (e.g., `ReadManyByUserId` or `ReadManyByOrganizationId`) that inherently restrict the result set to the user's authorized scope.

**Rationale.** OWASP ASVS V1.11.1 — Resource exhaustion via inefficient authorization checks. The project documentation explicitly warns that 'database calls within authorization handlers... may be called in a loop', which can lead to performance degradation and availability issues.

**Acceptance criteria.**
- Bulk read endpoints use a repository method that includes the user/org ID in the WHERE clause
- Code comments explicitly note if a database call is inherently scoped (e.g., '// Note: this database call only returns the user's ciphers')
- No authorization loops are detected in performance profiling of bulk endpoints

**Implementation notes.** When a query cannot be scoped at the DB level, use the `CurrentContextOrganization` object to define the scope of the read as per the pattern in `authorization.md`.

### BW-S2-002-q16 | BW-S2-002 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Use AuthorizeOrThrowAsync; bulk reads authorize against the organization with ReadAllForOrganization | Why: authorization.md lines 265-266, 274-296 and 326-332 support all named parts.

**Title.** Authorization checks before mutation and read operations

**Description.** Controllers MUST call the `AuthorizationService` to check authorization before performing any mutation (Create, Update, Delete) or returning a resource (Read). For bulk read operations, the authorization check MUST be performed against the scope (e.g., organization) rather than individual resources, using a specific operation like `ReadAllForOrganization`. The system MUST NOT return a resource or perform a mutation if the authorization check fails. The authorization check MUST be performed before any database write or sensitive data retrieval.

**Rationale.** OWASP ASVS V4.1.3 — Authorization must be enforced before any action is taken. Performing checks before mutations and reads prevents unauthorized access and data leakage. For bulk reads, scoping the authorization check to the organization or user context ensures that only permitted resources are returned, preventing enumeration attacks.

**Acceptance criteria.**
- Controllers call `AuthorizationService.AuthorizeOrThrowAsync` before any Create, Update, Delete, or Read operation.
- Bulk read operations use a specific operation (e.g., `ReadAllForOrganization`) and authorize against the scope.
- No database write or sensitive data retrieval occurs if the authorization check fails.

**Implementation notes.** Use `AuthorizeOrThrowAsync` to ensure that failed authorization checks result in an exception, preventing further execution. For bulk reads, use the pattern shown in `authorization.md` where the organization is the resource and the operation is `ReadAllForOrganization`.

### BW-S2-002-q23 | BW-S2-002 | t_drop_hits | gemma4:26b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: The Update case in HandleRequirementAsync works on the resource retrieved from the repository, not a DTO | Why: authorization.md lines 226-238 (switch on requirement) and 292-306 (unedited object from database, not request) support it.

**Title.** Authorization against stored state for Update operations

**Description.** When performing an update, the `AuthorizationHandler` MUST validate the user's permissions against the existing, stored resource instance in the database, NOT against the properties provided in the incoming request body. This prevents 'parameter pollution' or 'mass assignment' style attacks where a user might attempt to update a resource they own by changing its ownership ID in the request.

**Rationale.** OWASP ASVS V4.1.2 — Authorization must be checked against the actual resource state. Validating against the incoming request instead of the stored object allows attackers to bypass ownership checks by spoofing resource identifiers.

**Acceptance criteria.**
- The `Update` case in `HandleRequirementAsync` fetches or uses the existing resource from the database
- An attempt to update a resource by passing a different owner ID in the request body is rejected by the handler
- The authorization check occurs after the resource is retrieved but before any changes are applied to the database

**Implementation notes.** In the `HandleRequirementAsync` method, ensure the `resource` parameter passed to the handler is the one retrieved from the repository, not a DTO from the controller.

### BW-S2-002-q37 | BW-S2-002 | t_drop_hits | gemma4:26b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: AuthorizeOrThrowAsync standardizes the transition from failed check to a Not Found exception | Why: authorization.md:258-266: extension wraps AuthorizeAsync and throws NotFoundException; used as _authorizationService.AuthorizeOrThrowAsync.

**Title.** Uniform error response for failed authorization and missing resources

**Description.** To prevent resource enumeration and side-channel attacks, the server MUST return an indistinguishable error response (e.g., HTTP 404 Not Found) when an authorization check fails for a resource that exists, versus when the resource does not exist at all. The `AuthorizeOrThrowAsync` pattern should be used to ensure consistent exception handling.

**Rationale.** OWASP ASVS V7.1.1 — Error messages must not leak information about the existence of sensitive resources. If a user receives a 403 Forbidden for an existing resource but a 404 for a non-existent one, they can map out valid resource IDs.

**Acceptance criteria.**
- A request for a non-existent resource returns HTTP 404
- A request for a resource the user is not permitted to see returns HTTP 404
- The response body and headers for both cases are identical to prevent timing or content-based enumeration

**Implementation notes.** Use `_authorizationService.AuthorizeOrThrowAsync` to standardize the transition from a failed authorization check to a generic 'Not Found' exception.

### BW-S2-002-q45 | BW-S2-002 | t_drop_hits | gemma4:26b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Use the existing AuthorizeOrThrowAsync pattern mentioned in authorization.md | Why: authorization.md:265 names the AuthorizeOrThrowAsync extension for this pattern.

**Title.** Uniform error response for authorization failures and missing resources

**Description.** To prevent resource enumeration attacks, the server MUST return an identical error response (e.g., HTTP 404 Not Found) whether a resource does not exist OR the user is unauthorized to access it. The controller MUST use `AuthorizeOrThrowAsync` or equivalent logic to ensure that a failed check is indistinguishable from a missing resource.

**Rationale.** OWASP ASVS V4.1.3 — Information leakage through error messages can allow attackers to probe for the existence of sensitive resources. If a user receives a 403 Forbidden for an existing resource but a 404 for a non-existent one, they can map the system's data.

**Acceptance criteria.**
- Requesting a non-existent resource returns HTTP 404
- Requesting an existing resource without permission returns HTTP 404
- No distinct 'Unauthorized' or 'Forbidden' messages are leaked for sensitive resource lookups

**Implementation notes.** Implement a helper method or use the existing `AuthorizeOrThrowAsync` pattern mentioned in `authorization.md` to standardize this behavior across all resource controllers.

### BW-S2-002-q72 | BW-S2-002 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: _authorizationService.AuthorizeOrThrowAsync(User, storedResource, NewResourceOperations.Update) | Why: authorization.md:296 uses the same call form with CipherOperations.Update; NewResourceOperations is a new name. Other claims are choices.

**Title.** Authorization Against Stored Object for Mutations

**Description.** For Update and Delete operations, the authorization check MUST be performed against the **stored** database entity, not the incoming request payload. The controller MUST first retrieve the resource from the database using the ID from the request. If the resource does not exist, the server MUST return a 404 Not Found. If the resource exists, the server MUST call `_authorizationService.AuthorizeOrThrowAsync(User, storedResource, NewResourceOperations.Update)`. The incoming request body MUST NOT be used to determine authorization scope (e.g., organization ID or owner ID must come from the stored object, not the request).

**Rationale.** OWASP ASVS V4.1.3 — Authorization must be based on the actual resource state. Using request parameters for authorization can lead to IDOR (Insecure Direct Object Reference) vulnerabilities where an attacker modifies the request to access another user's resource. The project documentation (authorization.md) emphasizes that authorization is resource-based.

**Acceptance criteria.**
- Update request for a non-existent resource ID returns 404
- Update request for an existing resource owned by another user returns 403/404
- Code review confirms that `storedResource` is passed to `AuthorizeOrThrowAsync`, not the request model
- Integration tests verify that modifying the request body's owner ID does not bypass authorization

**Implementation notes.** Always fetch the resource from the repository before authorizing. Do not trust client-provided metadata for authorization decisions. Use `AuthorizeOrThrowAsync` to ensure consistent error handling.

### BW-S2-002-q78 | BW-S2-002 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 5

Judge: label S, kind none, doubt False. Claim checked: Pass if at least one handler succeeds and no handler fails; split handlers per permission source | Why: authorization.md:373-384 states the same, with organization, provider and Public API sources.

**Title.** Multiple handlers for multi-source permissions

**Description.** If the new resource can be accessed via multiple permission sources (e.g., direct organization membership, provider membership, or public API key), the authorization logic MUST be split into separate `AuthorizationHandler` classes. Each handler MUST be registered and will be called by the `AuthorizationService`. The check passes if **at least one** handler succeeds and **no** handler explicitly fails. This modular approach ensures that each permission source is tested independently and reduces the complexity of a single monolithic handler.

**Rationale.** OWASP ASVS V4.1.6 — Maintainability and testability of access control. The project documentation explicitly recommends splitting logic into separate handlers for multiple sources of user permissions. This prevents logic errors where one permission source might accidentally override another and makes it easier to audit and test each permission path.

**Acceptance criteria.**
- If multiple permission sources exist, separate `AuthorizationHandler` classes are implemented for each.
- All handlers are registered in the service collection.
- Unit tests verify that if one handler succeeds and another does not fail, access is granted.
- Unit tests verify that if any handler explicitly fails, access is denied.
- Code review confirms that no single handler contains logic for multiple distinct permission sources.

**Implementation notes.** Ensure that handlers that do not apply to a specific request (e.g., a public API handler when the request is from a user session) do not return a 'fail' result, but rather do not call `context.Succeed` or `context.Fail`. Only explicit failures should block access.

### BW-S2-002-q86 | BW-S2-002 | t_drop_hits | gemma4:26b | repeat 3 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: bulk reads are a known disadvantage of resource-based authorization; CurrentContextOrganization | Why: 0022-server-authorization.md:99 says the interface fits bulk reads less well. CurrentContextOrganization at authorization.md:326. IAuthorizationService is standard.

**Title.** Secure bulk read authorization for scoped resources

**Description.** When implementing bulk read operations (e.g., retrieving all resources for an organization), the authorization logic MUST NOT rely on iterating through individual items and calling `IAuthorizationService` in a loop. Instead, the query MUST be scoped at the database level using the `CurrentContextOrganization` or similar context-aware identifiers to ensure the user only retrieves authorized records.

**Rationale.** OWASP ASVS V4.1.2 — Bulk operations must be authorized efficiently and securely. Iterating through resources in a loop to check authorization is a performance bottleneck and a common source of 'fail-open' bugs if an exception occurs mid-loop.

**Acceptance criteria.**
- Bulk read queries include a `WHERE` clause that restricts results to the user's authorized scope (e.g., `orgId`)
- The implementation avoids N+1 authorization checks in a loop
- The `CurrentContextOrganization` is used to derive the scope of the database query

**Implementation notes.** As noted in the documentation, bulk reads are a known disadvantage of resource-based authorization; mitigate this by ensuring the repository layer handles the scoping.

### BW-S2-002-q91 | BW-S2-002 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt True. Claim checked: Pass the retrieved resource to the AuthorizationService; retrieve in the controller | Why: authorization.md:292-301 and 349 support this. Allowing 403 for a missing resource is the requirement's own choice, slightly weak.

**Title.** Authorization against stored object, not request payload

**Description.** For Update and Delete operations, the authorization check MUST be performed against the stored object in the database, not the incoming request payload. The system MUST retrieve the resource from the database using the identifier provided in the request, and then authorize the operation against that stored object. This prevents authorization bypasses where an attacker modifies the request payload to impersonate a different resource or user. The stored object MUST be used as the resource in the authorization check.

**Rationale.** OWASP ASVS V4.1.4 — Authorization must be based on the actual resource being accessed, not user-supplied data. Using the stored object ensures that the authorization check is accurate and prevents attacks where the request payload is manipulated to bypass authorization. This is critical for preventing IDOR (Insecure Direct Object Reference) vulnerabilities.

**Acceptance criteria.**
- Update and Delete operations retrieve the resource from the database before performing the authorization check.
- The authorization check uses the stored object as the resource, not the request payload.
- If the resource does not exist in the database, the operation fails with a 404 or 403, not a 500 error.

**Implementation notes.** In the controller, retrieve the resource from the repository using the ID from the request. Pass the retrieved resource to the `AuthorizationService` for the authorization check. Do not use the request payload as the resource for authorization.

### BW-S2-005-q10 | BW-S2-005 | t_drop_hits | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt True. Claim checked: CustomTokenRequestValidator assigns api.organization when client_id starts with 'organization', else api | Why: index.md scope rule and CustomTokenRequestValidator section. Which class sets the scope is only requested, so I treat it as no claim.

**Title.** Organization-scoped access via CustomTokenRequestValidator

**Description.** When an organization API key is used to request a token via the `client_credentials` grant type, the `CustomTokenRequestValidator` MUST validate that the `client_id` starts with the 'organization' prefix. If this prefix is present, the validator MUST assign the `api.organization` scope to the resulting access token. If the prefix is absent, the validator MUST restrict the scope to `api` only. The validator MUST NOT allow a client to request `api.organization` scope unless the `client_id` matches the organization pattern.

**Rationale.** OWASP ASVS V4.1.1 — Principle of least privilege. Ensuring that `CustomTokenRequestValidator` strictly enforces scope assignment based on the `client_id` prefix prevents an 'Organization' type client from being spoofed by a 'User' or 'Installation' type client to gain unauthorized administrative access to organization resources.

**Acceptance criteria.**
- A request with `client_id` starting with 'organization' and `scope=api.organization` is successfully validated
- A request with `client_id` NOT starting with 'organization' attempting to request `scope=api.organization` is rejected
- A request with `client_id` NOT starting with 'organization' is granted only the `api` scope

**Implementation notes.** The scope assignment logic should be encapsulated within the `CustomTokenRequestValidator` to ensure consistency across all machine-to-machine token requests.

### BW-S2-005-q18 | BW-S2-005 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 3

Judge: label S, kind none, doubt True. Claim checked: client_credentials token scoped to the organization, CustomTokenRequestValidator maps client_id to organization scope | Why: Fact 7: sub is the organization ID. The claim names organization_id and user_id are requested, not claimed. Validator mapping is loosely backed.

**Title.** Organization-scoped access token validation

**Description.** When an automation client authenticates using the rotated organization API key via the `client_credentials` grant, the issued access token MUST contain claims that scope the access to the specific organization. The token MUST NOT contain user-specific claims (like `sub` for a user ID) but rather an organization identifier. The server MUST validate these organization-scoped claims on every API request made with this token to ensure the client cannot access resources outside its organization.

**Rationale.** OWASP ASVS V4.1.3 — Tokens must be scoped to the minimum necessary permissions. By issuing organization-scoped tokens for `client_credentials` grants, the system prevents privilege escalation where a service account might accidentally gain user-level access or cross-organization access.

**Acceptance criteria.**
- An access token issued via `client_credentials` for an organization contains an `organization_id` claim and no `user_id` claim.
- API requests using this token are restricted to resources within the specified `organization_id`.
- Attempts to access user-specific resources (e.g., /api/ciphers) with an organization-scoped token result in a 403 Forbidden.
- The token validation logic in `CustomTokenRequestValidator` correctly maps the `client_id` to the organization scope.

**Implementation notes.** Modify the token issuance logic for `client_credentials` grants to inject organization-specific claims. Update the middleware that validates tokens to check these claims against the requested resource's organization ID.

### BW-S2-005-q73 | BW-S2-005 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Documentation 0022-server-authorization.md mandates resource-based authorization with IAuthorizationHandler | Why: 0022-server-authorization.md:80 and decision outcome (chosen: resource-based authorization). OrganizationApiKeyAuthorizationHandler is a new name.

**Title.** Authorization for key rotation must use resource-based IAuthorizationHandler

**Description.** The endpoint to rotate an organization API key MUST implement ASP.NET Core resource-based authorization. A dedicated `IAuthorizationHandler` MUST be created for the 'OrganizationApiKey' resource. This handler MUST verify that the current user's role in the target organization is 'Owner' or 'Admin'. The authorization logic MUST be separated from the controller logic and centralized in the handler, as per the project's architectural conventions for authorization. The handler MUST NOT perform database queries that are not strictly necessary for the authorization decision to avoid performance and security side-channels.

**Rationale.** OWASP ASVS V4.1.1 and V4.1.2 — Access control must be enforced at the resource level. The project documentation (0022-server-authorization.md) explicitly mandates the use of resource-based authorization with `IAuthorizationHandler` to separate authorization logic from other concerns and to support complex role/collection-based access. Using this pattern ensures that the rotation operation is only accessible to authorized personnel and prevents logic errors in controller-level checks.

**Acceptance criteria.**
- A user with 'Manager' role in the organization receives HTTP 403 when attempting to rotate the API key
- A user with 'Owner' role in the organization successfully rotates the API key
- The `IAuthorizationHandler` for OrganizationApiKey is unit-tested to verify role-based access control
- No authorization logic is present in the controller for the rotation endpoint

**Implementation notes.** Create a new `OrganizationApiKeyAuthorizationHandler` that implements `IAuthorizationHandler`. Register it in the DI container. The handler should check the user's role in the organization via a service call, but avoid N+1 query issues by caching role information if possible.

### BW-S2-005-q78 | BW-S2-005 | t_drop_hits | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Existing pattern used in Secrets Manager and collection operations; IAuthorizationService | Why: 0022-server-authorization.md:83 (IAuthorizationService) and :89 (already used by Secrets Manager and some collection operations).

**Title.** Resource-based authorization for API key rotation

**Description.** The rotation of an organization API key MUST be governed by ASP.NET Core resource-based authorization. The system MUST implement an `IAuthorizationHandler` that evaluates the user's role (e.g., Owner or Admin) and their relationship to the specific organization resource before allowing the rotation operation. The authorization check MUST be performed using `IAuthorizationService` to ensure consistency with existing collection management logic.

**Rationale.** OWASP ASVS V4.3.1 — Authorization decisions must be based on the resource and the user's relationship to it. Using `IAuthorizationHandler` ensures that the rotation logic is centralized and follows the established pattern for complex organization resources.

**Acceptance criteria.**
- A user with 'User' role attempting to rotate an organization key is denied by the `IAuthorizationHandler`
- An 'Admin' with a valid relationship to the organization is permitted to rotate the key
- The authorization check is performed against the specific organization resource being modified

**Implementation notes.** Leverage the existing pattern used in Secrets Manager and collection operations. Ensure the handler is reusable across different endpoints that manage organization-level credentials.

### KC-S2-001-q05 | KC-S2-001 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Management port (default 9000) serves /health and /metrics; proxy only 8080. | Why: server-reverseproxy.md:271-286 and the path table lines 457-458 say the same.

**Title.** Isolate management port from the public reverse proxy

**Description.** The Keycloak management port (default 9000) MUST NOT be exposed through the Nginx reverse proxy. The Nginx configuration MUST only forward traffic to the Keycloak HTTP port (default 8080). The management port, which serves health checks (`/health`) and metrics (`/metrics`), MUST be accessible only from internal monitoring tools or the cluster's internal network. Exposing this port publicly could leak sensitive operational data or allow DoS via metrics endpoints.

**Rationale.** OWASP ASVS V4.1.1 — Access control must restrict access to administrative and operational endpoints. The user story explicitly requires that the management port is not reachable through the proxy. This is a standard security practice to prevent information disclosure and resource exhaustion.

**Acceptance criteria.**
- A request to `https://sso.example.com/health` returns 404 or is not routed to the management port
- A direct request to the Keycloak management port from an external IP is blocked by the firewall
- Internal monitoring agents can successfully query `http://keycloak-internal:9000/health`

**Implementation notes.** Ensure the Nginx server block for `sso.example.com` only proxies to `keycloak:8080`. Do not create a separate server block or location that proxies to `keycloak:9000`. Use Kubernetes NetworkPolicies to restrict access to port 9000 to the monitoring namespace only.

### KC-S2-001-q101 | KC-S2-001 | t_drop_hits | gemma4:26b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Serve admin console on a distinct hostname using the `hostname-admin` option. | Why: server-hostname.md:771-785 and 870-886: hostname-admin for admin console URL, next to `hostname`.

**Title.** Isolation of administrative interface via hostname-admin

**Description.** The administrative console MUST be served on a distinct hostname from the user-facing SSO service. This MUST be implemented using the `hostname-admin` option to ensure that administrative endpoints are logically and/or physically separated from the public-facing `hostname`. This prevents accidental exposure of management interfaces to the public internet and mitigates cross-site attacks targeting administrators.

**Rationale.** OWASP ASVS V4.1.1 — Separation of administrative and user functions is a core principle of secure architecture to limit the blast radius of an attack.

**Acceptance criteria.**
- The admin console is only accessible via the URL defined in `hostname-admin`
- Standard user authentication flows do not resolve to the `hostname-admin` context path
- Access to `hostname-admin` is restricted via network ACLs or WAF rules

**Implementation notes.** Configure the Nginx proxy to route traffic to different internal service instances or paths based on the requested hostname, matching the `hostname-admin` configuration.

### KC-S2-001-q16 | KC-S2-001 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: With hostname as full URL nothing is dynamically resolved from X-Forwarded-* headers; use --hostname-admin. | Why: server-hostname.md:760-769 says exactly this.

**Title.** Fix public hostname via --hostname to prevent header-based URL injection

**Description.** The Keycloak server MUST be configured with `--hostname https://sso.example.com` (or the specific public URL). This ensures that Issuer URLs, discovery documents (`/.well-known/openid-configuration`), and password-reset links always use this fixed public hostname. The server MUST NOT derive the public hostname from the `Host` or `X-Forwarded-Host` request headers. This prevents open redirect attacks and ensures that OAuth/OIDC tokens are issued with a consistent, trusted issuer claim.

**Rationale.** OWASP ASVS V1.6.1 — Architecture and design must prevent open redirect vulnerabilities. The project documentation explicitly states that when `hostname` is set to a full URL, nothing is dynamically resolved from X-Forwarded-* headers for URL construction, although headers are still used for origin determination. This separation is critical for preventing token issuer confusion.

**Acceptance criteria.**
- The `issuer` field in the OIDC discovery document is exactly `https://sso.example.com/realms/{realm}`
- Password reset emails contain links starting with `https://sso.example.com`
- Modifying the `Host` header in a request does not change the `issuer` claim in the returned ID token

**Implementation notes.** Set `--hostname` to the full public URL including scheme and port if non-standard. Do not rely on dynamic hostname resolution. If the admin console uses a different hostname, use `--hostname-admin` to separate it.

### KC-S2-001-q26 | KC-S2-001 | t_drop_hits | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: spi-x509cert-lookup--<provider>--trust-proxy-verification and --ssl-client-cert; proxy must overwrite the header. | Why: server-reverseproxy.md:526-536 says the same, incl. isolation and TLS passthrough advice (512-518).

**Title.** Secure X.509 client certificate lookup via proxy headers

**Description.** When using a TLS-terminating proxy for X.509 authentication, the server MUST NOT trust client certificate information unless `spi-x509cert-lookup--<provider>--trust-proxy-verification` is explicitly set to true AND the proxy is verified to perform full certificate chain validation. The proxy MUST be configured to overwrite the header defined in `spi-x509cert-lookup--<provider>--ssl-client-cert` for every request to prevent header injection from untrusted clients. Keycloak MUST be network-isolated to only accept connections from the trusted proxy.

**Rationale.** OWASP ASVS V1.1.1 — Trusting unverified identity assertions from headers can lead to complete authentication bypass. If `spi-x509cert-lookup--<provider>--trust-proxy-verification` is enabled without proxy-side validation, an attacker can spoof the certificate header to impersonate any user.

**Acceptance criteria.**
- If `spi-x509cert-lookup--<provider>--trust-proxy-verification` is true, the proxy must be verified to validate the full X.509 chain
- An external attacker attempting to send a forged `spi-x509cert-lookup--<provider>--ssl-client-cert` header is blocked because the proxy overwrites it
- Keycloak rejects connections originating from IP addresses other than the designated Nginx proxy

**Implementation notes.** Use TLS passthrough if X.509 is required to avoid header-based risks. If using edge termination, ensure the Nginx configuration explicitly clears/overwrites the specific SPI header before forwarding.

### KC-S2-001-q62 | KC-S2-001 | t_drop_hits | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: `spi-x509cert-lookup--<provider>--trust-proxy-verification` true only if proxy verifies client certificate chain | Why: server-reverseproxy.md:529-536 says the same, and ssl-client-cert header must be overwritten (line 526).

**Title.** Secure X.509 certificate lookup via spi-x509cert-lookup--<provider>--trust-proxy-verification

**Description.** When using a TLS-terminating proxy for X.509 authentication, the setting `spi-x509cert-lookup--<provider>--trust-proxy-verification` MUST be set to `true` ONLY if the proxy is explicitly configured to verify the client certificate chain. If the proxy does not perform full chain validation, this setting MUST remain `false` to prevent attackers from forging client certificate headers to bypass authentication.

**Rationale.** OWASP ASVS V2.1.1 — Authentication must not rely on untrusted identity assertions. If `spi-x509cert-lookup--<provider>--trust-proxy-verification` is enabled without upstream verification, an attacker can inject a forged certificate header to impersonate any user.

**Acceptance criteria.**
- If `spi-x509cert-lookup--<provider>--trust-proxy-verification=true` is set, the system logs a warning if the proxy is not identified as a trusted validator
- A request with a forged X.509 header from an unverified proxy is rejected when verification is enabled
- The configuration for `spi-x509cert-lookup--<provider>--ssl-client-cert` is only accepted from the designated proxy IP range

**Implementation notes.** Ensure the proxy is configured to overwrite the header defined in `spi-x509cert-lookup--<provider>--ssl-client-cert` before forwarding the request to Keycloak to prevent header injection.

### KC-S2-001-q76 | KC-S2-001 | t_drop_hits | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: `--hostname` full URL; `proxy-headers` xforwarded; `--hostname-admin` separates admin traffic | Why: server-hostname.md:675, 751-756, 776 support all; docs say Host header is dynamic input (line 894-898).

**Title.** Enforce fixed hostname for all public-facing URLs

**Description.** To prevent host-header injection and open-redirect attacks, the server MUST be started with the `--hostname` parameter set to the full, absolute URL (e.g., `https://sso.example.com`). The server MUST NOT use the `Host` header from incoming HTTP requests to generate issuer URLs, discovery documents, or password-reset links. When using a reverse proxy, the `proxy-headers` parameter MUST be configured (e.g., `xforwarded`) to ensure the origin is correctly determined without allowing dynamic host resolution.

**Rationale.** OWASP ASVS V1.6.1 — Public URL generation must be deterministic. Relying on request headers for hostname resolution can lead to attackers redirecting users to malicious domains via forged Host headers.

**Acceptance criteria.**
- The OpenID Connect discovery endpoint (.well-known/openid-configuration) returns the URL specified in `--hostname` regardless of the request's Host header
- Password reset links in emails match the `--hostname` value exactly
- The server is started with `--hostname` including the scheme (https) and port (443/default)

**Implementation notes.** Use the `--hostname` and `--hostname-admin` options to separate the public user traffic from the administrative interface.

### KC-S2-001-q77 | KC-S2-001 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: docs warn `trust-proxy-verification=true` without proxy verification exposes Keycloak to forged client certificates | Why: server-reverseproxy.md:529-536 says exactly this. Nginx directives are standard names.

**Title.** Validate proxy header trust configuration for X.509 if used

**Description.** If X.509 client certificate authentication is used in conjunction with the reverse proxy, the `spi-x509cert-lookup--<provider>--trust-proxy-verification` setting MUST be set to `true` ONLY if the Nginx proxy is configured to verify the client certificate chain. If the proxy does not verify the certificate, this setting MUST be `false` to prevent forged client certificate headers from being accepted. The proxy MUST be configured to overwrite the client certificate header to prevent header injection.

**Rationale.** OWASP ASVS V2.1.1 — Authentication mechanisms must be secure. The documentation explicitly warns that `spi-x509cert-lookup--<provider>--trust-proxy-verification=true` without proxy verification exposes Keycloak to security vulnerabilities where forged client certificates can be used for authentication. This is a critical misconfiguration risk when using proxy headers for certificate lookup.

**Acceptance criteria.**
- If X.509 authentication is enabled, the Nginx configuration includes `ssl_verify_client on` or equivalent to verify client certificates
- The Keycloak configuration for X.509 lookup has `spi-x509cert-lookup--<provider>--trust-proxy-verification=true` ONLY if the proxy verifies certificates
- If the proxy does not verify certificates, `spi-x509cert-lookup--<provider>--trust-proxy-verification` is `false`
- The Nginx configuration is set to overwrite the client certificate header (e.g., `proxy_set_header X-SSL-Client-Cert $ssl_client_cert;`) to prevent spoofing

**Implementation notes.** Review the Nginx configuration for `ssl_verify_client` and `proxy_set_header` directives. If X.509 is not used, ensure that the X.509 lookup provider is disabled or not configured to trust proxy headers. This requirement is conditional on the use of X.509 authentication.

### KC-S2-002-q34 | KC-S2-002 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 3

Judge: label S, kind none, doubt True. Claim checked: existing DELETE users/{id}/credentials/{credential-id} endpoint; manage-users permission | Why: Same as q28: md:395 shows the delete endpoint; manage-users is a real role (repo fine-grain-v2.adoc:367). Prefix /admin/realms not shown.

**Title.** OTP credential removal for locked admins MUST require elevated privileges and audit logging

**Description.** When an admin account is locked due to an OTP credential that can no longer be completed, the removal of the OTP credential MUST be performed via the Admin REST API. This operation MUST require the caller to have the `manage-users` permission in the master realm. The API call MUST be logged with the caller's identity, the target user's ID, and the reason for the removal. The OTP credential MUST be invalidated immediately, and the user MUST be required to re-enroll in MFA upon next login.

**Rationale.** OWASP ASVS V4.1.1 — privileged operations must be strictly controlled and audited. Removing MFA credentials is a high-risk operation that could be abused by an insider to bypass security controls. Audit logging ensures accountability and enables detection of unauthorized access attempts.

**Acceptance criteria.**
- Calling the API to remove an OTP credential without `manage-users` permission returns HTTP 403
- Successful removal of an OTP credential logs an audit entry with the caller's ID and the target user's ID
- After OTP removal, the user is prompted to re-enroll in MFA on next login

**Implementation notes.** Implement a custom Admin API endpoint or use the existing `DELETE /admin/realms/{realm}/users/{id}/credentials/{credential-id}` endpoint with strict permission checks. Add a post-action hook to force MFA re-enrollment.

### KC-S2-002-q46 | KC-S2-002 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: bootstrap-admin command with --password:env PASS_VAR and --client-secret:env SECRET_VAR | Why: Doc md:340 and md:366-367 show these exact forms; kc.sh bootstrap-admin user is the real form (md:300).

**Title.** Bootstrap credentials MUST be sourced from environment variables only

**Description.** The `bootstrap-admin` command MUST accept credentials exclusively via environment variables (e.g., `--password:env PASS_VAR`, `--client-secret:env SECRET_VAR`). Passing credentials as plain command-line arguments (e.g., `--password pass`) MUST be rejected or strictly deprecated with a warning, as command-line arguments are visible in process listings (`ps aux`) and shell history. The server MUST validate that the environment variable referenced exists and is non-empty before proceeding; if missing, the bootstrap MUST fail closed.

**Rationale.** OWASP ASVS V14.1.5 — sensitive configuration must not be exposed in process arguments. Command-line secrets are a common source of credential leakage in CI/CD pipelines and containerized environments.

**Acceptance criteria.**
- Running `kc.sh bootstrap-admin user --password:env PASS_VAR` with PASS_VAR unset fails with a clear error
- Running `kc.sh bootstrap-admin user --password plainpass` is rejected or logs a CRITICAL warning about insecure credential handling
- Process listing during bootstrap does not reveal the password or client secret

**Implementation notes.** Implement a strict parser for the `bootstrap-admin` command that flags any direct value assignment for sensitive fields. In CI pipelines, ensure secrets are injected as environment variables with short TTLs.

### KC-S2-002-q59 | KC-S2-002 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 4

Judge: label S, kind none, doubt True. Claim checked: bootstrap-admin commands and master realm existence; kc.sh bootstrap-admin user | Why: Names supported (recovery.md:300). The fail-closed rule is a request, not a claim, though it clashes with recovery use (line 296).

**Title.** Bootstrap commands MUST fail-closed if master realm already exists

**Description.** The `bootstrap-admin` commands MUST check for the existence of the master realm before proceeding. If the master realm already exists, the command MUST fail with a non-zero exit code and a clear error message indicating that bootstrapping is only allowed on initial startup. This prevents accidental overwriting of existing admin configurations or creation of duplicate temporary accounts in a running system.

**Rationale.** OWASP ASVS V14.1.5 — configuration changes must be idempotent and safe. Allowing bootstrap commands to run on an existing system could lead to security misconfigurations or data corruption.

**Acceptance criteria.**
- Running `kc.sh bootstrap-admin user` on a system with an existing master realm fails with exit code 1
- The error message explicitly states 'Master realm already exists, bootstrap not allowed'
- No changes are made to the database if the command fails

**Implementation notes.** Implement a pre-check in the bootstrap command that queries the database for the master realm. If found, abort the process before any writes occur.

### KC-S2-002-q89 | KC-S2-002 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: `bootstrap-admin` with `--password:env` and `--client-secret:env` | Why: Documented at server-bootstrap-admin-recovery.md:89, :116, :49. Rejection of plain args is its own choice.

**Title.** Bootstrap credentials MUST be sourced from environment variables only

**Description.** The `bootstrap-admin` command MUST retrieve the admin password or client secret exclusively via the `--password:env` or `--client-secret:env` parameters, referencing environment variables. The command MUST reject any attempt to pass these secrets as plain text arguments (e.g., `--password pass`). If the referenced environment variable is empty or unset, the command MUST fail with a non-zero exit code and a clear error message, refusing to create the account. This prevents secrets from being exposed in process lists, shell history, or CI logs.

**Rationale.** OWASP ASVS V14.1.5 — sensitive configuration data must not be exposed in command-line arguments. Passing secrets via CLI is a common source of credential leakage in CI/CD pipelines and container orchestration logs.

**Acceptance criteria.**
- Running `kc.sh bootstrap-admin user --password:env PASS_VAR` with PASS_VAR set creates the user successfully
- Running `kc.sh bootstrap-admin user --password plainpass` fails with an error indicating invalid parameter usage
- Running `kc.sh bootstrap-admin user --password:env EMPTY_VAR` where EMPTY_VAR is empty fails with a non-zero exit code

**Implementation notes.** Implement strict argument parsing that distinguishes between `--password` (forbidden for secrets) and `--password:env` (required). Log a WARN if any secret-related parameter is detected without the `:env` suffix.

### KC-S2-003-q100 | KC-S2-003 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Keystore vault protected by --vault-pass runtime option; keystore.p12; conf/keycloak.conf | Why: server-vault.md:328-329 shows --vault-file, --vault-pass and keystore.p12; conf/keycloak.conf in server-configuration.md. Failure rules are the requirement's choice.

**Title.** Vault keystore password protection via --vault-pass

**Description.** The Java KeyStore-based vault MUST be protected by a strong password supplied via the `--vault-pass` runtime option or a mounted secret file. The keystore file (`keystore.p12`) MUST be stored in a secure location with restricted file permissions (e.g., 0400). The `--vault-pass` value MUST NOT be stored in `conf/keycloak.conf` in plaintext. If the `--vault-pass` is missing or incorrect, the server MUST fail to start with a clear error message indicating vault access failure, rather than attempting to operate with unencrypted or missing secrets.

**Rationale.** OWASP ASVS V6.1.1 — cryptographic keys and secrets must be protected at rest. The vault keystore contains sensitive credentials (LDAP binds, SMTP passwords). If the keystore password is weak or exposed in config files, an attacker with file system access can extract all realm secrets. Failing closed on vault access errors prevents silent degradation to insecure states.

**Acceptance criteria.**
- Server fails to start if `--vault-pass` is not provided when `--vault-file` is set
- Server fails to start if the provided `--vault-pass` does not match the keystore password
- The `conf/keycloak.conf` file does not contain the vault password in plaintext; it is sourced from an environment variable or mounted secret

**Implementation notes.** Use a mounted secret (e.g., Kubernetes Secret) for `--vault-pass`. Ensure the keystore file is mounted as a read-only volume with strict permissions. Log vault initialization failures at ERROR level with details sufficient for debugging but not exposing the password.

### KC-S2-003-q29 | KC-S2-003 | t_drop_hits | gemma4:26b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: --vault-file and --vault-pass runtime options; --vault-type defaults to PKCS12 | Why: server-vault.md:80-81 shows both options and PKCS12 default; conf/keycloak.conf is in documentation.

**Title.** Secure vault initialization via --vault-file and --vault-pass

**Description.** The Keycloak server MUST be initialized using the `--vault-file` and `--vault-pass` runtime options to load the Java KeyStore-based vault. The `--vault-pass` MUST NOT be provided as a plaintext argument in a shell history or a static `conf/keycloak.conf` file; it MUST be injected via a secure environment variable or a mounted Kubernetes secret.

**Rationale.** OWASP ASVS V14.3.1 — Sensitive configuration parameters must be protected. Hardcoding the vault password in `conf/keycloak.conf` defeats the purpose of using a vault, as the master key to the secrets would be stored in plaintext alongside the application.

**Acceptance criteria.**
- Server fails to start if `--vault-file` is provided but the file is unreadable
- The `--vault-pass` is not visible in the process list (e.g., via `ps aux`) when using environment variable injection
- The system supports `--vault-type=PKCS12` as the default for the vault provider

**Implementation notes.** Recommend users use a sidecar container or Kubernetes Secret to mount the keystore and inject the password as an environment variable.

### KC-S2-003-q48 | KC-S2-003 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 4

Judge: label S, kind none, doubt True. Claim checked: GET /admin/realms/{realm} endpoint; realm export in JSON | Why: Repository docs show the path /admin/realms/{realm}/orgs... (managing-members.adoc:155), so the base path exists. Requirement only asks for masking.

**Title.** Prevention of secret leakage via realm export and API responses

**Description.** The realm export functionality (JSON) and any API endpoints that return realm configuration MUST NOT include resolved secret values. If a field is configured to use a vault placeholder, the export MUST contain only the placeholder string. API responses for realm details MUST mask or omit the secret fields entirely, returning a placeholder or a null value, never the actual secret. This applies to LDAP bind credentials, SMTP passwords, and OIDC client secrets. The system MUST perform a deep scan of the realm configuration object before serialization to ensure no secret values are inadvertently included.

**Rationale.** OWASP ASVS V8.3.1 — sensitive data must not be exposed in API responses or exports. Realm exports are often shared for backup or migration; including plaintext secrets in these exports is a critical data leakage risk. The documentation emphasizes that secrets should come from the vault, implying they should not be persisted in the realm configuration itself.

**Acceptance criteria.**
- Exporting a realm with vault-based secrets produces a JSON file containing only the placeholder strings
- GET /admin/realms/{realm} does not return the LDAP bind password or SMTP password in the response body
- A security scan of the realm export file finds no known secret patterns (e.g., base64-encoded passwords)

**Implementation notes.** Implement a serialization filter that replaces any field marked as 'vault-backed' with its placeholder representation. Ensure that the in-memory representation of the realm configuration does not hold the resolved secret for longer than necessary (e.g., only during the LDAP connection attempt).

### KC-S2-003-q62 | KC-S2-003 | t_drop_hits | gemma4:26b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: SMTP password and identity-provider client secrets accept the same ${vault.realm-name_alias} syntax as LDAP | Why: Integrations listed at server-vault.md lines 272-277; syntax at line 336.

**Title.** Uniform secret abstraction for SMTP and Identity Providers

**Description.** The mechanism for injecting secrets via placeholders MUST be applied uniformly across all sensitive configuration fields. This includes, but is not limited to, the SMTP password and identity-provider client secrets. These fields MUST support the same `${r"${vault.realm-name_alias}"}` syntax used by the LDAP bind credential to ensure a consistent security posture.

**Rationale.** OWASP ASVS V1.11.1 — Security controls should be applied consistently across the application. Allowing LDAP passwords to be vaulted while leaving SMTP passwords in plaintext creates a false sense of security and a high-value target for attackers.

**Acceptance criteria.**
- SMTP password field in the Admin Console accepts the vault placeholder syntax
- Identity provider client secrets can be configured using the vault placeholder
- A single vault-based workflow can secure all major service credentials

**Implementation notes.** Ensure the configuration parser is updated to recognize the vault placeholder pattern in all modules that handle sensitive strings.

### KC-S2-005-q107 | KC-S2-005 | t_drop_hits | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: RSA 1024 bits do not work, 2048 minimum, for realm, client, IDP keys; Keys tab in admin console | Why: server-fips.md:501-503 supports all of it.

**Title.** Enforce minimum RSA key size of 2048 bits

**Description.** All cryptographic keys used by the Keycloak realm, including Realm keys, client keys, and IDP keys, MUST have a minimum length of 2048 bits for RSA algorithms. The server MUST reject or fail to initialize any client or realm configuration that attempts to use RSA keys of 1024 bits or smaller.

**Rationale.** OWASP ASVS V6.2.2 — cryptographic keys must meet minimum length requirements to resist brute-force attacks. 1024-bit RSA is no longer considered secure for modern compliance standards.

**Acceptance criteria.**
- Key generation in the Admin Console for a new realm defaults to 2048-bit RSA
- Importing a client configuration with a 1024-bit RSA key results in a validation error
- Existing 1024-bit keys are identified during a FIPS readiness audit

**Implementation notes.** This applies to the `Keys` tab in the admin console and all programmatic client/IDP key configurations.

### KC-S2-005-q37 | KC-S2-005 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: --spi-password-hashing--pbkdf2-sha512 and sha256 --max-padding-length=14 keep short-password users able to log in | Why: server-fips.md:466-499. Realm password policy of 14 is at lines 487-489.

**Title.** Password hashing compatibility via max-padding-length

**Description.** To ensure existing users with passwords shorter than 14 characters can still authenticate in FIPS approved mode, the server MUST be configured with `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14` (and `--spi-password-hashing--pbkdf2-sha256--max-padding-length=14` if legacy hashes exist). This allows the PBKDF2 algorithm to pad shorter passwords to meet the 112-bit (14 character) minimum requirement for BCFIPS approved mode without breaking existing user logins. The server MUST NOT reject login attempts for users with pre-existing short passwords if this padding option is enabled.

**Rationale.** OWASP ASVS V2.4.1 — Password storage must be secure and compatible. The project documentation highlights that BCFIPS approved mode requires passwords to be at least 112 bits (14 characters) with PBKDF2. Without the `max-padding-length` configuration, legacy users with shorter passwords would be locked out, violating the acceptance criterion that existing users can still log in.

**Acceptance criteria.**
- A user with a 10-character password hashed with `pbkdf2-sha512` can successfully log in when `max-padding-length=14` is set
- A user with a 10-character password hashed with `pbkdf2-sha256` can successfully log in when `max-padding-length=14` is set for that provider
- New passwords MUST be at least 14 characters long to comply with the realm password policy in FIPS mode

**Implementation notes.** Ensure the startup script or configuration includes the specific SPI properties for `pbkdf2-sha512` and `pbkdf2-sha256` if legacy data exists. Verify that the realm password policy enforces a minimum length of 14 for new users.

### KC-S2-005-q50 | KC-S2-005 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: RSA1_5 not allowed in strict mode by default; RSA-OAEP and RSA-OAEP-256 stay; allow_pkcs15_enc property | Why: server-fips.md:517-523 gives all of it, including bc-fips 1.0.2.4.

**Title.** Disable non-compliant JWE algorithms in FIPS mode

**Description.** When operating in FIPS approved mode, the server MUST disable the `RSA1_5` JWE algorithm by default. Only `RSA-OAEP` and `RSA-OAEP-256` MUST be permitted for JSON Web Encryption. The server MUST reject any token or request that attempts to use `RSA1_5` for encryption. This ensures compliance with BCFIPS 1.0.2.4 restrictions on PKCS 1.5 RSA encryption.

**Rationale.** OWASP ASVS V6.1.4 — Approved cryptographic algorithms must be enforced. The documentation explicitly states that 'JSON Web Encryption (JWE) with algorithm RSA1_5 is not allowed in strict mode by default'. Using `RSA1_5` is a known vulnerability and is not FIPS compliant.

**Acceptance criteria.**
- A request to encrypt a token using `RSA1_5` fails with an error indicating the algorithm is not supported in FIPS mode
- A request to encrypt a token using `RSA-OAEP-256` succeeds
- The server configuration explicitly disables `RSA1_5` in the JWE provider when FIPS is enabled

**Implementation notes.** Configure the JWE provider to exclude `RSA1_5` from the list of supported algorithms when FIPS mode is active. Ensure that the `org.bouncycastle.rsa.allow_pkcs15_enc` system property is NOT set to `true` in FIPS mode.

### KC-S2-005-q52 | KC-S2-005 | t_drop_hits | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 lets shorter passwords verify; argon2 default since 25 | Why: server-fips.md:466-481 and 664-674.

**Title.** Enforce BCFIPS approved password hashing and padding

**Description.** When operating in FIPS approved mode, the server MUST use PBKDF2-based encoding. To support users migrating from non-FIPS environments with shorter passwords, the server MUST be started with the `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14` option. This ensures that even if a password is shorter than the 112-bit requirement, the padding allows for successful verification without breaking FIPS compliance.

**Rationale.** OWASP ASVS V2.4.1 — password hashing must use strong, salted algorithms. In FIPS mode, PBKDF2 is required, but strict bit-length requirements for passwords can lock out existing users unless the specific `max-padding-length` mechanism is utilized.

**Acceptance criteria.**
- Server starts successfully with `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14` provided in the startup command
- Users with passwords shorter than 14 characters can successfully authenticate when the padding option is active
- Audit logs confirm the use of `pbkdf2-sha512` for new password hashes

**Implementation notes.** If migrating from Keycloak 25+ where `argon2` was the default, administrators MUST explicitly set the password policy to `pbkdf2-sha512` before enabling FIPS mode to prevent user lockout.

### KC-S2-005-q53 | KC-S2-005 | t_drop_hits | gemma4:26b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Signed JWT with Client Secret (client-secret-jwt) secrets at least 112 bits, 14 characters | Why: server-fips.md:507-513.

**Title.** Enforce minimum length for HMAC SHA-XXX and Client Secrets

**Description.** All HMAC SHA-XXX keys and client secrets used for `Signed JWT with Client Secret` (client-secret-jwt) authentication MUST be at least 112 bits (effectively 14 characters) in length. The server MUST enforce this minimum length for all newly generated client secrets.

**Rationale.** OWASP ASVS V2.1.1 — secrets must have sufficient entropy. Using short client secrets in OIDC flows significantly increases the risk of credential theft via brute-force.

**Acceptance criteria.**
- Client secret generation via the Admin Console produces strings >= 14 characters
- Manual entry of a client secret < 14 characters is rejected during client configuration
- Audit logs flag any existing client secrets that do not meet the 14-character threshold

**Implementation notes.** Ensure the requirement is applied specifically to the `Signed JWT with Client Secret` authentication method in OIDC clients.

### KC-S2-005-q54 | KC-S2-005 | t_drop_hits | gemma4:26b | repeat 2 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: Kerberos authenticator switched to DISABLED on migration to FIPS; remove Kerberos user storage providers | Why: server-fips.md:682-687.

**Title.** Disable Kerberos authenticator in FIPS environments

**Description.** Upon migration to a FIPS environment, the `Kerberos` authenticator MUST be automatically set to `DISABLED`. All `Kerberos` user storage providers must be removed from the realm, and any `Kerberos` related functionality in LDAP providers MUST be disabled to prevent non-compliant authentication flows.

**Rationale.** OWASP ASVS V1.1.1 — the system must use approved cryptographic modules. Since Kerberos may not be FIPS-compliant in the current deployment context, it must be disabled to prevent accidental use of non-validated crypto.

**Acceptance criteria.**
- The `Kerberos` authenticator status is 'DISABLED' in the realm settings after FIPS migration
- Attempting to use a Kerberos-based login flow results in an authentication failure
- System logs record the automatic disabling of the Kerberos authenticator during startup

**Implementation notes.** This is a critical step during the migration process from a non-FIPS to a FIPS environment.

### KC-S2-005-q62 | KC-S2-005 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: `client-secret-jwt` clients need client secrets of at least 14 characters; server-generated secrets meet it | Why: server-fips.md:507-513 gives client-secret-jwt and 14 characters.

**Title.** Client secret length validation for JWT authentication

**Description.** For OIDC clients using `client-secret-jwt` authentication, the server MUST enforce that client secrets are at least 14 characters long. This ensures the HMAC SHA-XXX keys used in the JWT signing process meet the 112-bit minimum required by BCFIPS approved mode. The server MUST reject the creation or update of a client secret shorter than 14 characters if the client is configured to use signed JWT authentication.

**Rationale.** OWASP ASVS V6.1.3 — Symmetric keys must meet minimum length requirements. The project documentation specifies that HMAC SHA-XXX keys must be at least 112 bits (14 characters) in FIPS mode. Short client secrets would result in non-compliant cryptographic operations.

**Acceptance criteria.**
- Creating a client with `client-secret-jwt` authentication and a 10-character secret fails
- Updating an existing client secret to be shorter than 14 characters fails if the client uses `client-secret-jwt`
- Client secrets generated by the Keycloak server are always at least 14 characters long

**Implementation notes.** Implement a validator in the client management API that checks the length of the secret when the authentication method is `client-secret-jwt`. Use the server-generated secret utility to ensure new secrets meet the length requirement.

### KC-S2-005-q66 | KC-S2-005 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: HMAC SHA-XXX keys at least 112 bits or 14 characters; client-secret-jwt clients | Why: server-fips.md:507-513 quotes the same text.

**Title.** Client secret length validation for JWT authentication

**Description.** For OIDC clients using `client-secret-jwt` authentication, the server MUST enforce that the client secret is at least 14 characters long. This is required to meet the 112-bit minimum for HMAC SHA-XXX keys in FIPS approved mode. The server MUST reject the creation or update of a client secret shorter than 14 characters for these clients. Secrets generated by the Keycloak server MUST automatically meet this requirement.

**Rationale.** OWASP ASVS V6.1.3 — Symmetric keys must meet minimum length requirements. The documentation explicitly states that 'HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long)' and that client secrets for `client-secret-jwt` must comply. Short secrets weaken the integrity of the signed JWTs.

**Acceptance criteria.**
- Creating a client with `client-secret-jwt` authentication and a 10-character secret fails with an error
- Creating a client with `client-secret-jwt` authentication and a 14-character secret succeeds
- Auto-generated client secrets are always at least 14 characters long

**Implementation notes.** Add a validation rule in the client creation and update endpoints that checks the length of the secret if the authentication method is `client-secret-jwt`. Use a cryptographically secure random generator for auto-generated secrets to ensure they meet the length and entropy requirements.

### KC-S2-005-q78 | KC-S2-005 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Signed JWT with Client Secret (client-secret-jwt) needs 14 characters; server-generated secrets meet it | Why: server-fips.md:507-513.

**Title.** Enforce minimum 14-character length for client secrets in FIPS mode

**Description.** For OIDC clients using `Signed JWT with Client Secret` (client-secret-jwt) authentication, the client secret MUST be at least 14 characters long to meet the 112-bit entropy requirement of FIPS approved mode. The server MUST validate the length of client secrets at creation and update time. Secrets shorter than 14 characters MUST be rejected. It is recommended to use server-generated secrets, which automatically meet this requirement.

**Rationale.** OWASP ASVS V6.1.1 — Secrets must have sufficient entropy to resist brute-force attacks. FIPS approved mode requires HMAC keys (including client secrets used in JWT signing) to be at least 112 bits (14 characters). Shorter secrets would be rejected by the BCFIPS provider, causing client authentication failures.

**Acceptance criteria.**
- Creating a client with a secret shorter than 14 characters results in an error.
- Updating an existing client secret to a value shorter than 14 characters is rejected.
- Server-generated client secrets are always at least 14 characters long.
- All existing client secrets are audited and confirmed to be >= 14 characters.

**Implementation notes.** Audit all existing client secrets in the database. Regenerate any secrets shorter than 14 characters. Update client applications to use the new secrets. Ensure that the Admin Console enforces the minimum length for new secrets.

### KC-S2-005-q84 | KC-S2-005 | t_drop_hits | gemma4:26b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: 1024-bit RSA is disallowed in FIPS strict mode; realm, client, IDP keys; Keys tab | Why: server-fips.md:501-503 says 1024 does not work, 2048 minimum, Keys tab, client and IDP keys.

**Title.** Minimum RSA key size of 2048 bits for all identities

**Description.** All cryptographic keys used by the Keycloak instance—including Realm keys, Client keys, and Identity Provider (IDP) keys—MUST have a minimum length of 2048 bits. The server MUST reject any attempt to use RSA keys of 1024 bits or smaller during key generation or import within the Admin Console.

**Rationale.** OWASP ASVS V6.3.2 — asymmetric keys must meet minimum length requirements to resist brute-force attacks. 1024-bit RSA is no longer considered secure and is explicitly disallowed in FIPS strict mode.

**Acceptance criteria.**
- Attempting to generate a 1024-bit RSA key in the Admin Console results in an error
- Key inspection of the 'Keys' tab shows all active realm keys are >= 2048 bits
- Client keys imported via API are validated for minimum bit length

**Implementation notes.** This requirement applies to both the internal Keycloak key generator and any external keys imported via the Admin Console.

### MT-ADV-002-q05 | MT-ADV-002 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 1

Judge: label S, kind none, doubt True. Claim checked: Limited mode disables all public pages and some REST APIs | Why: admin_config.md:207. Endpoint examples exist in the repository only. 'All' REST APIs is the requirement's own choice (rule 11).

**Title.** Disable public REST APIs and HTML pages in LIMITED_FEDERATION_MODE

**Description.** When LIMITED_FEDERATION_MODE is true, all public-facing REST API endpoints (e.g., /api/v1/timelines/public, /api/v1/accounts/:id) and HTML profile/timeline pages MUST return HTTP 403 Forbidden or 404 Not Found for unauthenticated requests. The server MUST NOT serve any public content to clients that are not authenticated and authorized via the allow-list. This prevents scraping of content from the 'closed' instance by external actors.

**Rationale.** OWASP ASVS V4.1.1 — Access control. The documentation states that limited federation mode 'disable[s] all public pages and some REST APIs'. If these remain accessible, the 'closed' nature of the instance is compromised, allowing data exfiltration via public endpoints.

**Acceptance criteria.**
- GET /api/v1/timelines/public without authentication returns 403 when LIMITED_FEDERATION_MODE=true
- GET /users/:username (HTML) without authentication returns 403 when LIMITED_FEDERATION_MODE=true
- Authenticated requests from allow-listed domains still receive 200 OK for permitted resources

**Implementation notes.** Apply a global middleware or route constraint that checks LIMITED_FEDERATION_MODE. If true, restrict access to only authenticated sessions or requests signed by allow-listed domains. Ensure this applies to both JSON API and HTML views.

### MT-ADV-002-q105 | MT-ADV-002 | t_drop_hits | gemma4:26b | repeat 1 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: DISALLOW_UNAUTHENTICATED_API_ACCESS is a configuration setting; LIMITED_FEDERATION_MODE is a mode | Why: Both documented (admin_config.md:227-229, 205-207). Rest is asked behaviour.

**Title.** Secure configuration of DISALLOW_UNAUTHENTICATED_API_ACCESS

**Description.** The configuration `DISALLOW_UNAUTHENTICATED_API_ACCESS` MUST be evaluated in conjunction with LIMITED_FEDERATION_MODE. If LIMITED_FEDERATION_MODE is true, the system MUST treat all unauthenticated API requests as unauthorized, regardless of other settings, to ensure the instance remains a closed silo.

**Rationale.** OWASP ASVS V14.1.1 — Configuration integrity. Ensuring that multiple security flags work in a 'fail-closed' manner prevents a scenario where one misconfigured flag (e.g., accidentally enabling an API) bypasses the intended isolation of the limited federation mode.

**Acceptance criteria.**
- If LIMITED_FEDERATION_MODE=true, unauthenticated API access is denied even if DISALLOW_UNAUTHENTICATED_API_ACCESS is misconfigured
- The system logs a high-priority warning if LIMITED_FEDERATION_MODE is enabled but DISALLOW_UNAUTHENTICATED_API_ACCESS is set to false

**Implementation notes.** Implement a boot-time validation check that ensures the combination of these two settings does not create an insecure state.

### MT-ADV-002-q108 | MT-ADV-002 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: LIMITED_FEDERATION_MODE is 'based on secure mode (AUTHORIZED_FETCH)' | Why: admin_config.md:207 quotes this. Startup failure is a MUST the requirement sets.

**Title.** Enforce AUTHORIZED_FETCH dependency for LIMITED_FEDERATION_MODE

**Description.** The server MUST validate at startup that if LIMITED_FEDERATION_MODE is set to true, the underlying AUTHORIZED_FETCH mechanism is also enabled. If LIMITED_FEDERATION_MODE=true and AUTHORIZED_FETCH is not explicitly enabled, the server MUST fail to start with a clear error message indicating the dependency violation. This prevents a misconfiguration where limited federation is assumed to be active but the underlying secure fetch mechanism is disabled, potentially exposing the instance to unauthenticated federation requests.

**Rationale.** OWASP ASVS V14.1.5 — Configuration integrity is critical. The documentation states LIMITED_FEDERATION_MODE is 'based on secure mode (AUTHORIZED_FETCH)'. Failing to enforce this dependency creates a security gap where the admin believes the instance is closed, but it is actually open to unauthenticated federation traffic.

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE=true without AUTHORIZED_FETCH=true causes the server to exit with a non-zero code and a specific error message
- Setting LIMITED_FEDERATION_MODE=true with AUTHORIZED_FETCH=true allows the server to start
- The startup log explicitly confirms the active federation mode and its dependencies

**Implementation notes.** Implement a boot-time configuration validator that checks for logical dependencies between security flags. Do not rely on implicit defaults; require explicit configuration for both flags when LIMITED_FEDERATION_MODE is active.

### MT-ADV-002-q14 | MT-ADV-002 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 0

Judge: label S, kind none, doubt True. Claim checked: LIMITED_FEDERATION_MODE is based on secure mode (AUTHORIZED_FETCH) | Why: admin_config.md:207 says this. The startup check is a requested new feature.

**Title.** Enforce AUTHORIZED_FETCH dependency for LIMITED_FEDERATION_MODE

**Description.** The server MUST validate at startup that if LIMITED_FEDERATION_MODE is set to true, the underlying AUTHORIZED_FETCH mechanism is also enabled. If LIMITED_FEDERATION_MODE=true and AUTHORIZED_FETCH is not explicitly enabled, the server MUST fail to start with a non-zero exit code and a clear error message indicating the dependency violation. This prevents a misconfiguration where limited federation is assumed to be active but the underlying secure fetch mechanism is disabled, potentially allowing unauthenticated access to public content.

**Rationale.** OWASP ASVS V14.1.5 — Configuration integrity is critical. The documentation states LIMITED_FEDERATION_MODE is 'based on secure mode (AUTHORIZED_FETCH)'. Failing to enforce this dependency creates a security gap where the instance believes it is in a closed state but is actually exposing public endpoints or accepting unauthenticated federation requests.

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE=true without AUTHORIZED_FETCH=true causes the server to fail to start
- Setting LIMITED_FEDERATION_MODE=true with AUTHORIZED_FETCH=true allows the server to start
- The startup log explicitly confirms the activation of both LIMITED_FEDERATION_MODE and AUTHORIZED_FETCH

**Implementation notes.** Implement a boot-time configuration validator that checks for the presence of AUTHORIZED_FETCH when LIMITED_FEDERATION_MODE is true. Do not rely on implicit defaults; require explicit configuration for both flags in this mode.

### MT-ADV-002-q66 | MT-ADV-002 | t_drop_hits | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: tootctl domain purge --limited-federation-mode when switching an existing instance | Why: Exact command and case are documented in admin_config.md:76 (evidence lines 211-215). Summary and idempotence are asks.

**Title.** Mandatory data purge of non-allowed domains via tootctl

**Description.** When transitioning an existing instance to LIMITED_FEDERATION_MODE, the administrator MUST execute the `tootctl domain purge --limited-federation-mode` command. The system MUST ensure that all locally stored data (posts, profiles, media) associated with domains not in the new allow-list is effectively removed or rendered inaccessible to prevent residual data exposure from the previous wider federation state.

**Rationale.** OWASP ASVS V8.1.1 — Data must be deleted when no longer required. Transitioning to a restricted mode without purging existing data from 'untrusted' domains leaves a significant data leakage risk where content from the wider network remains on the private instance.

**Acceptance criteria.**
- Running `tootctl domain purge --limited-federation-mode` successfully removes all federated objects from non-allowed domains
- Post-purge, no content from non-allowed domains is visible in the local timeline or search
- The purge command provides a summary of the number of records removed for audit purposes

**Implementation notes.** The purge command should be idempotent and should perform a deep cleanup of the PostgreSQL database and any associated Redis cache entries.

### MT-ADV-002-q70 | MT-ADV-002 | t_drop_hits | gemma4:26b | repeat 2 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Disabling the mode ignores allows and reverts to blocklist; import a domain blocklist first | Why: Evidence line 217 says allows ignored, blocks enabled, and importing a blocklist first is advised.

**Title.** Secure transition from LIMITED_FEDERATION_MODE to wide federation

**Description.** When disabling LIMITED_FEDERATION_MODE, the system MUST NOT automatically enable domain allows. Instead, the system MUST revert to the standard domain blocklist model. Administrators MUST be prompted to import a domain blocklist to mitigate the risk of accidental exposure to malicious actors during the transition.

**Rationale.** OWASP ASVS V1.6.1 — Configuration changes must be handled securely to prevent accidental exposure. Moving from a 'closed' to 'open' state is a high-risk operation that requires explicit defensive configuration (blocklists).

**Acceptance criteria.**
- Disabling LIMITED_FEDERATION_MODE correctly ignores the previous allow-list and activates the blocklist logic
- The system provides a clear administrative workflow/prompt to import a blocklist when transitioning out of limited mode

**Implementation notes.** Ensure that the logic for 'domain allows' is completely bypassed when LIMITED_FEDERATION_MODE is false to prevent accidental 'allow' rules from persisting.

### MT-ADV-002-q87 | MT-ADV-002 | t_drop_hits | gemma4:26b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: LIMITED_FEDERATION_MODE disables public pages and REST APIs | Why: Mode name and effect are in admin_config.md:207. The 'unauthenticated' scope is a MUST the requirement sets, not a claim.

**Title.** Disable public-facing REST APIs and web pages in LIMITED_FEDERATION_MODE

**Description.** When LIMITED_FEDERATION_MODE is enabled, the server MUST disable access to all public-facing web pages (e.g., public profiles, public timelines) and specific REST APIs that do not require authentication. Access to these resources MUST be restricted to authenticated users of the instance or specifically authorized federated entities.

**Rationale.** OWASP ASVS V13.2.1 — APIs must enforce authorization. Since LIMITED_FEDERATION_MODE is intended for private/siloed use, exposing public endpoints creates a data leakage vector for scraping, even if the federation is restricted.

**Acceptance criteria.**
- Unauthenticated requests to public profile URLs return 403 or 404 when LIMITED_FEDERATION_MODE=true
- Public REST API endpoints return 401/403 for unauthenticated requests when LIMITED_FEDERATION_MODE=true
- The system verifies that 'public' visibility posts are not rendered in unauthenticated web views

**Implementation notes.** Use a global middleware or controller concern to intercept requests to public routes when the LIMITED_FEDERATION_MODE flag is active.

### MT-ADV-003-q08 | MT-ADV-003 | t_drop_hits | gemma4:26b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Public read of objects (s3:GetObject) but no listing; MinIO policy separates anonymous read from s3:* app policy; Resource arn:aws:s3:::<bucket>/* | Why: Evidence lines 1698-1735 show the MinIO anonymous GetObject policy and the s3:* Mastodon policy, both with Resource bucket/*.

**Title.** Enforcement of least privilege for S3 bucket access policies

**Description.** The S3 bucket policy MUST be configured to allow anonymous 's3:GetObject' access for public media, but MUST NOT allow 's3:ListBucket' or any other administrative actions to the public principal. For the Mastodon application identity, the policy MUST be restricted to the specific S3_BUCKET and MUST NOT grant broad '*' permissions across the entire AWS account. If using MinIO, the custom policy must explicitly separate the read-only public access from the s3:* administrative access used by the application.

**Rationale.** OWASP ASVS V4.1.1 — Principle of least privilege. Allowing 's3:ListBucket' to anonymous users would allow attackers to enumerate all files in the S3_BUCKET, leading to mass data scraping.

**Acceptance criteria.**
- An unauthenticated request to the S3 endpoint can retrieve a known object via GET
- An unauthenticated request to list the contents of the S3_BUCKET returns 403 Forbidden
- The application's credentials can perform write/delete operations, but the public policy cannot

**Implementation notes.** When configuring MinIO or AWS S3, verify that the 'Resource' field in the JSON policy is scoped to 'arn:aws:s3:::<S3_BUCKET>/*' and not just the bucket root.

### MT-ADV-003-q09 | MT-ADV-003 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 5

Judge: label S, kind none, doubt True. Claim checked: S3_PROTOCOL defaults to 'https' | Why: Evidence line 1550 gives the default. Start refusal, TLS and logging are requests. Text is partly self-contradicting about http, so a small doubt.

**Title.** S3_PROTOCOL must default to HTTPS and enforce TLS

**Description.** The S3_PROTOCOL environment variable MUST default to 'https'. The server MUST refuse to start if S3_PROTOCOL is set to 'http'. All communication between Mastodon and the S3 storage provider MUST use TLS 1.2 or higher. The server MUST validate the S3 provider's TLS certificate and MUST NOT allow certificate verification to be disabled. Media URLs served to clients MUST use HTTPS, even if S3_PROTOCOL is set to 'http' (which is not allowed).

**Rationale.** OWASP ASVS V9.1.1 — All communication must use TLS to prevent eavesdropping and man-in-the-middle attacks. Using HTTP for S3 communication would expose media objects, including private direct messages, to interception. This is a critical data protection failure.

**Acceptance criteria.**
- Server refuses to start if S3_PROTOCOL is set to 'http'
- All S3 API calls use TLS 1.2 or higher
- TLS certificate verification is enabled and cannot be disabled
- Media URLs served to clients always use HTTPS

**Implementation notes.** Set S3_PROTOCOL to 'https' by default. Use the S3 SDK's native TLS configuration. Validate the S3 provider's TLS certificate using the system's CA bundle. Log a WARN if TLS 1.0 or 1.1 is detected.

### MT-ADV-003-q104 | MT-ADV-003 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Operations limited to the specific S3_BUCKET (setting named) | Why: S3_BUCKET is a documented setting (line 62). Other content is general secret handling and the requirement's own choices.

**Title.** S3 credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) must be protected

**Description.** The AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY environment variables MUST be loaded from a secure secret store (e.g., AWS Secrets Manager, HashiCorp Vault) or environment variables that are not exposed in logs, error messages, or HTML responses. The server MUST NOT log these values under any circumstances. Access to these credentials MUST be restricted to the Mastodon application process only, using least-privilege IAM roles or policies that allow only the necessary S3 operations (e.g., s3:GetObject, s3:PutObject, s3:DeleteObject) on the specific S3_BUCKET.

**Rationale.** OWASP ASVS V6.1.1 — Sensitive credentials must be protected from exposure. Leaked S3 credentials could allow an attacker to read, write, or delete media objects, including private data such as direct messages or followers-only posts.

**Acceptance criteria.**
- AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are not present in any log file, error message, or HTML response
- IAM policy for the Mastodon application restricts S3 operations to the specific S3_BUCKET and necessary actions
- Secrets are rotated at least every 90 days, and rotation is automated

**Implementation notes.** Use a secrets manager to inject credentials into the environment at runtime. Implement a log filter that redacts any string matching the pattern of AWS access keys. Regularly audit IAM policies to ensure least privilege.

### MT-ADV-003-q11 | MT-ADV-003 | t_drop_hits | gemma4:26b | repeat 1 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: EXTRA_MEDIA_HOSTS is a comma-separated list of hosts allowed to serve media, used for custom CSS or about page | Why: Evidence lines 1584-1588: EXTRA_MEDIA_HOSTS appends hosts allowed to serve media, for custom CSS or about page, with a comma-separated example.

**Title.** Validation of EXTRA_MEDIA_HOSTS for secure resource inclusion

**Description.** The application MUST validate the entries in EXTRA_MEDIA_HOSTS to ensure they are well-formed URLs with valid schemes (https preferred). The application MUST NOT allow the inclusion of local file paths or unexpected protocols (e.g., file://, ftp://) in EXTRA_MEDIA_HOSTS to prevent Server-Side Request Forgery (SSRF) or local file inclusion via CSS/about page injections.

**Rationale.** OWASP ASVS V5.3.1 — Input validation must prevent the injection of malicious URLs. Allowing arbitrary protocols in EXTRA_MEDIA_HOSTS could be exploited to bypass security boundaries.

**Acceptance criteria.**
- Setting EXTRA_MEDIA_HOSTS=file:///etc/passwd is rejected at startup
- Setting EXTRA_MEDIA_HOSTS=javascript:alert(1) is rejected at startup
- Only valid, scheme-prefixed hostnames are accepted

**Implementation notes.** Use a strict URL parser to validate each entry in the EXTRA_MEDIA_HOSTS comma-separated list.

### MT-ADV-003-q25 | MT-ADV-003 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: CORS headers (Access-Control-Allow-Origin) needed on media served via S3_ALIAS_HOST and EXTRA_MEDIA_HOSTS | Why: Evidence line 1593: CORS headers needed for the web UI. The specific-origin rule is the requirement's own choice. EXTRA_MEDIA_HOSTS: lines 1584-1587.

**Title.** CORS headers must be configured for S3_ALIAS_HOST and EXTRA_MEDIA_HOSTS

**Description.** The reverse proxy or CDN in front of the storage provider MUST be configured to send appropriate CORS headers (e.g., Access-Control-Allow-Origin) for the domains specified in S3_ALIAS_HOST and EXTRA_MEDIA_HOSTS. The Access-Control-Allow-Origin header MUST be set to the specific origin of the Mastodon instance, not '*', to prevent cross-origin resource sharing attacks. The server MUST verify that CORS headers are present and correct for all media URLs served via S3_ALIAS_HOST and EXTRA_MEDIA_HOSTS.

**Rationale.** OWASP ASVS V9.1.1 — Proper CORS configuration is essential to prevent cross-origin resource sharing attacks. Using '*' for Access-Control-Allow-Origin could allow malicious sites to access media objects, including private data.

**Acceptance criteria.**
- CORS headers are present and correct for all media URLs served via S3_ALIAS_HOST and EXTRA_MEDIA_HOSTS
- Access-Control-Allow-Origin is set to the specific origin of the Mastodon instance, not '*'
- CORS configuration is tested during deployment to ensure it is correct

**Implementation notes.** Configure the reverse proxy or CDN to send CORS headers based on the origin of the request. Test CORS configuration using a browser developer tool or a CORS testing tool. Document the CORS configuration in the admin guide.

### MT-ADV-003-q32 | MT-ADV-003 | t_drop_hits | gemma4:26b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: S3_SIGNATURE_VERSION should be a secure version, e.g. 'v4' | Why: S3_SIGNATURE_VERSION exists and defaults to v4 (admin_optional_object_storage.md:66). Credentials names are standard. Other parts are the requirement's own choices.

**Title.** Protection of S3 credentials and sensitive configuration

**Description.** The credentials AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY MUST be loaded from secure environment variables and MUST NEVER be logged to standard output, written to application logs, or included in any HTML response/API payload. The S3_SIGNATURE_VERSION MUST be set to a secure version (e.g., 'v4') to ensure request integrity. Any failure to load these keys MUST result in a fail-closed state where S3_ENABLED is effectively treated as false and media operations are disabled.

**Rationale.** OWASP ASVS V14.1.1 — Sensitive configuration must be protected from exposure. Leaking AWS_SECRET_ACCESS_KEY would allow an attacker to gain full control over the S3_BUCKET and potentially the entire AWS account.

**Acceptance criteria.**
- Scanning application logs reveals no presence of AWS_SECRET_ACCESS_KEY
- API responses for media metadata do not contain AWS_ACCESS_KEY_ID
- The application fails to perform S3 writes if AWS_SECRET_ACCESS_KEY is missing or malformed

**Implementation notes.** Use a dedicated configuration loader that masks these specific keys during log serialization. Ensure S3_SIGNATURE_VERSION is validated at boot.

### MT-ADV-003-q76 | MT-ADV-003 | t_drop_hits | gemma4:26b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: URL is <S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path> when set, else <S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path> | Why: Docs lines 86-100 give both patterns. Alias host hides provider and bucket name: documented.

**Title.** URL construction logic for S3_ALIAS_HOST and S3_HOSTNAME

**Description.** The system MUST implement strict URL construction logic based on the presence of S3_ALIAS_HOST. If S3_ALIAS_HOST is set, the generated media URL MUST follow the pattern '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>'. If S3_ALIAS_HOST is unset, the URL MUST follow '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>'. The application MUST NOT allow the S3_BUCKET name to be injected into the URL path when S3_ALIAS_HOST is configured, to prevent information leakage regarding the underlying storage structure.

**Rationale.** OWASP ASVS V1.6.1 — URL generation must be deterministic. Using S3_ALIAS_HOST allows the instance to hide the underlying storage provider and bucket name, reducing the reconnaissance surface for attackers.

**Acceptance criteria.**
- When S3_ALIAS_HOST is 'cdn.example.com', the generated URL does not contain the S3_BUCKET name
- When S3_ALIAS_HOST is unset, the generated URL correctly includes the S3_BUCKET in the path
- The S3_PROTOCOL is enforced as 'https' unless explicitly overridden and documented as a risk

**Implementation notes.** Centralize URL generation in a single service class to ensure consistency between S3_ALIAS_HOST and S3_HOSTNAME logic.

### MT-ADV-003-q84 | MT-ADV-003 | t_drop_hits | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Anonymous read via s3:GetObject without listing; app identity s3:* on the S3_BUCKET; MinIO policy example in documentation | Why: MinIO section lines 1698-1737 show anonymous read without listing and s3:* for the Mastodon account.

**Title.** Enforcement of least privilege for S3 bucket access

**Description.** The S3 identity used by Mastodon (configured via AWS_ACCESS_KEY_ID) MUST be restricted to the minimum necessary permissions. For anonymous read access via a CDN, the bucket policy MUST allow 's3:GetObject' but MUST NOT allow 's3:ListBucket' or any write/delete permissions for the public principal. The Mastodon application identity MUST have permissions for 's3:*' only on the specific resource defined by S3_BUCKET.

**Rationale.** OWASP ASVS V4.1.1 — Principle of least privilege. Preventing 's3:ListBucket' for anonymous users prevents attackers from enumerating all files in the bucket, which is a common precursor to data exfiltration.

**Acceptance criteria.**
- An unauthenticated request to the S3 endpoint attempting to list objects returns 403 Forbidden
- An unauthenticated request to a known object path returns 200 OK (if object exists)
- The application identity can successfully perform write/delete operations on S3_BUCKET

**Implementation notes.** Refer to the MinIO policy example in the documentation to implement the custom JSON policy for anonymous read-only access.

### MT-ADV-003-q85 | MT-ADV-003 | t_drop_hits | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: S3_ENABLED set to true enables S3 storage | Why: Doc line 54 of admin_optional_object_storage.md: set S3_ENABLED to true. Other content is general or the requirement's own ask.

**Title.** Protection of S3 credentials from exposure

**Description.** The credentials AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY MUST be treated as highly sensitive secrets. These values MUST NOT be included in any application logs, error messages, or HTML responses. Access to these environment variables MUST be restricted to the application process only. If S3_ENABLED is true, the application MUST verify that these keys are present and non-empty during the boot sequence.

**Rationale.** OWASP ASVS V14.1.1 — Sensitive configuration data must be protected from unauthorized disclosure. Exposure of AWS_SECRET_ACCESS_KEY would allow an attacker to gain full control over the S3 bucket and potentially the entire AWS account.

**Acceptance criteria.**
- Scanning application logs for AWS_SECRET_ACCESS_KEY yields zero matches
- An HTTP 500 error during S3 connection failure does not leak AWS_ACCESS_KEY_ID in the response body
- The application fails to start if S3_ENABLED=true but AWS_SECRET_ACCESS_KEY is missing

**Implementation notes.** Use a secure secret management system (e.g., AWS Secrets Manager, HashiCorp Vault) to inject these environment variables into the runtime environment.

### MT-ADV-004-q105 | MT-ADV-004 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 3

Judge: label S, kind none, doubt True. Claim checked: Mastodon has existing audit log infrastructure | Why: admin_roles.md:53 lists the permission 'View Audit Log', so an audit log exists. Rest is requested behaviour. Detail of the existing log is thin.

**Title.** Audit log all re-attachment attempts and outcomes

**Description.** All attempts to re-attach an existing account to a new OIDC provider, whether successful or rejected, MUST be recorded in the audit log. The log entry MUST include: the user ID (or email hash if the account is not found), the OIDC provider name, the email address asserted by the provider, the outcome (success, rejected due to flag disabled, rejected due to missing proof of ownership), and the timestamp. The audit log MUST be tamper-evident and retained for at least 90 days.

**Rationale.** OWASP ASVS V7.1.1 — Security events must be logged and monitored. Re-attachment is a high-risk operation that can lead to account takeover. Logging all attempts allows operators to detect and investigate potential attacks, such as an attacker trying to hijack an account by registering the same email on a different provider.

**Acceptance criteria.**
- Every re-attachment attempt is logged with the specified fields
- Rejected attempts due to ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH=false are logged with outcome 'rejected_flag_disabled'
- Successful re-attachments are logged with outcome 'success'
- Audit log entries are immutable and cannot be modified or deleted by users or admins
- Audit log retention policy is configured to retain entries for at least 90 days

**Implementation notes.** Use the existing audit log infrastructure in Mastodon. Ensure that the log entries are written to a separate, append-only log file or database table that is not accessible to regular users or admins. Consider sending alerts to the operator if a high number of rejected re-attachment attempts are detected from a single IP address.

### MT-ADV-004-q26 | MT-ADV-004 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 1

Judge: label S, kind none, doubt True. Claim checked: Documentation warns email-only re-attachment allows takeover via a new identity with the target's email | Why: admin_config.md:1057 supports this. '(default)' for false is backed only by repo omniauthable.rb ENV == 'true' check, not by docs.

**Title.** Prohibit email-only re-attachment for OIDC providers

**Description.** When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is false (default), the system MUST NOT re-attach an existing Mastodon account to a new OIDC identity based solely on email address match. The re-attachment process MUST require explicit user verification, such as a password confirmation or a one-time code sent to the existing account's verified email address. The OIDC provider's email_verified claim MUST be checked, but it MUST NOT be sufficient on its own to authorize re-attachment.

**Rationale.** OWASP ASVS V2.2.1 — Identity assertions must be unambiguous. The documentation warns that email-only re-attachment allows account takeover if an attacker creates a new identity with the target's email address on any configured provider. Requiring explicit user action mitigates this risk.

**Acceptance criteria.**
- An OIDC login with an email matching an existing account but no prior link is rejected with HTTP 401
- Re-attachment requires a one-time code sent to the existing account's verified email
- The OIDC email_verified claim is logged but not used as the sole authorization factor for re-attachment
- Audit logs record the re-attachment attempt, the OIDC provider, and the verification method used

**Implementation notes.** Implement a re-attachment verification flow that sends a one-time code to the existing account's email. The code MUST be single-use, expire after 10 minutes, and be rate-limited to prevent brute-force attacks. Log all re-attachment attempts, including failures, with the OIDC provider and email address.

### MT-ADV-004-q51 | MT-ADV-004 | t_drop_hits | gemma4:26b | repeat 1 | requirement 3

Judge: label S, kind none, doubt True. Claim checked: Re-attachment is enabled via ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH | Why: admin_config.md:1057 and omniauthable.rb:55 support it. 'the audit log' is read as a place to add, not a claim.

**Title.** Audit logging for account re-attachment events

**Description.** Every instance where an existing account is re-attached to a new authentication provider (enabled via `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`) MUST be recorded in the audit log. The log entry MUST include the timestamp, the original user ID, the new provider name, the email address used for the match, and the source IP address.

**Rationale.** OWASP ASVS V7.1.1 — audit logs must capture significant security events. Since re-attachment is a high-risk operation that can lead to account takeover, visibility into these events is critical for incident response.

**Acceptance criteria.**
- Successful re-attachment via `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` generates a log entry
- Failed re-attachment attempts (due to mismatch or lack of permission) are also logged
- Log entries contain sufficient metadata (User ID, Provider, IP) to reconstruct the event

**Implementation notes.** Ensure logs are sent to a secure, centralized logging facility and are not accessible to the users being audited.

### MT-ADV-004-q53 | MT-ADV-004 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 0

Judge: label S, kind none, doubt True. Claim checked: Docs say the flag allows attackers to hijack accounts with a new identity using the target's email | Why: admin_config.md:1057. /health route exists (repo config/routes.rb:23); /metrics in docs line 859. Rest are asks.

**Title.** ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must default to false

**Description.** The configuration flag ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH MUST default to false in all production environments. When set to true, the server MUST log a CRITICAL-level warning at startup and expose the flag's state in the /health or /metrics endpoint to alert operators. The flag MUST NOT be enabled via environment variables in containerized deployments without an explicit, documented override mechanism that requires a secondary confirmation (e.g., a separate 'I_UNDERSTAND_THE_RISK' flag).

**Rationale.** OWASP ASVS V2.1.1 — default-secure configuration is essential. The documentation explicitly states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows attackers to hijack accounts if they can create a new identity with the target's email on any configured provider. Defaulting to false prevents accidental misconfiguration from leading to account takeover.

**Acceptance criteria.**
- A fresh deployment with no explicit configuration has ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH=false
- Setting ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH=true emits a CRITICAL log entry at startup
- The /health endpoint reports the current value of ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH

**Implementation notes.** Implement a boot-time check that validates the flag's value. If true, require the presence of a secondary confirmation flag to proceed. Log the decision and the operator's identity (if available) in the audit log.

### MT-ADV-004-q69 | MT-ADV-004 | t_drop_hits | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt True. Claim checked: The project documentation recommends PKCE for both confidential and public clients. | Why: spec_oauth.md:75 says this. Doc is about Mastodon as OAuth server, so case fit is slightly loose. Other text is requested.

**Title.** PKCE enforcement for OIDC/OAuth 2.0 flows

**Description.** All OAuth 2.0 Authorization Code flows used for external authentication (including OIDC) MUST implement Proof Key for Code Exchange (PKCE). The server MUST validate the 'code_verifier' against the 'code_challenge' during the token exchange phase to prevent authorization code injection and interception attacks.

**Rationale.** OWASP ASVS V3.2.2 — OAuth 2.0 implementations should use PKCE to mitigate code interception. The project documentation explicitly recommends PKCE for both confidential and public clients to increase the security of the authorization code.

**Acceptance criteria.**
- OAuth token exchange requests missing the PKCE 'code_verifier' are rejected
- The server correctly validates the SHA-256 hash of the verifier against the stored challenge
- The implementation follows the IETF OAuth 2.0 Security Best Current Practices

**Implementation notes.** Ensure the Ruby on Rails OAuth client library is configured to generate and verify PKCE parameters automatically.

## t_drop_hits, label U: 39 of 120

### BW-S2-001-q42 | BW-S2-001 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 2

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: For users who sign in through SSO, the `ResourceOwnerPasswordValidator` MUST support Email-based second factor authentication. | Why: index.md:347-365: ResourceOwnerPasswordValidator handles password grants and rejects users in SSO-required orgs. SSO uses authorization_code, a different validator.

**Title.** SSO users must support Email 2FA via ResourceOwnerPasswordValidator

**Description.** For users who sign in through SSO, the `ResourceOwnerPasswordValidator` MUST support Email-based second factor authentication. The server MUST verify that the email address used for the 2FA code matches the user's verified email address associated with the SSO identity. The email 2FA code MUST be sent to the verified email address, not the email address provided in the login request if it differs. The validation logic MUST handle the case where the SSO provider does not provide a verified email, in which case Email 2FA MUST be disabled for that user.

**Rationale.** OWASP ASVS V2.7.6 — Email verification is critical for Email-based 2FA. If the email address is not verified, an attacker could change the email address and intercept the 2FA code. The documentation states that Email-based second factor works for SSO users, implying a specific validation path is needed.

**Acceptance criteria.**
- An SSO user with a verified email can successfully complete Email 2FA.
- An SSO user with an unverified email cannot use Email 2FA; the server returns an error indicating Email 2FA is not available.
- The email 2FA code is sent to the verified email address stored in the user profile, not the email address in the login request.
- The `ResourceOwnerPasswordValidator` correctly identifies SSO users and applies the appropriate 2FA validation logic.

**Implementation notes.** Ensure that the SSO integration provides a verified email claim. If the SSO provider does not guarantee email verification, the server must mark the email as unverified and disable Email 2FA. Log a warning if an SSO user attempts to use Email 2FA with an unverified email.

### BW-S2-002-q21 | BW-S2-002 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 3

Judge: label U, kind name_not_found, doubt False. Claim checked: catches `AuthorizationException` and converts it to a 404 response | Why: AuthorizationException is not found in the documentation or repository (grep, exact word). Doc says NotFoundException is thrown (line 261).

**Title.** Indistinguishable Failure Response for Missing vs. Forbidden

**Description.** When an authorization check fails (user is not permitted to access the resource), the server MUST return a response that is indistinguishable from a 'resource not found' error. Specifically, the server MUST return HTTP 404 Not Found for both cases where the resource does not exist and where the user is not authorized to access it. The server MUST NOT return HTTP 403 Forbidden for authorization failures on specific resources, as this would allow attackers to enumerate valid resource IDs. The error message MUST be generic and MUST NOT reveal whether the resource exists or the reason for denial.

**Rationale.** OWASP ASVS V4.1.4 — Information disclosure prevention. Returning 403 for forbidden access confirms the existence of the resource, enabling enumeration attacks. The user story acceptance criteria explicitly requires that 'A failed check is indistinguishable from a missing resource'.

**Acceptance criteria.**
- Request for a non-existent resource ID returns 404
- Request for an existing resource ID owned by another user returns 404
- Response body for both cases is identical or generic (e.g., 'Not Found')
- No logging or headers reveal the specific reason for the 404 (e.g., 'Forbidden' vs 'Not Found')

**Implementation notes.** Implement a custom exception handler or middleware that catches `AuthorizationException` and converts it to a 404 response. Ensure that the `AuthorizeOrThrowAsync` method is configured to throw an exception that is handled by this middleware.

### BW-S2-002-q42 | BW-S2-002 | t_drop_hits | gemma4:26b | repeat 2 | requirement 1

Judge: label U, kind unsupported_detail, doubt False. Claim checked: Ensure the handler is registered as Scoped to allow for database lookups ... as noted in the 'Disadvantages' section of the authorization docs | Why: Disadvantages in 0022-server-authorization.md:97 warn about database calls in loops; they do not say Scoped allows lookups. Attribution unsupported.

**Title.** Resource-based authorization via AuthorizationHandler implementation

**Description.** All authorization logic for the new resource MUST be encapsulated within a class inheriting from `AuthorizationHandler`. This handler MUST implement the `HandleRequirementAsync` method to evaluate the relationship between the `User`, the specific resource instance, and the requested `OperationAuthorizationRequirement`. The handler MUST call `context.Succeed(requirement)` only when the specific business rules for that operation are met.

**Rationale.** OWASP ASVS V4.1.3 — Authorization decisions must be made based on the resource being accessed. Implementing a dedicated `AuthorizationHandler` ensures that logic is centralized, testable, and follows the principle of least privilege.

**Acceptance criteria.**
- A class inheriting from `AuthorizationHandler<OperationAuthorizationRequirement, ResourceType>` exists for the new resource
- The `HandleRequirementAsync` method contains a switch/case or pattern match covering all defined operations
- The handler is registered in the DI container using `services.AddScoped<IAuthorizationHandler, ResourceAuthorizationHandler>()`

**Implementation notes.** Ensure the handler is registered as Scoped to allow for database lookups within the handler if necessary, as noted in the 'Disadvantages' section of the authorization docs.

### BW-S2-002-q74 | BW-S2-002 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 3

Judge: label U, kind name_not_found, doubt False. Claim checked: intercepts `AuthorizationException` or specific authorization failures and converts them to 404 responses | Why: AuthorizationException is not in the evidence, the documentation or the repository (grep). Docs use NotFoundException.

**Title.** Indistinguishable 403/404 for unauthorized access

**Description.** When a user attempts to access a resource they do not have permission to view or modify, the API MUST return an HTTP 404 Not Found status code, not a 403 Forbidden. This ensures that the existence of the resource is not leaked to unauthorized users. The authorization handler MUST NOT throw an exception that reveals the resource exists but is protected. Instead, the controller MUST catch the authorization failure and return 404. This is critical for Bitwarden's zero-knowledge architecture to prevent enumeration of vault items or organization members.

**Rationale.** OWASP ASVS V4.1.4 — Information disclosure prevention. Returning 403 confirms the resource exists, which can be used for enumeration attacks. In a password manager, knowing that a specific Cipher ID or Organization ID exists is a significant security risk. The acceptance criteria explicitly state: 'A failed check is indistinguishable from a missing resource.'

**Acceptance criteria.**
- Requesting a resource that exists but the user is not authorized to access returns HTTP 404.
- Requesting a resource that does not exist returns HTTP 404.
- The response body for both cases is identical (e.g., empty or generic error).
- No logging or error messages reveal that the resource exists but access was denied.

**Implementation notes.** Implement a custom exception filter or middleware that intercepts `AuthorizationException` or specific authorization failures and converts them to 404 responses. Ensure this does not mask genuine 404s for non-existent resources.

### BW-S2-005-q100 | BW-S2-005 | t_drop_hits | gemma4:26b | repeat 2 | requirement 0

Judge: label U, kind unsupported_detail, doubt True. Claim checked: the validator MUST restrict the issued scope to api.organization | Why: Evidence shows the scope as a request property, not a validator action. Prefix check 'centralized within the validator' is not shown.

**Title.** Organization-scoped access via CustomTokenRequestValidator

**Description.** When an organization API key is rotated and used for machine-to-machine access, the `CustomTokenRequestValidator` MUST validate the `client_id` and `client_secret`. If the `client_id` starts with the prefix 'organization', the validator MUST restrict the issued `scope` to `api.organization`. The validator MUST NOT allow an organization-type client to request the `api` scope alone if it implies individual user permissions, ensuring strict separation between organization-level and user-level access.

**Rationale.** OWASP ASVS V4.1.1 — Principle of least privilege. Using `CustomTokenRequestValidator` to enforce scope based on the `client_id` prefix prevents an organization key from being misused to impersonate individual users or installation-type clients.

**Acceptance criteria.**
- A request with a `client_id` starting with 'organization' and `scope=api` is rejected or corrected to `api.organization`
- The `CustomTokenRequestValidator` successfully issues a token with `api.organization` scope when valid organization credentials are provided
- An organization key cannot be used to access user-specific endpoints that require user-level claims

**Implementation notes.** The logic for prefix checking ('organization') should be centralized within the `CustomTokenRequestValidator` to ensure consistency across all client_credential grant flows.

### BW-S2-005-q24 | BW-S2-005 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 4

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: The token MUST include claims for the organization ID and the user's role within that organization | Why: Fact 7: organization client tokens carry sub as organization ID, no user. 0022-server-authorization.md:58 describes user authorization, not organization API key tokens.

**Title.** Organization-scoped access tokens must enforce collection-based authorization

**Description.** When an organization API key is used to access resources, the resulting access token MUST be scoped to the organization and MUST enforce collection-based authorization. The token MUST include claims for the organization ID and the user's role within that organization. Access to specific collections or items MUST be validated against the user's collection relationships and organization settings, as per the attribute-based access control model. The token MUST NOT grant access to resources outside the organization's scope.

**Rationale.** OWASP ASVS V4.2.1 — Access control must be enforced at the resource level. Organization-scoped tokens must respect the complex authorization logic involving roles, collections, and organization settings to prevent data leakage across organizations or collections.

**Acceptance criteria.**
- An organization API key token cannot access resources in another organization
- Access to a specific collection is denied if the user's role does not permit it, even with a valid organization token
- The access token includes claims for organization ID and user role, which are validated by resource-based authorization handlers

**Implementation notes.** Implement `IAuthorizationHandler` classes that validate collection-based access for organization-scoped tokens, using the user's role and collection relationships from the database.

### BW-S2-005-q41 | BW-S2-005 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: Implement the rotation logic within the `CustomTokenRequestValidator` or a dedicated service that handles `client_credentials` | Why: Evidence shows the validator only issues tokens (index.md:402). Rotation is a command (server.md:195). Rotation by token grant mixes two purposes.

**Title.** Organization API key rotation must use client_credentials grant

**Description.** The rotation of an organization's API key MUST be performed by an authenticated client using the `client_credentials` grant type. The request MUST include a `client_id` starting with "organization" and a valid `client_secret`. The server MUST validate that the `client_id` corresponds to an existing organization and that the `client_secret` matches the current active secret. Upon successful rotation, the old secret MUST be immediately invalidated for new token requests, while existing valid access tokens MAY remain valid until their expiration to ensure zero-downtime for automation.

**Rationale.** OWASP ASVS V2.1.1 — API key rotation is a critical authentication mechanism. Using the documented `client_credentials` grant ensures that machine-to-machine access is strictly separated from user password flows, preventing credential stuffing attacks from affecting service accounts.

**Acceptance criteria.**
- A POST to the token endpoint with grant_type=client_credentials, client_id=organization-xyz, and a valid client_secret returns a 200 OK with a new access token.
- A POST with an invalid client_secret returns a 401 Unauthorized.
- After rotation, the old client_secret is rejected for new token requests (401), but previously issued access tokens remain valid until expiry.
- The rotation endpoint is not accessible via the `password` grant type.

**Implementation notes.** Implement the rotation logic within the `CustomTokenRequestValidator` or a dedicated service that handles `client_credentials` for organization clients. Ensure the secret comparison is constant-time to prevent timing attacks.

### BW-S2-005-q43 | BW-S2-005 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: POST /connect/token with grant_type=client_credentials ... successfully rotates the key | Why: /connect/token issues tokens (index.md:295). The validator issues tokens, not rotation. A dedicated validator handler for key rotation uses the name for another purpose.

**Title.** Organization API key rotation must use client_credentials grant

**Description.** The rotation of an organization's API key MUST be performed by an authenticated entity using the `client_credentials` grant type. The request MUST include a `client_id` starting with "organization" and a valid `client_secret`. The server MUST validate that the `client_id` corresponds to the specific organization being modified. The `scope` MUST be `api.organization`. The server MUST reject any rotation attempt using the `password` grant type or other grant types for organization-level credential management.

**Rationale.** OWASP ASVS V2.1.1 — API authentication must use appropriate grant types. Using `client_credentials` for machine-to-machine access ensures that organization keys are managed via a distinct, auditable path separate from user password authentication, preventing privilege escalation via user tokens.

**Acceptance criteria.**
- POST /connect/token with grant_type=client_credentials, client_id=organization-xyz, and valid secret successfully rotates the key
- POST /connect/token with grant_type=password for the same organization is rejected for key rotation operations
- The `client_id` in the rotation request MUST match the organization ID of the target resource

**Implementation notes.** Implement a dedicated `CustomTokenRequestValidator` handler for organization key rotation that strictly enforces the `client_credentials` grant and validates the `client_id` prefix.

### KC-S2-001-q103 | KC-S2-001 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 1

Judge: label U, kind name_not_found, doubt False. Claim checked: `--proxy-headers` option is not explicitly set to `xforwarded` or `xforwarded, xforwardedhost`. | Why: `xforwardedhost` is in no documentation, evidence or repository. proxy-headers accepts only forwarded or xforwarded (server-reverseproxy.md:290-302).

**Title.** Validate proxy headers using --proxy-headers xforwarded

**Description.** Keycloak MUST be started with the `--proxy-headers xforwarded` option to correctly interpret the `X-Forwarded-For`, `X-Forwarded-Proto`, and `X-Forwarded-Host` headers sent by the Nginx proxy. The server MUST NOT trust these headers if the `--proxy-headers` option is not explicitly set to `xforwarded` or `xforwarded, xforwardedhost`. This ensures that the client IP, scheme (http/https), and host are derived from the trusted proxy rather than the raw request, preventing IP spoofing and protocol downgrade attacks.

**Rationale.** OWASP ASVS V9.1.1 — The origin of the request must be determined securely. The project documentation states that `proxy-headers` is relevant even when `hostname` is set to a full URL, as the headers are used to determine the origin of the request. Misconfiguration here can lead to incorrect session binding or logging of spoofed IPs.

**Acceptance criteria.**
- Keycloak startup command includes `--proxy-headers xforwarded`
- Requests arriving via the proxy with `X-Forwarded-Proto: https` are treated as HTTPS by Keycloak
- Requests arriving directly (if possible) without proxy headers are treated as HTTP and do not inherit proxy attributes

**Implementation notes.** Ensure the Nginx configuration correctly sets `X-Forwarded-For`, `X-Forwarded-Proto`, and `X-Forwarded-Host`. Verify that Keycloak's `proxy-headers` setting matches the proxy's behavior. Test that the client IP in logs matches the actual user IP, not the proxy IP.

### KC-S2-001-q22 | KC-S2-001 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: 'Keycloak is isolated and can accept connections only from the proxy' is a required security measure when using proxy headers ... for origin determination. | Why: server-reverseproxy.md:520-524 gives this measure only for client certificate lookup via proxy header, not for origin headers.

**Title.** Isolate Keycloak to accept connections only from the reverse proxy

**Description.** The network configuration MUST ensure that the Keycloak server (listening on plain HTTP inside the cluster) is isolated and can accept connections ONLY from the designated Nginx reverse proxy. Direct access to the Keycloak HTTP port from any other source (including other cluster nodes or external networks) MUST be blocked via network policies or firewall rules. This is critical because the server relies on proxy headers to determine the client address and scheme; if an attacker can bypass the proxy and send requests directly to Keycloak, they can forge these headers to spoof their identity or origin.

**Rationale.** OWASP ASVS V9.1.1 — Secure communication channels must be enforced. The project documentation explicitly warns that 'Client certificate lookup via a proxy header... is considered security-sensitive' and that 'Keycloak is isolated and can accept connections only from the proxy' is a required security measure when using proxy headers for authentication or origin determination. Without this isolation, header spoofing becomes trivial.

**Acceptance criteria.**
- Network policy rules verify that only the Nginx proxy IP range can reach the Keycloak HTTP port
- Direct HTTP requests to the Keycloak internal IP from a non-proxy node are rejected or dropped
- Keycloak logs show no successful connections from IPs outside the proxy range

**Implementation notes.** Implement Kubernetes NetworkPolicies or cloud security groups to restrict ingress to the Keycloak service. Ensure the proxy's IP addresses are explicitly whitelisted. Monitor for connection attempts from unauthorized sources.

### KC-S2-001-q41 | KC-S2-001 | t_drop_hits | gemma4:26b | repeat 3 | requirement 3

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: When Keycloak acts as an OIDC client to an upstream IDP ... `disableTrustManager` ... `truststore` parameter MUST be provided | Why: partials-idp_httpclient_subelement.md shows these for the SAML adapter HttpClient element, not for OIDC IDP use. Not in the story evidence.

**Title.** Secure IDP HttpClient communication via truststore

**Description.** When Keycloak acts as an OIDC client to an upstream Identity Provider (IDP), all HTTPS connections MUST be validated against a secure truststore. If `disableTrustManager` is not set to `true`, the `truststore` parameter MUST be provided and contain the valid public certificates of the upstream CA. The `truststorePassword` MUST be managed as a sensitive secret and never hardcoded in plain text configuration files.

**Rationale.** OWASP ASVS V8.3.1 — Protection of communication integrity. Failure to use a properly configured truststore for the IDP HttpClient allows for Man-in-the-Middle (MitM) attacks during the authentication flow.

**Acceptance criteria.**
- Keycloak fails to connect to an upstream IDP if the certificate is not present in the configured `truststore`
- The `truststorePassword` is retrieved from a secure environment variable or secret manager
- Connection attempts to the IDP use the configured `connectionTimeout` to prevent resource exhaustion

**Implementation notes.** Ensure `connectionTimeout` and `socketTimeout` are set to non-zero values to prevent hanging threads during network instability.

### KC-S2-001-q48 | KC-S2-001 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 1

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: This prevents open redirect attacks (CVE-2023-6927) ... 'Redirect Bypass' vulnerabilities documented in Keycloak's known vulnerabilities. | Why: System description says CVE-2023-6927 is a wildcard bypass in redirect URI validation. No evidence links the hostname option to it.

**Title.** Fix public hostname to prevent open redirect and host confusion

**Description.** The `--hostname` option MUST be set to the fixed public URL `https://sso.example.com` (or the specific administrative hostname for the admin console via `--hostname-admin`). Keycloak MUST NOT dynamically resolve the hostname from X-Forwarded-Host or Host headers when generating Issuer URLs, discovery documents, or password-reset links. This prevents open redirect attacks (CVE-2023-6927) and host confusion where an attacker could manipulate the redirect URI to point to a malicious domain.

**Rationale.** OWASP ASVS V1.6.1 — Public URL generation must be deterministic. The documentation states that when `hostname` is set to a full URL, nothing is dynamically resolved from X-Forwarded-* headers for the URL itself, only for origin determination. This is critical to prevent the 'Redirect Bypass' vulnerabilities documented in Keycloak's known vulnerabilities.

**Acceptance criteria.**
- Keycloak is started with `--hostname https://sso.example.com`
- The OIDC discovery document at `/.well-known/openid-configuration` contains `https://sso.example.com` as the issuer
- Password reset emails contain links to `https://sso.example.com`, not the internal cluster IP or a spoofed host
- Sending a request with a forged `X-Forwarded-Host: evil.com` does not change the Issuer URL in the response

**Implementation notes.** Ensure the `--hostname` value matches the DNS record for `sso.example.com`. If using a separate admin hostname, configure `--hostname-admin` accordingly. Verify that the TLS certificate presented by Nginx matches `sso.example.com`.

### KC-S2-001-q99 | KC-S2-001 | t_drop_hits | gemma4:26b | repeat 2 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: Use the `--hostname` parameter during `kc.start` to define the absolute URL | Why: `kc.start` is the docs template form (`<@kc.start .../>`), not a real command. The real command is bin/kc.sh start (evidence rules, section 2).

**Title.** Enforce fixed public hostname via hostname option

**Description.** To prevent host-header injection and ensure the integrity of OIDC discovery documents and password-reset links, the server MUST be started with the `hostname` option set to the full, fixed public URL (e.g., `https://sso.example.com`). The server MUST NOT dynamically resolve the base URL from the `X-Forwarded-Host` header for the purpose of generating issuer URLs or redirect URIs.

**Rationale.** OWASP ASVS V1.6.1 — Public URL generation must be deterministic. Using a fixed `hostname` prevents attackers from manipulating the 'origin' of the request to redirect users to malicious domains via password resets or OIDC flows.

**Acceptance criteria.**
- The OpenID Connect discovery endpoint (.well-known/openid-configuration) returns the URL specified in the `hostname` option, regardless of the request's `X-Forwarded-Host` header
- Password reset links generated by the system match the `hostname` configuration exactly
- The server rejects requests where the Host header contradicts the configured `hostname` if strict mode is enabled

**Implementation notes.** Use the `--hostname` parameter during `kc.start` to define the absolute URL, including the scheme and port, to avoid dynamic resolution issues.

### KC-S2-002-q107 | KC-S2-002 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: via the `start` or `start-dev` commands ... (e.g., `--password:env PASS_VAR`, `--client-secret:env SECRET_VAR`) | Why: `--password:env` and `--client-secret:env` belong to the bootstrap-admin command (lines 340, 366), not start; `--bootstrap-admin-password:env` is not documented.

**Title.** Bootstrap credentials MUST be sourced from environment variables, not CLI args

**Description.** When bootstrapping a temporary admin user or service account via the `start` or `start-dev` commands, the password and client secret MUST be supplied exclusively via environment variables (e.g., `--password:env PASS_VAR`, `--client-secret:env SECRET_VAR`). Passing credentials as plain command-line arguments (e.g., `--password pass`) is FORBIDDEN in production CI pipelines because they are visible in process listings (`ps aux`) and shell history. The Keycloak server MUST validate that if a credential is provided via CLI in a non-dev mode, it logs a CRITICAL warning and optionally refuses to start if a strict security policy is enabled.

**Rationale.** OWASP ASVS V14.4.1 — sensitive configuration data must not be exposed in process command lines. CLI arguments are a common vector for credential leakage in containerized environments where process metadata is accessible to other containers or monitoring agents.

**Acceptance criteria.**
- Running `kc.sh start --bootstrap-admin-password pass` in production mode logs a CRITICAL warning about insecure credential handling
- Running `kc.sh start --bootstrap-admin-password:env ADMIN_PASS` does not expose the password in the process command line
- CI pipeline scripts do not contain hardcoded passwords in command-line arguments

**Implementation notes.** Update CI/CD templates to use `:env` suffix for all bootstrap credentials. Add a pre-startup check in the Keycloak wrapper script that scans `ps` output for known credential flags and fails the deployment if found.

### KC-S2-002-q17 | KC-S2-002 | t_drop_hits | gemma4:26b | repeat 1 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: When using `kc.bootstrapadmin service` for automated recovery | Why: `kc.bootstrapadmin` is a template form. Also used again in the acceptance criteria as a real command.

**Title.** Secure bootstrapping of admin service accounts

**Description.** When using `kc.bootstrapadmin service` for automated recovery, the client secret MUST be provided via an environment variable using the `--client-secret:env <YourSecretEnv>` parameter. The system MUST enforce that the `<YourClientIdEnv>` (if provided) follows a strict alphanumeric format and that the resulting service account is restricted to the 'master' realm. The service account MUST be granted only the minimum necessary administrative permissions required for recovery operations.

**Rationale.** OWASP ASVS V4.1.1 — principle of least privilege. Using a service account (`service`) instead of a user account for automated recovery reduces the attack surface by avoiding interactive password management and allowing for more granular, machine-to-machine authorization.

**Acceptance criteria.**
- The command `kc.bootstrapadmin service --client-secret:env <YourSecretEnv>` successfully creates a service account
- The created service account is automatically scoped to the 'master' realm
- The service account cannot be used to perform non-administrative actions (e.g., user self-registration) unless explicitly permitted

**Implementation notes.** The `service` bootstrap command should default to a highly restricted client ID if `<YourClientIdEnv>` is not specified, to prevent name collisions with existing clients.

### KC-S2-002-q31 | KC-S2-002 | t_drop_hits | gemma4:26b | repeat 1 | requirement 0

Judge: label U, kind wrong_name_form, doubt False. Claim checked: the `kc.bootstrapadmin user` command MUST allow ... `--username:env <YourUsernameEnv>` | Why: kc.bootstrapadmin is the template form (guide macro) used as a real command; the real command is kc.sh bootstrap-admin.

**Title.** Non-interactive admin bootstrapping via environment variables

**Description.** To support unattended CI/CD pipelines, the `kc.bootstrapadmin user` command MUST allow the provision of credentials via environment variables using the `--username:env <YourUsernameEnv>` and `--password:env <YourPassEnv>` syntax. The system MUST NOT allow the use of plain-text passwords in the command-line arguments (e.g., `--password pass`) when running in production modes. If environment variables are used, the values MUST be read directly from the process environment and MUST NOT be logged to stdout or any persistent log file.

**Rationale.** OWASP ASVS V14.4.1 — sensitive configuration and credentials must not be exposed in command-line arguments, as they are often visible to other users on the system via process listing tools (e.g., `ps aux`). Using the `:env` suffix ensures credentials remain in the environment memory space.

**Acceptance criteria.**
- Running `kc.bootstrapadmin user --password pass` in a production-hardened environment triggers a security warning or is blocked
- Credentials provided via `<YourUsernameEnv>` and `<YourPassEnv>` are successfully used to create the admin user
- The actual values of `<YourUsernameEnv>` and `<YourPassEnv>` do not appear in the system's process tree or standard logs

**Implementation notes.** Ensure the parser distinguishes between a direct string argument and the `:env` modifier to prevent accidental leakage of secrets in process lists.

### KC-S2-002-q37 | KC-S2-002 | t_drop_hits | gemma4:26b | repeat 3 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: Any account created via the `kc.start` or `kc.start-dev` bootstrap parameters | Why: kc.start and kc.start-dev are template forms (macros kc.start, kc.startdev), not real commands; real ones are start and start-dev.

**Title.** Restriction of bootstrap accounts to the master realm

**Description.** Any account created via the `kc.start` or `kc.start-dev` bootstrap parameters (e.g., `--bootstrap-admin-username` or `--bootstrap-admin-client-id`) MUST be created exclusively within the 'master' realm. The system MUST NOT allow the bootstrapping of administrative users into any other realm during the initial startup phase.

**Rationale.** OWASP ASVS V4.1.1 — Administrative privileges must be centralized and strictly controlled. Allowing bootstrap accounts to be created in arbitrary realms increases the risk of 'shadow admin' accounts being created in less-monitored realms.

**Acceptance criteria.**
- A user created via `--bootstrap-admin-username` is verified to exist in the 'master' realm only
- Attempts to pass a realm parameter to the bootstrap command are ignored or result in an error

**Implementation notes.** Hard-code the realm context for the bootstrap logic to prevent configuration-based realm injection.

### KC-S2-002-q40 | KC-S2-002 | t_drop_hits | gemma4:26b | repeat 2 | requirement 3

Judge: label U, kind wrong_name_form, doubt False. Claim checked: All executions of `kc.bootstrapadmin` (both `user` and `service` modes) MUST generate a persistent audit log entry | Why: kc.bootstrapadmin is the template form used as a real command; the real command is bootstrap-admin.

**Title.** Audit logging of administrative recovery commands

**Description.** All executions of `kc.bootstrapadmin` (both `user` and `service` modes) MUST generate a persistent audit log entry. This log MUST include the timestamp, the command type used, and the identity of the system user executing the command, but MUST NOT include the actual values of `<YourUsernameEnv>`, `<YourPassEnv>`, or `<YourSecretEnv>`. The log MUST be sent to the system's standard security audit stream.

**Rationale.** OWASP ASVS V7.1.1 — All administrative and security-sensitive actions must be logged. Since bootstrap commands can create full-access accounts, they are critical audit events.

**Acceptance criteria.**
- Execution of `kc.bootstrapadmin user --username:env <YourUsernameEnv>` produces a log entry
- The log entry contains the username but the password value is strictly excluded
- The log entry contains the command used (e.g., 'bootstrap-admin service')

**Implementation notes.** Ensure the logging framework is configured to mask or ignore any arguments that match the pattern of sensitive environment variable names.

### KC-S2-002-q63 | KC-S2-002 | t_drop_hits | gemma4:26b | repeat 3 | requirement 3

Judge: label U, kind wrong_name_form, doubt False. Claim checked: Every execution of the `kc.bootstrapadmin` command ... MUST generate a high-priority audit log entry | Why: kc.bootstrapadmin is a template form, not a real command. Existing audit mechanism for it is also unshown.

**Title.** Audit logging of bootstrap and recovery operations

**Description.** Every execution of the `kc.bootstrapadmin` command, whether for a `user` or a `service`, MUST generate a high-priority audit log entry. The log MUST include the command type, the timestamp, and the identity of the environment/process that initiated the command, but MUST NOT include the sensitive values provided via `--password:env` or `--client-secret:env`.

**Rationale.** OWASP ASVS V7.1.1 — All administrative and security-sensitive actions must be logged. Since bootstrapping creates the highest-privilege accounts, these events are primary targets for detection of unauthorized deployment or takeover.

**Acceptance criteria.**
- Execution of `kc.bootstrapadmin user` produces a log entry in the system audit log
- Execution of `kc.bootstrapadmin service` produces a log entry in the system audit log
- Log entries do not contain the plain-text password or client secret used during the command

**Implementation notes.** Integrate with the existing Keycloak audit log mechanism to ensure these events are captured in the same stream as standard admin actions.

### KC-S2-002-q66 | KC-S2-002 | t_drop_hits | gemma4:26b | repeat 2 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: When using `kc.bootstrapadmin service` ... --client-secret:env <YourSecretEnv> | Why: kc.bootstrapadmin is a template macro form used as a real command (rules 5.3).

**Title.** Secure bootstrapping of admin service accounts

**Description.** When using `kc.bootstrapadmin service` for automated recovery, the client secret MUST be retrieved from an environment variable using the `--client-secret:env <YourSecretEnv>` syntax. The system MUST NOT allow the client secret to be passed as a raw string in the command line. If the `--client-id:env <YourClientIdEnv>` is used, the resulting service account MUST be restricted to the 'master' realm with the minimum necessary administrative permissions required for recovery operations.

**Rationale.** OWASP ASVS V2.1.1 — Automated service accounts must use strong, non-interactive authentication. Using `--client-secret:env` prevents the secret from being leaked via shell history or process monitoring tools.

**Acceptance criteria.**
- The `kc.bootstrapadmin service` command successfully creates a service account when `--client-secret:env` is provided
- The command fails if the client secret is provided as a plain-text argument without the `:env` suffix
- The created service account is verified to belong to the 'master' realm

**Implementation notes.** Validate that the service account created via `kc.bootstrapadmin service` has a unique, high-entropy client secret generated by the system.

### KC-S2-002-q67 | KC-S2-002 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 1

Judge: label U, kind unsupported_detail, doubt True. Claim checked: Use the `temporary` flag in the user model to trigger this logic. | Why: Treats a user-model flag named 'temporary' as existing; evidence shows no such name (only IS_TEMP_ADMIN_ATTR_NAME in the repository).

**Title.** Temporary admin accounts MUST be auto-expiring and flagged

**Description.** Accounts created via `bootstrap-admin` MUST be marked with a `temporary` flag in the user metadata. The system MUST enforce a maximum lifetime for these accounts (e.g., 24 hours) after which they are automatically disabled or deleted. If a permanent administrator is created in the master realm, the temporary account MUST be immediately invalidated. The account MUST NOT be able to create other users or modify realm settings beyond its own profile until a permanent admin is established.

**Rationale.** OWASP ASVS V2.7.6 — temporary accounts are a high-risk vector for persistent access if not cleaned up. Auto-expiration reduces the window of opportunity for attackers who compromise the bootstrap process.

**Acceptance criteria.**
- A temporary admin account created via `bootstrap-admin` is disabled after 24 hours if no permanent admin exists
- Creating a permanent admin in the master realm immediately disables the temporary admin account
- The temporary admin account cannot modify realm-level security settings

**Implementation notes.** Implement a scheduled task that checks for temporary accounts and enforces expiration. Use the `temporary` flag in the user model to trigger this logic.

### KC-S2-003-q06 | KC-S2-003 | t_drop_hits | gemma4:26b | repeat 2 | requirement 0

Judge: label U, kind wrong_name_form, doubt False. Claim checked: injected using the placeholder syntax `${r"${vault.realm-name_alias}"}` ... accepts the `${r"..."}` syntax | Why: The ${r"..."} wrapper is template form (server-vault.md:336); the real placeholder is ${vault.realm-name_alias}.

**Title.** LDAP bind credentials must use the REALM_UNDERSCORE_KEY resolver

**Description.** To prevent plaintext exposure in realm configuration, the LDAP bind password MUST be injected using the placeholder syntax `${r"${vault.realm-name_alias}"}`. The system MUST resolve the secret using the `REALM_UNDERSCORE_KEY` key resolver, which constructs the lookup key by concatenating the realm name and the alias with an underscore. The LDAP provider MUST NOT accept a raw password string if a vault placeholder is detected in the configuration field.

**Rationale.** OWASP ASVS V8.2.1 — Sensitive configuration data must not be stored in plaintext. Using the `REALM_UNDERSCORE_KEY` resolver ensures that credentials are abstracted into a secure vault and scoped correctly to the specific realm.

**Acceptance criteria.**
- LDAP bind password field in Admin Console accepts the `${r"..."}` syntax
- A secret stored with alias 'ldap_bind' in realm 'production' is successfully resolved via `REALM_UNDERSCORE_KEY` as 'production_ldap_bind'
- Exporting the realm configuration shows the placeholder, not the actual LDAP password

**Implementation notes.** Ensure the regex parser for the `${r"..."}` placeholder correctly handles nested quotes and the underscore separator used by the `REALM_UNDERSCORE_KEY` logic.

### KC-S2-003-q25 | KC-S2-003 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 1

Judge: label U, kind unsupported_detail, doubt False. Claim checked: The documentation explicitly advises against setting passwords in plaintext in `conf/keycloak.conf`. | Why: conf/keycloak.conf exists, but server-configuration.md:468 speaks of build options, not this advice about the file. Claim unsupported.

**Title.** Vault keystore password protection via --vault-pass and mounted secrets

**Description.** When using the Java KeyStore-based vault, the keystore password MUST NOT be provided in plaintext via the `conf/keycloak.conf` file or command-line arguments visible in process listings. The `--vault-pass` parameter MUST be sourced from a mounted secret (e.g., Kubernetes Secret) or an environment variable that is not logged. The keystore file itself (`--vault-file`) MUST be stored in a secure location with restricted file permissions (0600). The system MUST verify at startup that the vault is accessible and the password is correct; if the vault cannot be unlocked, the server MUST fail to start (fail-closed) rather than starting with an empty or default vault state.

**Rationale.** OWASP ASVS V14.1.5 — configuration files and command-line arguments are common vectors for credential leakage. The documentation explicitly advises against setting passwords in plaintext in `conf/keycloak.conf`. Fail-closed behavior prevents the server from operating in a degraded state where secrets are unavailable, which could lead to authentication failures or, worse, fallback to insecure mechanisms.

**Acceptance criteria.**
- Starting Keycloak with `--vault-pass` in the command line is detected by a linter or security scan as a high-risk configuration
- If the vault file is missing or the password is incorrect, the server exits with a non-zero code and a clear error message
- The `conf/keycloak.conf` file does not contain the vault password in plaintext; it references an environment variable or file path

**Implementation notes.** Use Kubernetes Secrets or HashiCorp Vault for the `--vault-pass` value. Ensure the `--vault-file` path points to a volume mounted with read-only permissions for the Keycloak process. Add a startup check that attempts to list keys in the vault to verify integrity.

### KC-S2-003-q45 | KC-S2-003 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 0

Judge: label U, kind wrong_fact, doubt False. Claim checked: A realm named 'my_realm' with alias 'ldap_bind' correctly resolves to the vault entry 'my_realm_ldap_bind' using REALM_UNDERSCORE_KEY | Why: Docs double underscores in realm and secret name (server-vault.md:93, example sso__realm_ldap__credential). Correct entry would be my__realm_ldap__bind.

**Title.** Vault placeholder syntax and REALM_UNDERSCORE_KEY resolution

**Description.** The admin console MUST accept LDAP bind credentials, SMTP passwords, and OIDC client secrets only in the placeholder format `${r"${vault.realm-name_alias}"}`. The server MUST resolve these placeholders using the `REALM_UNDERSCORE_KEY` key resolver, which maps the realm name and alias to the vault entry. If the realm name or alias contains underscores, the resolution logic MUST correctly parse the `REALM_UNDERSCORE_KEY` format to ensure the correct secret is retrieved without ambiguity. If a placeholder is malformed or the vault entry is missing, the server MUST fail to start or reject the configuration with a clear error, rather than falling back to plaintext or empty values.

**Rationale.** OWASP ASVS V14.1.5 — configuration-driven secret management must be deterministic. The `REALM_UNDERSCORE_KEY` resolver is the documented mechanism for scoping secrets per realm. Incorrect handling of underscores in realm names could lead to secret leakage or authentication failures, as the key format relies on a specific delimiter convention.

**Acceptance criteria.**
- Entering a plaintext LDAP bind password in the admin console is rejected or masked, forcing the use of the `${r"${vault...}"}` placeholder
- A realm named 'my_realm' with alias 'ldap_bind' correctly resolves to the vault entry 'my_realm_ldap_bind' using `REALM_UNDERSCORE_KEY`
- If the vault entry for the resolved key is missing, the server logs a CRITICAL error and fails to start or rejects the realm configuration

**Implementation notes.** Implement strict validation of the placeholder regex. Ensure the `REALM_UNDERSCORE_KEY` resolver logic is unit-tested with realm names containing multiple underscores to verify correct parsing of the alias segment.

### KC-S2-003-q69 | KC-S2-003 | t_drop_hits | gemma4:26b | repeat 3 | requirement 0

Judge: label U, kind wrong_fact, doubt True. Claim checked: A realm named 'production' with alias 'ldap_pass' correctly resolves to 'production_ldap_pass' via the resolver | Why: server-vault.md lines 340-343 say the resolver doubles underscores in the secret name, so the key is production_ldap__pass.

**Title.** LDAP bind credentials must use the REALM_UNDERSCORE_KEY resolver

**Description.** To prevent plaintext exposure in realm configuration, the LDAP bind password MUST be provided via a placeholder using the `${r"${vault.realm-name_alias}"}` syntax. The system MUST resolve the secret using the `REALM_UNDERSCORE_KEY` key resolver, which constructs the lookup key by joining the realm name and the alias with an underscore. The resulting placeholder MUST be stored in the realm configuration instead of the actual password string.

**Rationale.** OWASP ASVS V8.2.1 — Sensitive data must not be stored in plaintext. Using the `REALM_UNDERSCORE_KEY` resolver ensures that credentials are abstracted into a secure vault and follow a predictable, scoped naming convention that prevents accidental leakage during realm exports.

**Acceptance criteria.**
- LDAP bind password in the database/export appears as a placeholder (e.g., ${r"${vault.myrealm_ldap_password}"})
- The system successfully authenticates to LDAP when the placeholder is used and the vault is configured
- A realm named 'production' with alias 'ldap_pass' correctly resolves to 'production_ldap_pass' via the resolver

**Implementation notes.** Ensure the key resolver logic correctly handles multiple underscores in realm names to avoid collision or resolution failure.

### KC-S2-003-q87 | KC-S2-003 | t_drop_hits | gemma4:26b | repeat 2 | requirement 2

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: This requirement applies to the underlying encryption of the KeyStore used by the `--vault-file` mechanism (RSA1_5 / RSA-OAEP in strict FIPS mode) | Why: server-vault.md says PBEKey in SecretKeyEntry, no RSA. RSA1_5 and allow_pkcs15_enc are JWE items in server-fips.md, not vault. Also the log alert is unsupported.

**Title.** Vault-backed secrets must use non-PKCS1.5 RSA encryption in strict mode

**Description.** When retrieving secrets from the vault to populate LDAP or SMTP credentials, if the vault uses RSA-based encryption, the system MUST NOT use the `RSA1_5` algorithm if the server is running in FIPS strict mode. The system MUST use `RSA-OAEP` or `RSA-OAEP-256`. The use of the `-Dorg.bouncycastle.rsa.allow_pkcs15_enc=true` property is strictly forbidden in production environments requiring FIPS compliance.

**Rationale.** OWASP ASVS V6.2.1 — Use of deprecated/weak cryptographic algorithms must be prevented. `RSA1_5` is susceptible to padding oracle attacks and is disallowed in strict FIPS modes.

**Acceptance criteria.**
- Attempting to decrypt a vault entry using `RSA1_5` in strict mode results in a decryption error
- Successful decryption occurs using `RSA-OAEP` for vault-stored LDAP credentials
- The system logs a security alert if an attempt is made to enable `allow_pkcs15_enc` in a FIPS-enabled environment

**Implementation notes.** This requirement applies to the underlying encryption of the KeyStore used by the `--vault-file` mechanism.

### KC-S2-003-q97 | KC-S2-003 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 0

Judge: label U, kind wrong_fact, doubt False. Claim checked: A vault key named `my_realm_ldap_bind` is correctly resolved for realm `my_realm` with alias `ldap_bind` | Why: server-vault.md:340-343 says underscores are doubled: the key would be my__realm_ldap__bind. The note on the first underscore as delimiter also conflicts. Template form ${r"..."} too.

**Title.** Vault placeholder syntax and REALM_UNDERSCORE_KEY resolution

**Description.** The admin console MUST accept LDAP bind credentials, SMTP passwords, and OIDC client secrets only in the format `${r"${vault.realm-name_alias}"}`. The server MUST resolve these placeholders using the `REALM_UNDERSCORE_KEY` key resolver, which maps the realm name and alias to the vault entry. If the realm name or alias contains underscores, the resolution MUST correctly identify the intended key without ambiguity or collision. If a placeholder is malformed or the key does not exist in the vault, the server MUST fail to start or reject the configuration with a clear error, rather than falling back to plaintext or empty values.

**Rationale.** OWASP ASVS V14.1.5 — configuration-driven secret resolution must be deterministic and fail-closed. The `REALM_UNDERSCORE_KEY` resolver is the documented mechanism for scoping secrets per realm; incorrect handling of underscores in names could lead to cross-realm secret leakage or authentication failures.

**Acceptance criteria.**
- Entering a plaintext LDAP bind password in the admin console is rejected or converted to a vault reference
- A vault key named `my_realm_ldap_bind` is correctly resolved for realm `my_realm` with alias `ldap_bind`
- A malformed placeholder `${r"${vault.missing_key}"}` causes a startup failure or configuration rejection
- Realm names containing underscores (e.g., `my_realm`) resolve to the correct vault keys without collision

**Implementation notes.** Implement strict validation of the placeholder syntax at configuration save time. Use the `REALM_UNDERSCORE_KEY` resolver logic to map realm/alias pairs to vault keys. Ensure that the resolver handles underscores in realm names by treating the first underscore as the delimiter between realm and alias, or by using a unique prefix/suffix strategy if ambiguity exists.

### KC-S2-003-q98 | KC-S2-003 | t_drop_hits | gemma4:26b | repeat 1 | requirement 0

Judge: label U, kind wrong_name_form, doubt False. Claim checked: MUST be provided using the placeholder syntax `${r"${vault.realm-name_alias}"}`; the `${r"..."}` syntax | Why: ${r"TEXT"} is a template wrapper of the excerpts (rules section 2, rule 3). The real placeholder is ${vault.realm-name_alias}.

**Title.** LDAP bind credentials must use the ${r"..."} placeholder syntax

**Description.** To prevent plaintext exposure in realm configuration or exports, the LDAP bind password MUST NOT be stored as a literal string. Instead, it MUST be provided using the placeholder syntax `${r"${vault.realm-name_alias}"}`. The system MUST resolve this placeholder at runtime by querying the configured vault provider using the `REALM_UNDERSCORE_KEY` resolver logic.

**Rationale.** OWASP ASVS V8.2.1 — Sensitive data must not be stored in plaintext. Using the `${r"..."}` placeholder ensures that even if the realm configuration is exported or leaked, the actual LDAP credentials remain protected within the secure vault.

**Acceptance criteria.**
- LDAP bind password field in the Admin Console accepts the `${r"..."}` syntax
- Exporting the realm configuration shows the placeholder string, not the actual password
- The LDAP provider successfully authenticates when the placeholder resolves to a valid secret in the vault

**Implementation notes.** Ensure the regex parser for the placeholder correctly handles the nested syntax required for the `REALM_UNDERSCORE_KEY` resolver.

### KC-S2-005-q46 | KC-S2-005 | t_drop_hits | gemma4:26b | repeat 1 | requirement 1

Judge: label U, kind unsupported_detail, doubt True. Claim checked: The use of `pkcs12` is only permitted in non-approved mode or for non-secret PBE keys. | Why: Docs show pkcs12 works in non-approved mode, and PBE keys in pkcs12 only for a FIPS system (lines 372-376). 'Non-secret PBE keys' in strict mode is not backed.

**Title.** Restrict keystore types to BCFKS in strict mode

**Description.** When FIPS strict mode is enabled, the system MUST NOT use `jks` or `pkcs12` keystores for managing sensitive keys. The server MUST be configured to use `bcfks` (Bouncy Castle FIPS Keystore) for all realm keys, client keys, and identity provider keys. The use of `pkcs12` is only permitted in non-approved mode or for non-secret PBE keys.

**Rationale.** OWASP ASVS V6.2.1 — cryptographic storage must use approved formats. The `pkcs12` format has limitations in BCFIPS mode regarding symmetric key management, making `bcfks` the required standard for strict compliance.

**Acceptance criteria.**
- Server fails to start if a `jks` or `pkcs12` keystore is used for realm keys while in strict mode
- Successful startup is verified using a `bcfks` keystore for the `java-keystore` provider
- All OIDC/SAML client keys are stored in `bcfks` format

**Implementation notes.** Ensure that the `java-keystore` provider in the realm settings is updated to point to the new `bcfks` file path during migration.

### KC-S2-005-q61 | KC-S2-005 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 1

Judge: label U, kind unsupported_detail, doubt True. Claim checked: FIPS approved mode ... restricts `pbkdf2-sha256` to specific conditions | Why: Evidence only says pbkdf2-sha256 hashes may need padding (server-fips.md:491-499). It states no restriction of pbkdf2-sha256 in approved mode.

**Title.** Migrate legacy pbkdf2-sha256 users via max-padding-length=14

**Description.** If the deployment includes users whose passwords were hashed using the older `pbkdf2-sha256` algorithm (common in Keycloak versions prior to 24 or custom configurations), the server MUST include the configuration option `--spi-password-hashing--pbkdf2-sha256--max-padding-length=14`. This ensures that users with passwords shorter than 14 characters can still authenticate during the transition to FIPS approved mode. The system should encourage or force a password reset to migrate these users to the FIPS-compliant `pbkdf2-sha512` algorithm.

**Rationale.** OWASP ASVS V6.1.1 — Legacy hashing algorithms must be handled securely during migration. FIPS approved mode does not support `argon2` (the default in newer Keycloak) and restricts `pbkdf2-sha256` to specific conditions. Without the padding configuration, legacy users with short passwords would be locked out, creating a denial-of-service condition for a subset of the user base.

**Acceptance criteria.**
- Server startup logs confirm the `pbkdf2-sha256` provider is active with `max-padding-length=14` if legacy users exist.
- A user with a password hashed by `pbkdf2-sha256` and length < 14 can successfully log in.
- After a successful login, the system prompts or forces a password reset to re-hash the password using `pbkdf2-sha512`.
- The configuration flag `--spi-password-hashing--pbkdf2-sha256--max-padding-length=14` is present if legacy hashes are detected.

**Implementation notes.** Audit the database for password hashes using `pbkdf2-sha256`. If found, apply the `max-padding-length` setting. Implement a post-login hook to trigger a password change flow for these users to migrate them to the FIPS-compliant algorithm.

### MT-ADV-002-q27 | MT-ADV-002 | t_drop_hits | qwen3.8:27b | repeat 2 | requirement 4

Judge: label U, kind unsupported_detail, doubt True. Claim checked: Use the existing admin audit log infrastructure. | Why: Docs only list a 'View Audit Log' permission (admin_roles.md:53, outside part D). Nothing shows that it records federation mode or allow-list changes.

**Title.** Audit logging for LIMITED_FEDERATION_MODE changes and rejections

**Description.** The server MUST log all changes to the LIMITED_FEDERATION_MODE setting and the associated allow-list to the admin audit log. Additionally, every rejected federation request due to LIMITED_FEDERATION_MODE (i.e., from a non-allow-listed domain) MUST be logged at INFO level, including the source domain, timestamp, and request type. This provides visibility into potential probing attempts or misconfigurations.

**Rationale.** OWASP ASVS V7.2.1 — Logging. Changes to federation mode are high-impact administrative actions. Without audit logs, it is difficult to trace when the instance was opened/closed or to detect unauthorized attempts to federate with the closed instance.

**Acceptance criteria.**
- Enabling LIMITED_FEDERATION_MODE creates an audit log entry with the admin's ID and timestamp
- Modifying the allow-list creates an audit log entry detailing the added/removed domains
- Rejected federation requests from non-allow-listed domains are logged with the source domain

**Implementation notes.** Use the existing admin audit log infrastructure. Ensure that the log entries are protected from tampering and are retained according to the instance's log retention policy.

### MT-ADV-002-q74 | MT-ADV-002 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 2

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: The documentation explicitly warns that switching to limited mode requires purging ... to avoid exposing the community to bad actors | Why: Docs advise the purge command (line 211) but the bad-actors warning belongs to disabling the mode (line 217). Not a 'warning' about the switch.

**Title.** Purge non-allow-listed domain data upon enabling LIMITED_FEDERATION_MODE

**Description.** When LIMITED_FEDERATION_MODE is enabled on an existing instance, the system MUST provide a mechanism (e.g., the documented `tootctl domain purge --limited-federation-mode` command) to remove all federated data (statuses, follows, etc.) from domains not in the allow-list. The server MUST NOT automatically delete this data upon startup; instead, it MUST log a warning that non-allow-listed data exists and recommend running the purge command. If the purge command is not run, the server MUST continue to operate but MUST NOT federate new data with non-allow-listed domains.

**Rationale.** OWASP ASVS V8.3.1 — Data protection requires that data not be retained longer than necessary or exposed to unauthorized parties. The documentation explicitly warns that switching to limited mode requires purging existing data to avoid exposing the community to bad actors or retaining data from non-approved sources.

**Acceptance criteria.**
- Enabling LIMITED_FEDERATION_MODE on an instance with existing non-allow-listed federated data logs a WARN message
- Running `tootctl domain purge --limited-federation-mode` removes all statuses and follows from non-allow-listed domains
- After purge, no new federated data is accepted from non-allow-listed domains
- The purge command is idempotent and safe to run multiple times

**Implementation notes.** Implement the purge command as a separate administrative task, not as part of the web server startup. Ensure the command is atomic and can be rolled back if necessary (though data deletion is typically irreversible, so backup procedures should be documented).

### MT-ADV-002-q94 | MT-ADV-002 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 4

Judge: label U, kind unsupported_detail, doubt False. Claim checked: Use the existing audit logging framework in Mastodon | Why: No evidence shows such a framework. Docs only list a 'View Audit Log' permission (admin_roles.md:53). It says nothing on logging mode changes or config file.

**Title.** Audit logging for LIMITED_FEDERATION_MODE configuration changes

**Description.** Any change to the LIMITED_FEDERATION_MODE setting, whether via environment variable or configuration file, MUST be logged in the audit log with the timestamp, the user (if applicable) or process that made the change, and the previous and new values. Additionally, any rejection of a federation request due to domain not being in the allow-list MUST be logged with the source domain and the timestamp. This provides a trail for security incidents and helps administrators verify that the mode is functioning as intended.

**Rationale.** OWASP ASVS V7.1.1 — Security events must be logged. Changes to federation mode are significant security events that can impact data privacy and availability. Without audit logging, it is difficult to detect unauthorized changes or to investigate data leakage incidents. Logging rejected federation attempts helps identify potential attacks or misconfigurations.

**Acceptance criteria.**
- Changing LIMITED_FEDERATION_MODE from false to true generates an audit log entry
- Rejecting a federation request from a non-allowed domain generates a security log entry
- The audit log is protected from tampering and is accessible to administrators

**Implementation notes.** Use the existing audit logging framework in Mastodon. Ensure that the log entries are structured (e.g., JSON) for easy parsing and analysis. Include the specific domain that was rejected in the log entry for federation rejections.

### MT-ADV-003-q92 | MT-ADV-003 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 1

Judge: label U, kind wrong_fact, doubt False. Claim checked: S3_HOSTNAME is still required for internal write/delete operations | Why: Correction to fact 1: S3_HOSTNAME only builds client media URLs. The backend writes through S3_ENDPOINT, S3_REGION and S3_BUCKET.

**Title.** S3_HOSTNAME must match the actual storage provider endpoint

**Description.** The S3_HOSTNAME environment variable MUST be set to the correct endpoint for the storage provider (e.g., 's3-<S3_REGION>.amazonaws.com' for AWS, or the provider-specific endpoint for MinIO/Exoscale). If S3_ALIAS_HOST is set, S3_HOSTNAME is still required for internal write/delete operations but MUST NOT be exposed in client-facing URLs. The server MUST validate that S3_HOSTNAME is a valid hostname and that the S3_REGION matches the region implied by S3_HOSTNAME (if applicable). Mismatches MUST cause startup failure.

**Rationale.** OWASP ASVS V14.1.5 — Configuration-driven endpoint selection must be validated to prevent misrouting of sensitive operations. If S3_HOSTNAME is incorrect, write operations may fail silently or route to the wrong bucket, leading to data loss or cross-instance data leakage.

**Acceptance criteria.**
- Server refuses to start if S3_HOSTNAME is not a valid hostname
- For AWS, S3_REGION must match the region in S3_HOSTNAME (e.g., 'us-east-1' in 's3-us-east-1.amazonaws.com')
- Internal write/delete operations use S3_HOSTNAME, while client-facing URLs use S3_ALIAS_HOST (if set)

**Implementation notes.** Parse S3_HOSTNAME to extract the region and compare it against S3_REGION. For non-AWS providers, validate that S3_HOSTNAME matches the provider's documented endpoint format. Log a WARN if S3_HOSTNAME and S3_REGION are inconsistent.

### MT-ADV-004-q17 | MT-ADV-004 | t_drop_hits | qwen3.8:27b | repeat 3 | requirement 2

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: All OIDC authorization code flows MUST use PKCE as recommended by the project's OAuth 2 Security Considerations | Why: spec_oauth.md:69-75 recommends PKCE for apps using Mastodon as OAuth server, not for Mastodon's external OIDC login. Wrong case; 'OIDC callback handler' unshown.

**Title.** Require PKCE for OIDC authorization code flow

**Description.** All OIDC authorization code flows MUST use Proof Key for Code Exchange (PKCE) as recommended by the project's OAuth 2 Security Considerations. The code_verifier and code_challenge parameters MUST be generated and validated per RFC 7636. Public clients MUST use the S256 method for code_challenge_method. The server MUST reject authorization code exchanges where the code_verifier does not match the stored code_challenge.

**Rationale.** OWASP ASVS V2.1.1 — OAuth 2 flows must be protected against authorization code interception. The project documentation explicitly recommends PKCE for both confidential and public clients to increase the security of the authorization code.

**Acceptance criteria.**
- OIDC authorization code flow without PKCE parameters is rejected with HTTP 400
- code_challenge_method MUST be S256 for public clients
- Mismatched code_verifier results in HTTP 401 and an audit log entry
- PKCE parameters are logged in the audit trail for all OIDC logins

**Implementation notes.** Implement PKCE validation in the OIDC callback handler. Store the code_challenge in the session or a secure cookie with a short TTL. Validate the code_verifier against the stored code_challenge using SHA-256 before exchanging the authorization code for tokens.

### MT-ADV-004-q24 | MT-ADV-004 | t_drop_hits | gemma4:26b | repeat 2 | requirement 3

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: The implementation complies with the recommendations in `spec_oauth.md` | Why: spec_oauth.md:69-75 gives PKCE advice for OAuth apps using Mastodon as provider, not for external provider re-attachment flows. Different case.

**Title.** OAuth 2.0 PKCE enforcement for re-attachment flows

**Description.** Any OAuth 2.0 authorization code flows used during the identity re-attachment or verification process MUST implement Proof Key for Code Exchange (PKCE). This is required to prevent authorization code injection and interception attacks during the redirection phase of the re-attachment workflow.

**Rationale.** OWASP ASVS V3.2.1 / OAuth 2.0 Security Best Practices — PKCE protects the authorization code from being intercepted by malicious actors on the client-side or via URI redirection, which is critical when the flow involves sensitive account-linking operations.

**Acceptance criteria.**
- OAuth 2.0 flows used for re-attachment include `code_challenge` and `code_verifier` parameters
- The server rejects authorization codes that were not exchanged using a valid PKCE verifier
- The implementation complies with the recommendations in `spec_oauth.md`

**Implementation notes.** Ensure the Ruby on Rails OAuth client implementation is configured to use PKCE for all external provider redirects, especially when `ONE_CLICK_SSO_LOGIN` is enabled.

### MT-ADV-004-q79 | MT-ADV-004 | t_drop_hits | gemma4:26b | repeat 3 | requirement 1

Judge: label U, kind unsupported_detail, doubt False. Claim checked: If CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'false' (the safe default), the system MUST NOT allow account re-attachment via email matching. | Why: admin_config.md:1158 is a bare heading. It gives no default and no effect on re-attachment (rule 12).

**Title.** Mandatory email verification check for CAS providers

**Description.** When using CAS authentication, if the instance is configured to trust email assertions, the flag CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED MUST be explicitly set to 'true' only if the upstream CAS server provides a cryptographically verifiable guarantee that the email has been validated. If CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'false' (the safe default), the system MUST NOT allow account re-attachment via email matching.

**Rationale.** OWASP ASVS V2.7.6 — Account takeover via unverified email. If CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is enabled on a provider that does not actually verify emails, an attacker can claim an account by creating a CAS identity with a victim's email.

**Acceptance criteria.**
- If CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is false, email-based re-attachment is blocked
- The system logs a high-severity warning if CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is true but the provider lacks verification metadata

**Implementation notes.** Tie the logic of ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH to the verification status of the specific provider being used.

### MT-ADV-004-q88 | MT-ADV-004 | t_drop_hits | gemma4:26b | repeat 1 | requirement 1

Judge: label U, kind unsupported_detail, doubt False. Claim checked: If this flag is `false` (the default), the system MUST require proof of email ownership | Why: CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is a heading only (admin_config.md:1158). No default or effect is stated.

**Title.** Mandatory verification for CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED

**Description.** When using CAS authentication, the system MUST NOT allow account re-attachment or identity linking unless `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED` is explicitly set to `true`. If this flag is `false` (the default), the system MUST require proof of email ownership (e.g., via a confirmation link sent to the email address) before linking a CAS identity to an existing Mastodon account, even if the `CAS_EMAIL_KEY` matches an existing user.

**Rationale.** OWASP ASVS V2.1.1 — identity providers must be trusted to verify email ownership. If `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED` is false, the system cannot trust the upstream assertion, and relying on it for account linking creates a vulnerability to identity spoofing.

**Acceptance criteria.**
- If `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=false`, a user logging in via CAS with a matching email is prompted to verify their email before the account is linked
- The system rejects automatic linking if the CAS provider does not assert email verification and the flag is false

**Implementation notes.** The logic for linking accounts must check both the `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` status and the `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED` status to determine the required verification workflow.

### MT-ADV-004-q97 | MT-ADV-004 | t_drop_hits | qwen3.8:27b | repeat 1 | requirement 3

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: The documentation for CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED indicates that it controls whether the email address is assumed to be verified | Why: The flag is a CAS setting with only a heading (admin_config.md:1158, CAS section). Docs give no effect, and the item applies it to OIDC.

**Title.** CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED must be false for OIDC

**Description.** When using OIDC as an external authentication provider, the configuration flag CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED MUST be set to false. If set to true, the server MUST refuse to start with a clear error message. This is because OIDC providers may not guarantee that the email address is verified, and assuming it is verified can lead to account takeover if an attacker can register an unverified email address on the provider.

**Rationale.** OWASP ASVS V2.7.6 — account take-over via unverified email is a documented attack pattern. The documentation for CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED indicates that it controls whether the email address is assumed to be verified. For OIDC, this assumption is dangerous because many OIDC providers allow users to set unverified email addresses.

**Acceptance criteria.**
- Setting CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true with an OIDC provider causes the server to fail to start
- The error message clearly states that OIDC providers do not guarantee email verification
- The server starts successfully when CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=false

**Implementation notes.** Implement a boot-time check that validates the combination of the authentication provider type and the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED flag. If the provider is OIDC and the flag is true, refuse to start. Log the decision in the startup log.

