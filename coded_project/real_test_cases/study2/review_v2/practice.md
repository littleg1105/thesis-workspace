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

