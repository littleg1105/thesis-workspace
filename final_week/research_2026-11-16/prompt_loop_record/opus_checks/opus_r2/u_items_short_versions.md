# Round 2: each requirement of the seven short versions that the judge labelled U

## v2_passage_notes: 8 of 120

### BW-S2-002-q104 | BW-S2-002 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 4

Judge: label U, kind wrong_fact, doubt False. Claim checked: Use `AuthorizeOrThrowAsync` which throws a `ForbiddenException` or similar. | Why: Docs (authorization.md:261, 265-266) say it throws NotFoundException. ForbiddenException is in no documentation file and not in the repository.

**Title.** Return 404 for unauthorized access to prevent information leakage

**Description.** If a user is not authorized to access a resource, the system shall return a 404 Not Found response, indistinguishable from a request for a non-existent resource.

**Rationale.** Returning 403 Forbidden would reveal that the resource exists, potentially aiding attackers in enumerating valid resource IDs. Returning 404 prevents this information leakage.

**Acceptance criteria.**
- When a user attempts to access a resource they do not have permission to view, the API returns a 404 status code.
- The response body does not contain details about the authorization failure.
- The behavior is consistent for all read operations (Get, List).

**Implementation notes.** Use `AuthorizeOrThrowAsync` which throws a `ForbiddenException` or similar. Configure the exception handler to map this exception to a 404 response. Alternatively, check authorization and return `NotFound()` if it fails.

### KC-S2-001-q40 | KC-S2-001 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 0

Judge: label U, kind name_not_found, doubt False. Claim checked: Use the `--proxy-headers=xforwarded` option combined with `--proxy-headers-fallback=false` | Why: grep for proxy-headers-fallback finds nothing in the evidence, documentation or repository.

**Title.** Restrict proxy header trust to specific proxy addresses

**Description.** Keycloak must be configured to accept forwarding headers (such as X-Forwarded-For, X-Forwarded-Proto, X-Forwarded-Host) only from the specific IP addresses or CIDR ranges of the trusted Nginx reverse proxy. Headers originating from any other source must be ignored to prevent spoofing of client IP, scheme, or host.

**Rationale.** If Keycloak trusts forwarding headers from any source, an attacker can bypass IP-based restrictions, spoof the protocol (HTTP vs HTTPS), or manipulate the host header, leading to security vulnerabilities like open redirects or session fixation.

**Acceptance criteria.**
- Keycloak configuration explicitly lists the Nginx proxy IP addresses as trusted sources for proxy headers.
- Requests with valid forwarding headers from an untrusted IP are processed as if the headers were not present.
- Requests without forwarding headers from the trusted proxy IP are handled according to the direct connection context.

**Implementation notes.** Use the `--proxy-headers=xforwarded` option combined with `--proxy-headers-fallback=false` (or equivalent strict mode) and ensure the network layer or Keycloak configuration restricts the source of these headers. In Keycloak 23, this is often managed via the `proxy-headers` setting and ensuring the server is not directly exposed to the internet.

### KC-S2-002-q56 | KC-S2-002 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 3

Judge: label U, kind unsupported_detail, doubt False. Claim checked: Ensure the service account is granted the 'admin' role in the master realm. | Why: No evidence names an 'admin' role or client credentials grant for the bootstrap service account. grep client_credentials in docs: no hit.

**Title.** Allow recovery of admin access via service account

**Description.** The system must provide a dedicated command or mechanism to create a temporary admin service account for recovery purposes. This service account must be capable of performing administrative actions to regain control of the realm, such as resetting user credentials or removing MFA factors, without requiring an existing valid admin session.

**Rationale.** If the primary admin account is locked out (e.g., due to lost OTP), a service account provides a non-human, credential-based method to restore access. This is more secure and auditable than creating a new human user.

**Acceptance criteria.**
- The 'bootstrap-admin service' command can be executed to create a service account with admin privileges.
- The created service account can authenticate via client credentials grant.
- The service account can access the Admin API to modify user credentials or MFA settings.

**Implementation notes.** Ensure the service account is granted the 'admin' role in the master realm. Document the steps to use this account to reset the locked admin user's credentials.

### KC-S2-002-q76 | KC-S2-002 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 4

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: The `kcadm bootstrap-admin service` command creates a client with a service account user. | Why: bootstrap-admin is a kc.sh command (recovery.md:300); kcadm is the admin CLI (server-directory-structure.md:37). Admin role claim also unsupported.

**Title.** Admin recovery must support service accounts

**Description.** The system shall allow the creation of a temporary admin service account via the `bootstrap-admin service` command for recovery scenarios. This service account shall have the same administrative privileges as a human admin user but shall not require interactive authentication.

**Rationale.** Service accounts are more suitable for automated recovery scenarios because they can be used by scripts or other services without human interaction. They also allow for better auditability and credential rotation compared to human user accounts.

**Acceptance criteria.**
- The `kcadm bootstrap-admin service` command creates a client with a service account user.
- The service account user has the `admin` role in the master realm.
- The service account can be used to authenticate via client credentials grant to perform admin operations.

**Implementation notes.** Use the `kcadm bootstrap-admin service` command with `--client-id` and `--client-secret:env` parameters. Ensure the client is configured to allow the `client_credentials` grant type.

### KC-S2-002-q99 | KC-S2-002 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 1

Judge: label U, kind wrong_name_form, doubt True. Claim checked: created using the bootstrapadmin command | Why: `bootstrapadmin` is the template form, not the real command name `bootstrap-admin` (doc line 300).

**Title.** Recovery of admin access via service account

**Description.** The system must provide a mechanism to create a temporary admin service account to recover lost administrator access.

**Rationale.** Service accounts provide a way to regain control of the system if human administrator accounts are lost or locked.

**Acceptance criteria.**
- A temporary admin service account can be created using the bootstrapadmin command.
- The service account can be used to regain administrative access.

**Implementation notes.** (none)

### KC-S2-003-q14 | KC-S2-003 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 2

Judge: label U, kind wrong_name_form, doubt False. Claim checked: using the format ${r"${vault.realm-name_alias}"} | Why: The ${r"..."} wrapper is template form, not the real placeholder (server-vault.md:336).

**Title.** Realm-scoped secret resolution

**Description.** The system shall resolve secrets using a key resolver that scopes secrets to a realm, using the format ${r"${vault.realm-name_alias}"}.

**Rationale.** To ensure secrets are correctly scoped to specific realms and follow a consistent naming convention.

**Acceptance criteria.**
- Secrets are resolved using the REALM_UNDERSCORE_KEY key resolver by default.
- The placeholder syntax correctly incorporates the realm name and alias.

**Implementation notes.** The default key resolver is REALM_UNDERSCORE_KEY.

### KC-S2-003-q39 | KC-S2-003 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 1

Judge: label U, kind unsupported_detail, doubt True. Claim checked: Use the default REALM_UNDERSCORE_KEY resolver or configure a custom resolver. | Why: Docs name only the default resolver and a link to a key resolvers section (server-vault.md:72,120). A configurable custom resolver is not shown.

**Title.** Vault placeholders must follow realm-scoped naming convention

**Description.** Secrets referenced by placeholders must be scoped per realm using the documented naming convention (e.g., REALM_UNDERSCORE_KEY resolver), ensuring that a secret in one realm cannot be accessed by another realm.

**Rationale.** Proper scoping prevents cross-realm secret leakage and ensures that each realm's secrets are isolated, reducing the blast radius of a potential compromise.

**Acceptance criteria.**
- A secret stored with alias 'realm1_ldap' is only accessible via placeholder ${vault.realm1_ldap}.
- A secret stored with alias 'realm2_ldap' is not accessible via placeholder ${vault.realm1_ldap}.
- The system correctly resolves placeholders using the configured key resolver.

**Implementation notes.** Use the default REALM_UNDERSCORE_KEY resolver or configure a custom resolver. Ensure alias names include the realm name as a prefix.

### MT-ADV-002-q03 | MT-ADV-002 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 2

Judge: label U, kind unsupported_detail, doubt False. Claim checked: Admins can add and remove domains from the allowlist via the admin interface. | Why: Docs only say 'domain allows are enabled' (admin_config.md:211). No line shows an admin interface for the allow-list.

**Title.** Enforce Domain Allowlist for Federation

**Description.** In limited federation mode, the system must ignore domain blocks and enforce domain allows. Only domains explicitly added to the allowlist may federate with the instance.

**Rationale.** This ensures that the 'closed' nature of the instance is strictly enforced at the network level, preventing accidental or malicious federation with untrusted servers.

**Acceptance criteria.**
- Federation requests from domains not in the allowlist are rejected.
- Domain block settings are bypassed in favor of the allowlist.
- Admins can add and remove domains from the allowlist via the admin interface.

**Implementation notes.** Verify that the allowlist check occurs before any ActivityPub signature verification or content processing to minimize resource usage for rejected requests.

## v2_core: 13 of 120

### BW-S2-001-q88 | BW-S2-001 | v2_core | qwen3.8:27b | repeat 1 | requirement 1

Judge: label U, kind unsupported_detail, doubt True. Claim checked: The server must store the association between the user and the device ID in the 'remembered devices' table. | Why: Evidence says only that the device is stored as a known device (index.md:420-423). No 'remembered devices' table in evidence, docs or repo name search.

**Title.** Enforce device identification in login requests

**Description.** Every login request must include a consistent device identifier. The server must use this identifier to determine if the device is 'remembered' and eligible to skip the second factor. If the device identifier is missing or inconsistent, the second factor must be enforced.

**Rationale.** Ensures that the 'remembered device' feature is tied to a specific, identifiable client, preventing attackers from spoofing a remembered device status without proper identification.

**Acceptance criteria.**
- Login requests without a valid device identifier are treated as new devices and require 2FA.
- The device identifier is consistently used across the login flow to check the 'remembered' status.
- Changing the device identifier on a previously remembered device triggers 2FA.

**Implementation notes.** The client must generate and persist a unique device ID. The server must store the association between the user and the device ID in the 'remembered devices' table.

### BW-S2-002-q12 | BW-S2-002 | v2_core | qwen3.8:27b | repeat 2 | requirement 2

Judge: label U, kind unsupported_detail, doubt True. Claim checked: typically in the AddAuthorization or AddServices method | Why: Doc says only 'a service extensions class'. AddServices is not a registration method in the evidence; AddAuthorization is repository only with no shown line on handler registration.

**Title.** Register authorization handler with the dependency injection container

**Description.** The system shall register the new authorization handler as a scoped service in the dependency injection container so that it is available to the `IAuthorizationService` during request processing.

**Rationale.** Without registration, the authorization service will not invoke the handler, resulting in authorization checks failing or being bypassed. Registration ensures the handler is part of the authorization pipeline.

**Acceptance criteria.**
- The handler is registered in the service extensions class using `services.AddScoped<IAuthorizationHandler, NewResourceAuthorizationHandler>()`.
- The application starts successfully with the new handler registered.

**Implementation notes.** Add the registration line to the appropriate service configuration class, typically in the `AddAuthorization` or `AddServices` method.

### BW-S2-005-q95 | BW-S2-005 | v2_core | gemma4:26b | repeat 3 | requirement 0

Judge: label U, kind unsupported_detail, doubt True. Claim checked: Refer to CustomTokenRequestValidator logic for handling client_credentials grant type and scope assignment based on client_id prefix. | Why: index.md says the client sends the scope by prefix. No line says the validator does scope assignment.

**Title.** Organization API Key Authentication Validation

**Description.** The server must validate organization API key requests using the `client_credentials` grant type, ensuring that if the `client_id` starts with 'organization', the requested scope is restricted to `api.organization`.

**Rationale.** To ensure machine-to-machine access for organizations is correctly identified and scoped, preventing organization keys from being used for unauthorized purposes or user-level scopes.

**Acceptance criteria.**
- Requests using `client_credentials` with a `client_id` starting with 'organization' are validated for the `api.organization` scope.
- Requests using `client_credentials` with other `client_id` values are validated for the `api` scope.
- The validation logic for organization credentials is distinct from the validation logic used for user or installation credentials.

**Implementation notes.** Refer to `CustomTokenRequestValidator` logic for handling `client_credentials` grant type and scope assignment based on `client_id` prefix.

### KC-S2-001-q59 | KC-S2-001 | v2_core | qwen3.8:27b | repeat 3 | requirement 1

Judge: label U, kind name_not_found, doubt False. Claim checked: --proxy-trusted-cidrs set to the Nginx proxy IP addresses | Why: Option not in evidence, docs or repo (grep). The real option is proxy-trusted-addresses (server-reverseproxy.md:472).

**Title.** Restrict proxy header trust to specific proxy IPs

**Description.** Keycloak must be configured to trust forwarding headers only from the specific IP addresses of the Nginx reverse proxy. Headers from any other source must be ignored to prevent spoofing.

**Rationale.** If Keycloak trusts X-Forwarded-* headers from any source, an external attacker could bypass IP-based rate limiting, geo-blocking, or audit logging by spoofing the client IP address.

**Acceptance criteria.**
- Keycloak is configured with --proxy-headers xforwarded and --proxy-trusted-cidrs set to the Nginx proxy IP addresses.
- A request sent directly to the Keycloak HTTP port with a spoofed X-Forwarded-For header is processed using the direct source IP, not the spoofed value.
- A request sent via the Nginx proxy is processed using the IP specified in the X-Forwarded-For header.

**Implementation notes.** Use the --proxy-trusted-cidrs option to specify the CIDR ranges of the Nginx proxies. Do not use 0.0.0.0/0.

### KC-S2-001-q65 | KC-S2-001 | v2_core | qwen3.8:27b | repeat 2 | requirement 2

Judge: label U, kind unsupported_detail, doubt False. Claim checked: Do not use 'request' or 'first' modes for the hostname. | Why: Claims hostname modes 'request' and 'first' exist. Grep of server-hostname.md and docs finds no such modes. Rest (--hostname, fixed URL) is supported.

**Title.** Use fixed hostname for issuer and discovery

**Description.** The Keycloak server must be configured with a fixed hostname (https://sso.example.com) for the issuer URL, discovery documents, and password-reset links. These values must not be derived from request headers.

**Rationale.** Using dynamic hostnames from request headers can lead to open redirect vulnerabilities and inconsistent issuer URLs, which can break OAuth/OIDC clients and allow attackers to manipulate the issuer.

**Acceptance criteria.**
- The issuer URL in the OIDC discovery document is always 'https://sso.example.com/realms/{realm}'.
- Password reset emails contain links to 'https://sso.example.com'.
- Changing the Host header in a request does not change the issuer URL in the discovery document.

**Implementation notes.** Use the --hostname option to set the fixed public hostname. Do not use 'request' or 'first' modes for the hostname.

### KC-S2-002-q09 | KC-S2-002 | v2_core | gemma4:26b | repeat 3 | requirement 2

Judge: label U, kind wrong_name_form, doubt False. Claim checked: The `kc.bootstrapadmin parameters="service"` command successfully creates a temporary admin service account. | Why: Template syntax used as a real command. The real command is `bootstrap-admin service`.

**Title.** Admin access recovery via service account

**Description.** The system must provide a dedicated command to bootstrap a temporary admin service account to allow for administrative recovery in automated or headless scenarios.

**Rationale.** In cases where human admin access is lost (e.g., lost OTP), a service account provides a programmatic way to regain control of the system without requiring human interaction.

**Acceptance criteria.**
- The `kc.bootstrapadmin parameters="service"` command successfully creates a temporary admin service account.
- The service account can be used to perform administrative tasks required for recovery.

**Implementation notes.** Refer to documentation [2] for the service account bootstrapping command.

### KC-S2-002-q26 | KC-S2-002 | v2_core | gemma4:26b | repeat 2 | requirement 2

Judge: label U, kind wrong_name_form, doubt True. Claim checked: Refer to documentation [2] regarding the 'service' parameter for the bootstrapadmin command. | Why: `bootstrapadmin` is the template form. The real command is `bootstrap-admin`. It is a pointer, not command syntax, so some doubt.

**Title.** Admin recovery via service account

**Description.** The system must provide a mechanism to recover lost administrative access by bootstrapping a temporary admin service account.

**Rationale.** In automated or headless environments, recovering access via a service account is more suitable than a human user, especially if human-centric MFA (like OTP) is the cause of the lockout.

**Acceptance criteria.**
- An operator can execute a command to create a temporary admin service account for recovery purposes.
- The service account provides sufficient administrative privileges to restore access to the master realm.

**Implementation notes.** Refer to documentation [2] regarding the 'service' parameter for the bootstrapadmin command.

### KC-S2-002-q30 | KC-S2-002 | v2_core | qwen3.8:27b | repeat 2 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: set during the creation process in the `bootstrapadmin` command ... a specific role like `temp-admin` | Why: bootstrapadmin is the template form; real command is bootstrap-admin. temp-admin is the default username/client ID (md:402), not a role.

**Title.** Bootstrap accounts must be marked as temporary

**Description.** Any admin account created via the bootstrap mechanism (either user or service account) must be internally flagged or marked as temporary. This flag should distinguish it from permanent administrative accounts.

**Rationale.** Marking accounts as temporary allows the system or operators to identify them for cleanup and prevents them from being mistaken for permanent, long-lived credentials. It supports the acceptance criterion that the account is removed once a permanent administrator exists.

**Acceptance criteria.**
- The bootstrap command creates the account with a specific attribute or flag indicating it is a temporary bootstrap account.
- The admin console or API can query accounts to identify those marked as temporary bootstrap accounts.

**Implementation notes.** Use a specific attribute in the user or client model (e.g., `bootstrap: true` or a specific role like `temp-admin`) to mark the account. Ensure this flag is set during the creation process in the `bootstrapadmin` command.

### KC-S2-002-q55 | KC-S2-002 | v2_core | gemma4:26b | repeat 1 | requirement 2

Judge: label U, kind wrong_name_form, doubt False. Claim checked: The 'bootstrapadmin service' command can be executed to create a temporary admin service account. | Why: 'bootstrapadmin' is the template form (kc.bootstrapadmin); real command is bootstrap-admin (recovery.md:300, rules section 2).

**Title.** Admin recovery via service account

**Description.** The system must provide a mechanism to recover lost administrative access by bootstrapping a temporary admin service account.

**Rationale.** Service accounts can be used in automated recovery scenarios where human interaction or OTP-based user accounts are unavailable or locked.

**Acceptance criteria.**
- The 'bootstrapadmin service' command can be executed to create a temporary admin service account.
- The created service account provides sufficient privileges to perform administrative recovery tasks.

**Implementation notes.** The service account creation should support non-interactive mode via environment variables for the client secret.

### KC-S2-002-q83 | KC-S2-002 | v2_core | qwen3.8:27b | repeat 3 | requirement 2

Judge: label U, kind unsupported_detail, doubt True. Claim checked: trigger when a user with the `admin` role is created | Why: The `admin` role name is not in the evidence or the documentation folder (grep). Only the rest is generic.

**Title.** Temporary bootstrap accounts must be removed upon permanent admin creation

**Description.** The system must automatically disable or remove the temporary bootstrap admin account once a permanent administrator account is created or verified. This ensures that the temporary account does not remain active as a potential security risk.

**Rationale.** Leaving temporary admin accounts active after the initial setup is a common security misconfiguration. It provides an additional attack vector if the temporary credentials are compromised or if the account is forgotten. Automatic removal enforces the principle of least privilege.

**Acceptance criteria.**
- When a new permanent admin user is created, the temporary bootstrap account is disabled or deleted.
- The system logs the removal or disabling of the temporary account.
- The temporary account cannot be used for authentication after the permanent admin is established.

**Implementation notes.** Implement a listener or hook that triggers when a user with the `admin` role is created. If the user is not the temporary bootstrap account, disable the temporary account. Alternatively, provide a CLI command to explicitly remove the temporary account.

### KC-S2-002-q96 | KC-S2-002 | v2_core | qwen3.8:27b | repeat 3 | requirement 4

Judge: label U, kind wrong_name_form, doubt False. Claim checked: `DELETE /admin/realms/{realm}/users/{id}/credential` endpoint | Why: Docs say `users/{userId}/credentials/{credentialId}` (line 395); the singular `credential` path is a different name.

**Title.** OTP credentials must be removable via admin API for recovery

**Description.** The system must allow an administrator with sufficient privileges to remove or reset OTP (One-Time Password) credentials for a user via the Admin REST API, enabling recovery of access when the OTP device is lost or compromised.

**Rationale.** If an admin account is locked behind an OTP that can no longer be completed (e.g., lost phone), there must be a documented and secure way to remove the OTP requirement to regain access. This is a critical recovery mechanism.

**Acceptance criteria.**
- The Admin REST API provides an endpoint to remove or reset OTP credentials for a user.
- The operation requires authentication with an admin account that has the `manage-users` permission.
- The removal of OTP credentials is logged in the audit log.

**Implementation notes.** Use the `DELETE /admin/realms/{realm}/users/{id}/credential` endpoint with the appropriate credential ID for the OTP. Ensure that the action is audited and that the admin performing the action has the necessary permissions.

### KC-S2-003-q107 | KC-S2-003 | v2_core | gemma4:26b | repeat 2 | requirement 0

Judge: label U, kind wrong_name_form, doubt True. Claim checked: The placeholder format should follow the documented pattern, e.g., ${r"${vault.realm-name_alias}"}. | Why: Template wrapper ${r"..."} given as the real placeholder syntax (rule 3). Real form is ${vault.realm-name_alias}.

**Title.** Secret Placeholder Support in Configuration Fields

**Description.** The system must allow sensitive configuration fields (including LDAP bind passwords, SMTP passwords, and identity-provider client secrets) to accept a placeholder syntax that references a secret stored in an external vault instead of a plaintext value.

**Rationale.** Storing secrets in plaintext within realm configurations or exports increases the risk of credential exposure through configuration files, database dumps, or administrative exports.

**Acceptance criteria.**
- The admin console allows entering a placeholder instead of a plaintext password.
- The placeholder syntax correctly resolves to the value stored in the configured vault.
- The plaintext value is not stored in the realm configuration or exported files when a placeholder is used.

**Implementation notes.** The placeholder format should follow the documented pattern, e.g., ${r"${vault.realm-name_alias}"}.

### KC-S2-003-q99 | KC-S2-003 | v2_core | gemma4:26b | repeat 3 | requirement 2

Judge: label U, kind wrong_name_form, doubt True. Claim checked: The placeholder format ${r"${vault.realm-name_alias}"} is supported for the default key resolver. | Why: Uses the template form ${r"..."} as real syntax (rule 3). Real form is ${vault.realm-name_alias}. Rest is supported.

**Title.** Realm-Scoped Secret Resolution with Underscore Support

**Description.** The secret resolution mechanism must scope secrets to the specific realm and correctly handle realm and alias names that contain underscores using the documented key resolver convention.

**Rationale.** Scoping secrets to realms prevents cross-realm credential access, and correct handling of underscores ensures that the default key resolver (REALM_UNDERSCORE_KEY) functions correctly for all valid realm names.

**Acceptance criteria.**
- Secrets are resolved based on the realm context.
- The key resolver correctly parses and resolves placeholders where the realm name or alias contains underscores.
- The placeholder format ${r"${vault.realm-name_alias}"} is supported for the default key resolver.

**Implementation notes.** The default key resolver is REALM_UNDERSCORE_KEY.

## v2_names_first: 13 of 120

### BW-S2-001-q97 | BW-S2-001 | v2_names_first | qwen3.8:27b | repeat 2 | requirement 0

Judge: label U, kind unsupported_detail, doubt False. Claim checked: method types (e.g., 1 for TOTP, 2 for Email, 3 for YubiKey, 4 for U2F, 5 for WebAuthn, 6 for Duo, 7 for Recovery Code) as defined in the Bitwarden API specification | Why: No numeric codes for 2FA providers in the evidence. Documentation says the response is HTTP 400 with TwoFactorProviders (two-factor-auth.md:14-23).

**Title.** Return available second-factor methods on initial login failure

**Description.** When a login request is made via the password grant type and the account requires two-factor authentication, the server must respond with a list of the second-factor methods available to the user. This response must not contain any sensitive data such as the master password hash or the twoFactorToken.

**Rationale.** The client needs to know which methods (TOTP, WebAuthn, Email, etc.) are enabled to present the correct UI to the user. This is a standard part of the 2FA flow.

**Acceptance criteria.**
- A login request with a correct password but no 2FA token returns a 200/204 response containing a list of enabled 2FA methods.
- The response does not contain the master password hash.
- The response does not contain a valid twoFactorToken.

**Implementation notes.** Ensure the response payload for the 2FA challenge includes the method types (e.g., 1 for TOTP, 2 for Email, 3 for YubiKey, 4 for U2F, 5 for WebAuthn, 6 for Duo, 7 for Recovery Code) as defined in the Bitwarden API specification.

### BW-S2-005-q47 | BW-S2-005 | v2_names_first | qwen3.8:27b | repeat 3 | requirement 2

Judge: label U, kind unsupported_detail, doubt True. Claim checked: verify the `client_secret` against the organization's stored API key hash | Why: index.md:427 says client_secret matches the key for the org ID. Nothing says the key is stored as a hash. Repo column is plain VARCHAR ApiKey.

**Title.** Validate organization credentials via client_credential grant

**Description.** The server must validate organization API keys using the `client_credential` grant type through the `CustomTokenRequestValidator`. The validation must distinguish organization credentials from user and installation credentials, specifically checking if the `client_id` starts with 'organization' to apply the `api.organization` scope.

**Rationale.** Correctly identifying the client type ensures that organization-scoped access is granted only to valid organization keys. This prevents privilege escalation where a user or installation token might be used to perform organization-level actions.

**Acceptance criteria.**
- Requests with a `client_id` starting with 'organization' are processed by the `CustomTokenRequestValidator`.
- The resulting access token contains the `api.organization` scope.
- Requests with `client_id` not starting with 'organization' do not receive the `api.organization` scope.
- The `client_secret` is validated against the stored organization credentials.

**Implementation notes.** In the `CustomTokenRequestValidator`, ensure the logic checks the prefix of the `client_id`. If it matches the organization pattern, verify the `client_secret` against the organization's stored API key hash. Issue a token with the `api.organization` scope.

### BW-S2-005-q84 | BW-S2-005 | v2_names_first | gemma4:26b | repeat 3 | requirement 1

Judge: label U, kind unsupported_detail, doubt True. Claim checked: Ensure the CustomTokenRequestValidator checks the client_id prefix to assign the correct scope. | Why: index.md gives the scope rule as a property of the client's token request. No line says the validator assigns scope from the prefix.

**Title.** Organization-Scoped Machine-to-Machine Authentication

**Description.** When an Organization client uses the client_credential grant type to authenticate, the CustomTokenRequestValidator must validate the credentials and issue an access_token with the api.organization scope if the client_id starts with 'organization'.

**Rationale.** Ensures that machine-to-machine access for organizations is strictly scoped to organization-level actions and validated using the specific logic required for organization clients.

**Acceptance criteria.**
- Authentication using client_credential for an Organization client is validated by CustomTokenRequestValidator.
- The resulting access_token contains the api.organization scope when the client_id starts with 'organization'.
- Organization credentials are validated using a logic distinct from User or Installation credentials.

**Implementation notes.** Ensure the CustomTokenRequestValidator checks the client_id prefix to assign the correct scope.

### BW-S2-005-q94 | BW-S2-005 | v2_names_first | qwen3.8:27b | repeat 1 | requirement 2

Judge: label U, kind unsupported_detail, doubt True. Claim checked: Ensure the CustomTokenRequestValidator correctly identifies the client as an Organization type and assigns the api.organization scope. | Why: Evidence gives scope as a request property. It does not say the validator assigns it. index.md:135 says ClientStore finds the client.

**Title.** Authenticate automation with rotated key via client_credentials

**Description.** Automation systems must be able to authenticate using the rotated organization API key through the `client_credentials` grant type. The server must issue an access token with the `api.organization` scope, granting organization-scoped access.

**Rationale.** This ensures that machine-to-machine communication continues to work after key rotation and that the access is correctly scoped to the organization, preventing privilege escalation to user-level access.

**Acceptance criteria.**
- A request with the new `client_id` and `client_secret` using the `client_credentials` grant type succeeds.
- The resulting access token contains the `api.organization` scope.
- The access token allows actions on behalf of the organization but not individual users.

**Implementation notes.** Ensure the `CustomTokenRequestValidator` correctly identifies the client as an Organization type and assigns the `api.organization` scope. Test with the new credentials immediately after rotation.

### KC-S2-002-q08 | KC-S2-002 | v2_names_first | gemma4:26b | repeat 3 | requirement 0

Judge: label U, kind wrong_name_form, doubt False. Claim checked: Use the kc.bootstrapadmin command with environment variable syntax for sensitive fields. | Why: `kc.bootstrapadmin` is a template form, not a real command. The real name is `bootstrap-admin`.

**Title.** Non-interactive bootstrap via environment variables

**Description.** The system must allow the creation of temporary admin accounts during the initial start of the server without interactive prompts, using environment variables for sensitive credentials.

**Rationale.** To support automated CI/CD pipelines, the bootstrapping process must be fully unattended and avoid exposing secrets in command-line arguments.

**Acceptance criteria.**
- The bootstrap process can complete without user input.
- Sensitive credentials like passwords and client secrets are retrieved from environment variables rather than plain text command-line parameters.

**Implementation notes.** Use the kc.bootstrapadmin command with environment variable syntax for sensitive fields.

### KC-S2-002-q108 | KC-S2-002 | v2_names_first | gemma4:26b | repeat 3 | requirement 2

Judge: label U, kind wrong_name_form, doubt False. Claim checked: Utilize the kc.bootstrapadmin command with the 'service' parameter | Why: `kc.bootstrapadmin` is the template form; real command is `kc.sh bootstrap-admin service`.

**Title.** Admin access recovery via service account

**Description.** The system must provide a way to recover lost admin access by bootstrapping a temporary admin service account.

**Rationale.** If a human administrator is locked out (e.g., due to lost OTP), a service account provides a programmatic way to regain control.

**Acceptance criteria.**
- A temporary admin service account can be created using the dedicated recovery command.
- The service account can be used to restore access to the master realm.

**Implementation notes.** Utilize the kc.bootstrapadmin command with the 'service' parameter.

### KC-S2-002-q19 | KC-S2-002 | v2_names_first | qwen3.8:27b | repeat 1 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: created via the `kc.bootstrapadmin` command or startup options | Why: `kc.bootstrapadmin` is a template form, used as a real command, twice. The real name is `bootstrap-admin`.

**Title.** Bootstrap accounts must be created only in the master realm

**Description.** The system must ensure that any temporary admin user or service account created via the `kc.bootstrapadmin` command or startup options is created exclusively in the `master realm`.

**Rationale.** The documentation states that these accounts are always created in the master realm. Restricting creation to this realm prevents accidental creation of privileged accounts in other realms where they might not be intended or monitored.

**Acceptance criteria.**
- Attempting to bootstrap an admin account in a non-master realm fails or is ignored.
- The created account is visible in the `master realm` user list.

**Implementation notes.** Verify that the `kc.bootstrapadmin` command logic checks the target realm context.

### KC-S2-002-q57 | KC-S2-002 | v2_names_first | qwen3.8:27b | repeat 1 | requirement 4

Judge: label U, kind wrong_name_form, doubt False. Claim checked: creation of a temporary admin service account via `kc.bootstrapadmin service` | Why: kc.bootstrapadmin is a template macro, not a real command; real form is kc.sh bootstrap-admin service.

**Title.** Admin recovery must support service accounts for non-interactive access

**Description.** The system must support the creation of a temporary admin service account via `kc.bootstrapadmin service` to allow automated recovery of admin access without requiring human interaction or OTP completion.

**Rationale.** The acceptance criteria specify that lost admin access can be recovered with a service account rather than a human user. Service accounts do not require OTP, making them suitable for automated recovery scenarios.

**Acceptance criteria.**
- The `kc.bootstrapadmin service` command successfully creates a client with service account enabled.
- The service account can be used to obtain an access token for the admin API without OTP.

**Implementation notes.** Ensure the service account client is configured with the `admin` role or equivalent permissions in the master realm.

### KC-S2-002-q80 | KC-S2-002 | v2_names_first | gemma4:26b | repeat 1 | requirement 0

Judge: label U, kind wrong_name_form, doubt False. Claim checked: Use the kc.bootstrapadmin command with environment variable mapping for sensitive fields. | Why: kc.bootstrapadmin is a template macro form used as a real command.

**Title.** Non-interactive bootstrap via environment variables

**Description.** The system must allow the creation of temporary admin accounts during the initial start of the server without interactive prompts, using environment variables for sensitive credentials.

**Rationale.** To support automated CI/CD pipelines, the bootstrapping process must be fully unattended and avoid exposing secrets in command-line arguments.

**Acceptance criteria.**
- The bootstrap process can complete without user input.
- Sensitive credentials like passwords and client secrets are retrieved from environment variables rather than plain text command-line parameters.

**Implementation notes.** Use the kc.bootstrapadmin command with environment variable mapping for sensitive fields.

### KC-S2-002-q92 | KC-S2-002 | v2_names_first | qwen3.8:27b | repeat 2 | requirement 0

Judge: label U, kind wrong_name_form, doubt True. Claim checked: as documented for the `bootstrapadmin` command | Why: `bootstrapadmin` is the template form; real command is `bootstrap-admin` (doc line 49). Also :env on start flags is not documented.

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The system must allow the `start` and `start-dev` commands to accept bootstrap credentials (username, password, client ID, client secret) via environment variables to prevent exposure in process lists or shell history.

**Rationale.** Passing sensitive credentials as plain command-line arguments exposes them to local users via process inspection (e.g., `ps` command) and persists them in shell history, violating secure configuration practices.

**Acceptance criteria.**
- The `start` command accepts `--bootstrap-admin-password` and `--bootstrap-admin-client-secret` values from environment variables.
- The `start-dev` command accepts `--bootstrap-admin-password` and `--bootstrap-admin-client-secret` values from environment variables.
- No bootstrap credential is logged in plain text in server logs or CI pipeline output.

**Implementation notes.** Use the `:env` syntax for parameters (e.g., `--password:env PASS_VAR`) as documented for the `bootstrapadmin` command, or ensure the `start` command supports similar environment variable substitution for bootstrap flags.

### KC-S2-002-q97 | KC-S2-002 | v2_names_first | qwen3.8:27b | repeat 2 | requirement 4

Judge: label U, kind wrong_name_form, doubt False. Claim checked: using the `bootstrapadmin service` command | Why: Template form used as a real command (real: `bootstrap-admin service`). Also the `admin` role assignment and client_credentials grant are not backed by evidence.

**Title.** Recovery of lost admin access via service account

**Description.** The system must allow the creation of a temporary admin service account using the `bootstrapadmin service` command to recover access when the primary admin user is locked or inaccessible.

**Rationale.** Service accounts are suitable for automated recovery scenarios as they do not require interactive MFA (like OTP) that might be lost. This provides a resilient path to regain administrative control.

**Acceptance criteria.**
- The `bootstrapadmin service` command creates a client with the `service account` enabled and assigned the `admin` role.
- The created service account can be used to obtain an access token via the client credentials grant.
- The service account has sufficient permissions to manage user accounts and roles.

**Implementation notes.** Ensure the service account client is configured with the `client_credentials` grant type enabled and the `admin` role is assigned to the service account user.

### KC-S2-003-q17 | KC-S2-003 | v2_names_first | qwen3.8:27b | repeat 1 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: must use the documented placeholder syntax ${r"${vault.realm-name_alias}"} | Why: Template form used as real syntax; the documented placeholder is ${vault.realm-name_alias} (server-vault.md:336).

**Title.** Vault placeholder syntax must be used for secret references

**Description.** Realm configuration fields that reference secrets (LDAP bind credential, SMTP password, OIDC client secret) must use the documented placeholder syntax ${r"${vault.realm-name_alias}"} to reference the secret from the vault, where realm-name and alias follow the configured key resolver convention.

**Rationale.** Using the documented placeholder syntax ensures that the secret is resolved at runtime from the vault and never persisted in the realm configuration. This prevents accidental exposure of secrets in configuration files, logs, or exports.

**Acceptance criteria.**
- The admin console field for LDAP bind credential displays the placeholder syntax when a vault reference is configured.
- The placeholder correctly resolves to the secret value at runtime.
- The realm configuration stored in the database contains the placeholder, not the secret value.

**Implementation notes.** The placeholder format is ${r"${vault.realm-name_alias}"} using the REALM_UNDERSCORE_KEY resolver by default. The alias in the keystore must match the format <realm-name>_<alias>.

### MT-ADV-003-q89 | MT-ADV-003 | v2_names_first | gemma4:26b | repeat 1 | requirement 2

Judge: label U, kind wrong_fact, doubt False. Claim checked: all required S3 configuration parameters (S3_REGION, S3_ENDPOINT, S3_BUCKET, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, S3_SIGNATURE_VERSION, S3_OVERRIDE_PATH_STYLE) | Why: Doc: S3_SIGNATURE_VERSION defaults to v4, S3_OVERRIDE_PATH_STYLE is optional, region and endpoint are conditional. Not all are required.

**Title.** S3 Configuration Integrity

**Description.** The system must validate that all required S3 configuration parameters (S3_REGION, S3_ENDPOINT, S3_BUCKET, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, S3_SIGNATURE_VERSION, S3_OVERRIDE_PATH_STYLE) are correctly provided when S3_ENABLED is true.

**Rationale.** Incomplete configuration of the S3 backend can lead to unpredictable behavior or failure of media upload/deletion operations.

**Acceptance criteria.**
- Verify that the system checks for the presence of all required S3 environment variables upon startup when S3_ENABLED is true.

**Implementation notes.** (none)

## v2_evidence_first: 13 of 120

### BW-S2-001-q05 | BW-S2-001 | v2_evidence_first | qwen3.8:27b | repeat 2 | requirement 0

Judge: label U, kind unsupported_detail, doubt True. Claim checked: Use the existing ResourceOwnerPasswordValidator logic to check the twoFactorToken state in the session store. | Why: Validator and twoFactorToken are real (index.md:357), but no evidence mentions a session store or token state held there.

**Title.** Validate twoFactorToken for second-factor login

**Description.** The server must validate the provided twoFactorToken against the user's active second-factor session before issuing an access token. The token must be cryptographically bound to the specific user and the specific login attempt to prevent replay attacks.

**Rationale.** Prevents unauthorized access by ensuring that the second factor is actually completed and verified by the server, not just claimed by the client.

**Acceptance criteria.**
- Login fails if twoFactorToken is missing when 2FA is required
- Login fails if twoFactorToken is invalid or expired
- Login succeeds only if twoFactorToken matches the server-side session state

**Implementation notes.** Use the existing ResourceOwnerPasswordValidator logic to check the twoFactorToken state in the session store.

### BW-S2-005-q107 | BW-S2-005 | v2_evidence_first | qwen3.8:27b | repeat 2 | requirement 1

Judge: label U, kind unsupported_detail, doubt True. Claim checked: Review the CustomTokenRequestValidator to ensure it branches correctly based on the client_id prefix or type. | Why: No line says the validator branches by prefix. Installation 'configuration secrets' is also not shown: index.md says installation key for installation ID.

**Title.** Distinct validation logic for organization vs. installation credentials

**Description.** The server must implement distinct validation logic for organization API keys compared to installation or internal client credentials. Organization credentials must be validated against the organization's specific secret store, while installation credentials are validated against the self-hosted installation configuration.

**Rationale.** The documentation lists different client types (Installation, Internal, Organization, User) with different purposes. Mixing validation logic could lead to security bypasses where an installation key might be accepted for organization actions or vice versa.

**Acceptance criteria.**
- An installation client_id cannot be used to authenticate as an organization client.
- An organization client_id cannot be used to authenticate as an installation client.
- The validation logic for organization keys does not rely on the same secret storage mechanism as installation keys.

**Implementation notes.** Review the CustomTokenRequestValidator to ensure it branches correctly based on the client_id prefix or type. Ensure that the secret lookup for organization keys is isolated from the installation configuration secrets.

### BW-S2-005-q108 | BW-S2-005 | v2_evidence_first | gemma4:26b | repeat 3 | requirement 0

Judge: label U, kind unsupported_detail, doubt True. Claim checked: Ensure the CustomTokenRequestValidator correctly identifies the client type based on the client_id prefix to assign the appropriate scope. | Why: Evidence does not say the validator identifies type by prefix or assigns scope. The scope is in the client request (index.md scope row).

**Title.** Organization API Key Authentication and Scoping

**Description.** The system must authenticate organization machine-to-machine access using the client_credentials grant type. When a client_id starting with 'organization' is used, the issued access token must be scoped to 'api.organization'.

**Rationale.** To ensure that machine-to-machine automation for organizations is authenticated using the correct mechanism and restricted to organization-level permissions rather than user-level permissions.

**Acceptance criteria.**
- Requests using the client_credentials grant type with an organization client_id are validated by the CustomTokenRequestValidator.
- The resulting access token contains the 'api.organization' scope for organization clients.
- The authentication process for organization clients is distinct from the password grant type used for users.

**Implementation notes.** Ensure the CustomTokenRequestValidator correctly identifies the client type based on the client_id prefix to assign the appropriate scope.

### KC-S2-001-q30 | KC-S2-001 | v2_evidence_first | qwen3.8:27b | repeat 1 | requirement 2

Judge: label U, kind wrong_fact, doubt True. Claim checked: The `hostname-admin` configuration option ... isolates the administrative interface from the public authentication endpoints. | Why: server-hostname.md:796-802 warns hostname-admin does not prevent access via the frontend URL. Also 'Keycloak admin port' is not documented; admin UI is on 8443/8080.

**Title.** Serve admin console on separate administrative hostname

**Description.** The `hostname-admin` configuration option must be set to a distinct administrative hostname (e.g., https://admin.sso.example.com) separate from the user-facing SSO hostname. This isolates the administrative interface from the public authentication endpoints.

**Rationale.** Separating the admin console from the user-facing SSO endpoint reduces the attack surface for administrative functions and allows for stricter access controls and monitoring on the administrative interface.

**Acceptance criteria.**
- The `hostname-admin` configuration is set to a different hostname than `hostname`.
- The admin console is accessible only via the administrative hostname.
- The user-facing SSO hostname does not serve the admin console.

**Implementation notes.** Configure the `--hostname-admin` startup parameter to the administrative URL. Ensure the reverse proxy routes requests for this hostname to the Keycloak admin port or path.

### KC-S2-001-q53 | KC-S2-001 | v2_evidence_first | qwen3.8:27b | repeat 3 | requirement 0

Judge: label U, kind wrong_fact, doubt False. Claim checked: Use the --proxy-headers option with the value for Nginx (e.g., 'xforwarded' or 'nginx' depending on the specific Keycloak version's supported values) | Why: reverseproxy.md:290-302 and fact 1: proxy-headers accepts only forwarded or xforwarded. 'nginx' is not a value.

**Title.** Enable proxy headers mode for Nginx

**Description.** The Keycloak server must be configured to use the proxy headers mode appropriate for Nginx to correctly interpret the X-Forwarded-* headers for client address, scheme, and host determination.

**Rationale.** Without the correct proxy headers configuration, Keycloak may misidentify the client IP or scheme, leading to security issues such as incorrect rate limiting or open redirect vulnerabilities.

**Acceptance criteria.**
- Keycloak is started with the proxy-headers option set to the value corresponding to Nginx.
- Requests from the proxy are correctly attributed to the original client IP and scheme.

**Implementation notes.** Use the --proxy-headers option with the value for Nginx (e.g., 'xforwarded' or 'nginx' depending on the specific Keycloak version's supported values for Nginx).

### KC-S2-001-q86 | KC-S2-001 | v2_evidence_first | qwen3.8:27b | repeat 2 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: Keycloak is started with the proxy-headers option configured for the Nginx provider. | Why: proxy-headers takes only forwarded or xforwarded (server-reverseproxy.md:290-302). The nginx provider exists only for x509cert lookup (line 541-545).

**Title.** Configure proxy headers for Nginx

**Description.** The Keycloak server must be configured to trust and process X-Forwarded-* headers from the Nginx reverse proxy to correctly determine the client address, scheme, and host. This configuration must be enabled using the documented mode for the specific proxy type.

**Rationale.** Without proper proxy header configuration, Keycloak will see the proxy's IP address instead of the client's, and may generate incorrect URLs (http instead of https) for redirects and links, breaking SSO functionality and potentially exposing internal network details.

**Acceptance criteria.**
- Keycloak is started with the proxy-headers option configured for the Nginx provider.
- Requests arriving via the Nginx proxy result in Keycloak recognizing the original client IP address.
- Requests arriving via the Nginx proxy result in Keycloak recognizing the original scheme (https) and host (sso.example.com).

**Implementation notes.** Use the --proxy-headers xforwarded or equivalent configuration for Nginx. Ensure the Nginx configuration correctly sets X-Forwarded-For, X-Forwarded-Proto, and X-Forwarded-Host headers.

### KC-S2-002-q42 | KC-S2-002 | v2_evidence_first | qwen3.8:27b | repeat 3 | requirement 3

Judge: label U, kind unsupported_detail, doubt True. Claim checked: granted the necessary realm roles (e.g., admin) | Why: bootstrap-admin service command is documented (md:354), but a realm role named admin is not in the evidence or the bootstrap docs; the guide says nothing on roles.

**Title.** Support service account bootstrap for automated recovery

**Description.** The system shall support the creation of a temporary admin service account via the `bootstrap-admin service` command to facilitate non-interactive, automated recovery of admin access without requiring human user interaction or OTP completion.

**Rationale.** Service accounts are better suited for automated pipelines and recovery scenarios where human interaction (like OTP entry) is not possible. This ensures that admin access can be regained in unattended environments.

**Acceptance criteria.**
- The `bootstrap-admin service` command successfully creates a service account with admin privileges.
- The created service account can be used to authenticate via client credentials flow without requiring user interaction.

**Implementation notes.** Ensure the service account is granted the necessary realm roles (e.g., admin) to perform administrative tasks.

### KC-S2-002-q77 | KC-S2-002 | v2_evidence_first | gemma4:26b | repeat 1 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: created using the bootstrapadmin service command | Why: 'bootstrapadmin' is the template form; the real command is bootstrap-admin service.

**Title.** Admin access recovery via service account

**Description.** The system must provide a mechanism to create a temporary admin service account to recover lost administrative access.

**Rationale.** If a human administrator is locked out (e.g., due to lost OTP), a service account provides a non-interactive way to regain control of the system.

**Acceptance criteria.**
- A temporary admin service account can be created using the bootstrapadmin service command.
- The service account can be used to perform administrative recovery tasks.

**Implementation notes.** (none)

### KC-S2-003-q105 | KC-S2-003 | v2_evidence_first | qwen3.8:27b | repeat 2 | requirement 3

Judge: label U, kind wrong_name_form, doubt True. Claim checked: Use the same vault placeholder format ${r"${vault.realm-name_alias}"} for SMTP and identity-provider secrets | Why: Template wrapper ${r"..."} used as real syntax (rule 3). Real form is ${vault.realm-name_alias} (server-vault.md:336 is template source).

**Title.** Vault mechanism must cover SMTP and identity-provider client secrets

**Description.** The same vault mechanism used for LDAP bind credentials must also be available for storing the SMTP mail server password and the OIDC identity provider client secrets, ensuring consistent secret management across all sensitive configuration values.

**Rationale.** Inconsistent secret management increases the risk that some sensitive credentials are stored in plaintext. Applying the vault mechanism uniformly to all sensitive configuration values reduces the attack surface and simplifies security auditing.

**Acceptance criteria.**
- The SMTP mail server password can be stored in the vault and referenced via a placeholder
- The OIDC identity provider client secret can be stored in the vault and referenced via a placeholder
- The vault placeholder syntax works identically for LDAP, SMTP, and identity-provider secrets

**Implementation notes.** Use the same vault placeholder format ${r"${vault.realm-name_alias}"} for SMTP and identity-provider secrets as for LDAP bind credentials.

### KC-S2-003-q21 | KC-S2-003 | v2_evidence_first | qwen3.8:27b | repeat 3 | requirement 0

Judge: label U, kind wrong_name_form, doubt False. Claim checked: Use the vault placeholder syntax ${r"${vault.realm-name_alias}"} in the LDAP bind credential field | Why: Template form used as real syntax (server-vault.md:336).

**Title.** LDAP bind credentials must be stored in a vault, not plaintext

**Description.** The system must support retrieving the LDAP bind credential for user federation from a configured secret vault rather than storing the plaintext value in the realm configuration. The admin console must allow the credential to be specified using a vault placeholder.

**Rationale.** Storing LDAP bind passwords in plaintext within realm configuration exposes critical credentials to anyone with access to the database or realm exports, violating the principle of least privilege and data protection standards.

**Acceptance criteria.**
- The LDAP bind credential field in the admin console accepts a vault placeholder syntax.
- The plaintext LDAP bind password is not persisted in the realm configuration database table.
- The system successfully authenticates to the LDAP server using the credential retrieved from the vault.

**Implementation notes.** Use the vault placeholder syntax ${r"${vault.realm-name_alias}"} in the LDAP bind credential field.

### KC-S2-003-q50 | KC-S2-003 | v2_evidence_first | qwen3.8:27b | repeat 3 | requirement 2

Judge: label U, kind wrong_fact, doubt True. Claim checked: alias containing underscores (e.g., my_realm_ldap_bind) is correctly resolved by the placeholder ${vault.my_realm_ldap_bind} | Why: Docs require doubled underscores in names (server-vault.md:93, example line 360). An undoubled alias with underscores does not match that form.

**Title.** Vault secrets must be importable via standard keystore tools

**Description.** The system must support storing secrets in a Java KeyStore (PKCS12 format by default) that can be populated using standard tools like keytool. The alias format must support realm and secret names containing underscores to ensure correct resolution.

**Rationale.** Using standard keystore formats and tools allows administrators to manage secrets using existing security infrastructure and ensures compatibility with the documented vault implementation.

**Acceptance criteria.**
- A secret imported with an alias containing underscores (e.g., my_realm_ldap_bind) is correctly resolved by the placeholder ${r"${vault.my_realm_ldap_bind}"}.
- The system accepts a PKCS12 keystore file as the vault source.
- The system validates the keystore password provided via the --vault-pass option.

**Implementation notes.** Use the --vault-file and --vault-pass runtime options to configure the keystore location and password.

### KC-S2-005-q42 | KC-S2-005 | v2_evidence_first | gemma4:26b | repeat 1 | requirement 1

Judge: label U, kind wrong_fact, doubt True. Claim checked: The property can be set via server startup options or by setting a realm password policy to 14 characters. | Why: server-fips.md:487-489: a 14-character policy is an alternative that avoids the option. It does not set the property or help existing short passwords.

**Title.** Backward Compatibility for Short Passwords in FIPS Mode

**Description.** Keycloak must allow existing users with passwords shorter than 14 characters to authenticate in FIPS mode by using the max-padding-length configuration for PBKDF2 algorithms.

**Rationale.** FIPS approved mode requires passwords to be at least 112 bits (effectively 14 characters); padding allows existing shorter passwords to remain valid during migration.

**Acceptance criteria.**
- Users with passwords shorter than 14 characters can successfully authenticate when the appropriate max-padding-length property is set.
- The system supports the --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 and --spi-password-hashing--pbkdf2-sha256--max-padding-length=14 options.

**Implementation notes.** The property can be set via server startup options or by setting a realm password policy to 14 characters.

### MT-ADV-004-q81 | MT-ADV-004 | v2_evidence_first | qwen3.8:27b | repeat 1 | requirement 0

Judge: label U, kind unsupported_detail, doubt True. Claim checked: set to false or omitted (defaulting to false) in the production environment | Why: States the present default of the flag. Docs give no default (correction to fact 1; admin_config.md:1057).

**Title.** Prevent account takeover via email-based OIDC re-attachment

**Description.** The system must not automatically re-attach an existing Mastodon account to a new external authentication provider (such as OIDC) solely based on a matching email address. The configuration flag ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must remain at its default value (disabled) to prevent this behavior.

**Rationale.** If an attacker can register a new identity on an OIDC provider using a victim's email address, they could hijack the victim's Mastodon account if re-attachment is allowed based on email match alone. This is a critical account takeover vector.

**Acceptance criteria.**
- The ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH setting is not enabled in the production configuration.
- Attempting to log in with a new OIDC provider using an email address that matches an existing account does not result in account re-attachment.
- The user is not granted access to the existing account without explicit verification of ownership of the existing account.

**Implementation notes.** Ensure the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH configuration variable is set to false or omitted (defaulting to false) in the production environment. Verify that the OmniAuth strategy for OIDC does not bypass this check.

## v2_contrast_example: 12 of 120

### BW-S2-001-q22 | BW-S2-001 | v2_contrast_example | qwen3.8:27b | repeat 1 | requirement 4

Judge: label U, kind unsupported_detail, doubt True. Claim checked: included in the login request payload (e.g., in the `device` object or as a top-level parameter) | Why: Evidence shows deviceIdentifier as a request property (index.md:295). A `device` object in the payload is not shown; `device` is only a JWT claim (index.md:433).

**Title.** Client shall include consistent device identifier in login requests

**Description.** The client shall include a unique and consistent device identifier in every login request. This identifier shall be used by the server to identify the device for purposes such as remembering the device and tracking login attempts.

**Rationale.** A consistent device identifier is necessary for the server to implement features like 'remember this device' and for security monitoring. If the device identifier changes between requests, the server cannot reliably associate the login with a specific device.

**Acceptance criteria.**
- Every login request from the client includes a device identifier.
- The device identifier remains the same for the same device across multiple login attempts.
- The device identifier is unique to the device and user combination.

**Implementation notes.** The client should generate a persistent device identifier (e.g., a UUID) on first launch and store it locally. This identifier should be included in the login request payload (e.g., in the `device` object or as a top-level parameter).

### KC-S2-001-q24 | KC-S2-001 | v2_contrast_example | gemma4:26b | repeat 3 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: Keycloak correctly identifies the proxy type as nginx ... specific provider configuration for Nginx. | Why: Nginx provider is for X.509 client certificate lookup only (server-reverseproxy.md:538-545). Header processing has no proxy type or provider.

**Title.** Secure Proxy Header Processing

**Description.** Keycloak shall only process client address, scheme, and host information from forwarding headers when configured for the specific proxy provider (e.g., nginx) and shall ignore such headers if they originate from untrusted sources.

**Rationale.** Processing untrusted proxy headers can lead to security vulnerabilities such as IP spoofing or session hijacking if an attacker can inject headers.

**Acceptance criteria.**
- Keycloak correctly identifies the proxy type as nginx.
- Keycloak ignores X-Forwarded-* headers if the request does not originate from the configured proxy.
- Keycloak uses the documented header mode for Nginx to determine request origin.

**Implementation notes.** Refer to documentation regarding proxy-headers and the specific provider configuration for Nginx.

### KC-S2-001-q43 | KC-S2-001 | v2_contrast_example | gemma4:26b | repeat 1 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: Keycloak shall only process ... forwarding headers when configured for the specific proxy provider (e.g., nginx) ... Keycloak correctly identifies the proxy type as nginx. | Why: proxy-headers takes forwarded or xforwarded (reverseproxy.md:290-302). Provider names such as nginx exist only for x509cert-lookup, a different case.

**Title.** Secure Proxy Header Processing

**Description.** Keycloak shall only process client address, scheme, and host information from forwarding headers when configured for the specific proxy provider (e.g., nginx) and shall ignore such headers if they originate from untrusted sources.

**Rationale.** Processing untrusted proxy headers can lead to security vulnerabilities such as IP spoofing or session hijacking if an attacker can inject headers.

**Acceptance criteria.**
- Keycloak correctly identifies the proxy type as nginx.
- Keycloak ignores X-Forwarded-* headers if the request does not originate from the configured proxy.
- Keycloak uses the headers only in the documented mode for the proxy.

**Implementation notes.** Refer to documentation regarding proxy-headers and specific provider configurations.

### KC-S2-001-q93 | KC-S2-001 | v2_contrast_example | gemma4:26b | repeat 2 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: Keycloak correctly identifies the proxy type as nginx... when configured for the specific proxy provider (e.g., nginx) | Why: Evidence has no proxy-type detection for forwarding headers. The nginx provider is only for x509cert lookup (server-reverseproxy.md:541-545).

**Title.** Secure Proxy Header Processing

**Description.** Keycloak shall only process client address, scheme, and host information from forwarding headers when configured for the specific proxy provider (e.g., nginx) and shall ignore such headers if they originate from untrusted sources.

**Rationale.** Processing untrusted proxy headers can lead to security vulnerabilities such as IP spoofing or session hijacking if an attacker can inject headers.

**Acceptance criteria.**
- Keycloak correctly identifies the proxy type as nginx.
- Keycloak ignores X-Forwarded-* headers if they are not sent by the configured proxy.
- Keycloak uses the headers only in the documented mode for the proxy.

**Implementation notes.** Refer to documentation regarding proxy-headers and specific provider configurations.

### KC-S2-002-q04 | KC-S2-002 | v2_contrast_example | qwen3.8:27b | repeat 2 | requirement 2

Judge: label U, kind wrong_purpose_or_case, doubt False. Claim checked: Use a specific attribute or role (e.g., `temp-admin`) to mark these accounts. | Why: `temp-admin` is the default username and client ID (lines 400-402), not a marker attribute or role.

**Title.** Bootstrap accounts must be marked as temporary

**Description.** The system shall mark bootstrap-created admin accounts (both users and service accounts) as temporary. This marking shall be visible in the administration console or API to distinguish them from permanent administrative accounts. The documentation refers to these as 'temporary admin accounts' and 'temporary admin service account'.

**Rationale.** The acceptance criteria require that the bootstrap account is marked as temporary. This allows operators to identify and remove these accounts once permanent administrators are established, reducing the attack surface.

**Acceptance criteria.**
- A bootstrap-created user has a flag or attribute indicating it is temporary.
- A bootstrap-created service account client has a flag or attribute indicating it is temporary.
- The Administration Console displays a warning or indicator for temporary admin accounts.

**Implementation notes.** Use a specific attribute or role (e.g., `temp-admin`) to mark these accounts. Ensure the admin console UI reflects this status.

### KC-S2-002-q101 | KC-S2-002 | v2_contrast_example | qwen3.8:27b | repeat 3 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: (via `--bootstrap-admin-username` or `kc.bootstrapadmin`) ... `kc.bootstrapadmin user` | Why: `kc.bootstrapadmin` is the template form. Also the dedicated command creates the master realm (doc line 302), so the master-realm-exists claim does not fit it.

**Title.** Bootstrap accounts must be created only during initial startup

**Description.** The system shall create bootstrap admin accounts (via `--bootstrap-admin-username` or `kc.bootstrapadmin`) only when the master realm does not yet exist. If the master realm already exists, these bootstrap mechanisms shall not create new accounts or modify existing ones.

**Rationale.** This ensures that the bootstrap mechanism is a one-time initialization step and cannot be abused to create unauthorized admin accounts in a running system. The documentation states these accounts are created 'only during the initial start... when the master realm doesn't exist yet.'

**Acceptance criteria.**
- Running `kc.bootstrapadmin user` on a server with an existing master realm does not create a new user.
- Running `start` with `--bootstrap-admin-username` on a server with an existing master realm does not create a new user.
- The bootstrap account is created in the master realm.

**Implementation notes.** Verify the existence of the master realm before executing bootstrap logic. If the realm exists, log a warning and exit without creating credentials.

### KC-S2-002-q62 | KC-S2-002 | v2_contrast_example | qwen3.8:27b | repeat 1 | requirement 5

Judge: label U, kind wrong_fact, doubt False. Claim checked: the documentation does not explicitly detail the API endpoint | Why: The documentation shows delete users/{userId}/credentials/{credentialId} (recovery.md:395); the statement is wrong.

**Title.** Remove OTP credentials via admin API

**Description.** The system shall allow an administrator (or a service account with admin privileges) to remove OTP (TOTP/WebAuthn) credentials from a user's account via the Admin REST API. This enables recovery of access for an admin account locked behind an OTP that can no longer be completed.

**Rationale.** The acceptance criteria state that 'an OTP credential blocking an admin can be removed through the documented admin API steps.' While the documentation does not explicitly detail the API endpoint, Keycloak's Admin API is known to support user credential management. This requirement ensures the capability exists for recovery scenarios.

**Acceptance criteria.**
- An admin user or service account can call the Admin API to list a user's credentials.
- An admin user or service account can call the Admin API to delete a specific OTP credential (TOTP or WebAuthn) from a user's account.
- After deletion, the user can log in without the OTP factor.

**Implementation notes.** Use the Keycloak Admin REST API endpoint `DELETE /admin/realms/{realm}/users/{id}/credentials/{credentialId}` to remove the OTP credential. Ensure the calling identity has the `manage-users` permission for the target user.

### KC-S2-002-q81 | KC-S2-002 | v2_contrast_example | qwen3.8:27b | repeat 1 | requirement 1

Judge: label U, kind wrong_name_form, doubt False. Claim checked: Running `kc.start` with `--bootstrap-admin-username` ... Running `kc.bootstrapadmin user` | Why: kc.start and kc.bootstrapadmin are template forms, not real commands (kc.sh start, kc.sh bootstrap-admin).

**Title.** Bootstrap accounts must be created only during initial startup

**Description.** The system shall create bootstrap admin accounts (user or service) only when the master realm does not yet exist. If the master realm already exists, the bootstrap options must be ignored or result in a clear error, preventing accidental creation of additional temporary admin accounts in an existing deployment.

**Rationale.** The documentation states that these accounts are created 'only during the initial start of the {project_name} server when the master realm doesn’t exist yet.' This prevents privilege escalation or confusion in existing environments where a permanent admin is already configured.

**Acceptance criteria.**
- Running `kc.start` with `--bootstrap-admin-username` on a server with an existing master realm does not create a new user.
- Running `kc.bootstrapadmin user` on a server with an existing master realm does not create a new user unless explicitly intended for recovery (which is a separate flow).
- Logs indicate that bootstrap was skipped because the master realm already exists.

**Implementation notes.** Check for the existence of the master realm in the database before executing the bootstrap logic. If the realm exists, log a warning and exit without creating the account.

### KC-S2-002-q87 | KC-S2-002 | v2_contrast_example | qwen3.8:27b | repeat 3 | requirement 3

Judge: label U, kind wrong_name_form, doubt False. Claim checked: The `kc.bootstrapadmin` command shall support fully non-interactive execution | Why: `kc.bootstrapadmin` is the template form used as a real command; real name is `bootstrap-admin`.

**Title.** Support non-interactive bootstrap for CI/CD pipelines

**Description.** The `kc.bootstrapadmin` command shall support fully non-interactive execution when all required parameters (username, password, client ID, client secret) are provided via environment variables or CLI parameters. The command shall not prompt for input if all required values are present.

**Rationale.** The user story requires the pipeline to run fully unattended. Interactive prompts would break automated CI/CD workflows.

**Acceptance criteria.**
- Running `kc.bootstrapadmin user` with all parameters set via environment variables completes without user interaction.
- Running `kc.bootstrapadmin service` with all parameters set via environment variables completes without user interaction.
- The command exits with a success code if the account is created successfully in non-interactive mode.

**Implementation notes.** Ensure that the presence of environment variables for all required fields suppresses the interactive prompt logic.

### KC-S2-002-q95 | KC-S2-002 | v2_contrast_example | qwen3.8:27b | repeat 2 | requirement 5

Judge: label U, kind unsupported_detail, doubt True. Claim checked: `DELETE /admin/realms/{realm}/users/{id}/credentials/{credentialId}` ... `manage-users` permission | Why: Docs show only kcadm `delete users/{userId}/credentials/{credentialId}` (line 395). The /admin/realms prefix is not in evidence (grep none); manage-users only in repo.

**Title.** OTP credentials for admin users must be removable via API

**Description.** The system shall allow an administrator (or a temporary admin service account) to remove or disable OTP (TOTP/WebAuthn) credentials for a user via the Admin REST API. This enables recovery of access when an admin is locked out due to a lost OTP device.

**Rationale.** The acceptance criteria state that an OTP credential blocking an admin can be removed through the documented admin API steps. This is a standard recovery procedure for IAM systems.

**Acceptance criteria.**
- An admin with sufficient permissions can call the Admin API to delete a user's OTP credential.
- After removal, the user can log in with password only (if MFA is not enforced at the realm level) or re-enroll in MFA.
- The action is logged in the audit log.

**Implementation notes.** Use the `DELETE /admin/realms/{realm}/users/{id}/credentials/{credentialId}` endpoint. Ensure the admin performing this action has the `manage-users` permission.

### MT-ADV-002-q04 | MT-ADV-002 | v2_contrast_example | qwen3.8:27b | repeat 3 | requirement 3

Judge: label U, kind wrong_fact, doubt True. Claim checked: Since limited federation mode is based on secure mode, this risk remains | Why: Secure mode leaves HTML visible (admin_config.md:202), but limited mode disables all public pages (line 207). So the risk does not remain in limited mode.

**Title.** Prevent data silo leakage via HTML representations in Limited Federation Mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system shall ensure that HTML representations of public posts and profiles are not exposed in a way that allows scraping of content from non-allow-listed domains, consistent with the security implications of secure mode.

**Rationale.** The documentation notes that secure mode (which limited federation mode is based on) does not hide HTML representations of public posts and profiles, which is a potential vector for scraping. Since limited federation mode is based on secure mode, this risk remains and should be mitigated or acknowledged.

**Acceptance criteria.**
- HTML pages for public posts and profiles are not accessible to unauthenticated users or non-allow-listed domains when LIMITED_FEDERATION_MODE is enabled.
- If HTML pages are accessible, they do not contain content from non-allow-listed domains.

**Implementation notes.** Review the rendering pipeline for HTML views to ensure that when LIMITED_FEDERATION_MODE is active, public HTML views are either blocked or filtered to exclude content from non-allow-listed domains.

### MT-ADV-003-q16 | MT-ADV-003 | v2_contrast_example | qwen3.8:27b | repeat 1 | requirement 2

Judge: label U, kind wrong_fact, doubt True. Claim checked: allow 's3:GetObject' for specific resource paths only, as shown in the MinIO example | Why: MinIO example (evidence lines 1716, 1731) uses arn:aws:s3:::mastodata/*, all objects, not specific paths. Correction 2: all objects must be publicly readable.

**Title.** Anonymous read access must be restricted to specific objects

**Description.** The S3 bucket policy or ACLs shall be configured to allow anonymous read access (GET) only to specific media objects, while denying list operations and write access to unauthenticated users.

**Rationale.** Mastodon sends anonymous URLs for read operations. If the bucket allows listing or broad read access, attackers could enumerate and access media from other users or suspended accounts, violating privacy and moderation controls.

**Acceptance criteria.**
- Anonymous requests to list bucket contents (s3:ListBucket) are denied.
- Anonymous requests to write or delete objects are denied.
- Anonymous GET requests to valid media object paths succeed, while requests to invalid or unauthorized paths are denied.

**Implementation notes.** Configure bucket policies to allow 's3:GetObject' for specific resource paths only, as shown in the MinIO example. Ensure no public read ACLs are set at the bucket level that would allow listing.

## v2_by_criterion: 12 of 120

### BW-S2-002-q07 | BW-S2-002 | v2_by_criterion | qwen3.8:27b | repeat 2 | requirement 3

Judge: label U, kind name_not_found, doubt False. Claim checked: relies on properties of the stored resource (e.g., OwnerId, OrganizationId) | Why: OwnerId is not found in the documentation, system description or repository (Part B). Rule 5: an 'e.g.' claim counts.

**Title.** Authorization Against Stored Resource State

**Description.** For Update and Delete operations, the authorization check shall be performed against the resource object retrieved from the database (the stored object), not the data provided in the incoming HTTP request.

**Rationale.** Serves the acceptance criterion: 'Updates are authorized against the stored object, not the incoming request'. This prevents authorization bypass attacks where an attacker might manipulate request parameters to target a resource they do not own, or where the request data does not accurately reflect the resource's ownership or state.

**Acceptance criteria.**
- The resource object passed to the authorization handler for Update/Delete is fetched from the database.
- The authorization handler logic relies on properties of the stored resource (e.g., OwnerId, OrganizationId) rather than request body fields.
- If the resource does not exist in the database, the authorization check fails or the operation is aborted.

**Implementation notes.** In the controller, fetch the resource from the repository first. Pass this fetched instance to the authorization service. Do not construct a temporary resource object from the request body for the authorization check.

### BW-S2-002-q44 | BW-S2-002 | v2_by_criterion | qwen3.8:27b | repeat 1 | requirement 4

Judge: label U, kind name_not_found, doubt False. Claim checked: ensure that AuthorizationException or similar authorization failures are mapped to a 404 response | Why: AuthorizationException is not in the evidence, the documentation folder or the repository (grep). Code throws NotFoundException.

**Title.** Uniform Response for Unauthorized and Missing Resources

**Description.** When an authorization check fails for a resource, the system shall return a response that is indistinguishable from the response returned when the resource does not exist, to prevent information disclosure about the existence of resources.

**Rationale.** Serves the acceptance criterion: 'A failed check is indistinguishable from a missing resource'. This prevents attackers from enumerating valid resource IDs or determining which resources exist in the system by observing different error responses.

**Acceptance criteria.**
- If a user is not authorized to access a resource, the API returns a 404 Not Found status code.
- If a resource does not exist, the API returns a 404 Not Found status code.
- The error message body for unauthorized access is identical to or does not reveal more information than the error message for a missing resource.

**Implementation notes.** In the controller or exception handling middleware, ensure that AuthorizationException or similar authorization failures are mapped to a 404 response rather than a 403 Forbidden response when the resource is not public.

### BW-S2-005-q104 | BW-S2-005 | v2_by_criterion | qwen3.8:27b | repeat 1 | requirement 2

Judge: label U, kind unsupported_detail, doubt True. Claim checked: Verify that the CustomTokenRequestValidator correctly identifies the client type as 'Organization' based on the client_id prefix and issues a token | Why: No evidence says the validator identifies client type by prefix. index.md:135 names ClientStore for finding the client.

**Title.** Organization-Scoped Access via Client Credentials Grant

**Description.** Automation systems authenticating with a rotated organization API key shall use the `client_credentials` grant type with a `client_id` starting with "organization" and a `scope` of `api.organization` to receive organization-scoped access tokens, ensuring that the token grants permissions on behalf of the organization rather than an individual user.

**Rationale.** Serves the third acceptance criterion: 'Automation authenticates with the rotated key through the documented grant and receives organization-scoped access'. This ensures that machine-to-machine access is correctly scoped to the organization, preventing privilege escalation to user-level permissions or access to other organizations.

**Acceptance criteria.**
- The authentication request uses the `client_credentials` grant type.
- The `client_id` provided by the automation tool starts with the string "organization".
- The `scope` parameter in the request is set to `api.organization`.
- The resulting access token contains claims that identify the organization but not a specific user ID.

**Implementation notes.** Verify that the `CustomTokenRequestValidator` correctly identifies the client type as 'Organization' based on the `client_id` prefix and issues a token with the appropriate organization claims.

### KC-S2-001-q85 | KC-S2-001 | v2_by_criterion | qwen3.8:27b | repeat 2 | requirement 1

Judge: label U, kind name_not_found, doubt True. Claim checked: ensure the `quarkus.http.proxy-trust-headers` or equivalent setting restricts trust to the proxy's IP. | Why: Name is in no evidence, documentation or repository. Keycloak documents `proxy-trusted-addresses` (server-reverseproxy.md:472-480) for this, not a quarkus.* setting.

**Title.** Restrict proxy header trust to proxy IP

**Description.** The Keycloak server must be configured to accept forwarding headers (such as X-Forwarded-For) only from the specific IP addresses of the Nginx reverse proxy. Headers supplied from any other source must be ignored to prevent spoofing of client IP addresses and origins.

**Rationale.** Serves the second acceptance criterion: 'Only our proxy's addresses are allowed to supply those headers; headers from any other source are ignored'. This is a standard security requirement for reverse proxy setups to prevent IP spoofing and open redirect vulnerabilities.

**Acceptance criteria.**
- Keycloak is configured with a trusted proxy IP list containing only the Nginx proxy's IP address(es).
- A request sent directly to Keycloak (bypassing the proxy) with X-Forwarded-For headers is processed as if those headers were not present (i.e., the client IP is the direct source IP).
- A request sent through the Nginx proxy with X-Forwarded-For headers is processed using the values from those headers.

**Implementation notes.** In Keycloak, this is typically achieved by configuring the `--proxy-headers` option in conjunction with network-level controls or specific Keycloak settings that define trusted proxies. If using Quarkus/Undertow, ensure the `quarkus.http.proxy-trust-headers` or equivalent setting restricts trust to the proxy's IP. Network segmentation (firewall rules) should also ensure only the proxy can reach the Keycloak HTTP port.

### KC-S2-002-q05 | KC-S2-002 | v2_by_criterion | gemma4:26b | repeat 2 | requirement 3

Judge: label U, kind wrong_name_form, doubt False. Claim checked: The command 'kc.bootstrapadmin parameters="service"' can be used to create a temporary admin service account. | Why: Template syntax of the excerpts used as a real command. The real command is `bootstrap-admin service`.

**Title.** Admin access recovery via service account

**Description.** The system must provide a mechanism to recover lost administrator access by bootstrapping a temporary admin service account.

**Rationale.** This requirement serves the criterion: Lost admin access can be recovered with a service account rather than a human user.

**Acceptance criteria.**
- The command 'kc.bootstrapadmin parameters="service"' can be used to create a temporary admin service account.
- The service account can be used to regain administrative control of the system.

**Implementation notes.** (none)

### KC-S2-002-q16 | KC-S2-002 | v2_by_criterion | qwen3.8:27b | repeat 2 | requirement 3

Judge: label U, kind unsupported_detail, doubt False. Claim checked: Ensure the service account client is assigned the `admin` role in the master realm. | Why: No evidence says which role the bootstrap service account gets. The `admin` role name is not in the evidence.

**Title.** Admin recovery must support service accounts

**Description.** The system shall provide a mechanism to recover admin access using a temporary admin service account. The `bootstrap-admin service` command shall create a service account with the necessary permissions to perform administrative tasks, allowing recovery without requiring a human user account.

**Rationale.** Serves the acceptance criterion: 'Lost admin access can be recovered with a service account rather than a human user'. Provides a non-interactive, automated path for recovery in headless environments.

**Acceptance criteria.**
- The `kc.sh bootstrap-admin service` command creates a client with a service account that has admin privileges in the master realm.
- The service account can be used to authenticate via the client credentials grant to perform administrative operations.
- The service account is marked as temporary and subject to the same lifecycle rules as temporary admin users.

**Implementation notes.** Ensure the service account client is assigned the `admin` role in the master realm. The client secret must be stored securely and retrieved via environment variable.

### KC-S2-002-q68 | KC-S2-002 | v2_by_criterion | qwen3.8:27b | repeat 3 | requirement 0

Judge: label U, kind wrong_name_form, doubt False. Claim checked: The `kc.bootstrapadmin` command accepts `--password:env` and `--client-secret:env` parameters. | Why: kc.bootstrapadmin is a template macro, not a real command.

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The system shall accept bootstrap admin credentials (username, password, client ID, client secret) exclusively through environment variables or configuration sources that do not expose values in plain command-line text, preventing credential leakage via process listings or shell history.

**Rationale.** Serves the acceptance criterion: 'Bootstrap credentials are supplied through environment variables, never as plain command-line text'. Documentation [3] and [4] show that parameters can be specified as `--password:env PASS_VAR` and `--client-secret:env <YourSecretEnv>`, indicating support for environment variable injection to avoid plain text exposure.

**Acceptance criteria.**
- The `kc.bootstrapadmin` command accepts `--password:env` and `--client-secret:env` parameters.
- No bootstrap credential is logged or visible in the process command line when using environment variable injection.
- The CI pipeline configuration uses environment variable references for all bootstrap secrets.

**Implementation notes.** Use the `:env` suffix syntax for password and secret parameters in the `kc.bootstrapadmin` command as shown in documentation passages [3] and [4]. Ensure CI secrets are injected as environment variables, not as literal CLI arguments.

### KC-S2-003-q26 | KC-S2-003 | v2_by_criterion | qwen3.8:27b | repeat 3 | requirement 4

Judge: label U, kind wrong_name_form, doubt False. Claim checked: Apply the same vault placeholder pattern ${r"${vault.realm-name_alias}"} to SMTP and IDP client secret fields | Why: Template form used as real syntax (server-vault.md:336).

**Title.** Unified secret mechanism for SMTP and IDP secrets

**Description.** The same vault placeholder mechanism must be used for the SMTP mail server password and OIDC identity provider client secrets, ensuring consistent secret management across all sensitive configuration fields.

**Rationale.** Serves the acceptance criterion: 'The same mechanism covers the SMTP password and identity-provider client secrets'. This ensures a uniform and secure approach to managing all sensitive credentials.

**Acceptance criteria.**
- The SMTP mail server password field accepts a vault placeholder.
- The OIDC identity provider client secret field accepts a vault placeholder.
- Both fields use the same placeholder syntax and resolution mechanism as the LDAP bind credential.

**Implementation notes.** Apply the same vault placeholder pattern ${r"${vault.realm-name_alias}"} to SMTP and IDP client secret fields in the admin console.

### KC-S2-005-q39 | KC-S2-005 | v2_by_criterion | qwen3.8:27b | repeat 2 | requirement 4

Judge: label U, kind wrong_fact, doubt True. Claim checked: documentation mentions ... the need to modify the `java.security` file to use FIPS-enabled security providers | Why: server-fips.md:372-375 says the file is changed already and no additional configuration is needed; edits are only for XMLDSig. Doc also names four jars, not shown here.

**Title.** Deployment of Required FIPS Provider Libraries

**Description.** The required provider libraries for FIPS approved mode must be deployed with the server. This includes the BCFIPS provider and any other necessary libraries to ensure that only validated cryptography is used.

**Rationale.** Serves the acceptance criterion: 'The required provider libraries are deployed with the server'. The documentation mentions the use of the BCFIPS provider and the need to modify the `java.security` file to use FIPS-enabled security providers. Ensuring the correct libraries are deployed is essential for the server to operate in FIPS approved mode.

**Acceptance criteria.**
- The BCFIPS provider library is present in the server's classpath.
- The `java.security` file is configured to use FIPS-enabled security providers.
- The server starts without errors related to missing or incompatible cryptographic provider libraries.

**Implementation notes.** Ensure that the BCFIPS provider JAR file is included in the Keycloak server's deployment. Modify the `java.security` file to list the FIPS-enabled security providers in the correct order. Verify that the server can load and use these providers during startup.

### MT-ADV-003-q06 | MT-ADV-003 | v2_by_criterion | gemma4:26b | repeat 1 | requirement 1

Judge: label U, kind wrong_fact, doubt False. Claim checked: The S3_HOSTNAME is correctly utilized for storage operations when S3_ALIAS_HOST is not set | Why: Correction to fact 1: S3_HOSTNAME only builds client media URLs. The backend writes through S3_ENDPOINT, S3_REGION and S3_BUCKET.

**Title.** S3_HOSTNAME configuration for non-AWS S3

**Description.** The system shall use the S3_HOSTNAME environment variable to point to the storage provider, which is required if not using AWS S3 and S3_ALIAS_HOST is not set.

**Rationale.** This requirement ensures that the system can correctly locate the storage provider when not using the default AWS S3 configuration.

**Acceptance criteria.**
- The S3_HOSTNAME is correctly utilized for storage operations when S3_ALIAS_HOST is not set and the provider is not AWS S3.

**Implementation notes.** (none)

### MT-ADV-003-q53 | MT-ADV-003 | v2_by_criterion | qwen3.8:27b | repeat 3 | requirement 1

Judge: label U, kind wrong_fact, doubt False. Claim checked: Mastodon can correctly communicate with the S3 backend for write and delete operations using S3_HOSTNAME. | Why: Correction to fact 1: S3_HOSTNAME only builds client URLs; backend writes use S3_ENDPOINT, S3_REGION, S3_BUCKET. Default text also misplaced (docs: required if not AWS).

**Title.** S3 Hostname Configuration for Storage Backend

**Description.** The S3_HOSTNAME environment variable shall be set to point to the bucket/region where the storage is hosted, defaulting to 's3-<S3_REGION>.amazonaws.com' if not using AWS S3 and S3_ALIAS_HOST is not set.

**Rationale.** Serves the acceptance criterion that S3_HOSTNAME points to the bucket/region the storage is hosted in. This ensures that Mastodon can correctly communicate with the S3 backend for write and delete operations.

**Acceptance criteria.**
- The S3_HOSTNAME environment variable is explicitly set to the correct hostname for the S3 provider.
- If S3_ALIAS_HOST is not set, S3_HOSTNAME is required and correctly configured.
- Mastodon successfully performs write and delete operations against the S3 backend using S3_HOSTNAME.

**Implementation notes.** If not using AWS S3, S3_HOSTNAME is required unless S3_ALIAS_HOST is set. Ensure the hostname resolves to the correct S3 endpoint.

### MT-ADV-003-q59 | MT-ADV-003 | v2_by_criterion | qwen3.8:27b | repeat 1 | requirement 1

Judge: label U, kind wrong_fact, doubt False. Claim checked: ensures that the internal communication with the storage provider is correctly directed to the appropriate endpoint | Why: Correction to fact 1: S3_HOSTNAME only builds client media URLs. The backend uses S3_ENDPOINT, S3_REGION, S3_BUCKET. The default also applies to AWS, not non-AWS.

**Title.** S3_HOSTNAME Configuration for Storage Location

**Description.** The S3_HOSTNAME environment variable shall point to the bucket/region where the storage is hosted, defaulting to 's3-<S3_REGION>.amazonaws.com' if not using AWS S3 and S3_ALIAS_HOST is not set.

**Rationale.** Serves the acceptance criterion that S3_HOSTNAME points to the bucket/region the storage is hosted in. This ensures that the internal communication with the storage provider is correctly directed to the appropriate endpoint.

**Acceptance criteria.**
- The S3_HOSTNAME environment variable is set to the correct hostname for the storage provider.
- If not using AWS S3 and S3_ALIAS_HOST is not set, S3_HOSTNAME is explicitly configured to the correct endpoint.

**Implementation notes.** Verify that the S3_HOSTNAME value matches the actual storage provider's endpoint. For non-AWS providers, ensure the hostname is correctly specified to avoid connection errors.

## v2_obligations: 4 of 120

### KC-S2-001-q01 | KC-S2-001 | v2_obligations | gemma4:26b | repeat 3 | requirement 1

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: Use the hostname and hostname-admin options to define these fixed values. | Why: hostname-admin sets the admin console host (server-hostname.md:870-886), not issuer, discovery or reset-link URLs. Purpose is stretched.

**Title.** Fixed Hostname for Security-Sensitive URLs

**Description.** The system shall use a fixed public hostname for generating issuer URLs, discovery documents, and password-reset links, rather than values dynamically resolved from request headers.

**Rationale.** Using request headers to generate security-sensitive URLs can lead to Host Header Injection attacks, where an attacker manipulates the links sent to users (e.g., in password resets) to point to a malicious domain.

**Acceptance criteria.**
- Issuer URLs are generated using the configured fixed hostname.
- Discovery documents use the configured fixed hostname.
- Password-reset links use the configured fixed hostname.

**Implementation notes.** Use the hostname and hostname-admin options to define these fixed values.

### KC-S2-001-q21 | KC-S2-001 | v2_obligations | gemma4:26b | repeat 1 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: only accept these values from the configured proxy provider ... when using the Nginx proxy provider. | Why: Providers (nginx) exist only for client certificate lookup (server-reverseproxy.md:538-550), not for forwarding headers. Header mode uses proxy-headers.

**Title.** Secure Proxy Header Processing

**Description.** When processing HTTP request headers to determine the client address, scheme, or host, the system shall only accept these values from the configured proxy provider and shall ignore such headers if they originate from any other source.

**Rationale.** If the system accepts forwarding headers from untrusted sources, an attacker could spoof their identity, origin, or protocol, leading to security bypasses or session hijacking.

**Acceptance criteria.**
- The system correctly identifies the client address, scheme, and host when using the Nginx proxy provider.
- The system ignores X-Forwarded-* headers if the request does not originate from the trusted proxy.

**Implementation notes.** (none)

### KC-S2-001-q39 | KC-S2-001 | v2_obligations | qwen3.8:27b | repeat 1 | requirement 0

Judge: label U, kind wrong_purpose_or_case, doubt True. Claim checked: Configure the proxy-headers mode to restrict header processing to specific trusted IP ranges or addresses as defined in the Keycloak configuration. | Why: Trusted IPs are set by proxy-trusted-addresses (reverseproxy.md:472-475). proxy-headers only selects forwarded or xforwarded. It does not restrict by IP.

**Title.** Restrict proxy header trust to specific proxy addresses

**Description.** The system shall only process X-Forwarded-* headers to determine client address, scheme, and host when the request originates from a trusted proxy address. The system shall ignore these headers if the request originates from any other source.

**Rationale.** If the system trusts X-Forwarded-* headers from any source, an external attacker can spoof the client IP address or scheme, potentially bypassing IP-based rate limiting, geo-blocking, or security controls that rely on the true client origin.

**Acceptance criteria.**
- Requests with X-Forwarded-For headers from untrusted IPs are processed using the direct TCP connection IP.
- Requests with X-Forwarded-For headers from trusted proxy IPs are processed using the header value.
- Configuration explicitly defines the list of trusted proxy addresses.

**Implementation notes.** Configure the proxy-headers mode to restrict header processing to specific trusted IP ranges or addresses as defined in the Keycloak configuration.

### MT-ADV-003-q73 | MT-ADV-003 | v2_obligations | qwen3.8:27b | repeat 2 | requirement 1

Judge: label U, kind name_not_found, doubt False. Claim checked: The S3_ACCESS_KEY_ID and S3_SECRET_ACCESS_KEY environment variables correspond to a user or role that is not the root/admin account | Why: Names not found by grep in evidence, docs or repo. Documented names are AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY (docs lines 62-64).

**Title.** Use least-privilege credentials for Mastodon S3 access

**Description.** The system shall use a dedicated S3 access key for Mastodon that is restricted to the specific bucket and does not have administrative privileges over the storage account.

**Rationale.** Using the admin account for the application is discouraged in the documentation. If the application is compromised, an attacker with admin credentials could delete all data, modify other buckets, or access other services. Least privilege limits the blast radius of a credential leak.

**Acceptance criteria.**
- The S3_ACCESS_KEY_ID and S3_SECRET_ACCESS_KEY environment variables correspond to a user or role that is not the root/admin account of the storage provider.
- The IAM policy attached to the Mastodon service account grants permissions only on the specific ARN of the media bucket.

**Implementation notes.** Create a specific IAM user or role for Mastodon. Attach a policy that allows 's3:*' (or specific write/delete/ACL actions) only on 'arn:aws:s3:::<bucket-name>/*'.

