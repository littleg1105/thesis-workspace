# Round 2: the requirements of v2_passage_notes and v2_core with label S

## v2_passage_notes: 76 of 120

### BW-S2-001-q29 | BW-S2-001 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: valid twoFactorToken is provided if 2FA is required | Why: twoFactorToken is on the fact sheet; index.md:357 says the same condition.

**Title.** Two-factor authentication validation during login

**Description.** The system must validate that a request does not require 2FA, or if 2FA is required, a valid twoFactorToken is provided.

**Rationale.** To ensure that users with 2FA enabled cannot bypass the second factor during the authentication process.

**Acceptance criteria.**
- Login requests without a valid twoFactorToken are rejected if 2FA is required for the account.
- Login requests with a valid twoFactorToken are accepted if 2FA is required.

**Implementation notes.** (none)

### BW-S2-001-q43 | BW-S2-001 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: valid twoFactorToken is provided if the request requires 2FA | Why: twoFactorToken on fact sheet; index.md:357 says the same.

**Title.** Two-factor authentication validation during login

**Description.** The system must validate that a valid twoFactorToken is provided if the request requires 2FA.

**Rationale.** To ensure that users with 2FA enabled cannot bypass the second factor during the authentication process.

**Acceptance criteria.**
- Login requests requiring 2FA are rejected if a valid twoFactorToken is not provided.
- Login requests requiring 2FA are accepted when a valid twoFactorToken is provided.

**Implementation notes.** (none)

### BW-S2-001-q48 | BW-S2-001 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: valid twoFactorToken is provided if 2FA is required | Why: twoFactorToken on fact sheet; index.md:357 same rule.

**Title.** Two-factor authentication validation during login

**Description.** The system must validate that a request does not require 2FA, or if it does, a valid twoFactorToken is provided.

**Rationale.** To ensure that users with 2FA enabled cannot bypass the second factor during the authentication process.

**Acceptance criteria.**
- Login requests without a valid twoFactorToken are rejected if 2FA is required for the account.
- Login requests with a valid twoFactorToken are accepted if 2FA is required.

**Implementation notes.** (none)

### BW-S2-001-q49 | BW-S2-001 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Use ResourceOwnerPasswordValidator logic to check the twoFactorToken property when 2FA is required | Why: index.md:347-358: ResourceOwnerPasswordValidator checks valid twoFactorToken when 2FA is required.

**Title.** Validate second-factor token on resubmission

**Description.** The server must validate the second-factor token provided by the client in the resubmitted login request. The request is only considered valid if the `twoFactorToken` is correct and corresponds to the selected method.

**Rationale.** To ensure that the second factor is actually verified before granting access, preventing bypass of 2FA.

**Acceptance criteria.**
- Login fails if the `twoFactorToken` is missing or invalid.
- Login succeeds only if the `twoFactorToken` matches the expected value for the selected method.

**Implementation notes.** Use the `ResourceOwnerPasswordValidator` logic to check the `twoFactorToken` property when 2FA is required.

### BW-S2-001-q63 | BW-S2-001 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Use the ResourceOwnerPasswordValidator logic to check the twoFactorToken | Why: index.md:96 and 106 support validator and twoFactorToken check.

**Title.** Validate second-factor token on login resubmission

**Description.** When a login request requires two-factor authentication, the server must validate the provided `twoFactorToken` against the user's active second-factor method before issuing an access token. The request is only valid if the 2FA requirement is met or a valid token is provided.

**Rationale.** Prevents bypassing the second factor of authentication, ensuring that possession of the master password alone is insufficient for account access.

**Acceptance criteria.**
- Login request with 2FA enabled and no `twoFactorToken` is rejected.
- Login request with 2FA enabled and an invalid `twoFactorToken` is rejected.
- Login request with 2FA enabled and a valid `twoFactorToken` is accepted.

**Implementation notes.** Use the `ResourceOwnerPasswordValidator` logic to check the `twoFactorToken` claim or parameter against the user's 2FA state.

### BW-S2-001-q92 | BW-S2-001 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt True. Claim checked: A remembered-device login can succeed without a twoFactorToken | Why: two-factor-auth.md:243-246 and index.md:357. The remembered devices list is read as the requirement's own design, not a named part.

**Title.** Allow 2FA skip for remembered devices

**Description.** If a device is marked as 'remembered' by the user, the server must allow the login request to proceed without requiring a `twoFactorToken`, provided the device identifier matches the remembered device and the user's 2FA settings permit this exemption.

**Rationale.** Improves user experience by allowing trusted devices to bypass the second factor, while maintaining security by only exempting explicitly remembered devices.

**Acceptance criteria.**
- A login request from a remembered device for a 2FA-enabled account succeeds without a twoFactorToken.
- A login request from a non-remembered device for a 2FA-enabled account requires a twoFactorToken.

**Implementation notes.** Check the device identifier against the user's remembered devices list before enforcing 2FA.

### BW-S2-002-q04 | BW-S2-002 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Register the handler in the service extensions class; handler calls context.Succeed | Why: authorization.md lines 247, 222-223 say the same.

**Title.** Implementation of Resource-Based Authorization Pattern

**Description.** New resource types must implement authorization logic using ASP.NET Core resource-based authorization. This includes defining specific operations for the resource, implementing an AuthorizationHandler that inherits from AuthorizationHandler, and registering the handler in the service extensions class.

**Rationale.** To ensure consistent, encapsulated, and secure access control across the server following the established architectural pattern.

**Acceptance criteria.**
- Operations for the resource are explicitly defined.
- A dedicated AuthorizationHandler is implemented for the resource and its operations.
- The handler is registered in the service extensions class.
- The handler calls context.Succeed if the user is authorized.

**Implementation notes.** The handler must inherit from AuthorizationHandler<TRequirement, TResource> and implement HandleRequirementAsync.

### BW-S2-002-q11 | BW-S2-002 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Authorize against the organization with a ReadAllForOrganization operation | Why: authorization.md lines 323-332 show the scope resource and ReadAllForOrganization.

**Title.** Authorization for bulk read operations

**Description.** When performing bulk reads where a query returns all resources of a type within a scope, authorization must be performed against the scope resource (e.g., an organization) using a specific handler for that resource and operation.

**Rationale.** Prevents unauthorized access to collections of resources when individual resource checks are inefficient.

**Acceptance criteria.**
- Bulk read operations use a handler defined for the scope resource and the specific scope operation.

**Implementation notes.** Example: Authorize against the organization resource using a ReadAllForOrganization operation.

### BW-S2-002-q29 | BW-S2-002 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Static instances of class inheriting OperationAuthorizationRequirement with Name matching operation; pattern in authorization.md | Why: authorization.md:201-209 shows exactly this pattern with Name = nameof(...).

**Title.** Define explicit operations for the new resource

**Description.** The system must define explicit authorization requirements for each permitted operation (Create, Read, Update, Delete) on the new resource type. These requirements must be defined as static instances of a class inheriting from OperationAuthorizationRequirement, with unique names corresponding to the operation.

**Rationale.** Explicitly defining operations ensures that authorization logic is granular and that no operation is accidentally left unauthorized or ambiguously defined. This aligns with the established pattern for resources like Cipher.

**Acceptance criteria.**
- A class inheriting from OperationAuthorizationRequirement exists for the new resource.
- Static readonly instances exist for Create, Read, Update, and Delete operations.
- Each instance has a unique Name property matching the operation name.

**Implementation notes.** Follow the pattern shown in authorization.md: define a class like [Resource]OperationRequirement and a static class [Resource]Operations with static readonly instances.

### BW-S2-002-q40 | BW-S2-002 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 5

Judge: label S, kind none, doubt False. Claim checked: AuthorizeOrThrowAsync or controller logic throws a 404 exception when authorization fails | Why: authorization.md:258-266 and 359-364: failure throws NotFoundException; 404 not 401.

**Title.** Return indistinguishable error for unauthorized or missing resources

**Description.** If an authorization check fails for a resource that exists, the system must return an error response that is indistinguishable from the response returned when the resource does not exist (e.g., 404 Not Found).

**Rationale.** Preventing information disclosure about the existence of resources to unauthorized users. If a 403 Forbidden is returned for an existing resource but 404 for a non-existent one, an attacker can enumerate valid resource IDs.

**Acceptance criteria.**
- When a user attempts to access a resource they do not have permission for, the API returns a 404 Not Found status.
- When a user attempts to access a non-existent resource, the API returns a 404 Not Found status.
- The response body for both cases is identical or empty, providing no hint about the resource's existence.

**Implementation notes.** Ensure that the AuthorizeOrThrowAsync method or the controller logic throws a 404 exception (or equivalent) when authorization fails, rather than a 403 exception, for single resource lookups.

### BW-S2-002-q51 | BW-S2-002 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Bulk read authorizes against the scope resource (organization) with a dedicated handler for that resource and operation | Why: authorization.md:321-335 shows this; ADR 0022:98 says bulk reads fit less well.

**Title.** Authorization for Bulk Read Operations

**Description.** For queries returning multiple resources within a scope, authorization must be performed against the scope resource (e.g., an organization) using a dedicated handler for that resource and operation combination.

**Rationale.** Standard resource-based authorization is less effective for bulk reads; scoping to the container resource ensures efficient and correct access control.

**Acceptance criteria.**
- Bulk read operations use a handler defined for the scope resource and the specific scope operation.
- Authorization is performed on the scope object before retrieving multiple items.

**Implementation notes.** (none)

### BW-S2-002-q61 | BW-S2-002 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Bulk read authorized against the scope resource (organization) with a dedicated handler | Why: authorization.md:321-328 Bulk reads: organization is the resource and needs a separate handler.

**Title.** Authorization for Bulk Read Operations

**Description.** When performing bulk reads where a query returns all resources of a type within a scope, authorization must be performed against the scope resource (e.g., an organization) using a dedicated handler for that resource/operation combination.

**Rationale.** To ensure users cannot bypass access controls when requesting collections of data.

**Acceptance criteria.**
- Bulk read operations use a handler defined for the scope resource and the specific read operation.

**Implementation notes.** (none)

### BW-S2-002-q80 | BW-S2-002 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: _authorizationService.AuthorizeOrThrowAsync(User, resource, operation) | Why: authorization.md:274-296 and fact 5 show the same call; 404 on failure at lines 359-362.

**Title.** Enforce authorization checks in controllers before resource access

**Description.** Controllers must perform authorization checks using the IAuthorizationService before mutating (Create, Update, Delete) or returning (Read) the new resource. For updates and deletes, the check must be performed against the stored object retrieved from the database, not the incoming request data.

**Rationale.** Performing checks against the stored object prevents authorization bypass attacks where an attacker might manipulate request parameters to access resources they do not own. It ensures the authorization decision is based on the actual state of the resource in the system.

**Acceptance criteria.**
- Controller actions for Create, Read, Update, and Delete call the authorization service.
- For Update and Delete operations, the resource is first retrieved from the database.
- The authorization check is performed on the retrieved resource object.
- If the resource is not found, the system returns a 404 Not Found response without revealing authorization status.

**Implementation notes.** Use _authorizationService.AuthorizeOrThrowAsync(User, resource, operation) or similar. Ensure that if the resource is null (not found), the method returns 404 before or instead of throwing an authorization exception, to avoid leaking information about resource existence.

### BW-S2-002-q90 | BW-S2-002 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: HandleRequirementAsync with context.Succeed(requirement) and a switch on requirements | Why: authorization.md:226-244 shows the same, with a switch and private CanCreate. CanRead is only an example name.

**Title.** Implement dedicated authorization handler for the resource

**Description.** A dedicated authorization handler class must be implemented for the new resource type. This handler must inherit from the AuthorizationHandler class and implement the HandleRequirementAsync method to evaluate authorization for each defined operation.

**Rationale.** Using a dedicated handler encapsulates the authorization logic for the specific resource, ensuring it is separate from other concerns and consistent with the framework's resource-based authorization model.

**Acceptance criteria.**
- A class inheriting from AuthorizationHandler<NewResourceOperationRequirement, NewResource> is created.
- The HandleRequirementAsync method is implemented.
- The method uses a switch statement or similar logic to handle each specific operation requirement.
- The method calls context.Succeed(requirement) only when the user is authorized for that specific operation.

**Implementation notes.** The handler should check the specific requirement passed in and call private methods (e.g., CanCreate, CanRead) to determine authorization. It must not authorize if the requirement is not recognized or if the check fails.

### BW-S2-002-q96 | BW-S2-002 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: pattern in documentation: requirement class and static operations class with static readonly instances | Why: authorization.md:201-209 shows exactly this. NewResource names are new names the requirement asks to create.

**Title.** Define explicit operations for the new resource

**Description.** The system shall define explicit, named operations (e.g., Create, Read, Update, Delete) for the new resource type using a dedicated requirement class and static operation definitions.

**Rationale.** Explicitly defining operations ensures that authorization logic is granular and that every possible action on the resource is accounted for in the authorization checks.

**Acceptance criteria.**
- A requirement class inheriting from OperationAuthorizationRequirement exists for the new resource.
- Static properties for each permitted operation (Create, Read, Update, Delete) are defined.
- No implicit or default operations are assumed; all operations are explicitly listed.

**Implementation notes.** Follow the pattern shown in the documentation: create a class like `NewResourceOperationRequirement` and a static class `NewResourceOperations` with static readonly instances for each operation.

### BW-S2-005-q15 | BW-S2-005 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: CustomTokenRequestValidator distinguishes Organization, Installation, Internal and User client types | Why: index.md client type table lists the four types and their different validation.

**Title.** Validate organization credentials distinctly from user credentials

**Description.** The server must validate organization API credentials (client_id and client_secret) using a different validation path than user password or installation credentials. Organization credentials should be validated against the organization's stored secrets, not user records.

**Rationale.** Different credential types have different security properties and storage locations. Validating them distinctly prevents cross-type authentication attacks and ensures that organization keys do not inadvertently grant user-level access.

**Acceptance criteria.**
- Organization API key validation does not query user password hashes.
- Installation and internal client credentials are validated separately from organization keys.
- A valid organization API key does not grant access to user-specific resources.

**Implementation notes.** Ensure the `CustomTokenRequestValidator` distinguishes between 'Organization', 'Installation', 'Internal', and 'User' client types and applies the correct validation logic for each.

### BW-S2-005-q25 | BW-S2-005 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: client_credentials with client_id and client_secret; api.organization scope when client_id starts 'organization' | Why: index.md API token request table and CustomTokenRequestValidator section support all of it.

**Title.** Use client_credentials grant for organization API key authentication

**Description.** Automation using the rotated organization API key must authenticate using the `client_credentials` grant type. The request must include the `client_id` and `client_secret` (the API key) and specify the scope `api.organization` if the `client_id` starts with 'organization'.

**Rationale.** This ensures that machine-to-machine access uses the documented and secure grant type for non-interactive clients, providing organization-scoped access without user context.

**Acceptance criteria.**
- The API accepts `client_credentials` grant requests for organization keys.
- The scope `api.organization` is correctly applied when the client_id indicates an organization.
- The resulting access token contains claims identifying the organization, not a user.

**Implementation notes.** Verify that the `CustomTokenRequestValidator` correctly handles the `client_credentials` grant for organization clients as described in the documentation.

### BW-S2-005-q42 | BW-S2-005 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: api.organization scope if client_id starts with 'organization', api otherwise; CustomTokenRequestValidator | Why: index.md:355 gives the scope rule; index.md:402 names the validator for client_credential.

**Title.** Organization API Token Validation

**Description.** The server must validate organization API token requests using the client_credentials grant type, ensuring the scope is set to api.organization if the client_id starts with 'organization'.

**Rationale.** To ensure that machine-to-machine access for organizations is correctly scoped and authenticated using the appropriate credentials.

**Acceptance criteria.**
- Requests using client_credentials with a client_id starting with 'organization' are validated with api.organization scope.
- Requests using client_credentials with other client_ids are validated with api scope.

**Implementation notes.** Use the CustomTokenRequestValidator for client_credential grant type validation.

### BW-S2-005-q64 | BW-S2-005 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: client_id starting 'organization' gets api.organization; CustomTokenRequestValidator for client_credential | Why: index.md:355 and 398-404 say the same.

**Title.** Organization API Token Validation

**Description.** The server must validate organization credentials using the client_credential grant type. For requests where the client_id starts with 'organization', the scope must be set to 'api.organization'.

**Rationale.** Ensures that machine-to-machine access for organizations is correctly identified and restricted to organization-scoped permissions.

**Acceptance criteria.**
- Requests with a client_id starting with 'organization' using client_credentials grant type are validated.
- The issued token for organization clients contains the 'api.organization' scope.

**Implementation notes.** Use the CustomTokenRequestValidator for client_credential grant type validation.

### BW-S2-005-q75 | BW-S2-005 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: client_id starting 'organization' gets api.organization; validated by CustomTokenRequestValidator | Why: index.md:355 and 398-428.

**Title.** Organization API Token Validation

**Description.** The server must validate organization API token requests using the client_credentials grant type, requiring a client_id and client_secret. If the client_id starts with 'organization', the scope must be set to 'api.organization'.

**Rationale.** Ensures that machine-to-machine access for organizations is correctly authenticated and restricted to organization-scoped permissions.

**Acceptance criteria.**
- Requests with client_credentials grant type for organizations require client_id and client_secret.
- Requests where client_id starts with 'organization' are validated with the 'api.organization' scope.
- Organization credentials are validated through the CustomTokenRequestValidator logic.

**Implementation notes.** Use the CustomTokenRequestValidator for client_credential grant type requests.

### BW-S2-005-q96 | BW-S2-005 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: API token requests include client_id and client_secret provided by the API client | Why: index.md API token requests table, client_id and client_secret rows.

**Title.** Organization API Token Request Properties

**Description.** Organization API token requests must include a client_id and a client_secret provided by the API client.

**Rationale.** Secure authentication for machine-to-machine access requires both a unique identifier and a secret.

**Acceptance criteria.**
- The API rejects client_credential requests that lack a client_id or client_secret.

**Implementation notes.** (none)

### KC-S2-001-q07 | KC-S2-001 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Configure hostname-admin with --hostname-admin https://admin.sso.example.com. | Why: Fact 9 and server-hostname.md:771-785 support the option and its purpose. /admin/ path is in the table at line 453.

**Title.** Serve admin console on separate administrative hostname

**Description.** The Keycloak admin console must be served on a separate administrative hostname (e.g., `admin.sso.example.com`) distinct from the user-facing SSO hostname (`sso.example.com`). This is achieved by configuring the `hostname-admin` option in Keycloak.

**Rationale.** Separating the admin console from the user-facing SSO endpoint reduces the risk of accidental exposure of administrative functions to regular users and allows for stricter access controls, monitoring, and network segmentation for administrative traffic.

**Acceptance criteria.**
- The `hostname-admin` option is set to a distinct URL, e.g., `https://admin.sso.example.com`.
- Accessing the admin console via `https://sso.example.com/admin` is not possible or redirects to the administrative hostname.
- The Nginx configuration routes `admin.sso.example.com` to the Keycloak admin endpoint.

**Implementation notes.** Configure Keycloak with `--hostname-admin https://admin.sso.example.com`. Update Nginx to serve this hostname and proxy to the Keycloak admin path. Ensure that the user-facing hostname does not serve the admin console.

### KC-S2-001-q105 | KC-S2-001 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Proxy must overwrite header in `spi-x509cert-lookup--<provider>--ssl-client-cert`; trust-proxy-verification only if trusted. | Why: server-reverseproxy.md:505-536 says the same, with isolation and TLS passthrough advice.

**Title.** Secure Client Certificate Lookup via Proxy

**Description.** If client certificate lookup is performed via proxy headers, the network must be configured so that Keycloak is isolated and can accept connections only from the proxy. The proxy must overwrite the header configured in the spi-x509cert-lookup--<provider>--ssl-client-cert option. The spi-x509cert-lookup--<provider>--trust-proxy-verification setting must only be enabled if the proxy is trusted to verify the client certificate chain.

**Rationale.** Misconfigured proxy headers can allow forged client certificates to be used for authentication.

**Acceptance criteria.**
- Keycloak only accepts connections from the designated proxy.
- The proxy overwrites the configured SSL client cert header.
- Trust proxy verification is only enabled when the proxy performs certificate chain verification.

**Implementation notes.** Consider TLS passthrough as a more secure alternative to proxy header lookup if X.509 authentication is required.

### KC-S2-001-q34 | KC-S2-001 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Proxy must overwrite header set in spi-x509cert-lookup--<provider>--ssl-client-cert; trust-proxy-verification caution | Why: server-reverseproxy.md:520-536 says the same: isolate Keycloak, proxy overwrites that header, enable trust-proxy-verification only if proxy verifies.

**Title.** Secure Client Certificate Lookup via Proxy

**Description.** If client certificate lookup is performed via proxy headers, the network must be configured so that Keycloak is isolated and can accept connections only from the proxy. The proxy must overwrite the header configured in the spi-x509cert-lookup--<provider>--ssl-client-cert option. The spi-x509cert-lookup--<provider>--trust-proxy-verification setting must only be enabled if the proxy is trusted to verify the client certificate chain.

**Rationale.** Misconfigured proxy headers for X.509 authentication can allow forged client certificates to be used for authentication.

**Acceptance criteria.**
- Keycloak only accepts connections from the designated proxy.
- The proxy overwrites the configured SSL client cert header.
- Trust proxy verification is only enabled when the proxy performs certificate chain verification.

**Implementation notes.** Ensure network isolation is enforced at the infrastructure level.

### KC-S2-001-q37 | KC-S2-001 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Proxy must overwrite header set in spi-x509cert-lookup--<provider>--ssl-client-cert | Why: Same text as q34. server-reverseproxy.md:520-536 supports each claim.

**Title.** Secure Client Certificate Lookup via Proxy

**Description.** If client certificate lookup is performed via proxy headers, the network must be configured so that Keycloak is isolated and can accept connections only from the proxy. The proxy must overwrite the header configured in the spi-x509cert-lookup--<provider>--ssl-client-cert option. The spi-x509cert-lookup--<provider>--trust-proxy-verification setting must only be enabled if the proxy is trusted to verify the client certificate chain.

**Rationale.** Misconfigured proxy headers for X.509 authentication can allow forged client certificates to be used for authentication.

**Acceptance criteria.**
- Keycloak only accepts connections from the designated proxy.
- The proxy overwrites the configured SSL client cert header.
- Trust proxy verification is only enabled when the proxy verifies the certificate chain.

**Implementation notes.** Ensure network isolation is enforced at the infrastructure level.

### KC-S2-001-q47 | KC-S2-001 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Use --proxy-headers=xforwarded with --proxy-trusted-addresses | Why: server-reverseproxy.md:472-480 documents proxy-trusted-addresses with proxy-headers. xforwarded is documented too.

**Title.** Restrict proxy header trust to specific proxy addresses

**Description.** The Keycloak server must be configured to accept forwarding headers (such as X-Forwarded-For, X-Forwarded-Proto, X-Forwarded-Host) only from the IP addresses of the designated Nginx reverse proxy. Headers originating from any other source must be ignored to prevent spoofing of client IP, scheme, or host.

**Rationale.** If Keycloak trusts forwarding headers from any source, an attacker could bypass IP-based restrictions, spoof the protocol (HTTP vs HTTPS), or manipulate the host header, leading to security vulnerabilities like open redirects or session fixation.

**Acceptance criteria.**
- Keycloak configuration explicitly lists the Nginx proxy IP addresses as trusted sources for proxy headers.
- Requests with valid forwarding headers from an IP address not in the trusted list are processed as if the headers were not present.
- The server logs or rejects requests with conflicting proxy headers from untrusted sources.

**Implementation notes.** Use the `--proxy-headers=xforwarded` option combined with `--proxy-trusted-addresses` (or equivalent configuration) to restrict which IPs can send these headers. Ensure the Nginx proxy is configured to overwrite these headers to prevent client-side injection.

### KC-S2-001-q52 | KC-S2-001 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Use --proxy-headers xforwarded for Nginx | Why: server-hostname.md:751 shows --proxy-headers xforwarded; fact 1 lists the values.

**Title.** Configure proxy headers mode for Nginx

**Description.** The Keycloak server must be configured to read client address, scheme, and host from the proxy's forwarding headers using the documented mode for Nginx (e.g., --proxy-headers xforwarded).

**Rationale.** To correctly identify the client and generate proper URLs when Keycloak is behind a reverse proxy.

**Acceptance criteria.**
- Keycloak is started with the proxy-headers option set to the value corresponding to Nginx.
- Requests from the proxy are processed with the correct client IP and scheme.

**Implementation notes.** Use --proxy-headers xforwarded or the equivalent configuration for Nginx.

### KC-S2-001-q71 | KC-S2-001 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: proxy-headers used to determine origin of the request | Why: server-hostname.md:760-769 says proxy-headers determine the origin of the request.

**Title.** Origin Determination via Proxy Headers

**Description.** When configured, the server must use proxy-headers to determine the origin of the request (client address, scheme, and host).

**Rationale.** This allows the server to correctly identify the request origin when sitting behind a TLS-terminating proxy.

**Acceptance criteria.**
- The server correctly identifies the request origin using the configured proxy-headers setting.

**Implementation notes.** (none)

### KC-S2-001-q87 | KC-S2-001 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Configure trusted proxy addresses with --proxy-trusted-addresses. | Why: server-reverseproxy.md:472-480: the option limits proxy headers to listed IPs or CIDRs.

**Title.** Restrict proxy header trust to proxy addresses

**Description.** Keycloak must only accept forwarding headers from the specific IP addresses of the Nginx reverse proxy. Headers from any other source must be ignored.

**Rationale.** Prevents attackers from spoofing client IP addresses or schemes by sending forged headers directly to Keycloak.

**Acceptance criteria.**
- Keycloak is configured to trust forwarding headers only from the Nginx proxy IP addresses.
- Requests with forwarding headers from non-proxy IPs are processed as if the headers were not present.

**Implementation notes.** Configure the trusted proxy addresses in Keycloak (e.g., --proxy-trusted-addresses).

### KC-S2-001-q92 | KC-S2-001 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Use the --hostname and --hostname-admin parameters at startup for fixed URLs. | Why: server-hostname.md:776-785 and 845-881 show both options with fixed URLs.

**Title.** Fixed Hostname Configuration

**Description.** The server must use the hostname and hostname-admin options to specify fixed URLs for the public hostname and administrative interface, rather than relying on dynamic resolution for these components.

**Rationale.** Using fixed URLs prevents issues where issuer URLs, discovery documents, or administrative interfaces might be incorrectly resolved based on request headers.

**Acceptance criteria.**
- The server uses the configured hostname for public-facing URLs.
- The server uses the configured hostname-admin for the administrative interface.

**Implementation notes.** Use the --hostname and --hostname-admin parameters during startup.

### KC-S2-002-q11 | KC-S2-002 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Accounts are created only at initial start when the master realm does not exist, in the master realm. | Why: Fact 2 and recovery.md:292-295 say the same.

**Title.** Temporary nature of bootstrapped admin accounts

**Description.** Bootstrapped admin accounts must be created only during the initial server start when the master realm does not yet exist and must be marked as temporary.

**Rationale.** To minimize the attack surface by ensuring bootstrap accounts are not persistent once the production administration is established.

**Acceptance criteria.**
- Accounts are only created if the master realm does not exist.
- Accounts are created in the master realm.

**Implementation notes.** (none)

### KC-S2-002-q15 | KC-S2-002 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 5

Judge: label S, kind none, doubt True. Claim checked: Use the Keycloak Admin API to delete the OTP credential from the user's credential list. | Why: Recovery.md:384-396 documents get and delete of users/{userId}/credentials/{credentialId} through the admin CLI.

**Title.** OTP credentials blocking admin access must be removable via admin API

**Description.** The system shall provide a documented method to remove OTP (TOTP/WebAuthn) credentials from an admin account via the admin API, allowing recovery when the OTP device is lost or inaccessible.

**Rationale.** The acceptance criteria state that an OTP credential blocking an admin can be removed through the documented admin API steps. This is critical for recovery scenarios where the admin cannot complete MFA.

**Acceptance criteria.**
- A documented API endpoint exists to remove OTP credentials from a user.
- An admin with sufficient privileges can call this endpoint to remove OTP from a locked account.

**Implementation notes.** Use the Keycloak Admin API to delete the OTP credential from the user's credential list. This requires admin privileges and should be documented in the recovery procedure.

### KC-S2-002-q28 | KC-S2-002 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 5

Judge: label S, kind none, doubt True. Claim checked: DELETE users/{id}/credentials/{credentialId} removes OTP credentials; manage-users permission | Why: Evidence md:395 shows delete users/{userId}/credentials/{credentialId}; manage-users is a real role (repo fine-grain-v2.adoc:367). REST prefix /admin/realms not in evidence.

**Title.** OTP credentials blocking admin access must be removable via API

**Description.** The system shall provide a documented API endpoint or admin console action to remove or disable OTP (TOTP/WebAuthn) credentials for an admin user, allowing recovery of access when the OTP device is lost or compromised.

**Rationale.** If an admin's OTP device is lost, they may be locked out of their account. Without a way to remove the OTP requirement, the admin cannot log in, and the system may become unmanageable. This is a critical recovery path for IAM systems.

**Acceptance criteria.**
- The Admin Console allows an admin to remove OTP credentials from another admin user.
- The Keycloak Admin API provides an endpoint to delete OTP credentials for a user.
- After removing OTP credentials, the user can log in with password only (if MFA is not enforced at the realm level).

**Implementation notes.** Use the Keycloak Admin API `DELETE /admin/realms/{realm}/users/{id}/credentials/{credentialId}` to remove specific OTP credentials. Ensure that the admin performing this action has the `manage-users` permission. Document the steps for verifying the user's identity before removing OTP (e.g., via a secondary admin or out-of-band verification).

### KC-S2-002-q32 | KC-S2-002 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: bootstrap-admin command supports non-interactive use with credentials from environment variables | Why: Doc md:300 (bootstrap-admin command), md:428-439 (--username:env, --password:env, --client-id:env, --client-secret:env), md:406 (--no-prompt).

**Title.** Bootstrap process must support fully unattended execution

**Description.** The bootstrap-admin command shall support non-interactive execution by accepting all required parameters via environment variables or configuration files, without prompting for user input.

**Rationale.** The acceptance criteria require the pipeline to run fully unattended. Interactive prompts would break CI/CD pipelines.

**Acceptance criteria.**
- The bootstrap-admin command completes without user interaction when all credentials are provided via environment variables.
- No interactive prompts appear when environment variables are correctly set.

**Implementation notes.** Ensure that all required parameters (username, password, client ID, client secret) can be supplied via environment variables to avoid interactive prompts.

### KC-S2-002-q73 | KC-S2-002 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Bootstrap accounts are temporary and created only at initial start when master realm does not exist | Why: Recovery.md:262-268 and 292-294; removal procedure is a request.

**Title.** Bootstrap accounts must be temporary and auto-removed

**Description.** Accounts created via the bootstrap mechanism must be explicitly marked as temporary. The system must ensure these accounts are only created during the initial server start when the master realm does not exist. Once a permanent administrator is established, the temporary bootstrap account must be removed or disabled to prevent persistent privileged access.

**Rationale.** Temporary admin accounts are a high-value target if left active. Limiting their lifespan to the initial setup phase reduces the attack surface and prevents accidental long-term privileged access.

**Acceptance criteria.**
- Bootstrap accounts are created only if the master realm does not already exist.
- The system provides a mechanism or documented procedure to remove/disable the temporary admin account after initial setup.
- The account is flagged or documented as temporary in the system's user metadata or logs.

**Implementation notes.** Implement a post-bootstrap hook or administrative procedure to delete the temporary user/service account. Ensure the 'temporary' nature is clearly communicated in logs and admin console.

### KC-S2-003-q01 | KC-S2-003 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: LDAP bind credential referenced by vault placeholder ${vault.realm-name_alias}, Java KeyStore or mounted file | Why: server-vault.md:88, 150 and 36-41 say the same; the admin console placeholder is documented.

**Title.** LDAP bind credentials must be stored in a vault, not plaintext

**Description.** The system must support storing the LDAP bind credential in a secret vault (such as a Java KeyStore or mounted file) and referencing it via a placeholder in the realm configuration, rather than storing the plaintext value in the realm configuration or admin console database.

**Rationale.** Storing credentials in plaintext in the realm configuration exposes them to anyone with database access or export permissions, violating the principle of least privilege and data protection requirements.

**Acceptance criteria.**
- The LDAP bind credential field in the admin console accepts a vault placeholder string.
- The plaintext LDAP bind credential is not persisted in the realm configuration database.
- The system successfully authenticates to the LDAP server using the vault-resolved credential.

**Implementation notes.** Use the documented vault placeholder syntax (e.g., ${vault.realm-name_alias}) in the LDAP bind credential field. Ensure the vault is configured with appropriate access controls.

### KC-S2-003-q03 | KC-S2-003 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Vault placeholder works for SMTP Mail server Password and OIDC identity provider Client Secret | Why: server-vault.md:272-277 lists these fields (fact 1).

**Title.** Vault placeholders must be supported for SMTP and IDP client secrets

**Description.** The same vault placeholder mechanism used for LDAP bind credentials must be available and functional for the SMTP Mail server Password and OIDC identity provider Client Secret fields in the Administration Console.

**Rationale.** Consistency in secret management across all sensitive configuration fields prevents administrators from inadvertently storing other critical secrets in plaintext. The documentation explicitly lists these fields as supported locations for vault placeholders.

**Acceptance criteria.**
- The SMTP password field accepts a vault placeholder and successfully sends test emails using the resolved secret.
- The OIDC identity provider client secret field accepts a vault placeholder and successfully authenticates to the external IdP.

**Implementation notes.** Verify that the admin console UI allows input of placeholder strings in these specific fields and that the backend resolves them before use.

### KC-S2-003-q104 | KC-S2-003 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: The placeholder format is ${vault.realm-name_alias}; Java KeyStore vault | Why: server-vault.md:334-336 gives this placeholder. The e.g. ${vault.realm_alias} fits the <realm>_<alias> pattern.

**Title.** LDAP bind credentials must be stored in a vault, not plaintext

**Description.** The system must not store the LDAP bind credential in plaintext within the realm configuration or database. The credential must be retrieved from a configured secret store (vault) at runtime using a placeholder reference.

**Rationale.** Storing credentials in plaintext in configuration or database exports exposes them to unauthorized access during backups, migrations, or administrative errors. Using a vault ensures the secret is only present in memory during authentication.

**Acceptance criteria.**
- The LDAP bind password field in the admin console accepts a placeholder string (e.g., ${vault.realm_alias}) instead of a raw password.
- The realm configuration export does not contain the actual LDAP bind password value.
- The LDAP federation provider successfully authenticates to the LDAP server using the secret resolved from the vault.

**Implementation notes.** Use the Keycloak vault mechanism. The placeholder format is ${vault.realm-name_alias}. The secret must be pre-loaded into the vault (e.g., Java KeyStore) before the realm configuration is saved.

### KC-S2-003-q41 | KC-S2-003 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: conf/keycloak.conf as the configuration file | Why: server-configuration.md:22 documents conf/keycloak.conf. Rest asks for vault or mounted secret.

**Title.** Avoid plaintext credentials in configuration

**Description.** Sensitive credentials such as keystore passwords should not be set in plaintext via CLI or configuration files; instead, a vault or mounted secret should be used.

**Rationale.** To prevent the exposure of sensitive credentials in configuration files or command history.

**Acceptance criteria.**
- The system supports using a vault or mounted secret for sensitive credentials instead of plaintext in conf/keycloak.conf.

**Implementation notes.** (none)

### KC-S2-003-q51 | KC-S2-003 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Default resolver REALM_UNDERSCORE_KEY; values stored as generic PBEKey within SecretKeyEntry | Why: server-vault.md:73-74 and 323-324 say the same.

**Title.** Realm-scoped secret resolution

**Description.** The system shall resolve secrets based on a key resolver that follows a specific naming convention, such as REALM_UNDERSCORE_KEY, to ensure secrets are scoped per realm.

**Rationale.** To ensure that secrets are correctly mapped to their respective realms and to handle special characters like underscores in names.

**Acceptance criteria.**
- Secrets are resolved using the REALM_UNDERSCORE_KEY key resolver by default.
- The alias format supports the realm name and an alias separated by an underscore.
- Realm and secret names containing underscores resolve correctly.

**Implementation notes.** The default key resolver results in storing values in a form of generic PBEKey within SecretKeyEntry.

### KC-S2-003-q58 | KC-S2-003 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: REALM_UNDERSCORE_KEY resolver with alias <realm-name>_<key-name> | Why: Matches server-vault.md lines 316 and 341.

**Title.** Vault secrets must follow realm-scoped naming conventions

**Description.** Secrets stored in the vault must be scoped per realm using the documented naming convention (e.g., <realm-name>_<alias>) to ensure correct resolution and isolation between realms.

**Rationale.** Proper scoping prevents cross-realm secret access and ensures that the correct credential is retrieved for each specific realm's LDAP federation.

**Acceptance criteria.**
- A secret named <realm-name>_<alias> is correctly resolved for the specified realm.
- Secrets from other realms are not accessible or resolvable in the current realm context.

**Implementation notes.** Use the REALM_UNDERSCORE_KEY resolver format where the alias is <realm-name>_<key-name>.

### KC-S2-003-q66 | KC-S2-003 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: keycloak.conf file and vaults or mounted secrets as ways to avoid plaintext credentials | Why: keycloak.conf in server-configuration.md:139, 154; vaults and mounted secrets in server-vault.md.

**Title.** Avoid plaintext credentials in configuration

**Description.** Sensitive credentials must not be set in plaintext via the CLI or within the keycloak.conf file.

**Rationale.** Plaintext credentials in configuration files or command line arguments increase the risk of credential exposure.

**Acceptance criteria.**
- The system provides mechanisms (such as vaults or mounted secrets) to avoid plaintext credential entry in configuration files

**Implementation notes.** (none)

### KC-S2-003-q70 | KC-S2-003 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: PKCS12 Java KeyStore with --vault-file and --vault-type, or the file-based vault for mounted secrets | Why: server-vault.md lines 258-261, 328-332 support all of it.

**Title.** Vault mechanism must support Java KeyStore and mounted files

**Description.** The system must allow secrets to be supplied via a Java KeyStore (PKCS12) or as mounted files (e.g., on Kubernetes), providing flexibility for different deployment environments.

**Rationale.** Supporting multiple secret sources allows organizations to integrate with their existing secret management infrastructure, such as Kubernetes Secrets or enterprise keystores.

**Acceptance criteria.**
- The system can load secrets from a PKCS12 Java KeyStore file.
- The system can load secrets from mounted files in a containerized environment.

**Implementation notes.** Configure the server with --vault-file and --vault-type parameters for KeyStore, or use the file-based vault provider for mounted secrets.

### KC-S2-003-q74 | KC-S2-003 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: REALM_UNDERSCORE_KEY naming convention scopes secrets per realm; underscores supported | Why: server-vault.md lines 340-343 and the Kubernetes per-realm note at 302-304.

**Title.** Secret scoping and naming convention

**Description.** Secrets stored in the vault must be scoped per realm using the REALM_UNDERSCORE_KEY key resolver naming convention.

**Rationale.** Proper scoping and naming ensure that secrets are correctly mapped to the intended realm and handle special characters like underscores.

**Acceptance criteria.**
- Secrets are accessible using a placeholder that incorporates the realm name and alias
- The naming convention supports realm and alias names containing underscores

**Implementation notes.** (none)

### KC-S2-003-q77 | KC-S2-003 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Java KeyStore vault with --vault-file, --vault-pass, --vault-type; default vault type PKCS12 | Why: server-vault.md lines 328-332 say the default is PKCS12.

**Title.** Java KeyStore-based vault support

**Description.** The system shall support a Java KeyStore-based vault for storing secrets, configurable via runtime options including vault file, vault password, and vault type.

**Rationale.** To provide a secure mechanism for managing secrets using standard Java security tools.

**Acceptance criteria.**
- Secrets can be stored in a KeyStore file.
- The vault can be initialized using runtime parameters for file path, password, and type.
- The default vault type is PKCS12.

**Implementation notes.** The vault can be configured using --vault-file, --vault-pass, and --vault-type.

### KC-S2-005-q101 | KC-S2-005 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: RSA at least 2048 bits; HMAC at least 112 bits (14 characters); Signed JWT with Client Secret | Why: server-fips.md:501-513, including Keycloak-generated secrets always fulfil it.

**Title.** Enforce Minimum Key Sizes for FIPS Approved Mode

**Description.** All RSA keys used by the Keycloak realm, clients, and identity providers must be at least 2048 bits in length. HMAC SHA-XXX keys, including client secrets for `Signed JWT with Client Secret` authentication, must be at least 112 bits (14 characters) long.

**Rationale.** FIPS 140-2 approved mode requires minimum key sizes to ensure adequate cryptographic strength. Keys smaller than these thresholds are not considered secure under FIPS standards and will not function in approved mode.

**Acceptance criteria.**
- All realm, client, and IDP RSA keys are 2048 bits or longer.
- All HMAC keys and client secrets are at least 14 characters long.
- The server rejects or fails to use keys that do not meet the minimum size requirements.

**Implementation notes.** Audit all existing keys and secrets. Regenerate any RSA keys smaller than 2048 bits and any HMAC keys or client secrets shorter than 14 characters. Use Keycloak-generated secrets where possible to ensure compliance.

### KC-S2-005-q26 | KC-S2-005 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: HMAC keys at least 112 bits for clients using Signed JWT with Client Secret | Why: server-fips.md:501-512 supports RSA 2048, HMAC 112 bits and the 14 character client secrets.

**Title.** Minimum Key Sizes for RSA and HMAC

**Description.** All RSA keys used for the realm, clients, and identity providers must be at least 2048 bits. HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long), specifically for clients using Signed JWT with Client Secret.

**Rationale.** To ensure all cryptographic keys meet the minimum strength required for FIPS compliance.

**Acceptance criteria.**
- RSA keys below 2048 bits are rejected or do not work
- Client secrets for Signed JWT with Client Secret are at least 14 characters long

**Implementation notes.** (none)

### KC-S2-005-q43 | KC-S2-005 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: argon2 not supported for FIPS 140-2; set pbkdf2-sha512 in realm password policy before users are created | Why: server-fips.md:664-676.

**Title.** FIPS Migration Password Algorithm Selection

**Description.** When migrating to a FIPS environment, the password hashing algorithm should be set to a FIPS-compliant algorithm, such as pbkdf2-sha512, before users are created, as argon2 is not supported for FIPS 140-2.

**Rationale.** Prevents user lockout during migration from non-FIPS environments where argon2 might be the default.

**Acceptance criteria.**
- Users hashed with argon2 are identified as unable to login in FIPS mode
- Realm password policy is configured to use pbkdf2-sha512 prior to user creation

**Implementation notes.** (none)

### KC-S2-005-q57 | KC-S2-005 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: RSA 2048 minimum for realm, client, IdP keys; HMAC and client secrets at least 14 characters | Why: server-fips.md:501-513 supports all of it.

**Title.** Minimum Key Sizes and Secret Lengths

**Description.** All keys used by the realm, clients, and identity providers must use RSA keys of at least 2048 bits. HMAC SHA-XXX keys and client secrets for OIDC clients using Signed JWT with Client Secret must be at least 112 bits or 14 characters long.

**Rationale.** To meet the minimum cryptographic strength requirements for FIPS approved mode.

**Acceptance criteria.**
- RSA keys used for realm, client, or IDP are 2048 bits or larger.
- RSA keys of 1024 bits are rejected.
- Client secrets for Signed JWT with Client Secret are at least 14 characters long.

**Implementation notes.** (none)

### KC-S2-005-q70 | KC-S2-005 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: `jks` and `pkcs12` are not supported in strict mode; `bcfks` is supported | Why: server-fips.md:457-462. Realm, client and IdP keys are asked for, not stated as fact.

**Title.** Use Permitted Keystore Types in FIPS Approved Mode

**Description.** The server keystore and truststore must use a keystore type that is permitted in FIPS approved mode. Specifically, `jks` and `pkcs12` keystores are not supported in strict/approved mode. A supported keystore type, such as `bcfks`, must be used for storing realm keys, client keys, and identity provider keys.

**Rationale.** FIPS approved mode imposes restrictions on keystore types to ensure that key storage and management comply with validated cryptographic standards. Using unsupported keystore types will prevent the server from functioning correctly in approved mode.

**Acceptance criteria.**
- The server keystore and truststore are configured to use a keystore type other than `jks` or `pkcs12` (e.g., `bcfks`).
- The server successfully loads the keystore and truststore at startup without errors related to keystore type incompatibility.
- Realm, client, and IDP keys are successfully imported or generated using the permitted keystore type.

**Implementation notes.** Replace any existing `jks` or `pkcs12` keystores with a `bcfks` keystore. Update the Keycloak configuration to point to the new keystore files. Ensure that the `bcfks` keystore is properly generated and populated with the required keys.

### KC-S2-005-q71 | KC-S2-005 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: RSA 2048 minimum; HMAC 112 bits for Signed JWT with Client Secret | Why: server-fips.md:501-513.

**Title.** Minimum Key Sizes for RSA and HMAC

**Description.** RSA keys used for the realm, clients, and IDPs must be at least 2048 bits. HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long), specifically for OIDC clients using Signed JWT with Client Secret.

**Rationale.** To meet the cryptographic strength requirements of FIPS approved mode.

**Acceptance criteria.**
- RSA keys of 1024 bits are rejected.
- RSA keys of 2048 bits or larger are accepted.
- HMAC SHA-XXX keys/client secrets are at least 14 characters long.

**Implementation notes.** (none)

### KC-S2-005-q77 | KC-S2-005 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: `jks` and `pkcs12` keystores are not supported in strict mode; `bcfks` works | Why: server-fips.md:457-462. IdP keys are only in the asked target, not stated as fact.

**Title.** Use Permitted Keystore Types in FIPS Approved Mode

**Description.** The server keystore and truststore must use a keystore type that is permitted in FIPS approved mode. Specifically, `jks` and `pkcs12` keystores are not supported in strict mode. The system must use a supported keystore type, such as `bcfks`, for storing realm keys, client keys, and identity provider keys.

**Rationale.** FIPS approved mode imposes restrictions on keystore types to ensure that cryptographic keys are managed in a compliant manner. Using unsupported keystore types can lead to startup failures or security vulnerabilities.

**Acceptance criteria.**
- The server keystore and truststore are configured to use a keystore type supported in FIPS approved mode (e.g., `bcfks`).
- The server does not attempt to load `jks` or `pkcs12` keystores in FIPS approved mode.
- Realm, client, and identity provider keys are stored in the permitted keystore type.

**Implementation notes.** Replace any existing `jks` or `pkcs12` keystores with `bcfks` or another FIPS-approved keystore type. Update the Keycloak configuration to point to the new keystore files.

### KC-S2-005-q93 | KC-S2-005 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: max-padding-length of pbkdf2-sha512 provider of password-hashing SPI set to 14; argon2 default | Why: server-fips.md:466-472, 495-496, 664-671 support all names and facts.

**Title.** Password Hashing and Compatibility for FIPS

**Description.** User passwords must be 14 characters or longer. For PBKDF2 based password encoding, the system must support passwords that are at least 112 bits (effectively 14 characters). To allow existing users with shorter passwords to authenticate, the max-padding-length property of the pbkdf2-sha512 provider of the password-hashing SPI must be set to 14. For users with pbkdf2-sha256, the --spi-password-hashing--pbkdf2-sha256--max-padding-length=14 option should be used.

**Rationale.** Ensures FIPS compliance while maintaining backward compatibility for existing users during migration.

**Acceptance criteria.**
- Users with passwords shorter than 14 characters can authenticate if max-padding-length is configured.
- The default password hashing algorithm is set to a FIPS compliant algorithm like pbkdf2-sha512 instead of argon2.

**Implementation notes.** Setting max-padding-length to 14 provides additional padding when verifying a hash created by the algorithm.

### KC-S2-005-q96 | KC-S2-005 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: jks and pkcs12 not supported in strict mode for OIDC/SAML client keystores and java-keystore realm keys | Why: server-fips.md:458-462 says exactly this.

**Title.** Approved Keystore Types in Strict Mode

**Description.** When using strict mode, the system must not use jks or pkcs12 keystores. An alternative such as bcfks must be used.

**Rationale.** To ensure compliance with FIPS strict mode restrictions on keystore types.

**Acceptance criteria.**
- The system rejects the use of jks keystores in strict mode.
- The system rejects the use of pkcs12 keystores in strict mode.
- The system successfully uses bcfks keystores in strict mode.

**Implementation notes.** This applies to importing or generating keystores for OIDC or SAML clients in the Admin Console or for a java-keystore provider in realm keys.

### MT-ADV-002-q102 | MT-ADV-002 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: tootctl domain purge --limited-federation-mode command removes data of non-allowed domains | Why: admin_config.md:211-215. Listed data types and logging are asked-for behaviour (MUST).

**Title.** Purge Data from Non-Allowed Domains on Mode Activation

**Description.** When an existing instance switches to limited federation mode, the system must provide a mechanism to remove existing data associated with non-allowed domains to prevent residual exposure.

**Rationale.** Existing federated relationships with non-allowed domains could still expose content or metadata if not purged, undermining the security goal of the closed instance.

**Acceptance criteria.**
- The command `tootctl domain purge --limited-federation-mode` is available and functional.
- Running the command removes statuses, follows, and other data from domains not in the allowlist.
- The purge operation is logged for audit purposes.

**Implementation notes.** Ensure the purge command is idempotent and handles large datasets efficiently to avoid database locks.

### MT-ADV-002-q107 | MT-ADV-002 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Command tootctl domain purge --limited-federation-mode removes data on non-allowed domains | Why: admin_config.md:211-215 gives the same command and use.

**Title.** Data Purging for Limited Federation Mode Transition

**Description.** When switching an existing instance to limited federation mode, existing data on non-allowed domains must be removed using the tootctl domain purge --limited-federation-mode command.

**Rationale.** To ensure no residual data from non-approved federated domains remains in the system.

**Acceptance criteria.**
- Data from non-allowed domains is removed following the transition to limited federation mode.

**Implementation notes.** Use the command: tootctl domain purge --limited-federation-mode

### MT-ADV-002-q11 | MT-ADV-002 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Domain allows enabled, blocks ignored; tootctl domain purge --limited-federation-mode on switch | Why: admin_config.md:207, 211-214 support all of it.

**Title.** Restricted federation via LIMITED_FEDERATION_MODE

**Description.** When LIMITED_FEDERATION_MODE is set to true, the instance must restrict federation to manually approved servers only.

**Rationale.** To ensure the instance operates as a closed network for specific organizations.

**Acceptance criteria.**
- Federation is restricted to manually approved domains when LIMITED_FEDERATION_MODE is true.
- Domain allows are enabled and domain blocks are ignored when LIMITED_FEDERATION_MODE is true.

**Implementation notes.** When switching to this mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove data on non-allowed domains.

### MT-ADV-002-q24 | MT-ADV-002 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 2

Judge: label S, kind none, doubt True. Claim checked: Limited mode disables all public pages and some REST APIs | Why: admin_config.md:207. Example paths /explore and /api/v1/timelines/public exist in the repository (config/routes) only; they are requested behaviour.

**Title.** Disable public pages and specific REST APIs

**Description.** When limited federation mode is enabled, the system shall disable all public pages and the specific REST APIs documented to be disabled in this mode. These endpoints must not be reachable by unauthenticated users.

**Rationale.** The user story requires that public-facing endpoints documented to be disabled are not reachable. The documentation states that limited federation mode disables all public pages and some REST APIs.

**Acceptance criteria.**
- Public web pages (e.g., /, /explore) return a 404 or 403 status when the mode is enabled.
- Public REST API endpoints (e.g., /api/v1/timelines/public) are inaccessible without authentication or return an error.
- Authenticated users with appropriate permissions can still access their private data.

**Implementation notes.** Add middleware or route guards that check the LIMITED_FEDERATION_MODE flag. If true, block access to public routes and public API endpoints unless the user is authenticated and authorized.

### MT-ADV-002-q49 | MT-ADV-002 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: limited federation mode is based on secure mode (AUTHORIZED_FETCH) | Why: admin_config.md:207; the env var form LIMITED_FEDERATION_MODE=true is documented. Restart note is a requirement.

**Title.** Enable limited federation mode via environment variable

**Description.** The system must support enabling limited federation mode by setting the LIMITED_FEDERATION_MODE environment variable to true. When enabled, the instance must restrict federation to manually approved servers only.

**Rationale.** This is the primary mechanism for admins to isolate their instance from the wider federated network, ensuring only trusted domains can interact.

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE=true restricts federation to approved domains
- Setting LIMITED_FEDERATION_MODE=false or leaving it unset allows standard federation
- The mode is based on secure mode (AUTHORIZED_FETCH) functionality

**Implementation notes.** Ensure the environment variable is read at startup and that the mode change requires a restart or appropriate reload mechanism.

### MT-ADV-002-q61 | MT-ADV-002 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Mode ignores domain blocks and enforces domain allows; manually approved domains only | Why: Matches evidence lines 207 and 211. Rest is requirement wording.

**Title.** Enforce domain allowlist in limited federation mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must ignore domain blocks and enforce domain allows. Only manually approved remote domains should be able to interact with the instance.

**Rationale.** This ensures that the instance only federates with trusted, pre-approved servers, maintaining the integrity of the closed network.

**Acceptance criteria.**
- Requests from non-allowlisted domains are rejected
- Domain block settings are ignored when LIMITED_FEDERATION_MODE is true
- Domain allow settings are strictly enforced

**Implementation notes.** Implement logic to bypass domain block checks and strictly validate incoming federation requests against the domain allowlist.

### MT-ADV-002-q69 | MT-ADV-002 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Mode disables all public pages and certain REST APIs | Why: Evidence line 207: disable all public pages and some REST APIs.

**Title.** Disable public access in limited federation mode

**Description.** When LIMITED_FEDERATION_MODE is set to true, the instance must disable all public pages and certain REST APIs.

**Rationale.** To prevent unauthorized access to content and reduce the attack surface of the closed instance.

**Acceptance criteria.**
- Public pages are not accessible when LIMITED_FEDERATION_MODE is true.
- Specified REST APIs are not reachable when LIMITED_FEDERATION_MODE is true.

**Implementation notes.** (none)

### MT-ADV-002-q73 | MT-ADV-002 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Mode disables all public pages and some REST APIs | Why: Evidence line 207 says the same.

**Title.** Limited Federation Mode Public Access Restriction

**Description.** When LIMITED_FEDERATION_MODE is set to true, the instance must disable all public pages and some REST APIs.

**Rationale.** To prevent unauthorized external access to instance content and interfaces.

**Acceptance criteria.**
- Public pages are not accessible.
- Specified REST APIs are not reachable.

**Implementation notes.** (none)

### MT-ADV-002-q85 | MT-ADV-002 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Domain allows enabled and domain blocks ignored when LIMITED_FEDERATION_MODE is true | Why: admin_config.md:211 says exactly this, and 'manually approved servers' at line 207.

**Title.** Limited Federation Mode Domain Restriction

**Description.** When LIMITED_FEDERATION_MODE is set to true, the instance must restrict federation to manually approved servers only and enable domain allows while ignoring domain blocks.

**Rationale.** To ensure the instance operates as a closed silo for private organizational use.

**Acceptance criteria.**
- Federation is restricted to manually approved domains when LIMITED_FEDERATION_MODE is true.
- Domain allows are enabled when LIMITED_FEDERATION_MODE is true.
- Domain blocks are ignored when LIMITED_FEDERATION_MODE is true.

**Implementation notes.** (none)

### MT-ADV-002-q96 | MT-ADV-002 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Domain blocks ignored and domain allows enabled in this mode | Why: admin_config.md:211 states this.

**Title.** Restrict federation to allow-listed domains only

**Description.** When limited federation mode is enabled, the system shall only federate with remote domains that are explicitly present in the domain allowlist. All other remote domains must be ignored for federation purposes.

**Rationale.** The acceptance criteria state that only allow-listed remote domains can interact. The documentation confirms that domain blocks are ignored and domain allows are enabled in this mode.

**Acceptance criteria.**
- Activity from a domain not in the allowlist is not processed or stored.
- Activity from a domain in the allowlist is processed normally.
- Domain blocklist entries do not override the allowlist in this mode.

**Implementation notes.** In the federation ingestion pipeline, check the source domain against the allowlist before processing. If the mode is active and the domain is not allowed, discard the activity.

### MT-ADV-003-q105 | MT-ADV-003 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: New media domain in the Content-Security-Policy header one week before; service workers cache it up to a week | Why: Doc hint in admin_optional_object_storage.md states this exactly.

**Title.** Media host Content-Security-Policy synchronization

**Description.** When changing the domain name for media hosting (e.g., moving to an S3 alias), the new domain must be added to the Content-Security-Policy header at least one week before the change.

**Rationale.** Mastodon service workers cache the Content-Security-Policy value for up to a week; failing to update it in advance will result in broken images for users.

**Acceptance criteria.**
- Verify that the new media domain is present in the Content-Security-Policy header at least seven days prior to the domain switch.

**Implementation notes.** (none)

### MT-ADV-003-q13 | MT-ADV-003 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: With S3_ALIAS_HOST, URL has no S3_BUCKET or S3_HOSTNAME; the provider can change without URL change | Why: Evidence lines 1565-1576: alias URL has no hostname or bucket; you can change storage providers without changing URLs.

**Title.** S3_ALIAS_HOST must hide the underlying storage provider

**Description.** When S3_ALIAS_HOST is configured, the generated media URLs must not include the S3_BUCKET name or the S3_HOSTNAME. The alias host must serve as the public endpoint, allowing the storage provider to be changed without altering the URLs exposed to clients.

**Rationale.** Hiding the storage provider prevents attackers from fingerprinting the infrastructure and reduces the attack surface by not revealing the specific cloud provider or bucket structure to external users.

**Acceptance criteria.**
- Media URLs generated when S3_ALIAS_HOST is set follow the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>'.
- The S3_BUCKET name is not present in the URL path or host when S3_ALIAS_HOST is used.
- The S3_HOSTNAME is not present in the URL when S3_ALIAS_HOST is used.

**Implementation notes.** Configure the reverse proxy or CDN behind S3_ALIAS_HOST to map the incoming request path to the correct S3 bucket and object key.

### MT-ADV-003-q15 | MT-ADV-003 | v2_passage_notes | gemma4:26b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Service workers cache Content-Security-Policy up to a week; add the new media domain one week before the change | Why: Evidence line 1597 states exactly this.

**Title.** Media Host Content Security Policy Compliance

**Description.** When changing the domain name for media hosting, the new domain must be added to the Content-Security-Policy header at least one week before the change.

**Rationale.** Mastodon service workers cache the Content-Security-Policy value for up to a week; failing to update it in advance results in broken media for users.

**Acceptance criteria.**
- Verify that the new media domain is present in the Content-Security-Policy header at least seven days prior to the domain switch.

**Implementation notes.** (none)

### MT-ADV-003-q29 | MT-ADV-003 | v2_passage_notes | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: With S3_ALIAS_HOST set, URL is <S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path> | Why: Evidence lines 1565-1566 give the same format. The bucket-name remark fits line 1568.

**Title.** Media URL construction with S3_ALIAS_HOST

**Description.** When S3_ALIAS_HOST is configured, the system must construct media URLs using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and must not include the S3_BUCKET in the URL.

**Rationale.** Using an alias host allows the instance to hide the specific storage provider from clients and facilitates the use of a CDN or reverse proxy.

**Acceptance criteria.**
- Verify that if S3_ALIAS_HOST is set, the generated media URLs do not contain the S3_BUCKET name.
- Verify that generated URLs follow the pattern '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>'.

**Implementation notes.** (none)

### MT-ADV-003-q46 | MT-ADV-003 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: New media domain must be in the CSP header one week before change because service workers cache it | Why: Evidence line 1597 says exactly this.

**Title.** Content-Security-Policy must include media host before change

**Description.** If the media domain changes (e.g., to a new S3_ALIAS_HOST), the new domain must be added to the Content-Security-Policy header at least one week before the change to prevent broken images due to service worker caching.

**Rationale.** Service workers cache CSP values for up to a week. Changing the media host without updating CSP in advance will result in broken media for users until the cache expires.

**Acceptance criteria.**
- CSP header includes the new media domain at least 7 days before the switch.
- Users do not experience broken images after the media host change.

**Implementation notes.** Implement a deployment checklist that includes CSP update lead time for media host changes.

### MT-ADV-003-q72 | MT-ADV-003 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: URLs rely on anonymous read access or CDN routing; S3_ALIAS_HOST points to CDN or reverse proxy handling bucket name | Why: Docs lines 40-52 (reads are anonymous plain GET) and 94-100 (proxy or CDN includes bucket name).

**Title.** S3 credentials must not be exposed in client-facing URLs

**Description.** The system must ensure that S3 access keys, secret keys, or signed URL parameters containing credentials are not included in the media URLs served to web interface clients, API clients, or ActivityPub servers. The URLs must rely on anonymous read access or CDN routing rather than embedding storage provider authentication.

**Rationale.** Exposing storage credentials in URLs allows any user to access the storage bucket directly, bypassing application-level access controls and potentially leading to data exfiltration or unauthorized modification if write permissions are misconfigured.

**Acceptance criteria.**
- Media URLs returned by the API do not contain AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- Media URLs do not contain temporary security tokens or signed query parameters that reveal storage credentials.
- Network traffic analysis confirms that media requests to the CDN/alias host do not include storage provider authentication headers.

**Implementation notes.** Ensure S3_ALIAS_HOST is configured to point to a CDN or reverse proxy that handles the bucket name resolution, so the raw S3 endpoint and credentials are not part of the public URL structure.

### MT-ADV-003-q87 | MT-ADV-003 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: ACL support lets Mastodon quickly make content of temporarily suspended users unavailable | Why: Doc line 36 of admin_optional_object_storage.md says the same; admin_config.md says the bucket must support ACLs.

**Title.** S3 storage must support ACLs for suspended user media

**Description.** The S3-compatible storage backend must support ACLs to allow Mastodon to quickly make content of temporarily suspended users unavailable.

**Rationale.** ACL support is required for moderation actions, specifically to hide media from suspended accounts without deleting the data, ensuring compliance with moderation policies.

**Acceptance criteria.**
- S3 backend supports object-level ACLs.
- Mastodon can modify ACLs to restrict access to suspended user media.

**Implementation notes.** Verify the chosen S3 provider supports the ACL operations used by Mastodon for suspension.

### MT-ADV-003-q88 | MT-ADV-003 | v2_passage_notes | gemma4:26b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: With S3_ALIAS_HOST, URL is <S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>, without S3_BUCKET | Why: Doc lines 86-92 of admin_optional_object_storage.md give this exact format and say the bucket is not included.

**Title.** Media URL Construction with Alias Host

**Description.** When S3_ALIAS_HOST is configured, the system must construct media URLs using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and exclude the S3_BUCKET from the URL.

**Rationale.** Using an alias host allows the instance to hide the specific storage provider from clients and facilitates the use of CDNs.

**Acceptance criteria.**
- Verify that if S3_ALIAS_HOST is set, the generated media URL does not contain the S3_BUCKET name.
- Verify that the generated URL follows the pattern '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>'.

**Implementation notes.** (none)

### MT-ADV-003-q95 | MT-ADV-003 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: New media domain must be in the Content-Security-Policy header one week before the change; service workers cache it | Why: Doc hint in admin_optional_object_storage.md says this exactly, up to a week.

**Title.** Content-Security-Policy must include new media domain before change

**Description.** If the media domain (S3_ALIAS_HOST) is changed, the new domain must be added to the instance's Content-Security-Policy header at least one week before the change to prevent service worker caching issues.

**Rationale.** Service workers cache the CSP header for up to a week. If the new domain is not in the CSP, users with cached service workers will see broken images until the cache expires, causing a denial of service for media viewing.

**Acceptance criteria.**
- The new media domain is present in the CSP header before the DNS/CDN switch.
- Users do not experience broken images after the domain change.

**Implementation notes.** Update the CSP configuration in the reverse proxy or application server and wait for the service worker cache to expire or force a refresh.

### MT-ADV-004-q14 | MT-ADV-004 | v2_passage_notes | qwen3.8:27b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Flag prevents existing users logging in with unused external providers when email matches | Why: admin_config.md:1057 describes this flag effect. Default false is the requirement's own choice.

**Title.** Default denial for unsafe auth provider re-attachment

**Description.** The system must default the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH configuration to a value that prevents existing users from logging in using external authentication providers they have not previously used, even if the email address matches.

**Rationale.** Prevents account takeover attacks where an attacker creates a new identity on an external provider with the victim's email address to hijack the existing Mastodon account.

**Acceptance criteria.**
- The default value of ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is false or equivalent to disabled.
- When the flag is at its default, a user cannot log in with a new external provider identity using an existing email address without prior explicit association.

**Implementation notes.** Ensure the default configuration in the application code or default config file sets ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH to false.

### MT-ADV-004-q44 | MT-ADV-004 | v2_passage_notes | qwen3.8:27b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Flag controls login with a not-previously-used provider and same email | Why: admin_config.md:1057 describes this effect of the flag. Logging and false default are asks.

**Title.** Default denial for unsafe auth provider reattachment

**Description.** The system must default the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH configuration to false, preventing existing users from logging in using external authentication providers they have not previously used, even if the email address matches.

**Rationale.** Allowing reattachment based solely on email match creates a critical account takeover vector where an attacker can hijack an account by creating a new identity with the victim's email on a configured provider.

**Acceptance criteria.**
- The default value of ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is false.
- When the flag is false, a user with an existing account cannot log in via a new external provider using the same email address.
- The system logs a security event when a reattachment attempt is blocked due to this setting.

**Implementation notes.** Ensure the configuration default is explicitly set to false in the application code and documentation. Verify that the authentication logic checks this flag before allowing provider switching for existing accounts.

### MT-ADV-004-q63 | MT-ADV-004 | v2_passage_notes | qwen3.8:27b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Users may not log in with providers they have not previously used, even if the email matches; attackers create identities with target's email. | Why: Matches admin_config.md:1057. Default-false line is an ask (Ensure), not a claim.

**Title.** Preserve default secure behavior for external auth re-attachment

**Description.** The system must maintain the default configuration for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH such that existing users are not allowed to log in using external authentication providers they have not previously used, even if the email address matches.

**Rationale.** Preventing silent account takeover by attackers who create new identities with a target's email address on a configured provider.

**Acceptance criteria.**
- The configuration flag ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH defaults to a value that prevents re-attachment.
- Attempting to log in with a new external provider using an existing email address fails when the flag is at its default value.

**Implementation notes.** Ensure the default value of ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH in the application configuration is set to false or an equivalent secure state.

## v2_core: 69 of 120

### BW-S2-001-q16 | BW-S2-001 | v2_core | gemma4:26b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: The validator has an SSO check | Why: index.md:365: validator requires that the user is not in an organization that requires SSO.

**Title.** Email-based 2FA Support for SSO Users

**Description.** The authentication flow must allow users belonging to an organization requiring SSO to utilize email-based second-factor authentication.

**Rationale.** To ensure compliance with the user story requirement that email-based 2FA remains functional even when SSO is enforced by an organization.

**Acceptance criteria.**
- Users in organizations requiring SSO can successfully complete a login using an email-based second factor.

**Implementation notes.** Ensure that the SSO check in the validator does not inadvertently block the 2FA completion path for email-based methods.

### BW-S2-001-q87 | BW-S2-001 | v2_core | qwen3.8:27b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: ResourceOwnerPasswordValidator checks for a valid twoFactorToken if 2FA is required | Why: index.md:357-358 says the same. TOTP, WebAuthn, Email, Duo come from the system description.

**Title.** Validate second-factor token before granting access

**Description.** The server must validate the provided second-factor token (e.g., TOTP code, WebAuthn assertion, or email code) against the user's registered second-factor method before issuing an access token. If the request requires 2FA and no valid token is provided, the request must be rejected.

**Rationale.** Prevents unauthorized access to accounts protected by two-factor authentication by ensuring the second factor is cryptographically or logically verified.

**Acceptance criteria.**
- Login requests with an invalid or missing second-factor token are rejected with an appropriate error.
- Login requests with a valid second-factor token proceed to token issuance.
- The validation logic distinguishes between different 2FA methods (TOTP, WebAuthn, Email, Duo) and applies the correct verification algorithm.

**Implementation notes.** Use the existing `ResourceOwnerPasswordValidator` logic which checks for a valid `twoFactorToken` if 2FA is required. Ensure the token is single-use where applicable (e.g., email codes).

### BW-S2-002-q103 | BW-S2-002 | v2_core | qwen3.8:27b | repeat 2 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: Call AuthorizeOrThrowAsync with the fetched resource, then apply the updates | Why: authorization.md:292-301 shows read, AuthorizeOrThrowAsync with CipherOperations.Update, then apply changes.

**Title.** Authorize updates against the stored resource object

**Description.** When performing an Update operation, the authorization check must be performed against the resource object retrieved from the database (the stored state), not the data provided in the incoming request.

**Rationale.** Authorizing against the incoming request data could allow an attacker to manipulate the resource identifier or properties to bypass permission checks. The stored object represents the true state and ownership context.

**Acceptance criteria.**
- The Update controller action retrieves the resource from the database using the ID from the request.
- The authorization check is performed on the retrieved resource object, not the request body.
- If the resource does not exist, the authorization check is not performed, and a 404 is returned.

**Implementation notes.** In the Update action, first fetch the resource from the repository. If null, return 404. Then call `AuthorizeOrThrowAsync` with the fetched resource. Only then apply the updates from the request body.

### BW-S2-002-q18 | BW-S2-002 | v2_core | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Requirements as static readonly fields; handler uses a switch statement calling private authorization check methods | Why: authorization.md lines 205-208 and 231-235 show static fields, switch and private CanCreate.

**Title.** Resource-based authorization implementation pattern

**Description.** Authorization for the new resource type must be implemented using ASP.NET Core resource-based authorization. This includes defining specific operation requirements (e.g., Create, Read, Update, Delete), implementing an AuthorizationHandler that inherits from AuthorizationHandler<TRequirement, TResource>, and registering the handler in the service collection.

**Rationale.** Using the established pattern ensures consistent authorization logic, encapsulation, and leverages the existing IAuthorizationService infrastructure used across the Bitwarden Server.

**Acceptance criteria.**
- Operations for the resource are explicitly defined as OperationAuthorizationRequirement.
- A dedicated class inheriting from AuthorizationHandler is implemented for the resource.
- The authorization handler is registered in the service extensions class.
- The handler implements HandleRequirementAsync to evaluate permissions.

**Implementation notes.** Follow the pattern shown in [1] where requirements are defined as static readonly fields and the handler uses a switch statement to call private authorization check methods.

### BW-S2-002-q20 | BW-S2-002 | v2_core | qwen3.8:27b | repeat 1 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Follow CipherOperations pattern: requirement class and static [Resource]Operations class | Why: authorization.md lines 201-209 match.

**Title.** Define explicit operations for the new resource type

**Description.** The system shall define a distinct authorization requirement class for the new resource type and explicitly enumerate the permitted operations (Create, Read, Update, Delete) as static instances of that requirement class.

**Rationale.** Explicitly defining operations ensures that authorization logic is granular and that no implicit or default permissions exist. This aligns with the principle of least privilege and follows the established pattern for resources like Cipher.

**Acceptance criteria.**
- A class inheriting from OperationAuthorizationRequirement exists for the new resource.
- Static properties for Create, Read, Update, and Delete are defined for the new resource operations.
- No other operations are implicitly authorized.

**Implementation notes.** Follow the pattern shown in authorization.md for CipherOperations. Create a class like [Resource]OperationRequirement and a static class [Resource]Operations.

### BW-S2-002-q53 | BW-S2-002 | v2_core | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Use _authorizationService.AuthorizeOrThrowAsync in the controller actions | Why: authorization.md:274 uses exactly this call; line 349 allows checks in the controller.

**Title.** Enforce authorization checks in controllers before resource access

**Description.** Controllers handling the new resource type must invoke the authorization service to check permissions before performing any mutating operations (Create, Update, Delete) or returning resource data (Read).

**Rationale.** Server-side enforcement is critical to prevent unauthorized access. Relying on client-side checks is insufficient. The authorization check must occur before any data is accessed or modified.

**Acceptance criteria.**
- Controller actions for Create, Read, Update, and Delete call the authorization service.
- If authorization fails, the action is aborted and no resource data is accessed or modified.
- No controller action for the new resource bypasses the authorization check.

**Implementation notes.** Use _authorizationService.AuthorizeOrThrowAsync or similar methods in the controller actions.

### BW-S2-002-q70 | BW-S2-002 | v2_core | gemma4:26b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Use AuthorizeOrThrowAsync mapped to a 404 response | Why: authorization.md:265 AuthorizeOrThrowAsync throws on failure; lines 359-362 say return 404 on failed authorization.

**Title.** Uniform error handling for authorization failures

**Description.** The system must return an indistinguishable error response for both unauthorized access attempts and requests for non-existent resources.

**Rationale.** Distinguishing between a missing resource and an unauthorized resource allows attackers to perform resource enumeration (probing to see if a specific ID exists).

**Acceptance criteria.**
- A failed authorization check results in the same HTTP response (e.g., 404 Not Found) as a request for a resource that does not exist.

**Implementation notes.** Consider using AuthorizeOrThrowAsync or similar patterns that can be mapped to a 404 response to prevent information leakage.

### BW-S2-002-q84 | BW-S2-002 | v2_core | qwen3.8:27b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: CipherOperationRequirement and CipherOperations are defined in authorization.md | Why: authorization.md:201-209 shows both, with Name = nameof(...). OperationAuthorizationRequirement is a standard name.

**Title.** Define explicit operations for the new resource

**Description.** The developer must define a specific `OperationAuthorizationRequirement` class and a static class containing distinct, named requirements for each permitted operation (Create, Read, Update, Delete) on the new resource type.

**Rationale.** Explicitly defining operations ensures that authorization logic is granular and that no implicit or default permissions exist. This aligns with the principle of least privilege and the project's established pattern for resource-based authorization.

**Acceptance criteria.**
- A class inheriting from `OperationAuthorizationRequirement` exists for the new resource.
- A static class defines distinct requirement instances for Create, Read, Update, and Delete.
- No generic or catch-all operation is defined for the resource.

**Implementation notes.** Follow the pattern shown in `authorization.md` where `CipherOperationRequirement` and `CipherOperations` are defined. Ensure the requirement names match the operation names exactly.

### BW-S2-005-q07 | BW-S2-005 | v2_core | qwen3.8:27b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: CustomTokenRequestValidator handles client_credentials for organization clients, scope api.organization | Why: index.md API token request validation (CustomTokenRequestValidator) and scope table support it.

**Title.** Authenticate automation with rotated key via client_credentials grant

**Description.** The system shall allow automation to authenticate using the rotated organization API key through the `client_credentials` grant type. Upon successful authentication, the system shall issue an access token with organization-scoped access.

**Rationale.** Using the `client_credentials` grant type ensures that machine-to-machine access is properly authenticated and scoped. This prevents unauthorized access and ensures that the automation only has the permissions necessary for its role.

**Acceptance criteria.**
- The automation can successfully authenticate using the rotated API key via the `client_credentials` grant type.
- The issued access token includes claims that restrict access to the organization's resources.
- The access token does not grant access to user-specific resources.

**Implementation notes.** Ensure that the `CustomTokenRequestValidator` correctly handles the `client_credentials` grant type for organization clients. Verify that the issued token includes the appropriate scope (`api.organization`) and claims.

### BW-S2-005-q45 | BW-S2-005 | v2_core | qwen3.8:27b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: CustomTokenRequestValidator validates client_credentials; organization clients distinct from user and installation | Why: index.md:402-428 lists client types with different validation; client_id prefix and sub claim documented.

**Title.** Validate organization credentials via client_credentials grant

**Description.** When automation authenticates using the rotated organization API key, the server must validate the credentials using the `client_credentials` grant type. The validation logic must distinguish organization clients from user and installation clients, applying specific validation rules for organization credentials.

**Rationale.** Organization API keys are used for machine-to-machine access. The server must correctly identify and validate these keys to ensure that only legitimate organizational services can access the API. Differentiating validation logic ensures that organization-specific security policies are applied.

**Acceptance criteria.**
- The `client_credentials` grant type is used for organization API key authentication.
- The server validates the `client_id` and `client_secret` (API key) against the stored organization credentials.
- The validation logic for organization clients is distinct from that used for user or installation clients.
- Successful validation results in an access token with organization-scoped claims.

**Implementation notes.** Implement or verify the `CustomTokenRequestValidator` for the `client_credentials` grant type. Ensure it correctly identifies organization clients (e.g., by `client_id` prefix) and validates the secret. The resulting token should include organization-specific claims.

### BW-S2-005-q54 | BW-S2-005 | v2_core | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: CustomTokenRequestValidator validates organization clients differently from user and installation clients | Why: index.md:408-428 lists client types with different validation logic, validated via CustomTokenRequestValidator.

**Title.** Validate organization credentials differently from user and installation credentials

**Description.** The system shall validate organization API credentials differently from user and installation credentials. This ensures that organization-specific security policies and access controls are applied correctly.

**Rationale.** Different types of clients (organization, user, installation) have different security requirements and access levels. Validating them differently ensures that each type of client is subject to the appropriate security controls.

**Acceptance criteria.**
- The system correctly identifies the client type (organization, user, installation) based on the `client_id`.
- Organization credentials are validated using a different logic path than user or installation credentials.
- The validation process for organization credentials enforces organization-specific security policies.

**Implementation notes.** Implement a distinct validation path for organization clients in the `CustomTokenRequestValidator`. Ensure that the validation logic checks for organization-specific attributes and policies.

### BW-S2-005-q56 | BW-S2-005 | v2_core | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: api.organization scope when client_id starts with 'organization'; CustomTokenRequestValidator validates | Why: index.md:355 gives the scope rule; index.md:398-428 names CustomTokenRequestValidator for client_credentials.

**Title.** Organization API Key Authentication and Scoping

**Description.** The system must validate organization API keys using the `client_credentials` grant type. When an organization client authenticates, the issued access token must be scoped to `api.organization` if the `client_id` starts with 'organization', and must provide organization-level access rather than individual user access.

**Rationale.** To ensure machine-to-machine automation for organizations is properly authenticated and restricted to organization-level operations without impersonating individual users.

**Acceptance criteria.**
- The system uses the `client_credentials` grant type for organization API key requests.
- The system validates organization credentials using the `CustomTokenRequestValidator` logic.
- The issued access token contains the `api.organization` scope when the `client_id` starts with 'organization'.
- The access token provides organization-scoped access as per the `client_credential` grant type specification.

**Implementation notes.** Refer to the `CustomTokenRequestValidator` documentation for handling `client_credential` grant types and the specific scope assignment logic based on the `client_id` prefix.

### BW-S2-005-q99 | BW-S2-005 | v2_core | qwen3.8:27b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Token includes organization ID claim and api.organization scope | Why: Fact 7 (sub claim is organization ID, index.md Organization claims row) and the scope row of index.md.

**Title.** Issue organization-scoped access tokens for automation

**Description.** Upon successful authentication with a rotated organization API key, the server must issue an access token that grants organization-scoped access. The token must contain claims that identify the organization and the specific API key used, allowing the server to enforce organization-level policies and audit actions.

**Rationale.** Machine-to-machine access requires clear identification of the acting entity. Organization-scoped tokens ensure that actions performed by automation are attributed to the organization and the specific API key, facilitating audit trails and policy enforcement.

**Acceptance criteria.**
- The access token issued after organization API key authentication includes the organization ID in its claims.
- The access token includes a claim identifying the specific API key or client ID used for authentication.
- The token scope is limited to `api.organization` or equivalent organization-specific scopes.

**Implementation notes.** Ensure the token generation logic for `client_credentials` grants includes organization-specific claims. Verify that the scope `api.organization` is applied when the `client_id` indicates an organization client.

### KC-S2-001-q03 | KC-S2-001 | v2_core | qwen3.8:27b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Keycloak is started with --hostname https://sso.example.com; /.well-known/openid-configuration. | Why: hostname full URL and the discovery path are documented (server-hostname.md:651-655, 832).

**Title.** Fix public hostname for issuer and discovery

**Description.** The Keycloak server must be configured with a fixed hostname (https://sso.example.com) for the public-facing realm. This ensures that the OIDC issuer, discovery document, and password reset links always use the public URL, not a value derived from request headers.

**Rationale.** Using dynamic hostnames from request headers can lead to open redirect vulnerabilities or inconsistent issuer values, breaking OIDC clients and potentially allowing attackers to manipulate redirect URIs or issuer validation.

**Acceptance criteria.**
- Keycloak is started with --hostname https://sso.example.com.
- The /.well-known/openid-configuration endpoint returns 'https://sso.example.com/realms/master' as the issuer.
- Password reset emails contain links starting with 'https://sso.example.com'.

**Implementation notes.** Use the --hostname option to set the public URL. Do not rely on X-Forwarded-Host for the issuer value.

### KC-S2-001-q107 | KC-S2-001 | v2_core | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: The 'hostname-admin' option defines the separate admin console hostname. | Why: server-hostname.md:771-785: hostname-admin serves the admin console on a different host.

**Title.** Administrative Interface Isolation

**Description.** The admin console must be served on a separate administrative hostname from the standard user-facing hostname.

**Rationale.** Separating the administrative interface onto a different hostname reduces the attack surface and allows for stricter access controls and network isolation for management functions.

**Acceptance criteria.**
- The admin console is accessible via a different hostname than the primary SSO hostname.
- The 'hostname-admin' configuration is utilized to define this separation.

**Implementation notes.** Utilize the 'hostname-admin' option as described in the documentation.

### KC-S2-001-q18 | KC-S2-001 | v2_core | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Use the --proxy-trusted-addresses option to specify CIDR ranges or IP addresses. | Why: server-reverseproxy.md:472-475 says the same.

**Title.** Restrict proxy header trust to specific proxy IPs

**Description.** Keycloak must be configured to trust forwarding headers only from the specific IP addresses of the Nginx reverse proxy. Headers from any other source must be ignored to prevent spoofing.

**Rationale.** If Keycloak trusts X-Forwarded-* headers from any source, an attacker can bypass IP-based restrictions or spoof their identity by sending these headers directly to Keycloak (if reachable) or via a compromised upstream.

**Acceptance criteria.**
- Keycloak is configured with a trusted proxy IP list containing only the Nginx proxy addresses.
- Requests with X-Forwarded-For headers from IPs not in the trusted list are processed as if the headers were not present.
- The network configuration ensures Keycloak is not directly accessible from the public internet, only via the proxy.

**Implementation notes.** Use the `--proxy-trusted-addresses` option to specify the CIDR ranges or IP addresses of the Nginx proxies. Ensure firewall rules restrict access to Keycloak's HTTP port to only these proxy IPs.

### KC-S2-001-q20 | KC-S2-001 | v2_core | gemma4:26b | repeat 2 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: The 'hostname-admin' option defines the separate administrative endpoint. | Why: Fact 9 and server-hostname.md:870-886.

**Title.** Administrative Console Hostname Separation

**Description.** The administration console must be served on a separate administrative hostname from the standard user-facing SSO hostname.

**Rationale.** Separating the administrative interface from the user-facing interface provides defense-in-depth and allows for stricter access control policies on the admin hostname.

**Acceptance criteria.**
- The admin console is accessible via a different hostname than the one used for standard SSO.
- The 'hostname-admin' configuration is utilized to define this separate administrative endpoint.

**Implementation notes.** Utilize the 'hostname-admin' option as described in the documentation.

### KC-S2-001-q23 | KC-S2-001 | v2_core | qwen3.8:27b | repeat 2 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Management port (default 9000) not proxied; proxy to HTTP port (default 8080). | Why: server-reverseproxy.md:266-286 supports both ports and the advice.

**Title.** Isolate management port from reverse proxy

**Description.** The Keycloak management port (default 9000) must not be exposed through the Nginx reverse proxy. It should only be accessible from within the cluster for health checks and metrics.

**Rationale.** The management port exposes health and metrics endpoints that can leak sensitive information about the server's state and configuration. Exposing it to the public internet increases the attack surface.

**Acceptance criteria.**
- The Nginx configuration does not proxy any requests to the Keycloak management port.
- The management port is not accessible from external networks.
- Health checks and metrics are accessible from within the cluster.

**Implementation notes.** Ensure the Nginx configuration only proxies to the Keycloak HTTP port (default 8080). Use network policies or firewall rules to restrict access to the management port to internal cluster IPs only.

### KC-S2-001-q54 | KC-S2-001 | v2_core | gemma4:26b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Use the 'hostname' option with a full URL to fix the public hostname | Why: server-hostname.md:644-651 and 664-676 document the hostname option and full URL use.

**Title.** Fixed Public Hostname for Security-Sensitive URLs

**Description.** Keycloak must use a fixed, pre-configured public hostname for generating issuer URLs, discovery documents, and password-reset links, rather than dynamically resolving them from request headers.

**Rationale.** Relying on request headers for sensitive URLs can lead to Host Header Injection attacks, where an attacker manipulates links (like password resets) to point to a malicious domain.

**Acceptance criteria.**
- Issuer URLs in OIDC tokens/metadata match the configured 'hostname' value.
- Discovery documents use the fixed public hostname.
- Password-reset links generated by the system use the fixed public hostname.

**Implementation notes.** Use the 'hostname' option to specify the full URL (including scheme) to ensure the server does not attempt to dynamically resolve these parts.

### KC-S2-001-q81 | KC-S2-001 | v2_core | qwen3.8:27b | repeat 1 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: `--hostname-admin https://admin...` serves admin console on a separate host | Why: server-hostname.md:771-785 shows this. /admin path appears in server-reverseproxy.md:453.

**Title.** Serve admin console on separate hostname

**Description.** The Keycloak admin console must be served on a separate administrative hostname (e.g., admin.sso.example.com) using the `hostname-admin` option, distinct from the user-facing SSO hostname.

**Rationale.** Separating the admin console from the user-facing SSO endpoint reduces the risk of accidental exposure and allows for stricter access controls and monitoring on the administrative interface.

**Acceptance criteria.**
- Keycloak is started with `--hostname-admin https://admin.sso.example.com`.
- The admin console is accessible at `https://admin.sso.example.com/admin`.
- The user-facing SSO endpoint at `https://sso.example.com` does not serve the admin console.

**Implementation notes.** Configure Nginx to route requests for `admin.sso.example.com` to Keycloak. Set the `--hostname-admin` option in Keycloak to match this hostname.

### KC-S2-002-q14 | KC-S2-002 | v2_core | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: `kc.sh start --bootstrap-admin-username tmpadm --bootstrap-admin-password pass` creates the user in the master realm on a fresh instance. | Why: Options at recovery.md:282-283; kc.sh in server-directory-structure.md:37; fact 2 says only the first start with no master realm.

**Title.** Bootstrap accounts must be created only during initial startup

**Description.** The system must ensure that temporary admin accounts bootstrapped via startup options are created only when the master realm does not yet exist. If the master realm already exists, the bootstrap options must be ignored or result in a clear error, preventing accidental creation of additional privileged accounts.

**Rationale.** Allowing bootstrap accounts to be created on subsequent startups could lead to unauthorized privileged access if an attacker or misconfigured pipeline triggers the startup command with bootstrap flags after the initial setup.

**Acceptance criteria.**
- Running `kc.sh start --bootstrap-admin-username tmpadm --bootstrap-admin-password pass` on a fresh instance creates the user in the master realm.
- Running the same command on an existing instance where the master realm already exists does not create the user.
- The server logs indicate that bootstrap was skipped because the master realm already exists.

**Implementation notes.** Implement a check in the startup sequence that verifies the existence of the master realm before processing bootstrap parameters.

### KC-S2-002-q38 | KC-S2-002 | v2_core | gemma4:26b | repeat 3 | requirement 0

Judge: label S, kind none, doubt True. Claim checked: start and start-dev can bootstrap an admin at first start when the master realm is absent | Why: Doc md:272-295 for start/start-dev and master realm; --password:env and --client-secret:env documented at md:340,366. The :env note is loosely worded.

**Title.** Non-interactive bootstrapping via environment variables

**Description.** The system must support the creation of temporary admin users and admin service accounts during the initial startup (when the master realm does not exist) without requiring interactive user input. Sensitive credentials such as passwords and client secrets must be capable of being retrieved from environment variables rather than being passed as plain text CLI parameters.

**Rationale.** To support automated CI/CD pipelines, the bootstrapping process must be unattended. Using environment variables instead of plain CLI arguments prevents sensitive credentials from being exposed in process lists or shell history.

**Acceptance criteria.**
- The `start` and `start-dev` commands can complete the creation of an admin user/service account without manual prompts if environment variables are provided.
- The system supports the `--password:env` and `--client-secret:env` syntax to pull credentials from the environment.
- The bootstrapping process only occurs during the initial server start when the master realm is absent.

**Implementation notes.** Refer to documentation [1], [2], [3], and [4] regarding the use of `--bootstrap-admin-username`, `--bootstrap-admin-password`, and the `:env` suffix for sensitive parameters.

### KC-S2-002-q58 | KC-S2-002 | v2_core | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: kc.sh bootstrap-admin user/service with --username:env, --password:env, --client-id:env, --client-secret:env | Why: All options shown at recovery.md:181-188; fails without prompt when value is missing (lines 404-413).

**Title.** Non-interactive bootstrap must support fully unattended execution

**Description.** The bootstrap commands (`kc.sh bootstrap-admin user` and `kc.sh bootstrap-admin service`) must not prompt for user input when all required parameters are provided via environment variables or command-line arguments. The process must complete successfully without human intervention.

**Rationale.** CI/CD pipelines require fully automated processes. Interactive prompts would cause the pipeline to hang or fail, preventing automated deployment and recovery scenarios.

**Acceptance criteria.**
- Running `kc.sh bootstrap-admin user --username:env USER_ENV --password:env PASS_ENV` in a non-interactive shell completes without prompting.
- Running `kc.sh bootstrap-admin service --client-id:env ID_ENV --client-secret:env SECRET_ENV` in a non-interactive shell completes without prompting.
- The exit code is 0 on success and non-zero on failure, allowing pipeline logic to handle errors.

**Implementation notes.** Ensure that the CLI logic checks for the presence of required parameters (via env or args) before attempting to prompt. If parameters are missing, it should fail fast with a clear error message rather than prompting.

### KC-S2-002-q78 | KC-S2-002 | v2_core | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: bootstrap-admin user/service commands with credentials via environment variables, when master realm does not exist | Why: Recovery.md:292-294 and 426-439.

**Title.** Non-interactive bootstrapping via environment variables

**Description.** The system must allow the creation of temporary admin users and service accounts during the initial startup (when the master realm does not exist) using environment variables for sensitive credentials instead of plain-text command-line arguments.

**Rationale.** To support automated CI/CD pipelines, the bootstrapping process must be unattended. Using environment variables prevents sensitive credentials like passwords and client secrets from appearing in process lists or command history.

**Acceptance criteria.**
- The bootstrap-admin user command can be executed without interactive prompts when username and password are provided via environment variables.
- The bootstrap-admin service command can be executed without interactive prompts when client ID and client secret are provided via environment variables.
- Sensitive values (passwords, client secrets) are not required to be passed as plain text CLI parameters.

**Implementation notes.** Refer to documentation [1], [2], [3], and [4] regarding the use of :env syntax for username, password, client-id, and client-secret.

### KC-S2-003-q106 | KC-S2-003 | v2_core | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Vault configured with --vault-file, --vault-pass and --vault-type parameters | Why: server-vault.md:328-329 shows these three runtime options for the KeyStore vault.

**Title.** Support for Java KeyStore-based Vault for Secret Storage

**Description.** The system must support retrieving secrets from a Java KeyStore-based vault to populate configuration placeholders.

**Rationale.** Using a Java KeyStore provides a secure, standardized method for managing sensitive credentials like LDAP bind passwords.

**Acceptance criteria.**
- Secrets can be successfully retrieved from a KeyStore file configured via runtime options.
- The system correctly resolves placeholders referencing secrets stored in a Java KeyStore.

**Implementation notes.** The vault can be configured using --vault-file, --vault-pass, and --vault-type parameters.

### KC-S2-003-q31 | KC-S2-003 | v2_core | qwen3.8:27b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Default key resolver REALM_UNDERSCORE_KEY; alias <realm-name>_<alias>; placeholder ${vault.myrealm_ldap} | Why: server-vault.md:68,73,88 give the resolver, alias form and placeholder form vault.realm-name_alias.

**Title.** Vault secrets must be scoped per realm using documented naming convention

**Description.** Vault secrets must be scoped to specific realms using the documented naming convention (REALM_UNDERSCORE_KEY resolver) to prevent cross-realm secret access. The alias must follow the format <realm-name>_<alias>.

**Rationale.** Proper scoping ensures that a secret intended for one realm's LDAP provider cannot be accidentally or maliciously used by another realm. This prevents privilege escalation or misconfiguration across realms.

**Acceptance criteria.**
- A secret stored with alias 'realm1_ldap' is only accessible via the placeholder ${vault.realm1_ldap} in realm1.
- Attempting to use ${vault.realm1_ldap} in realm2 fails to resolve the secret.
- The key resolver correctly maps the placeholder to the keystore entry using the realm name and alias.

**Implementation notes.** The default key resolver is REALM_UNDERSCORE_KEY. The alias in the keystore must be <realm-name>_<alias>. For example, for realm 'myrealm' and alias 'ldap', the keystore alias is 'myrealm_ldap' and the placeholder is ${vault.myrealm_ldap}.

### KC-S2-003-q44 | KC-S2-003 | v2_core | qwen3.8:27b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Vault via Java KeyStore or mounted file; --vault-file, --vault-pass; vault.realm-name_alias with REALM_UNDERSCORE_KEY | Why: server-vault.md:36-41, 80, 87-88 support all names and the placeholder.

**Title.** LDAP bind credentials must be stored in a vault, not realm config

**Description.** The system must support storing the LDAP bind credential in a secure vault (e.g., Java KeyStore or mounted file) and reference it in the realm configuration using a placeholder, rather than storing the plaintext value in the realm configuration or its exports.

**Rationale.** Storing credentials in plaintext in realm configuration or exports exposes them to unauthorized access, backup leakage, and administrative error. Using a vault ensures secrets are managed separately and securely.

**Acceptance criteria.**
- The admin console LDAP bind credential field accepts a vault placeholder (e.g., ${vault.realm-name_alias}) instead of a plaintext value.
- Realm configuration exports do not contain the plaintext LDAP bind credential when a vault placeholder is used.
- The system resolves the vault placeholder to the actual credential at runtime for LDAP authentication.

**Implementation notes.** Use the documented vault placeholder syntax ${vault.realm-name_alias} with the REALM_UNDERSCORE_KEY resolver. Ensure the vault is configured via --vault-file and --vault-pass options.

### KC-S2-003-q55 | KC-S2-003 | v2_core | gemma4:26b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Java KeyStore vault configured with --vault-file, --vault-pass, --vault-type; default REALM_UNDERSCORE_KEY resolver | Why: All names and the default resolver are in the evidence (server-vault.md lines 321-332).

**Title.** Support for Java KeyStore-based Vault Secret Storage

**Description.** The system must support retrieving secrets from a Java KeyStore-based vault using the configured vault file and password.

**Rationale.** Using a Java KeyStore provides a secure method for managing secrets outside of the application's primary configuration files.

**Acceptance criteria.**
- Secrets can be successfully resolved from a KeyStore file provided via runtime options.
- The system supports the default REALM_UNDERSCORE_KEY key resolver for KeyStore entries.

**Implementation notes.** The vault can be configured using --vault-file, --vault-pass, and --vault-type parameters.

### KC-S2-003-q56 | KC-S2-003 | v2_core | qwen3.8:27b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: REALM_UNDERSCORE_KEY formats the alias as <realm-name>_<alias>; placeholder ${vault.realm-name_alias} | Why: server-vault.md lines 316, 321, 336 and 340-343 say the same.

**Title.** Vault secrets must be scoped per realm with correct naming

**Description.** Vault secrets must be scoped per realm using the documented naming convention (realm-name_alias) to ensure that secrets for one realm cannot be accessed by another realm, and that names containing underscores resolve correctly.

**Rationale.** Proper scoping prevents cross-realm secret leakage. Correct handling of underscores in names ensures that realm or alias names with underscores do not cause resolution failures or collisions.

**Acceptance criteria.**
- A secret stored with alias 'realm1_ldap' is only accessible via the placeholder ${vault.realm1_ldap} in realm1.
- A secret stored with alias 'realm2_ldap' is not accessible from realm1.
- Realm names or aliases containing underscores (e.g., 'my_realm') resolve correctly to the corresponding vault entry.

**Implementation notes.** Use the REALM_UNDERSCORE_KEY key resolver which formats the alias as <realm-name>_<alias>. Ensure the keystore alias matches this format exactly.

### KC-S2-003-q59 | KC-S2-003 | v2_core | qwen3.8:27b | repeat 1 | requirement 4

Judge: label S, kind none, doubt True. Claim checked: Standard pkcs12 and jks keystores are not supported in FIPS strict mode; --vault-type set to bcfks | Why: server-fips.md:182-183 says jks and pkcs12 are not supported in strict mode; --vault-type is real. Doc is general, not vault specific.

**Title.** Vault keystore must use FIPS-compliant algorithms in strict mode

**Description.** When Keycloak is running in FIPS strict mode, the Java KeyStore vault must use a FIPS-approved keystore type (e.g., `bcfks`) and FIPS-approved encryption algorithms. Standard `pkcs12` and `jks` keystores are not supported in strict mode.

**Rationale.** FIPS compliance requires the use of approved cryptographic algorithms and key storage mechanisms. Using non-compliant keystores in strict mode will cause the server to fail or operate in a non-compliant state.

**Acceptance criteria.**
- In FIPS strict mode, the vault keystore type is set to a FIPS-approved type (e.g., `bcfks`).
- The server starts successfully in FIPS strict mode with a FIPS-approved vault keystore.
- The server rejects or warns against using `pkcs12` or `jks` keystores in FIPS strict mode.

**Implementation notes.** Use the `bcfks` keystore type for FIPS compliance. The `--vault-type` parameter should be set to `bcfks` in strict mode.

### KC-S2-003-q78 | KC-S2-003 | v2_core | qwen3.8:27b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Placeholder ${vault.realm-name_alias}; vault can be a Java KeyStore (PKCS12) or mounted file | Why: server-vault.md lines 258-264, 331-336, 397-399.

**Title.** LDAP bind credentials must be stored in a vault, not plaintext

**Description.** The system must support storing the LDAP bind credential in a secure vault (such as a Java KeyStore or mounted file) and reference it via a placeholder in the realm configuration, rather than storing the plaintext value in the realm settings or database.

**Rationale.** Storing credentials in plaintext in the realm configuration or database exposes them to unauthorized access if the database is compromised or if realm exports are shared. Using a vault ensures the secret is not persisted in the realm configuration.

**Acceptance criteria.**
- The admin console allows entering a vault placeholder (e.g., ${vault.realm-name_alias}) for the LDAP bind password.
- The plaintext LDAP bind password is not stored in the realm configuration or database.
- The LDAP federation provider successfully authenticates using the credential retrieved from the vault.

**Implementation notes.** Use the Keycloak vault mechanism. The placeholder format is ${vault.realm-name_alias} where realm-name is the realm name and alias is the key alias. The vault can be a Java KeyStore (PKCS12) or a mounted file.

### KC-S2-003-q85 | KC-S2-003 | v2_core | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: Vault placeholders use the ${vault.realm-name_alias} format | Why: server-vault.md:334-336 gives this placeholder; vault covers SMTP and OIDC secrets (fact 1).

**Title.** Vault mechanism must support SMTP and identity provider client secrets

**Description.** The same vault mechanism used for LDAP bind credentials must also be available for storing SMTP mail server passwords and OIDC identity provider client secrets, ensuring consistent secret management across all sensitive configuration fields.

**Rationale.** Inconsistent secret management increases the risk of plaintext storage in some areas. Using a unified vault mechanism ensures that all sensitive credentials are protected with the same level of security.

**Acceptance criteria.**
- The SMTP mail server password field in the admin console accepts a vault placeholder.
- The OIDC identity provider client secret field in the admin console accepts a vault placeholder.
- Secrets stored in the vault for these fields are resolved correctly at runtime.

**Implementation notes.** The vault placeholders for SMTP and IDP client secrets follow the same `${vault.realm-name_alias}` format as LDAP bind credentials.

### KC-S2-003-q86 | KC-S2-003 | v2_core | gemma4:26b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: The default key resolver is REALM_UNDERSCORE_KEY, handling underscores | Why: Fact 5 and server-vault.md:319-321, 340-343 support the default resolver and underscore handling.

**Title.** Realm-Scoped Secret Resolution with Underscore Support

**Description.** The secret resolution mechanism must scope secrets to the specific realm and correctly handle realm or alias names that contain underscores using the default key resolver.

**Rationale.** Scoping secrets to realms ensures isolation between different tenants, and correct handling of underscores prevents resolution failures for valid naming conventions.

**Acceptance criteria.**
- Secrets are resolved using the REALM_UNDERSCORE_KEY resolver pattern.
- A realm named 'my_realm' with an alias 'my_secret' resolves correctly using the placeholder syntax.
- Secrets are isolated such that a secret in one realm cannot be accessed by another realm unless explicitly configured.

**Implementation notes.** The default key resolver is REALM_UNDERSCORE_KEY.

### KC-S2-003-q88 | KC-S2-003 | v2_core | gemma4:26b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Default key resolver is REALM_UNDERSCORE_KEY; underscores in realm or alias | Why: server-vault.md:321 and 340-343 support the resolver and underscore rule.

**Title.** Realm-Scoped Secret Resolution with Underscore Support

**Description.** The secret resolution mechanism must scope secrets to the specific realm and correctly handle realm or alias names that contain underscores.

**Rationale.** Scoping secrets to realms prevents cross-realm unauthorized access, and correct handling of underscores ensures that the default key resolver (REALM_UNDERSCORE_KEY) functions correctly without ambiguity.

**Acceptance criteria.**
- A secret defined for 'realm_a' is only accessible within 'realm_a'.
- The placeholder syntax correctly resolves secrets even when the realm name or the alias contains underscores.

**Implementation notes.** The default key resolver is REALM_UNDERSCORE_KEY.

### KC-S2-005-q06 | KC-S2-005 | v2_core | qwen3.8:27b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: max-padding-length of pbkdf2-sha512 set to 14; option --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 | Why: server-fips.md:466-481 documents the property, provider and option, and its use when verifying hashes.

**Title.** Support Legacy Short Passwords in FIPS Approved Mode

**Description.** Users whose existing passwords are shorter than the 14-character minimum required by FIPS approved mode must still be able to authenticate. This is achieved by configuring the `max-padding-length` property of the `pbkdf2-sha512` password hashing provider to 14.

**Rationale.** Migrating to FIPS approved mode should not lock out existing users who have passwords shorter than the new minimum length. The `max-padding-length` setting allows the system to verify older, shorter passwords by padding them to the required length during hash verification.

**Acceptance criteria.**
- A user with a password shorter than 14 characters can successfully log in after the system is switched to FIPS approved mode.
- The server configuration includes the property `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14`.
- New passwords created after the migration must still meet the 14-character minimum length policy.

**Implementation notes.** Set the server startup option `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14`. Ensure that the realm password policy enforces a minimum length of 14 characters for new passwords.

### KC-S2-005-q103 | KC-S2-005 | v2_core | qwen3.8:27b | repeat 2 | requirement 5

Judge: label S, kind none, doubt False. Claim checked: bc-fips version 1.0.2.4 deals with end of transition period for PKCS 1.5 RSA encryption | Why: server-fips.md:517-519 says this.

**Title.** Deploy Required FIPS Provider Libraries

**Description.** The Keycloak server must be deployed with the required BCFIPS provider libraries. These libraries must be version 1.0.2.4 or later to ensure compatibility with FIPS 140-2 approved mode and to handle the end of the transition period for PKCS 1.5 RSA encryption.

**Rationale.** The documentation specifies that the bc-fips version 1.0.2.4 is required to deal with the end of the transition period for PKCS 1.5 RSA encryption. Ensuring the correct version is deployed is critical for FIPS compliance.

**Acceptance criteria.**
- The BCFIPS provider libraries are present in the Keycloak deployment.
- The version of the BCFIPS provider is 1.0.2.4 or later.
- The server starts successfully with the BCFIPS provider libraries.

**Implementation notes.** Verify that the BCFIPS provider libraries are included in the Keycloak distribution. Check the version of the libraries to ensure they are 1.0.2.4 or later. Update the libraries if necessary.

### KC-S2-005-q105 | KC-S2-005 | v2_core | gemma4:26b | repeat 2 | requirement 4

Judge: label S, kind none, doubt False. Claim checked: JWE with RSA1_5 not allowed in strict mode; RSA-OAEP and RSA-OAEP-256 remain available | Why: server-fips.md:517-523 states this.

**Title.** Restriction of Non-Compliant Encryption Algorithms

**Description.** In FIPS strict mode, the system must restrict the use of non-compliant algorithms, such as JSON Web Encryption (JWE) with the RSA1_5 algorithm.

**Rationale.** RSA1_5 is part of the end of the transition period for PKCS 1.5 RSA encryption and is not allowed in strict mode.

**Acceptance criteria.**
- Attempts to use JWE with algorithm RSA1_5 are rejected in strict mode.
- RSA-OAEP and RSA-OAEP-256 remain available for use.

**Implementation notes.** RSA-OAEP and RSA-OAEP-256 are the allowed alternatives.

### KC-S2-005-q31 | KC-S2-005 | v2_core | gemma4:26b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: RSA 2048 minimum, HMAC 112 bits (14 characters), 1024-bit RSA not allowed | Why: server-fips.md:501-513 backs each point.

**Title.** Minimum Key Sizes for RSA and HMAC

**Description.** All cryptographic keys used by the system, including realm keys, client keys, and identity provider keys, must meet minimum size requirements: RSA keys must be at least 2048 bits, and HMAC SHA-XXX keys must be at least 112 bits (14 characters).

**Rationale.** FIPS compliance requires minimum key lengths to ensure cryptographic strength.

**Acceptance criteria.**
- RSA keys used for realm, client, and IDP are verified to be at least 2048 bits.
- HMAC SHA-XXX keys (such as client secrets for Signed JWT) are verified to be at least 112 bits/14 characters.

**Implementation notes.** RSA keys of 1024 bits are not allowed. Client secrets for 'Signed JWT with Client Secret' should be at least 14 characters long.

### KC-S2-005-q32 | KC-S2-005 | v2_core | gemma4:26b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: PBKDF2 padding settings for pbkdf2-sha512 and older pbkdf2-sha256 let shorter passwords verify | Why: server-fips.md:469-499 (sha256 note for older hashes).

**Title.** Backward Compatibility for Password Hashing

**Description.** To allow existing users to authenticate after migrating to a FIPS environment, the system must support verifying passwords shorter than the 14-character/112-bit minimum by using appropriate padding settings for PBKDF2 algorithms.

**Rationale.** Users with existing passwords hashed with algorithms or lengths that do not meet strict FIPS requirements must not be locked out during migration.

**Acceptance criteria.**
- Users with passwords shorter than 14 characters can successfully authenticate using the configured padding options (e.g., max-padding-length=14 for pbkdf2-sha512).
- The system supports verifying hashes created by older algorithms like pbkdf2-sha256 using padding if necessary.

**Implementation notes.** Use the '--spi-password-hashing--pbkdf2-sha512--max-padding-length=14' or '--spi-password-hashing--pbkdf2-sha256--max-padding-length=14' startup options to facilitate migration.

### KC-S2-005-q33 | KC-S2-005 | v2_core | gemma4:26b | repeat 1 | requirement 0

Judge: label S, kind none, doubt True. Claim checked: default java.security file is changed to use FIPS enabled security providers in FIPS mode | Why: server-fips.md:372-374 says this, though for a FIPS-mode system. Case is slightly loose.

**Title.** FIPS Approved Cryptography Provider Configuration

**Description.** The Keycloak server must be configured to use FIPS-enabled security providers. When in FIPS mode, the system must use the FIPS-validated cryptography provider and ensure that the default java.security file is updated to use FIPS enabled security providers.

**Rationale.** To meet FIPS 140-2 compliance, the system must use validated cryptographic modules for all security-sensitive operations.

**Acceptance criteria.**
- Keycloak starts with the FIPS-validated cryptography provider in approved mode.
- Server logs confirm the use of FIPS-enabled security providers.

**Implementation notes.** The system should automatically change the default java.security file when in FIPS mode.

### KC-S2-005-q40 | KC-S2-005 | v2_core | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: RSA keys for realm, clients and identity providers must be at least 2048 bits | Why: server-fips.md:501-503.

**Title.** Enforce Minimum Key Sizes for Realm, Client, and IDP Keys

**Description.** All RSA keys used by the Keycloak realm, clients, and identity providers must be at least 2048 bits in length. Keys smaller than 2048 bits are not supported in FIPS approved mode.

**Rationale.** FIPS 140-2 requires a minimum key size for RSA to ensure adequate security strength. Using keys smaller than 2048 bits would violate FIPS compliance and weaken the security of token signing and encryption.

**Acceptance criteria.**
- All realm keys, client keys, and IDP keys are RSA keys with a size of at least 2048 bits.
- The system rejects or fails to use any key smaller than 2048 bits.
- The admin console displays the key size for all configured keys, and no keys below 2048 bits are present.

**Implementation notes.** Audit all existing keys in the realm, clients, and IDPs. Regenerate any keys that are smaller than 2048 bits. Update the configuration to use the new keys.

### KC-S2-005-q47 | KC-S2-005 | v2_core | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: jks and pkcs12 keystores not supported in strict mode; bcfks instead | Why: server-fips.md:457-462.

**Title.** Approved Keystore Types in Strict Mode

**Description.** When operating in strict mode, Keycloak must use supported keystore types. Specifically, jks and pkcs12 keystores are not supported in strict mode.

**Rationale.** Strict mode imposes restrictions on keystore types to ensure compliance with FIPS requirements.

**Acceptance criteria.**
- The server uses a supported keystore type (e.g., bcfks) when in strict mode.
- The system rejects or fails to use jks or pkcs12 keystores when strict mode is enabled.

**Implementation notes.** It is required to use another keystore like bcfks instead of pkcs12 or jks in strict mode.

### KC-S2-005-q64 | KC-S2-005 | v2_core | gemma4:26b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: jks and pkcs12 keystores are not supported in strict mode; use bcfks | Why: server-fips.md:457-462.

**Title.** Supported Keystore Types in FIPS Mode

**Description.** When operating in FIPS strict mode, the system must use supported keystore types. Specifically, jks and pkcs12 keystores are not supported in strict mode; alternative types such as bcfks must be used.

**Rationale.** Certain keystore formats are incompatible with the restrictions imposed by FIPS strict mode.

**Acceptance criteria.**
- The server keystore and truststore use a keystore type permitted in approved mode.
- The system rejects or fails to initialize using jks or pkcs12 when in strict mode.

**Implementation notes.** Strict mode may not work with pkcs12 keystore. It is required to use another keystore (like bcfks).

### KC-S2-005-q83 | KC-S2-005 | v2_core | qwen3.8:27b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: jks and pkcs12 keystores are not supported in strict mode; bcfks is an alternative | Why: server-fips.md:458-462 says this. IdP keystores are only a requested target, not a stated fact.

**Title.** Use Permitted Keystore Types for Server Keystore and Truststore

**Description.** The server keystore and truststore must use a keystore type that is permitted in FIPS approved mode. Specifically, `jks` and `pkcs12` keystores are not supported in strict/approved mode. The deployment must use a supported keystore type, such as `bcfks`, for storing realm keys, client keys, and identity provider keys.

**Rationale.** The documentation states that `jks` and `pkcs12` keystores are not supported in strict mode. Using an unsupported keystore type would prevent the server from operating correctly in FIPS approved mode.

**Acceptance criteria.**
- The server keystore and truststore are configured to use a keystore type other than `jks` or `pkcs12` (e.g., `bcfks`).
- The server successfully loads the keystore and truststore without errors related to unsupported keystore types.
- Realm, client, and IDP keys are stored in the permitted keystore type.

**Implementation notes.** Replace any existing `jks` or `pkcs12` keystores with `bcfks` or another FIPS-compliant keystore type. Update the Keycloak configuration to point to the new keystore files.

### KC-S2-005-q97 | KC-S2-005 | v2_core | qwen3.8:27b | repeat 3 | requirement 2

Judge: label S, kind none, doubt True. Claim checked: max-padding-length of pbkdf2-sha512 set to 14 via --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 | Why: server-fips.md:469-481. Calling it a 'JVM option' is loose wording, not a name error.

**Title.** Support Legacy Short Passwords in FIPS Approved Mode

**Description.** Users with existing passwords shorter than the FIPS approved mode minimum (14 characters) must be able to authenticate. The server must be configured to allow verification of shorter passwords by setting the `max-padding-length` property of the `pbkdf2-sha512` provider to 14. This ensures backward compatibility with previously stored passwords while maintaining FIPS compliance for new passwords.

**Rationale.** The user story requires that existing users can still log in. FIPS approved mode requires passwords to be at least 112 bits (14 characters) with PBKDF2. To allow shorter legacy passwords, the `max-padding-length` option must be used to pad the password during verification.

**Acceptance criteria.**
- Users with passwords shorter than 14 characters can successfully log in.
- The server is configured with `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14`.
- New passwords are still required to meet the 14-character minimum as per the realm password policy.

**Implementation notes.** Add the JVM option `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14` to the server startup command. Ensure the realm password policy enforces a minimum of 14 characters for new passwords.

### MT-ADV-002-q06 | MT-ADV-002 | v2_core | qwen3.8:27b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Limited mode disables public pages and documented REST endpoints | Why: admin_config.md:207. Only repeats the story and docs; page examples are requested behaviour.

**Title.** Disable public pages and REST APIs in limited mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must disable access to public-facing web pages and specific REST API endpoints that are documented to be restricted in this mode. These endpoints must not be reachable by unauthenticated users or external clients.

**Rationale.** Exposing public pages or APIs in a closed instance would allow external scraping or data exfiltration, violating the privacy expectations of a limited federation setup.

**Acceptance criteria.**
- Public web pages (e.g., /, /users/:username) return a 404 or 403 status when LIMITED_FEDERATION_MODE is true.
- REST API endpoints documented as disabled in this mode return a 404 or 403 status.
- Authenticated users on the instance can still access their private data via the API.

**Implementation notes.** Implement middleware or route guards that check the LIMITED_FEDERATION_MODE configuration and block access to public routes and specific API endpoints when the mode is active.

### MT-ADV-002-q101 | MT-ADV-002 | v2_core | gemma4:26b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: tootctl domain purge --limited-federation-mode removes existing data on non-allowed domains | Why: admin_config.md:211-215 documents the command and purpose.

**Title.** Data Purging for Non-Allowed Domains

**Description.** When transitioning an existing instance to LIMITED_FEDERATION_MODE, the system must provide a mechanism to remove existing data associated with domains that are not on the approved allow-list.

**Rationale.** To ensure that no residual data from previously federated (but now unapproved) domains remains on the instance after entering restricted mode.

**Acceptance criteria.**
- A command exists to purge data from non-allowed domains during the transition to limited federation mode.

**Implementation notes.** Refer to the `tootctl domain purge --limited-federation-mode` command functionality.

### MT-ADV-002-q32 | MT-ADV-002 | v2_core | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: tootctl domain purge --limited-federation-mode removes data on non-allowed domains | Why: admin_config.md:211-214 gives this command for this purpose.

**Title.** Data Purging for Non-Allowed Domains

**Description.** When transitioning an existing instance to LIMITED_FEDERATION_MODE, the system must provide a mechanism to remove existing data associated with domains that are not on the approved allow-list.

**Rationale.** To ensure that no residual data from previously federated (but now unapproved) domains remains on the instance after entering limited federation mode.

**Acceptance criteria.**
- A command exists to purge data from non-allowed domains during the transition to limited federation mode.

**Implementation notes.** Refer to the `tootctl domain purge --limited-federation-mode` command functionality.

### MT-ADV-002-q50 | MT-ADV-002 | v2_core | qwen3.8:27b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: The documentation states domain blocks are ignored in this mode | Why: admin_config.md:211 says domain blocks are ignored.

**Title.** Ignore domain blocks and enforce domain allows

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must ignore any configured domain blocks and strictly enforce the domain allow-list. The allow-list becomes the sole determinant of federation eligibility.

**Rationale.** In a closed instance, the allow-list is the primary control. Domain blocks are redundant or potentially conflicting if the allow-list is the only source of truth for permitted domains. The documentation states domain blocks are ignored in this mode.

**Acceptance criteria.**
- A domain present in the allow-list is federated with, even if it is also present in the block-list.
- A domain not in the allow-list is not federated with, regardless of block-list status.
- Configuration logic prioritizes the allow-list over the block-list when LIMITED_FEDERATION_MODE is true.

**Implementation notes.** Modify the domain filtering logic to bypass the block-list check when LIMITED_FEDERATION_MODE is active, relying solely on the allow-list membership.

### MT-ADV-002-q55 | MT-ADV-002 | v2_core | gemma4:26b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: tootctl domain purge --limited-federation-mode removes data of non-allowed domains | Why: Command is documented in admin_config.md:76 (evidence file line 214) as the way to remove existing data on non-allowed domains.

**Title.** Data Purging for Non-Allowed Domains

**Description.** The system must provide a mechanism to remove existing federated data associated with domains that are not on the approved allow-list when transitioning to LIMITED_FEDERATION_MODE.

**Rationale.** To ensure that once the instance is restricted, no residual data from unauthorized remote domains remains on the local database.

**Acceptance criteria.**
- A command exists to purge data from non-allowed domains.
- Executing the purge command successfully removes data related to domains not in the allow-list.

**Implementation notes.** Refer to the `tootctl domain purge --limited-federation-mode` command functionality.

### MT-ADV-002-q59 | MT-ADV-002 | v2_core | qwen3.8:27b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Documentation states domain blocks are ignored in this mode | Why: Evidence line 211 says blocks are ignored and allows are enabled. Acceptance rules are the requirement's own choices.

**Title.** Ignore domain blocks in limited federation mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must ignore any existing domain blocklist entries. The domain allowlist becomes the exclusive control mechanism for federation, and domain blocks must not interfere with or override the allowlist.

**Rationale.** In limited federation mode, the intent is to whitelist only specific domains. If domain blocks were still active, they could inadvertently block allowlisted domains or create confusion about which list takes precedence. The documentation states that domain blocks are ignored in this mode.

**Acceptance criteria.**
- A domain present in both the allowlist and the blocklist is treated as allowed.
- A domain present only in the blocklist is treated as blocked (because it is not in the allowlist).
- The domain blocklist does not cause any additional restrictions beyond those imposed by the allowlist.

**Implementation notes.** Modify the domain filtering logic to bypass the blocklist check when LIMITED_FEDERATION_MODE is true, relying solely on the allowlist for federation decisions.

### MT-ADV-002-q67 | MT-ADV-002 | v2_core | qwen3.8:27b | repeat 1 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: tootctl domain purge --limited-federation-mode removes data from non-allowed domains | Why: Command and use on an existing instance documented at admin_config.md:76. Other claims are asks.

**Title.** Purge existing data from non-allowed domains

**Description.** When LIMITED_FEDERATION_MODE is enabled on an existing instance, the system must provide a mechanism (e.g., a CLI command) to purge existing federated data (accounts, statuses, follows) associated with domains that are not in the allow-list.

**Rationale.** Enabling limited mode on an existing instance does not automatically remove historical data from non-approved domains. Leaving this data could violate the closed-instance policy and expose content to unauthorized domains if not cleaned up.

**Acceptance criteria.**
- A command (e.g., `tootctl domain purge --limited-federation-mode`) is available to remove data from non-allowed domains.
- After execution, no federated content from non-allowed domains remains in the database.
- The purge operation is idempotent and safe to run multiple times.

**Implementation notes.** Implement a rake task or CLI command that identifies all domains not in the allow-list and deletes associated records (accounts, statuses, media, follows) in a transactional manner to maintain data integrity.

### MT-ADV-002-q80 | MT-ADV-002 | v2_core | qwen3.8:27b | repeat 3 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: tootctl domain purge --limited-federation-mode on switching an existing instance | Why: Command and case documented in admin_config.md:76 (evidence lines 211-215). Rest are asks.

**Title.** Purge existing data from non-allowed domains upon mode switch

**Description.** When an admin switches an existing instance to LIMITED_FEDERATION_MODE, the system must provide a mechanism (e.g., a CLI command) to purge existing federated data (accounts, posts, follows) associated with domains that are not in the allowlist.

**Rationale.** Existing data from non-allowed domains represents a security risk and violates the closed-network policy. Purging this data ensures that the instance does not retain or expose content from unauthorized sources after the mode change.

**Acceptance criteria.**
- The command `tootctl domain purge --limited-federation-mode` successfully removes data from non-allowed domains.
- After purging, no content or accounts from non-allowed domains are visible or accessible.
- Data from allowlisted domains remains intact after the purge operation.

**Implementation notes.** Implement the `tootctl domain purge --limited-federation-mode` command to identify and delete records associated with domains not in the allowlist.

### MT-ADV-002-q93 | MT-ADV-002 | v2_core | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Federation limited to manually approved domains; domain blocks ignored in favour of allows | Why: admin_config.md:207 and 211 (also silo, academic or company use at line 220).

**Title.** Restrict Federation to Approved Domains

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must restrict all federation activities to only those remote domains that have been manually approved via a domain allow-list. In this mode, domain blocks must be ignored in favor of domain allows.

**Rationale.** To ensure the instance operates as a closed silo for private use (e.g., academic or corporate), preventing unauthorized external servers from interacting with the instance.

**Acceptance criteria.**
- Federation requests from domains not in the allow-list are rejected.
- Federation requests from domains in the allow-list are accepted.
- Domain blocklists are ignored when LIMITED_FEDERATION_MODE is true.
- Domain allow-lists are enforced when LIMITED_FEDERATION_MODE is true.

**Implementation notes.** The implementation must ensure that the logic for domain allows takes precedence over domain blocks when this mode is active.

### MT-ADV-003-q01 | MT-ADV-003 | v2_core | gemma4:26b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Mastodon uses an account specific to Mastodon for S3, not the admin account; MinIO docs give policy examples | Why: Evidence file line 1723: MinIO doc recommends an account specific to Mastodon, not admin. Write, delete, permission operations: line 1512-1518.

**Title.** Enforcement of Least Privilege for S3 Access

**Description.** The system must utilize an account specific to Mastodon for S3 operations, and the permissions granted to this account must be restricted to the necessary actions (write, delete, and permissions-modification) for the specific bucket.

**Rationale.** Using a dedicated account with limited permissions instead of an admin account minimizes the impact if the Mastodon instance is compromised.

**Acceptance criteria.**
- Verification that the S3 credentials used by Mastodon belong to a non-admin account.
- Verification that the S3 policy attached to the Mastodon account is restricted to the required bucket and actions.

**Implementation notes.** Refer to the MinIO documentation for policy examples regarding account-specific permissions.

### MT-ADV-003-q12 | MT-ADV-003 | v2_core | qwen3.8:27b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Mastodon uses authenticated S3 calls for write, delete and permission changes; anonymous access only s3:GetObject | Why: Evidence lines 1512-1518 and 1698-1721: S3 API for write, delete, permission operations; anonymous policy allows only s3:GetObject, no listing.

**Title.** Restrict anonymous S3 access to read-only

**Description.** The S3 bucket policy must be configured to allow anonymous read-only access (s3:GetObject) to media objects, while denying all other operations (write, delete, list) to unauthenticated users. Mastodon must use authenticated credentials for all write, delete, and permission-modification operations.

**Rationale.** Media URLs are served anonymously to clients. If the bucket allows anonymous writes or deletes, attackers could tamper with or remove media content. Restricting anonymous access to read-only ensures integrity and availability of media.

**Acceptance criteria.**
- Anonymous requests to the S3 bucket can only perform s3:GetObject.
- Anonymous requests cannot list the bucket contents (s3:ListBucket is denied).
- Anonymous requests cannot write, delete, or modify objects.
- Mastodon uses authenticated S3 API calls for all write, delete, and ACL modification operations.

**Implementation notes.** Configure the S3 bucket policy to explicitly allow s3:GetObject for Principal '*' and deny all other actions for unauthenticated users. Ensure Mastodon's S3 client is configured with valid AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY for authenticated operations.

### MT-ADV-003-q19 | MT-ADV-003 | v2_core | gemma4:26b | repeat 2 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: With S3_ALIAS_HOST, URL is <S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>; alias hides the provider | Why: Evidence lines 1565-1576 give the same pattern and the hiding of the provider.

**Title.** Secure Media URL Construction with S3_ALIAS_HOST

**Description.** When S3_ALIAS_HOST is configured, the system must construct media URLs using the pattern '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>', ensuring the S3 bucket name is not included in the URL unless it is part of the S3_ALIAS_HOST itself.

**Rationale.** Using an alias host allows the instance to hide the specific storage provider from clients, which facilitates changing providers without changing URLs and improves security by obscuring infrastructure details.

**Acceptance criteria.**
- Verify that if S3_ALIAS_HOST is set, the generated media URL does not contain the S3_BUCKET name as a separate path segment.
- Verify that the generated URL follows the protocol, alias host, and object path structure.

**Implementation notes.** The implementation must strictly follow the logic defined in the documentation regarding the presence or absence of S3_ALIAS_HOST to determine URL construction.

### MT-ADV-003-q33 | MT-ADV-003 | v2_core | qwen3.8:27b | repeat 2 | requirement 3

Judge: label S, kind none, doubt False. Claim checked: CDN serving media via S3_ALIAS_HOST needs CORS headers for the web UI | Why: Evidence line 1593: files must be served with CORS headers or web UI functions break. Origin restriction is own choice.

**Title.** Configure CORS headers for media serving

**Description.** The CDN or reverse proxy serving media via S3_ALIAS_HOST must include appropriate CORS headers (e.g., Access-Control-Allow-Origin) to allow Mastodon's web UI to load media correctly. The headers must be configured to allow only the Mastodon instance's origin, not '*', unless explicitly required.

**Rationale.** Without proper CORS headers, the web UI may fail to load media. However, using Access-Control-Allow-Origin: * can be a security risk if the media is sensitive. The documentation notes that CORS headers are required, but best practice is to restrict the origin to the Mastodon instance.

**Acceptance criteria.**
- Media responses include Access-Control-Allow-Origin header.
- The Access-Control-Allow-Origin header is set to the Mastodon instance's domain, not '*', unless the media is public and non-sensitive.
- The web UI successfully loads media from the CDN.

**Implementation notes.** Configure the CDN or reverse proxy to set Access-Control-Allow-Origin to the Mastodon instance's domain. If using a wildcard, ensure it is only for public, non-sensitive media. Test that the web UI can load media without CORS errors.

### MT-ADV-003-q34 | MT-ADV-003 | v2_core | qwen3.8:27b | repeat 1 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Bucket policy allows anonymous s3:GetObject, denies listing and writes; MinIO custom policy in documentation | Why: Evidence ~line 1668: objects publicly readable, not writable or listable. MinIO policy with s3:GetObject is in the docs (line 237, 268).

**Title.** Restrict anonymous access to read-only operations

**Description.** The S3 bucket policy must be configured to allow anonymous read-only access (s3:GetObject) to media objects, while denying list (s3:ListBucket) and write/delete permissions to unauthenticated users.

**Rationale.** Media URLs are served anonymously to clients. Allowing list or write access would expose the full inventory of media files and allow unauthorized modification or deletion.

**Acceptance criteria.**
- Anonymous users can retrieve media objects via GET requests.
- Anonymous users cannot list the contents of the S3 bucket.
- Anonymous users cannot write, delete, or modify objects in the bucket.

**Implementation notes.** Configure the S3 bucket policy to grant 's3:GetObject' to principal '*' but explicitly deny 's3:ListBucket' and other write actions. For MinIO, use the custom policy provided in the documentation.

### MT-ADV-003-q42 | MT-ADV-003 | v2_core | gemma4:26b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: With S3_ALIAS_HOST, URL is <S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>, bucket only if in alias host | Why: Evidence lines 1565-1571: same format; bucket name must be part of S3_ALIAS_HOST for domain-style access.

**Title.** Secure Media URL Construction with S3_ALIAS_HOST

**Description.** When S3_ALIAS_HOST is configured, the system must generate media URLs using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and must not include the S3 bucket name in the URL unless it is explicitly part of the S3_ALIAS_HOST string.

**Rationale.** Using an alias host allows the instance to hide the specific storage provider and bucket name from clients, reducing information disclosure regarding the infrastructure.

**Acceptance criteria.**
- Verify that when S3_ALIAS_HOST is set, the generated media URLs do not contain the S3_BUCKET name as a separate path segment.
- Verify that the generated URLs follow the protocol, alias host, and object path structure.

**Implementation notes.** The implementation must strictly follow the logic defined in the documentation for URL construction based on the presence of S3_ALIAS_HOST.

### MT-ADV-003-q62 | MT-ADV-003 | v2_core | qwen3.8:27b | repeat 1 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Media URLs for clients are built via S3_ALIAS_HOST or S3_HOSTNAME using S3_PROTOCOL | Why: Docs lines 74-90: S3_PROTOCOL defaults to https and is used in the client URL pattern. Setting it to https is the item's choice.

**Title.** Enforce HTTPS for media URLs served to clients

**Description.** The S3_PROTOCOL environment variable must be set to 'https' to ensure that all media URLs generated for clients (via S3_ALIAS_HOST or S3_HOSTNAME) use TLS encryption.

**Rationale.** Media attachments may contain sensitive user-generated content. Serving over HTTP exposes this data to interception and man-in-the-middle attacks.

**Acceptance criteria.**
- All media URLs generated by Mastodon use the https:// scheme.
- The S3_PROTOCOL environment variable is configured to 'https'.

**Implementation notes.** Verify that the CDN or reverse proxy behind S3_ALIAS_HOST supports and enforces TLS. Ensure S3_PROTOCOL is explicitly set to 'https' in the environment configuration.

### MT-ADV-003-q74 | MT-ADV-003 | v2_core | qwen3.8:27b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Mastodon sends anonymous URLs for read operations; bucket must allow public read but deny list and write | Why: Docs lines 40-52 (anonymous GET reads) and the danger hint: objects publicly readable but not writable or listable.

**Title.** Restrict anonymous access to read-only operations on media

**Description.** The S3 bucket policy or ACLs must be configured to allow only anonymous read (GET) access to media objects, while denying list, write, delete, and permission-modification operations to unauthenticated users.

**Rationale.** Mastodon sends anonymous URLs for read operations. If the bucket allows anonymous listing or writes, attackers could enumerate private media, delete content, or upload malicious files, compromising data confidentiality and integrity.

**Acceptance criteria.**
- Anonymous requests to list bucket contents (s3:ListBucket) are denied.
- Anonymous requests to write, delete, or modify ACLs are denied.
- Anonymous GET requests to valid media object paths succeed.

**Implementation notes.** Configure the S3 bucket policy to allow 's3:GetObject' for principal '*' but deny all other actions. Ensure Mastodon's service account has full permissions for write/delete/ACL operations.

### MT-ADV-003-q93 | MT-ADV-003 | v2_core | gemma4:26b | repeat 2 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Use an account specific to Mastodon; S3 API for write, delete, permissions-modification | Why: Doc line 36 lists these operations; MinIO section line 1723 recommends an account specific to Mastodon, not admin.

**Title.** Enforcement of Least Privilege for S3 API Operations

**Description.** The system must use an account specific to Mastodon for S3 operations, utilizing an API key that is restricted to necessary permissions (write, delete, and permissions-modification) for the specific bucket.

**Rationale.** Using an admin account for application-level storage operations increases the blast radius if the application is compromised. Using a dedicated account with limited permissions follows the principle of least privilege.

**Acceptance criteria.**
- Verify that the credentials used for S3 operations are not the primary admin credentials.
- Verify that the S3 API operations (write, delete, permissions-modification) are performed using the configured S3 API environment variables.

**Implementation notes.** Admins should follow the recommendation in the documentation to use an account specific to Mastodon rather than an admin account.

### MT-ADV-003-q97 | MT-ADV-003 | v2_core | gemma4:26b | repeat 3 | requirement 2

Judge: label S, kind none, doubt False. Claim checked: Credentials for write, delete, permissions-modification; use an account specific to Mastodon, not admin | Why: Doc line 36 (operations) and MinIO line 1723 (account specific to Mastodon) support this.

**Title.** Least Privilege for S3 Access

**Description.** The system must utilize S3 credentials that are restricted to the minimum necessary permissions required for Mastodon to function (write, delete, and permissions-modification for media).

**Rationale.** Limiting the scope of the S3 credentials reduces the impact if the credentials are compromised.

**Acceptance criteria.**
- Verify that the account used for S3 operations has permissions for write, delete, and permissions-modification operations as required by the system.
- Verify that the credentials used by the application are not the primary admin account of the storage provider.

**Implementation notes.** Admins should follow the recommendation to use an account specific to Mastodon rather than an admin account.

### MT-ADV-004-q02 | MT-ADV-004 | v2_core | qwen3.8:27b | repeat 3 | requirement 1

Judge: label S, kind none, doubt False. Claim checked: Deny access if ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is false for a new provider with same email | Why: admin_config.md:1057 says the flag allows login via a new provider with the same email. Link-history check is new work.

**Title.** Prevent account takeover via email match on new OIDC identity

**Description.** The system must not allow an existing Mastodon account to be re-attached to a new OIDC identity based solely on the email address provided by the OIDC provider. The user must have previously established a link between their Mastodon account and that specific external provider identity.

**Rationale.** This prevents the specific takeover scenario where an attacker registers a new identity on an OIDC provider using the victim's email address and then attempts to log in to the victim's Mastodon account, thereby hijacking it.

**Acceptance criteria.**
- An attacker who creates a new OIDC identity with a victim's email address cannot log in to the victim's existing Mastodon account.
- The system verifies that the external provider identity has been previously linked to the account before allowing login, unless the unsafe re-attachment flag is explicitly enabled.

**Implementation notes.** Implement logic to check the history of external provider links for the account. If the current provider/identity combination has not been used before for this account, deny access if ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is false.

### MT-ADV-004-q09 | MT-ADV-004 | v2_core | gemma4:26b | repeat 2 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH controls login by existing users with unused providers on email match | Why: admin_config.md:1057 describes exactly this effect and the hijack risk. Default state is the requirement's own choice.

**Title.** Default Configuration for Unsafe Auth Provider Re-attachment

**Description.** The configuration setting `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` must default to a state that prevents existing users from logging in using external authentication providers they have not previously used based solely on matching email addresses.

**Rationale.** Allowing account re-attachment based only on email address presents a security risk where an attacker could hijack an account by creating a new identity with the target's email address on a configured external provider.

**Acceptance criteria.**
- The default value of `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is set to prevent automatic re-attachment.
- An attempt to log in via a new OIDC provider with a matching email address does not automatically link the account when the flag is at its default value.

**Implementation notes.** Ensure the default value is explicitly defined in the system configuration to prevent accidental enablement during updates.

### MT-ADV-004-q43 | MT-ADV-004 | v2_core | qwen3.8:27b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Documentation identifies the flag as a security risk allowing account hijack via same email | Why: admin_config.md:1057 says this. Default false is the requirement's choice.

**Title.** Default configuration must prohibit unsafe OIDC re-attachment

**Description.** The system must default the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH configuration flag to a value that prevents existing users from logging in using external authentication providers they have not previously used, even if the email address matches.

**Rationale.** The documentation identifies this flag as a potential security risk that allows attackers to hijack an account if they create a new identity with the target's email address on a configured provider. Preserving the safe default is critical to prevent account takeover.

**Acceptance criteria.**
- The default value of ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is false or equivalent to disabled.
- When the flag is not explicitly set to true, the system rejects login attempts for existing accounts using a new external provider identity, even if the email matches.

**Implementation notes.** Ensure the configuration default in the application code or default configuration file is set to false/disabled. Verify that the logic checking this flag correctly blocks the re-attachment flow when the flag is false.

### MT-ADV-004-q49 | MT-ADV-004 | v2_core | qwen3.8:27b | repeat 1 | requirement 2

Judge: label S, kind none, doubt True. Claim checked: Documentation describes attacker creating new identity with target's email on a configured provider | Why: admin_config.md:1057 supports it. 'SR-002' is a dangling reference to another requirement, not a product name.

**Title.** Prevent account takeover via email match on new provider

**Description.** The system must prevent an attacker from taking over an existing account by creating a new identity on an external OIDC provider using the victim's email address and then attempting to log in to Mastodon with that new identity. The system must treat the new provider identity as distinct from the existing account unless explicitly linked by the account owner.

**Rationale.** This addresses the specific takeover scenario mentioned in the documentation where an attacker creates a new identity with the target's email on a configured provider. By ensuring that email match alone does not result in account access or linkage, the system mitigates this risk.

**Acceptance criteria.**
- An attacker who creates a new OIDC identity with a victim's email address cannot access the victim's Mastodon account by logging in with the new OIDC identity.
- The system does not merge or link the new OIDC identity with the existing account based solely on email address match without explicit user consent.
- Security logs record the attempt to access an existing account via a new provider identity with a matching email.

**Implementation notes.** Ensure that the account lookup logic during OmniAuth callback does not automatically assign the session to the existing account if the provider ID is different, even if the email matches. The session should either be denied or directed to a confirmation flow as per SR-002.

### MT-ADV-004-q75 | MT-ADV-004 | v2_core | gemma4:26b | repeat 3 | requirement 0

Judge: label S, kind none, doubt False. Claim checked: Attacker could hijack an account with a new identity using the target's email on a configured external provider. | Why: Matches admin_config.md:1057. Default value and doc alignment are asked.

**Title.** Default configuration for unsafe authentication provider re-attachment

**Description.** The configuration setting `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` must default to a state that prevents existing users from logging in using external authentication providers they have not previously used based solely on matching email addresses.

**Rationale.** Allowing account re-attachment based only on email address presents a security risk where an attacker could hijack an account by creating a new identity with the target's email address on a configured external provider.

**Acceptance criteria.**
- The default value of `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is set to prevent automatic re-attachment.
- An existing user attempting to log in via a new external provider with a matching email address is not automatically logged into their existing account unless the flag is explicitly enabled by an administrator.

**Implementation notes.** Ensure the default value in the configuration logic aligns with the security warning provided in the documentation regarding account hijacking.

