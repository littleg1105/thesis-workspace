# Practice items for the names (not in the sample)

Use these three items to test `names_rules.md` before you start. They are not scored. Write your three letters, each with one line of reason, in the file `practice_labels.txt`.


---

## Practice story 1: BW-S2-005. Rotate an organization API key used for machine-to-machine access

**Project.** bitwarden

**Story.** As a backend developer, I want to implement rotation of an organization's API key that automation uses for machine-to-machine access, following the server's architectural conventions, so that a compromised key can be replaced without affecting user logins.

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

| Name | Kind | Where the search found it | Was it in the prompt? |
|---|---|---|---|
| `CustomTokenRequestValidator` | name of the product | fact sheet (the documentation gives this name) | no |
| `client_credentials` | standard name | fact sheet | no |
| `client_id` | standard name | fact sheet | no |
| `client_secret` | standard name | fact sheet | no |


---

## Practice story 2: BW-S2-001. Handle second-factor login and remembered devices in a new client

**Project.** bitwarden

**Story.** As a developer of a new Bitwarden client, I want the login flow to handle accounts that require a second factor, including letting users skip it on a device they chose to remember, so that users with two-factor authentication enabled can log in through our client.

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

| Name | Kind | Where the search found it | Was it in the prompt? |
|---|---|---|---|
| `REALM_UNDERSCORE_KEY` | name of the product | fact sheet (the documentation gives this name) | no |
| `view-events` | name of the product | repository only | no |

