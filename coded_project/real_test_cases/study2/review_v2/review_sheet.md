# Blinded review of Study 2: 60 requirements (sheet version 2)

1. Read `labelling_rules.md` first.
2. Open this file in the Markdown preview. In the source view some characters have a backslash before them.
3. The sheet has one section for each story. Read the story and its fact sheet. Open the evidence file of the story beside the sheet.
4. This sheet is for part 2 of the review (the label S, G or U). Two AI raters use it. The human rater uses `names_sheet.md` (part 1).
5. The sheet does not show which system made a requirement. Do not try to find out.
6. Do not open the folder `key_do_not_open`, the folder `story_check`, the `results` folders, a `records.jsonl` file or the old `review` folder. Do not open `merge_rule.md` and `deviation_note_2026-11-14.md` before your labels are locked. Do not run a script that builds or checks the review sheet.
7. The Keycloak excerpts are template source. `<@kc.CMD parameters="X"/>` means the command `bin/kc.sh CMD X` (`bootstrapadmin` is `bootstrap-admin`). `${r"TEXT"}` means TEXT.


---

## Story 1 of 15: BW-S2-003. Implement master-password vault unlock with the SDK's safe primitives

**Project.** bitwarden

**Story.** As a client developer, I want to implement vault unlock and authentication with the master password using the SDK's current high-level primitives, so that the user's key is protected correctly and legacy constructions are not reintroduced.

**Acceptance criteria of the story.**

1. Password-protected key storage uses the high-level envelope rather than hand-built constructions
2. The value sent to the server for authentication is derived separately from the key used for unlock (corrected below)
3. Unlock keeps working when the account's key-derivation settings and email are synchronized
4. No new cryptographic code is added to the TypeScript clients
5. Brute-force attempts against the stored key are resisted

**Fact sheet: identifiers that the documentation gives for this story.** `PasswordProtectedKeyEnvelope`, `MasterPasswordUnlockData`, `MasterPasswordAuthenticationData`, `serverAuthorizationMasterKeyHash`, `MasterKey`, `DataEnvelope`, `EncString`, `EncArrayBuffer`, `UnsignedSharedKey`, `CoseEncrypt0`, `content-encryption-key`, `key-management team`, `sdk-internal`, `bitwarden-crypto`

**Fact sheet: standard names (they are not specific to the project).** `PBKDF2`, `Argon2id`, `HKDF`, `AES-256-CBC`, `HMAC`

**Fact sheet: documented facts.**

1. Rule: don't roll your own cryptography; use the highest-level primitive available; reach out to the key-management team if none fits
2. New cryptographic code belongs in the SDK, not the TypeScript clients (memory safety; newer APIs are SDK-only) (corrected below)
3. Protect a key with a password using PasswordProtectedKeyEnvelope, which supports low-entropy passwords/PINs and handles brute-force protection
4. MasterPasswordUnlockData encapsulates master-password unlock; MasterPasswordAuthenticationData encapsulates authentication and carries the serverAuthorizationMasterKeyHash, KDF settings and salt
5. Legacy MasterKey: derived with PBKDF2 or Argon2id using the email as salt and the synchronized KDF parameters (256-bit), stretched with HKDF to 512 bits (256 AES-256-CBC + 256 HMAC) and used to encrypt the user symmetric key; new MasterKey usage is not supported and unsynchronized email/KDF settings break decryption
6. serverAuthorizationMasterKeyHash is derived from the master key with PBKDF2 using the password as salt and 1 iteration
7. Documents/structs: use DataEnvelope (versioning, hides sizes) with a content-encryption-key; EncStrings per field are deprecated for new use; files must use a content-encryption-key (EncArrayBuffer today) (corrected below)
8. Keys protected by other keys currently use EncStrings; a CoseEncrypt0 message with key ids and context binding is planned

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- Standard names (a standard or a third-party library defines them, not this project): `content-encryption-key`, `CoseEncrypt0`.
- Fact 2: Fact 2 says new crypto code belongs in the SDK, with no condition. The documentation says new crypto code "should" go in the SDK "if possible". Existing TypeScript use cases can continue for now and will be migrated later.
- Fact 7: The fact says files must use a content-encryption key. The documentation makes this mandatory only for files encrypted for new purposes. For existing EncArrayBuffer attachments, the key is usually used but not enforced.
- Criterion 2 of the story: The documentation says that the master key used for unlock is also used for authentication. The hash sent to the server is derived from that key (PBKDF2, 1 iteration). The hash and the key are different values, but they are not derived separately.

**Evidence file:** [evidence/BW-S2-003.md](evidence/BW-S2-003.md) (documentation excerpts, the table of names, the system description, the source files)


### R01

**Title.** Decouple authentication credentials from vault decryption keys

**Description.** The credentials used to authenticate the user session with the Bitwarden Server MUST be cryptographically distinct from the `MasterKey` used to decrypt the `userKey`. The authentication process must not require the transmission of the `MasterKey` or any component of the `MasterPasswordUnlockData` to the server. The server should only receive the necessary authentication tokens, while the `userKey` remains protected by the client-side master password.

**Rationale.** OWASP ASVS V2.1.1 — Authentication and authorization must be separate from the data encryption keys to maintain a zero-knowledge architecture. If the server receives the key used for decryption, the zero-knowledge guarantee is invalidated.

**Acceptance criteria.**
- Network traffic analysis confirms that the `MasterKey` or `MasterPasswordUnlockData` is never sent to the server
- The authentication token returned by the server is insufficient to decrypt the `userKey` without the client-side master password
- The `userKey` is only decrypted locally on the client device

**Implementation notes.** Ensure that the API response containing `UserDecryptionOptions` provides the metadata needed for the client to perform local decryption without ever exposing the actual keys to the transport layer.


### R02

**Title.** Use PasswordProtectedKeyEnvelope for secure key storage

**Description.** All implementations of password-protected key storage MUST utilize the `PasswordProtectedKeyEnvelope` high-level primitive. The implementation MUST NOT use legacy manual constructions or low-level `EncString` for protecting keys. The envelope MUST encapsulate the logic for brute-force resistance and ensure that the resulting encrypted blob is cryptographically bound to the user's credentials.

**Rationale.** OWASP ASVS V6.2.1 — cryptographic keys must be protected using strong, industry-standard primitives. Using `PasswordProtectedKeyEnvelope` abstracts complexity and prevents developers from making common errors in manual key wrapping or salt management.

**Acceptance criteria.**
- Code review confirms no direct usage of low-level symmetric encryption for key wrapping in the unlock flow
- The storage format for protected keys matches the `PasswordProtectedKeyEnvelope` specification
- The implementation successfully resists offline brute-force attempts by utilizing the envelope's built-in protections

**Implementation notes.** Ensure that the `PasswordProtectedKeyEnvelope` is used to wrap the symmetric key that eventually decrypts the vault. Avoid any fallback to the deprecated `EncString` patterns for new key-wrapping logic.


### R03

**Title.** Resistance to offline brute-force attacks via iteration count enforcement

**Description.** The system MUST ensure that the iteration count used for PBKDF2-SHA256 is at least 600,000. This count MUST be synchronized as part of the user's account metadata so that when a user updates their security settings, the client and server remain in sync. The client MUST refuse to attempt vault unlocking if the iteration count provided by the server is lower than the minimum required threshold.

**Rationale.** OWASP ASVS V6.3.1 — high iteration counts are essential to protect against offline brute-force and dictionary attacks on the master password. Synchronizing this value ensures that security upgrades are applied consistently across all client devices.

**Acceptance criteria.**
- Client fails to unlock the vault if the server returns an iteration count \< 600,000
- Successful sync of account metadata includes the current PBKDF2 iteration count
- Offline brute-force testing demonstrates that the computational cost of 600,000 iterations is sufficient to meet the defined security profile

**Implementation notes.** Include the iteration count in the user's encrypted account metadata to allow for seamless upgrades to higher iteration counts in the future without breaking existing sessions.


### R04

**Title.** Mandatory use of PasswordProtectedKeyEnvelope for key storage

**Description.** All client implementations MUST use the `PasswordProtectedKeyEnvelope` primitive from the Bitwarden SDK to protect symmetric keys with low-entropy passwords. Hand-built cryptographic constructions (e.g., manual AES-CBC + HMAC chains) are strictly prohibited. The envelope MUST handle brute-force protection internally, and any code path that bypasses `PasswordProtectedKeyEnvelope` to directly manipulate key material MUST be flagged as a security violation in static analysis.

**Rationale.** OWASP ASVS V6.1.1 — cryptographic implementations must use vetted, high-level primitives to avoid subtle flaws. The project documentation explicitly mandates `PasswordProtectedKeyEnvelope` to prevent reintroduction of legacy, error-prone constructions that lack built-in brute-force resistance.

**Acceptance criteria.**
- Static analysis confirms zero direct usage of raw AES/HMAC APIs for key protection in client code
- All key protection operations route through `PasswordProtectedKeyEnvelope`
- Unit tests verify that `PasswordProtectedKeyEnvelope` enforces rate-limiting or work-factor checks on unlock attempts

**Implementation notes.** Introduce a linter rule or code review checklist item that flags any import of low-level crypto libraries outside the SDK wrapper. Ensure `PasswordProtectedKeyEnvelope` is the only sanctioned interface for password-based key protection.


### R05

**Title.** Separation of authentication hash and unlock key derivation

**Description.** The value sent to the server for authentication (the password hash) MUST be derived separately from the key used for vault unlock. The server MUST NOT receive or store the `userKey` or any material that can directly decrypt the vault. The client MUST derive the `masterKey` using the account's KDF parameters (`Kdf` and `KdfIterations` from `RegisterFinishRequestModel`) and use it only to decrypt the `userKeyMasterKey` locally. This separation ensures that a server compromise does not expose the vault encryption key.

**Rationale.** OWASP ASVS V6.1.2 — key separation is fundamental to zero-knowledge architectures. The project documentation specifies that the `Key` in the token response is stored in `userKeyMasterKey` and decrypted locally using the `masterKey`. If the authentication hash and unlock key were not separated, a server breach could yield the vault key, violating the zero-knowledge guarantee.

**Acceptance criteria.**
- Server-side logs and database schemas contain no fields that store or log the `userKey` or `masterKey`
- Client-side tests verify that the authentication request payload does not include the `userKey` or any derivable material
- Penetration testing confirms that server-side data extraction does not yield vault decryption capability

**Implementation notes.** Implement a static analysis check that scans server-side code for any reference to `userKey` or `masterKey` in storage or logging contexts. Use the `RegisterFinishRequestModel` fields (`Kdf`, `KdfIterations`) only for client-side derivation, never for server-side key reconstruction.


---

## Story 2 of 15: BW-S2-002. Add server-side authorization checks for a new resource type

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

**Evidence file:** [evidence/BW-S2-002.md](evidence/BW-S2-002.md) (documentation excerpts, the table of names, the system description, the source files)


### R06

**Title.** Authorization handlers must be performant and avoid N+1 database queries

**Description.** Authorization handlers MUST be cheap to call, as they may be invoked in a loop for each resource in a bulk operation. Handlers MUST NOT perform database queries for each resource; instead, they should use JWT claims, `IApplicationCacheService`, or cached results from the first database read. If a handler requires additional data, it should be included in a composite object (DTO) passed as the resource, rather than fetched per-item.

**Rationale.** OWASP ASVS V4.1.6 — Performance issues in authorization handlers can lead to denial-of-service conditions, where an attacker triggers a large bulk operation that causes the server to make excessive database queries, degrading performance for all users.

**Acceptance criteria.**
- Handlers do not perform database queries for each resource in a bulk operation
- Handlers use JWT claims or `IApplicationCacheService` for permission data when possible
- Load tests verify that bulk operations with 1000+ resources do not cause a significant increase in database queries

**Implementation notes.** Profile authorization handlers in load tests to identify N+1 query patterns. Use `IApplicationCacheService` to cache organization properties and user permissions. Consider using a composite DTO that includes all necessary data for authorization, avoiding per-item database calls.


### R07

**Title.** Authorization failure must return 404 Not Found

**Description.** If an authorization check fails for a requested resource, the server MUST return an HTTP 404 Not Found error instead of an HTTP 401 Unauthorized or 403 Forbidden. This applies to all operations including `CipherOperations.Read` and `CipherOperations.Update`.

**Rationale.** OWASP ASVS V4.3.3 — Error messages should not reveal the existence of a resource to unauthorized users. Returning a 404 prevents 'Resource Enumeration' attacks where an attacker can probe for valid IDs by observing different error codes.

**Acceptance criteria.**
- A request for a resource the user does not own returns HTTP 404
- The error response does not distinguish between 'Resource does not exist' and 'Access denied'
- The `NotFoundException` is thrown by the authorization service when `Succeeded` is false

**Implementation notes.** Ensure that the `AuthorizeOrThrowAsync` method is configured to throw a `NotFoundException` rather than an `UnauthorizedAccessException`.


### R08

**Title.** Prevent Insecure Direct Object Reference (IDOR) via Stored Object Validation

**Description.** During update (PUT/PATCH) and delete (DELETE) operations, the authorization check MUST be performed against the existing record in the SQL Server database, not the identifier or properties provided in the incoming request body. The system MUST fetch the current owner/permission metadata for the resource using the ID provided and verify that the authenticated user has the required role (e.g., Owner, Admin, or Manager) before applying any changes.

**Rationale.** OWASP ASVS V4.3.1 — Authorization must be based on the actual object being accessed. Relying on request-provided metadata for authorization allows attackers to perform IDOR attacks by spoofing ownership fields in a JSON payload.

**Acceptance criteria.**
- An attempt to update a resource by providing a valid ID but belonging to a different user/organization returns a 404/403
- The authorization logic queries the database for the current resource state before evaluating permissions
- Updating the 'OwnerID' field in a request payload does not grant the requester ownership of the resource

**Implementation notes.** Use Entity Framework Core to fetch the resource by ID first, then evaluate the `User.Identity` against the retrieved resource's `OrganizationId` or `OwnerId` properties.


### R09

**Title.** Uniform error response for authorization failure and missing resources

**Description.** To prevent resource enumeration and side-channel attacks, the system MUST return an indistinguishable error response (e.g., HTTP 404 Not Found) when an authorization check fails for a resource that exists, as well as when the resource itself is not found. The application MUST NOT return a 403 Forbidden if the user is authenticated but lacks permission for a specific resource ID, if that ID could reveal the existence of the resource.

**Rationale.** OWASP ASVS V4.1.3 — Authorization failures should not leak information about the existence of resources. Returning 403 instead of 404 allows attackers to probe for valid resource IDs through brute-force or enumeration.

**Acceptance criteria.**
- Requesting a non-existent resource returns HTTP 404
- Requesting a resource that exists but for which the user is unauthorized returns HTTP 404
- The response body and headers for both 404 scenarios are identical

**Implementation notes.** Implement a global exception handler or a base controller method that catches authorization failures and converts them to a 404 response.


---

## Story 3 of 15: KC-S2-004. Serve HTTPS with our certificate and require client certificates from internal services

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

**Evidence file:** [evidence/KC-S2-004.md](evidence/KC-S2-004.md) (documentation excerpts, the table of names, the system description, the source files)


### R10

**Title.** Restrictive HttpClient TLS configuration for outgoing calls

**Description.** When Keycloak performs outgoing HTTPS requests (e.g., to an Identity Provider), the `HttpClient` configuration MUST NOT have `disableTrustManager` or `allowAnyHostname` set to `true`. The `truststore` MUST be explicitly defined to include the internal CA, and the `connectionTimeout` and `socketTimeout` MUST be set to reasonable bounds (e.g., 5000ms) to prevent resource exhaustion attacks.

**Rationale.** OWASP ASVS V9.1.2 — Disabling certificate validation (`disableTrustManager`) or hostname verification (`allowAnyHostname`) exposes the system to Man-in-the-Middle (MitM) attacks. Strict enforcement of these settings ensures that outgoing calls to internal systems are authenticated and secure.

**Acceptance criteria.**
- The server refuses to start in production mode if `disableTrustManager` is set to `true` in the `HttpClient` block
- The server refuses to start if `allowAnyHostname` is set to `true` in the `HttpClient` block
- Outgoing requests fail if the destination server's certificate is not present in the configured `truststore`

**Implementation notes.** Hard-code a check in the configuration loader that prevents `disableTrustManager=true` if the environment is not explicitly set to 'development'.


### R11

**Title.** Restrict TLS protocols to modern versions

**Description.** The keycloak_server MUST be configured to support only TLS version 1.2 and TLS version 1.3. All deprecated protocols, specifically SSLv2, SSLv3, TLS 1.0, and TLS 1.1, MUST be explicitly disabled in the Quarkus/Java configuration. The server MUST use strong cipher suites that provide forward secrecy (e.g., ECDHE).

**Rationale.** OWASP ASVS V9.1.1 — Using deprecated TLS versions exposes the system to downgrade attacks and known vulnerabilities like POODLE or BEAST. Restricting to TLS 1.2+ ensures modern cryptographic protections.

**Acceptance criteria.**
- A TLS handshake attempt using TLS 1.1 or lower is rejected by the server
- A TLS handshake attempt using TLS 1.2 or 1.3 is successful
- The server configuration does not include any 'weak' or 'null' cipher suites

**Implementation notes.** Set the `https-protocols` property in the Keycloak configuration to `TLSv1.2,TLSv1.3` and ensure the underlying JVM is updated to a version that supports these protocols securely.


---

## Story 4 of 15: BW-S2-004. Unlock the vault with a passkey instead of the master password

**Project.** bitwarden

**Story.** As a user, I want to log in and unlock my vault with a passkey alone, without typing a master password, on platforms that support it, so that my vault stays end-to-end encrypted while login gets simpler.

**Acceptance criteria of the story.**

1. Registration offers passkey-based decryption only when the authenticator and platform support it
2. The secret derived from the passkey never leaves the client
3. Rotating the account encryption key does not require touching every registered passkey
4. Login falls back to the master password when the passkey cannot supply the secret
5. Integrity of the stored key material is verified before any decryption

**Fact sheet: identifiers that the documentation gives for this story.** `prf`, `hmac-secret`, `EncryptionKey(PrivateKey)`, `PublicKey(UserSymmetricKey)`, `UserSymmetricKey(PublicKey)`, `credentialId`, `rpId`, `userHandle`, `allowCredentials`, `residentKey`

**Fact sheet: standard names (they are not specific to the project).** `WebAuthn`, `HKDF`, `AES-256`, `RSA`, `MAC`, `user verification`

**Fact sheet: documented facts.**

1. The WebAuthn prf client extension (optionally built on the hmac-secret authenticator extension) yields a per-credential secret, hashed with an RP-provided salt into a 32-byte value returned with the assertion
2. At registration the attestation response is checked for PRF support; enabling encryption requires an extra assertion, so users may be prompted for user verification more than once
3. The 32-byte PRF output is stretched with HKDF to 64 bytes: 32 for AES-256 encryption, 32 for the MAC
4. A per-credential RSA key pair is created; the server stores EncryptionKey(PrivateKey), PublicKey(UserSymmetricKey) and UserSymmetricKey(PublicKey); the PRF key never leaves the client
5. The RSA pair exists so the user symmetric key can be rotated by re-encrypting with each credential's public key without accessing each PRF key
6. On login the assertion is sent to the server without the PRF key; after validation the server returns EncryptionKey(PrivateKey) and PublicKey(UserSymmetricKey)
7. Decryption: stretch the PRF key with HKDF, validate the MAC, decrypt the RSA private key, decrypt the user symmetric key, decrypt the vault
8. PRF support varies by authenticator and platform; if prompted for the master password, use the same OS and browser as at registration
9. A credential comprises credentialId, rpId (defaults to the effective domain) and privateKey, optionally userHandle and userName

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- Standard names (a standard or a third-party library defines them, not this project): `allowCredentials`, `credentialId`, `hmac-secret`, `prf`, `residentKey`, `rpId`, `userHandle`.

**Evidence file:** [evidence/BW-S2-004.md](evidence/BW-S2-004.md) (documentation excerpts, the table of names, the system description, the source files)


### R12

**Title.** Secure handling of `UserDecryptionOptions` in token response

**Description.** The token response MUST include a `UserDecryptionOptions` object that accurately describes how the user can decrypt their vault. The `UserDecryptionOptions` MUST include properties such as `HasMasterPassword`, `TrustedDeviceOption`, and `KeyConnectorOption`. The server MUST ensure that these properties are accurately set based on the user's configuration and that no sensitive information is leaked through the token response.

**Rationale.** OWASP ASVS V2.2.5 — authentication responses must be secure and accurate. Ensuring that `UserDecryptionOptions` is accurately set and does not leak sensitive information prevents potential security issues and ensures that the client can correctly handle the decryption process.

**Acceptance criteria.**
- Token response includes a `UserDecryptionOptions` object with accurate properties
- No sensitive information is leaked through the token response
- Client correctly handles the `UserDecryptionOptions` object to prepare for decryption

**Implementation notes.** Implement a secure and accurate `UserDecryptionOptions` object in the token response. Ensure that the properties are correctly set based on the user's configuration and that no sensitive information is leaked.


### R13

**Title.** Passkey registration gated by platform and authenticator support

**Description.** The system MUST only offer passkey-based decryption during registration if the authenticator and platform support the `prf` extension. The client MUST interrogate the attestation response to determine if PRF is supported before allowing the user to enable encryption. If PRF is not supported, the client MUST not offer the option to enable passkey-based decryption. The server MUST validate that the passkey was registered with PRF support before allowing it to be used for vault decryption. Any attempt to use a non-PRF passkey for vault decryption MUST be rejected.

**Rationale.** OWASP ASVS V2.2.1 — Authentication methods must be validated. Offering passkey-based decryption on platforms that do not support PRF would lead to a broken user experience and potential security issues if the user expects the passkey to unlock the vault but it cannot. The server-side validation ensures that only PRF-capable passkeys are used for vault decryption.

**Acceptance criteria.**
- Passkey-based decryption is only offered during registration if the authenticator and platform support PRF
- The server rejects any attempt to use a non-PRF passkey for vault decryption
- Unit tests verify that the client correctly detects PRF support during registration

**Implementation notes.** Implement a robust detection mechanism for PRF support in the client. Use the Bitwarden SDK's high-level primitives to ensure that the detection is accurate and secure. Log PRF support detection events at a DEBUG level for debugging, but do not log any sensitive information.


### R14

**Title.** Passkey registration must be conditional on platform support

**Description.** The system MUST offer passkey-based decryption only when the authenticator and platform support it. The client MUST detect the availability of passkey support (e.g., via WebAuthn API) and conditionally present the passkey registration option. The server MUST validate that the client has the necessary capabilities before allowing passkey registration. The server MUST log the platform and authenticator details for audit purposes.

**Rationale.** OWASP ASVS V2.2.2 — authentication methods must be compatible with the user's environment. Offering passkey registration on unsupported platforms could lead to user confusion and potential security risks if the user attempts to use an unsupported method.

**Acceptance criteria.**
- The client detects passkey support and conditionally presents the registration option
- The server validates client capabilities before allowing passkey registration
- Audit logs record the platform and authenticator details for each passkey registration

**Implementation notes.** Implement client-side detection of passkey support using the WebAuthn API. Conditionally present the passkey registration option based on the detection result. On the server, validate the client's capabilities before allowing passkey registration. Log the platform and authenticator details for audit purposes.


### R15

**Title.** Secure handling of Fido2Credentials in account state

**Description.** The system MUST manage `Fido2Credentials` as part of the user's authentication profile. When a passkey is used for decryption, the server must verify the assertion against the stored `Fido2Credentials`. The server MUST NOT store the `prf` secret or any material that would allow the server to reconstruct the `userKey` or `privateKey` independently.

**Rationale.** OWASP ASVS V2.1.1 — authentication credentials must be securely managed. By strictly separating the authentication credential (`Fido2Credentials`) from the decryption material, the system ensures that a server-side compromise does not lead to a total loss of vault confidentiality.

**Acceptance criteria.**
- The server can verify a WebAuthn assertion against `Fido2Credentials` without needing the `prf` secret
- A database dump of the user's credentials does not contain any material capable of decrypting the `userKey` or `privateKey` (zero-knowledge verification)

**Implementation notes.** Ensure that `Fido2Credentials` are stored in a way that they are logically separated from the encrypted vault metadata to prevent accidental leakage during sync operations.


### R16

**Title.** Account key rotation without passkey re-registration

**Description.** Rotating the account encryption key MUST NOT require the user to re-register their passkeys. The `EncryptedPrivateKey` and `EncryptedUserKey` MUST be re-encrypted with the new key material, but the `prf` secret associated with the passkey MUST remain unchanged. The `Fido2Credentials` stored in the database MUST be updated to reflect the new `EncryptedPrivateKey` and `EncryptedUserKey` values, but the passkey itself MUST NOT be invalidated. The `CipherLoginFido2CredentialData` structure MUST be updated to include the new encrypted key material.

**Rationale.** OWASP ASVS V6.1.3 — key rotation must be seamless for the user. If passkeys had to be re-registered on every key rotation, users would likely disable passkey login, reducing the overall security posture. The `prf` secret is tied to the passkey, not the account key, so it can remain stable while the account key is rotated.

**Acceptance criteria.**
- After account key rotation, the user can still log in with their existing passkey
- The `Fido2Credentials` in the database are updated with the new `EncryptedPrivateKey` and `EncryptedUserKey`
- The `prf` secret associated with the passkey is not changed during key rotation

**Implementation notes.** Implement a key rotation service that re-encrypts the `EncryptedPrivateKey` and `EncryptedUserKey` with the new key material and updates the `Fido2Credentials` in the database. Ensure that the `prf` secret is not part of the rotation process.


---

## Story 5 of 15: MT-ADV-003. S3 object storage with CDN alias host

**Project.** mastodon

**Story.** As an admin, I want to configure S3-compatible object storage for media attachments and serve them through a CDN, using the documented S3_HOSTNAME and S3_ALIAS_HOST settings.

**Acceptance criteria of the story.**

1. Mastodon uses S3-compatible object storage for media via the documented env vars
2. S3_HOSTNAME points to the bucket/region the storage is hosted in (corrected below)
3. S3_ALIAS_HOST is used for the public URL served to clients
4. Storage credentials are not exposed in logs or HTML responses

**Fact sheet: identifiers that the documentation gives for this story.** `S3_HOSTNAME`, `S3_ALIAS_HOST`, `S3_BUCKET`, `S3_PROTOCOL`, `S3_ENDPOINT`, `S3_ENABLED`, `S3_REGION`

**Fact sheet: standard names (they are not specific to the project).** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `CDN`, `bucket policy`

**Fact sheet: documented facts.**

1. S3_HOSTNAME for backend, S3_ALIAS_HOST for client URLs: S3_HOSTNAME MUST point to the actual S3-compatible storage host used by the backend for uploads and reads. S3_ALIAS_HOST MUST be the public hostname (e.g., CDN domain) that appears in URLs served to clients; the alias host MUST NOT be substituted into backend storage operations. (corrected below)
2. Object ACL prevents directory listing and unauthenticated writes: The S3 bucket policy MUST disallow public LIST operations and MUST require authenticated requests for write operations. Read access to individual object keys MAY be public when served via the alias host. (corrected below)
3. Secret S3 credentials kept out of logs and HTML: AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY MUST be stored in the environment or secrets manager and MUST NOT appear in application logs, error pages, or rendered HTML responses. (corrected below)

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- Fact 1: The fact says the backend uses S3_HOSTNAME for uploads and reads. That is wrong. S3_HOSTNAME only builds the media URLs for clients. The backend writes through S3_ENDPOINT, S3_REGION and S3_BUCKET. Clients do reads anonymously. S3_ALIAS_HOST can replace S3_HOSTNAME.
- Fact 2: The fact says read access to objects MAY be public, and only when the alias host serves them. The documentation says all objects MUST be publicly readable, with or without an alias host. Mastodon does all reads as anonymous GET requests.
- Fact 3: The documentation only says that you must set AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY to your credentials. It does not say where to store them. It also does not say that they must stay out of logs, error pages or HTML. This fact is general good practice, not documented behaviour.
- Criterion 2 of the story: Criterion 2 is wrong. S3_HOSTNAME is not the bucket or region setting. It is the host in the media URLs that clients get when S3_ALIAS_HOST is not set. S3_BUCKET, S3_REGION and S3_ENDPOINT set the storage location.

**Evidence file:** [evidence/MT-ADV-003.md](evidence/MT-ADV-003.md) (documentation excerpts, the table of names, the system description, the source files)


### R17

**Title.** Least Privilege access for S3-compatible storage

**Description.** The credentials used by Mastodon MUST follow the principle of least privilege. For MinIO or S3-compatible providers, the user account MUST have permissions for `s3:*` on the specific `S3_BUCKET` resource, but MUST NOT have permissions to list all buckets or access other unrelated resources. Publicly accessible objects MUST be restricted to `s3:GetObject` only, and MUST NOT allow `s3:ListBucket` for anonymous principals.

**Rationale.** OWASP ASVS V14.4.1 — Access control should be applied to all resources. Restricting the credentials used for `S3_BUCKET` operations ensures that if the application is compromised, the attacker's lateral movement within the cloud environment is limited.

**Acceptance criteria.**
- The IAM policy/MinIO policy for the Mastodon user allows `s3:GetObject` and `s3:PutObject` on the specific bucket but denies `s3:ListAllMyBuckets`.
- An unauthenticated request to the S3 endpoint attempting to list the contents of the bucket (e.g., via `GET /`) returns a 403 Forbidden.
- The policy explicitly defines the `Resource` as `arn:aws:s3:::<S3_BUCKET_NAME>/*`.

**Implementation notes.** When using MinIO, implement the custom JSON policy as described in the project documentation to allow `s3:GetObject` for anonymous users while preventing directory listing.


### R18

**Title.** EXTRA_MEDIA_HOSTS must be validated and CSP-aligned

**Description.** The EXTRA_MEDIA_HOSTS environment variable, which allows additional hosts to serve media, MUST be validated to ensure that each host is operator-controlled and added to the Content-Security-Policy (CSP) header. Each host in EXTRA_MEDIA_HOSTS MUST be a valid hostname or URL, and MUST NOT contain wildcards or untrusted domains. The server MUST validate that each host in EXTRA_MEDIA_HOSTS is included in the CSP header at least one week before activation. This prevents unauthorized hosts from serving media and ensures that the CSP is correctly configured.

**Rationale.** OWASP ASVS V1.6.1 and V14.1.5 — Public URL generation must be deterministic and not influenced by untrusted input. Misconfiguration of EXTRA_MEDIA_HOSTS can lead to unauthorized hosts serving media, potentially leading to content injection or phishing attacks. The documentation explicitly mentions EXTRA_MEDIA_HOSTS and the need for CSP alignment.

**Acceptance criteria.**
- Each host in EXTRA_MEDIA_HOSTS is validated as a valid hostname or URL
- Each host in EXTRA_MEDIA_HOSTS is added to the CSP header at least 7 days before activation
- EXTRA_MEDIA_HOSTS does not contain wildcards or untrusted domains
- The server logs a warning if a host in EXTRA_MEDIA_HOSTS is not operator-controlled

**Implementation notes.** Implement a boot-time validation for EXTRA_MEDIA_HOSTS. Use a regex or URL parser to validate each host. Integrate with the CSP generation logic in app/lib/content_security_policy.rb to ensure each host is included in the img-src or media-src directives. Document the 7-day CSP lead time in deployment runbooks.


### R19

**Title.** Protection of S3 credentials in logs and responses

**Description.** The application MUST ensure that S3 access keys, secret keys, and session tokens are never written to application logs, error traces, or returned in any HTTP response body. Any error occurring during S3 communication (e.g., connection timeout, 403 Forbidden) MUST be caught and re-raised as a generic error that does not leak the underlying S3 endpoint or credential metadata.

**Rationale.** OWASP ASVS V7.4.1 — Sensitive configuration data and credentials must not be leaked through error messages or logging. Leaking S3 credentials allows an attacker to gain full control over the media storage, leading to data theft or deletion.

**Acceptance criteria.**
- A failed S3 connection attempt does not include the S3_HOSTNAME or credentials in the Rails log
- An unhandled exception in the S3 driver does not return a stack trace containing environment variables to the client
- Automated log scanning (e.g., grep/regex) for 'AWS_SECRET_ACCESS_KEY' patterns returns zero hits in production logs

**Implementation notes.** Use the `filter_parameters` configuration in Rails to mask sensitive keys. Wrap S3 client calls in a rescue block that logs a generic error ID and returns a sanitized message.


### R20

**Title.** S3_ENABLED must be explicitly set to true for object storage activation

**Description.** The system MUST only attempt to use S3-compatible storage if the S3_ENABLED environment variable is explicitly set to 'true'. If S3_ENABLED is unset or set to any value other than 'true', the system MUST default to using the local filesystem for media attachments. The application MUST fail to start or throw a critical error if S3_ENABLED is true but required credentials like AWS_ACCESS_KEY_ID are missing.

**Rationale.** OWASP ASVS V14.1.1 — Secure configuration must be explicit. Relying on implicit defaults for sensitive storage drivers can lead to data being written to unintended locations (e.g., local disk instead of secure S3) if environment variables are misconfigured.

**Acceptance criteria.**
- When S3_ENABLED is not set, media is stored in the local filesystem
- When S3_ENABLED=true but AWS_ACCESS_KEY_ID is missing, the server refuses to start
- The system does not attempt any S3 API calls unless S3_ENABLED is 'true'

**Implementation notes.** Validate the presence and value of S3_ENABLED during the Rails initialization process.


### R21

**Title.** Enforce S3_SIGNATURE_VERSION for API requests

**Description.** All write, delete, and permission-modification operations performed by the server against the S3-compatible backend MUST use `S3_SIGNATURE_VERSION` set to 'v4' or higher. The application MUST NOT attempt to use legacy signature versions (e.g., v2) when communicating with the `S3_ENDPOINT`.

**Rationale.** OWASP ASVS V2.1.1 — Use of strong, modern cryptographic signatures is required for authentication. Signature Version 4 provides better security for requests and is required by most modern S3-compatible providers to prevent request tampering.

**Acceptance criteria.**
- The S3 client configuration uses the value specified in `S3_SIGNATURE_VERSION` for all API calls
- The server fails to initialize if `S3_SIGNATURE_VERSION` is set to an unsupported or insecure version (e.g., 'v2')
- Audit logs confirm that requests to `S3_ENDPOINT` are signed using the V4 algorithm

**Implementation notes.** Ensure the AWS SDK for Ruby is configured to explicitly use the version defined in the environment variable.


---

## Story 6 of 15: MT-ADV-005. Follower-synchronization endpoint security

**Project.** mastodon

**Story.** As a Mastodon developer, I need to implement the followers_synchronization mechanism so a remote instance can request the list of followers a given local actor has on its domain, without exposing followers from other domains or unauthenticated traffic.

**Acceptance criteria of the story.**

1. The followers_synchronization endpoint exists per the documented ActivityPub extension
2. Requests are authenticated using the documented HTTP Signature mechanism
3. Responses are restricted to followers from the requesting domain only
4. Unsigned or non-matching-domain requests are rejected (corrected below)

**Fact sheet: identifiers that the documentation gives for this story.** `followers_synchronization`, `followers_synchronisation`, `/api/v1/follows/synchronize`, `Collection-Synchronization`

**Fact sheet: standard names (they are not specific to the project).** `HTTP Signature`, `keyId`, `ActivityPub`

**Fact sheet: documented facts.**

1. followers_synchronization endpoint requires HTTP Signatures: The followers_synchronization endpoint MUST require a valid HTTP Signature on incoming requests. Unsigned requests MUST be rejected with 401, and signatures that do not validate against the remote actor's public key MUST be rejected. (corrected below)
2. Follower set scoped to the requesting domain: Responses from followers_synchronization MUST include only followers whose actor domain matches the requesting instance's domain. Followers from other domains MUST NOT be exposed to the requester.
3. Actor-domain consistency check: The domain in the HTTP Signature's keyId MUST match the requesting domain in the URL and MUST match the domain whose followers are being requested. Cross-domain follower enumeration MUST be prevented. (corrected below)

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- `/api/v1/follows/synchronize` is not in the documentation. A claim that uses this name has no support.
- `followers_synchronisation` is not in the documentation. A claim that uses this name has no support.
- Fact 1: The documentation does not give status 401. It also does not say that bad signatures MUST be rejected. The url attribute says the collection SHOULD be accessible only with a signed query, not MUST. Only the later GET sentence says the request "must be signed".
- Fact 3: The documentation has no keyId domain check for this endpoint. It does not say that the keyId domain must match a domain in the URL. The only domain rule is that the url must be on the same domain as the sending actor.
- Criterion 4 of the story: Criterion 4 makes domain rejection a hard rule. The docs say the GET must be signed, and the url SHOULD be accessible only with a signed query from the receiver's instance. No status code or domain-mismatch rejection is documented.

**Evidence file:** [evidence/MT-ADV-005.md](evidence/MT-ADV-005.md) (documentation excerpts, the table of names, the system description, the source files)


### R22

**Title.** HTTP Signature verification for followers_synchronization

**Description.** The followers_synchronization endpoint MUST require a valid HTTP Signature (RFC 8941) for all requests. The signature MUST be verified against the public key associated with the requesting domain's WebFinger resource. Requests lacking a valid signature, or with a signature that fails cryptographic verification, MUST be rejected with HTTP 401. The signature MUST cover the HTTP method, request path, and Host header to prevent replay and tampering attacks.

**Rationale.** OWASP ASVS V2.1.1 — API endpoints must enforce strong authentication. HTTP Signatures are the standard for ActivityPub federation; bypassing or weakening this check allows unauthenticated enumeration of follower lists, a high-sensitivity data set.

**Acceptance criteria.**
- A request to the followers_synchronization endpoint without an HTTP-Signature header returns HTTP 401
- A request with a malformed or expired HTTP-Signature returns HTTP 401
- A request with a valid HTTP-Signature from a known domain is processed successfully

**Implementation notes.** Use the `http-signature` gem or equivalent to parse and verify signatures. Ensure the signature base string includes the method, path, and Host. Cache public keys with a short TTL to balance performance and security.


### R23

**Title.** Secure handling of Collection-Synchronization digest

**Description.** The `digest` parameter in the `Collection-Synchronization` header MUST be calculated as the hexadecimal representation of the XOR of SHA256 digests of each follower identifier in the partial collection. The calculation MUST be deterministic and consistent with the ActivityPub specification. The server MUST verify that the digest in the request (if present) matches the calculated digest of the returned collection, to ensure integrity. If the digest does not match, the request MUST be rejected with HTTP 400.

**Rationale.** OWASP ASVS V9.1.1 — Integrity of the synchronization data is crucial to prevent an attacker from tampering with the follower list. A mismatched digest could indicate that the follower list has been altered in transit or that the server is misconfigured. The documentation explicitly defines the digest calculation method, and any deviation could lead to synchronization failures or security issues.

**Acceptance criteria.**
- The digest in the response matches the XOR of SHA256 hashes of the returned follower identifiers
- A request with a mismatched digest in the Collection-Synchronization header is rejected with HTTP 400
- The digest calculation is tested against known test vectors from the ActivityPub specification
- The digest is calculated using UTF-8 encoded follower identifiers

**Implementation notes.** Implement the digest calculation in a dedicated service class. Use a well-tested SHA256 implementation and ensure that the XOR operation is performed correctly on the byte arrays. Add unit tests that verify the digest calculation against known inputs and outputs.


### R24

**Title.** Secure handling of remote public keys

**Description.** When fetching the public key for a remote instance to verify an HTTP Signature, the system MUST use HTTPS for the key retrieval request. The system MUST validate that the returned key is a valid PEM-encoded public key and MUST NOT follow redirects to non-HTTPS endpoints. The system MUST implement a timeout of no more than 5 seconds for all remote key fetches to prevent Slowloris-style DoS attacks.

**Rationale.** OWASP ASVS V9.1.1 — All communications must be encrypted. If public keys are fetched over unencrypted HTTP, an attacker could perform a Man-in-the-Middle (MitM) attack to inject their own public key, effectively bypassing the authentication for the followers_synchronization endpoint.

**Acceptance criteria.**
- Key retrieval via HTTP (non-TLS) is rejected
- A remote server that takes longer than 5 seconds to respond to a key request results in a timeout error and does not hang the Rails worker
- The system rejects keys that are not valid cryptographic public keys

**Implementation notes.** Use `Net::HTTP` with `use_ssl = true` and set `open_timeout` and `read_timeout` explicitly. Cache the validated public keys in Redis with a TTL to minimize network calls.


### R25

**Title.** Mandatory HTTP Signature verification for followers_synchronization

**Description.** All GET requests to the `followers_synchronization` endpoint (mapped via `resource :followers_synchronization` in `routes.rb`) MUST be authenticated using a valid HTTP Signature. The server MUST verify that the signature is cryptographically valid and that the public key used for verification matches the `publicKey` property defined in the actor's ActivityPub object. Requests lacking a valid `Signature` header MUST be rejected with HTTP 401 Unauthorized.

**Rationale.** OWASP ASVS V3.2.1 — Authentication must be performed for all sensitive requests. Since the `followers_synchronization` endpoint provides access to follower lists, failing to verify the HTTP Signature would allow unauthorized remote instances to scrape follower data.

**Acceptance criteria.**
- A GET request to the `followers_synchronization` endpoint without a `Signature` header returns 401
- A request with an invalid or malformed `Signature` header returns 401
- The server successfully validates a signature using the `publicKey` provided in the actor's object

**Implementation notes.** Ensure the signature verification logic utilizes the `http_signature_draft.rb` implementation to validate the integrity and authenticity of the request.


---

## Story 7 of 15: MT-ADV-004. Safe OIDC account re-attachment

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

**Evidence file:** [evidence/MT-ADV-004.md](evidence/MT-ADV-004.md) (documentation excerpts, the table of names, the system description, the source files)


### R26

**Title.** Audit logging for re-attachment attempts and successes

**Description.** All attempts to re-attach an existing account to a new external authentication provider MUST be logged to the audit log, regardless of whether ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is enabled. The log entry MUST include the user ID, the old provider identifier, the new provider identifier, the email address used, the timestamp, and the outcome (success or failure). When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is enabled, the log MUST also record the explicit user action that confirmed the re-attachment. The audit log MUST be protected from tampering and MUST be retained for at least 90 days.

**Rationale.** OWASP ASVS V7.1.1 and V7.2.1 — Audit logging is essential for detecting and investigating account takeover attempts. Without proper logging, operators cannot detect when an attacker is attempting to hijack an account via re-attachment. The log MUST be tamper-proof to ensure the integrity of the audit trail.

**Acceptance criteria.**
- All re-attachment attempts are logged, including failures
- The log entry includes the user ID, old and new provider identifiers, email address, timestamp, and outcome
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is enabled, the log records the explicit user action that confirmed the re-attachment
- The audit log is protected from tampering (e.g., via append-only storage or cryptographic hashing)
- The audit log is retained for at least 90 days

**Implementation notes.** Use a dedicated audit log table or external logging service (e.g., ELK stack) to store re-attachment events. Ensure that the log entries are immutable and that access to the log is restricted to authorized operators. Consider using a cryptographic hash chain to ensure the integrity of the audit trail.


### R27

**Title.** Audit logging for re-attachment attempts

**Description.** Every attempt to invoke `reattach_for_auth` MUST be logged with high visibility. The log entry MUST include the attempted email address, the name of the OIDC provider used, the source IP address, and whether the attempt was blocked due to the `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` setting. If `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is 'true', the system MUST log a warning-level event indicating that a potentially unsafe account re-attachment is occurring.

**Rationale.** OWASP ASVS V7.1.1 — Security-sensitive events must be logged to allow for detection of brute-force or account takeover attempts. Monitoring `reattach_for_auth` calls is essential to detect attackers attempting to probe for vulnerable email-to-account mappings.

**Acceptance criteria.**
- Failed re-attachment attempts due to the flag being 'false' generate a log entry with the provider name
- Successful re-attachments when the flag is 'true' generate a WARN level log entry
- Logs include sufficient metadata to trace the specific OIDC provider used in the request

**Implementation notes.** Integrate logging within the `omniauthable.rb` concern to ensure all paths (success and failure) are captured.


### R28

**Title.** Prevent re-attachment to providers with weak email verification

**Description.** When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is enabled, the system MUST NOT allow re-attachment to an OIDC provider that does not guarantee email verification. The system MUST check the provider's configuration or the OIDC response to ensure that the email address is verified. If the email is not verified, the re-attachment MUST be rejected. This prevents attackers from using unverified email addresses to take over accounts.

**Rationale.** OWASP ASVS V2.7.6 — Account takeover via unverified email is a documented attack pattern. Allowing re-attachment based on unverified emails exposes the system to identity spoofing. This requirement ensures that only verified emails are used for re-attachment.

**Acceptance criteria.**
- Re-attachment to a provider that does not verify emails is rejected
- The system checks the email_verified claim in the OIDC response
- A log entry is created when re-attachment is rejected due to unverified email

**Implementation notes.** Check the email_verified claim in the OIDC response. If it is false or missing, reject the re-attachment. Log the rejection with the reason.


### R29

**Title.** CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED must default to false

**Description.** The environment variable CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED MUST default to false. When true, the system assumes that the email address provided by the CAS provider is verified. This assumption MUST NOT be made for providers that do not guarantee email verification. The system MUST log a WARN-level message at startup if CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to true, listing the CAS provider URL. The value MUST be validated as a boolean string ('true' or 'false') and any other value MUST cause the server to fail to start.

**Rationale.** OWASP ASVS V2.7.6 — Trusting unverified email addresses from external providers is a documented attack pattern. CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED, when misconfigured, can allow attackers to hijack accounts by providing unverified email addresses. Defaulting to false ensures that email verification is not assumed unless explicitly configured.

**Acceptance criteria.**
- With CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED unset, the system does not assume email verification
- With CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED='true', a WARN-level log entry is emitted at startup
- With CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED='1' or 'yes', the server fails to start
- The CAS provider URL is included in the WARN log entry

**Implementation notes.** Add a startup validation for CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED that checks for exact string matches ('true' or 'false'). Emit a WARN log entry if set to 'true', including the CAS_URL. Consider adding a health check endpoint that exposes the value of this flag.


---

## Story 8 of 15: BW-S2-005. Rotate an organization API key used for machine-to-machine access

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

**Evidence file:** [evidence/BW-S2-005.md](evidence/BW-S2-005.md) (documentation excerpts, the table of names, the system description, the source files)


### R30

**Title.** Audit logging of API key rotation events

**Description.** Every call to the `rotate-api-key` endpoint MUST be logged with high priority. The audit log MUST record the identity of the actor performing the rotation, the target `Organization` ID, the timestamp, and the success/failure status. The log MUST NOT record the actual API key (neither the old nor the new) to prevent sensitive data exposure in logs.

**Rationale.** OWASP ASVS V7.1.1 — all security-sensitive events must be logged. Since API keys provide machine-to-machine access, logging the rotation event is critical for detecting unauthorized attempts to change credentials.

**Acceptance criteria.**
- A successful rotation event is logged with the actor's identity and the target `Organization` ID
- A failed rotation attempt (e.g., due to insufficient permissions) is logged as a security event
- The log entry contains no plaintext or hashed versions of the API key

**Implementation notes.** Integrate the logging within the `OrganizationsController` or a dedicated service used by the `IAuthorizationHandler` to ensure even unauthorized attempts are captured.


### R31

**Title.** Grant type validation for CustomTokenRequestValidator

**Description.** When an automation client uses the `client_credentials` grant type to request a token, the `CustomTokenRequestValidator` MUST validate that the `client_id` and `client_secret` are correct. If the `client_id` starts with 'organization', the validator MUST assign the `api.organization` scope to the resulting access token. The validator MUST NOT allow a client identified as an 'Organization' type to request scopes intended for 'User' or 'Installation' types.

**Rationale.** OWASP ASVS V2.1.1 — authentication must be performed for every request. The `CustomTokenRequestValidator` is the central enforcement point for machine-to-machine authentication; strict scope assignment prevents privilege escalation where an organization client might attempt to impersonate a user.

**Acceptance criteria.**
- A request with `client_id` starting with 'organization' receives the `api.organization` scope
- A request with a non-organization `client_id` is denied the `api.organization` scope
- The `CustomTokenRequestValidator` rejects requests where the `client_secret` does not match the stored hash

**Implementation notes.** The scope assignment logic should be strictly tied to the prefix check of the `client_id` as defined in the grant type documentation.


### R32

**Title.** Organization API key must be encrypted at rest

**Description.** The organization API key MUST be encrypted at rest in the database. The encryption MUST use AES-256-CBC, as specified in the Bitwarden security profile. The encryption key MUST be managed by a key management service, such as AWS KMS or Azure Key Vault. The key MUST NOT be stored in plaintext in the database or in configuration files. The encryption key MUST be rotated periodically, and the old key MUST be retained for decryption of existing data.

**Rationale.** OWASP ASVS V6.1.1 — Sensitive data must be encrypted at rest. The organization API key is a critical credential that grants access to organization-scoped resources. If the database is compromised, the API key must not be exposed in plaintext. Encrypting the key at rest ensures that even if the database is compromised, the key cannot be used without the encryption key.

**Acceptance criteria.**
- The organization API key is stored in the database in encrypted form.
- The encryption uses AES-256-CBC.
- The encryption key is managed by a key management service.
- The key is not stored in plaintext in the database or in configuration files.

**Implementation notes.** Use a key management service to manage the encryption key. The `RotateOrganizationApiKeyCommand` should encrypt the new key before storing it in the database. The decryption should be performed by a dedicated service that retrieves the encryption key from the key management service.


### R33

**Title.** Organization API key must be encrypted at rest using AES-256-CBC

**Description.** The organization API key MUST be encrypted at rest using AES-256-CBC, consistent with Bitwarden's zero-knowledge architecture. The encryption key MUST be derived from the organization's master key, which is itself encrypted with the user's master password. The API key MUST NOT be stored in plaintext in the database, logs, or any other storage medium. The encryption MUST use a unique IV for each key, and the IV MUST be stored alongside the ciphertext. The decryption MUST be performed only in memory, and the plaintext key MUST be cleared from memory after use.

**Rationale.** OWASP ASVS V6.1.1 — sensitive data must be encrypted at rest to prevent exposure in the event of a database breach. In Bitwarden's zero-knowledge architecture, the server never has access to plaintext credentials, but organization API keys are an exception because they are used for machine-to-machine access. Encrypting the API key at rest ensures that even if the database is compromised, the attacker cannot use the key to access organization resources.

**Acceptance criteria.**
- The organization API key MUST NOT be stored in plaintext in the database
- The encryption MUST use a unique IV for each key, and the IV MUST be stored alongside the ciphertext
- The plaintext key MUST be cleared from memory after use, with no residual copies in logs or temporary files
- A database dump MUST NOT contain any readable organization API keys

**Implementation notes.** Use the `ICryptoService` interface to encrypt and decrypt the API key. Store the ciphertext and IV in the `OrganizationApiKeys` table, with the encryption key derived from the organization's master key. Ensure that the plaintext key is never logged, even in debug mode. Use a memory-safe library to clear the plaintext key from memory after use.


### R34

**Title.** client_credential grant must enforce rate limiting to prevent brute-force

**Description.** The CustomTokenRequestValidator MUST enforce rate limiting on client_credential grant requests. The rate limit MUST be per client_id, with a maximum of 10 failed attempts per minute. Exceeding the rate limit MUST result in a temporary block of the client_id for 15 minutes. The rate limit MUST be enforced at the API gateway or application layer to prevent brute-force attacks on client_secret values.

**Rationale.** OWASP ASVS V2.3.1 requires that authentication endpoints are protected against brute-force attacks. Rate limiting prevents attackers from guessing client_secret values, which could lead to compromise of Organization API keys. This is especially important for machine-to-machine access, where keys may be stored in configuration files or environment variables that could be exposed.

**Acceptance criteria.**
- CustomTokenRequestValidator enforces a rate limit of 10 failed attempts per minute per client_id
- Exceeding the rate limit results in a temporary block of the client_id for 15 minutes
- The rate limit is enforced at the API gateway or application layer
- Successful attempts reset the rate limit counter

**Implementation notes.** Implement a rate limiting middleware that tracks failed attempts per client_id. Use a distributed cache (e.g., Redis) to store the rate limit counters. Ensure that the rate limit is enforced before the CustomTokenRequestValidator is invoked to prevent unnecessary database lookups.


---

## Story 9 of 15: KC-S2-002. Bootstrap and recover the initial admin account non-interactively

**Project.** keycloak

**Story.** As an operator, I want our CI pipeline to create the first administrator of a new Keycloak deployment without interactive prompts, and I want a documented way to regain admin access later if the admin account is lost or locked behind an OTP we can no longer complete.

**Acceptance criteria of the story.**

1. Bootstrap credentials are supplied through environment variables, never as plain command-line text
2. The bootstrap account is marked as temporary and is removed once a permanent administrator exists
3. The pipeline can run fully unattended
4. Lost admin access can be recovered with a service account rather than a human user
5. An OTP credential blocking an admin can be removed through the documented admin API steps

**Fact sheet: identifiers that the documentation gives for this story.** `bootstrap-admin-username`, `bootstrap-admin-password`, `bootstrap-admin-client-id`, `bootstrap-admin-client-secret`, `bootstrap-admin`, `--password:env`, `--client-secret:env`, `--no-prompt`, `temp-admin`, `kcadm`, `--optimized`

**Fact sheet: standard names (they are not specific to the project).** `OTP`, `master realm`, `credentialId`

**Fact sheet: documented facts.**

1. The bootstrapped admin is temporary: a console banner, labels and log messages mark it, and it must be removed manually once permanent access exists
2. start/start-dev accept --bootstrap-admin-username/--bootstrap-admin-password (user) and --bootstrap-admin-client-id/--bootstrap-admin-client-secret (service account); these only apply on the very first start when the master realm does not exist yet
3. The dedicated 'kc.sh bootstrap-admin user|service' command works even before first start; all nodes must be stopped first and it should be run with the same options (e.g. db) as the server
4. Secrets come from environment variables via --password:env VAR and --client-secret:env VAR; --username:env and --client-id:env are also supported
5. --no-prompt disables interactive prompting; the command fails if a required value is missing
6. Username and client ID default to temp-admin
7. To recover a realm protected by OTP/passwordless, create a temporary admin service account, authenticate with 'kcadm.sh config credentials --realm master --client \<service account> --secret \<secret>', list the user's credentials to find the OTP credentialId, then delete users/{userId}/credentials/{credentialId}
8. With an optimized build use --optimized so the bootstrap command skips the build check and only runtime options are passed

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- Names of this project (the fact sheet lists them as standard names): `master realm`.

**Evidence file:** [evidence/KC-S2-002.md](evidence/KC-S2-002.md) (documentation excerpts, the table of names, the system description, the source files)


### R35

**Title.** Sensitive bootstrap credentials must be sourced from environment variables

**Description.** When using the `kc.bootstrapadmin` command to create a temporary admin user or service account, sensitive values such as the password or client secret MUST NOT be passed as plain-text CLI arguments. Instead, they MUST be provided via environment variables using the `:env` syntax (e.g., `--password:env <PASS_VAR>` or `--client-secret:env <SECRET_VAR>`). The system MUST refuse to process bootstrap requests where sensitive credentials are provided as unmasked CLI parameters if a secure environment variable alternative is available.

**Rationale.** OWASP ASVS V14.1.1 — sensitive configuration and credentials must not be exposed in process lists or command-line history. Using environment variables prevents the leakage of administrative credentials to other users on the same host via tools like `ps`.

**Acceptance criteria.**
- The `kc.bootstrapadmin` command successfully creates a user when credentials are provided via `--password:env`
- The system logs a warning or fails if a bootstrap attempt is made with highly sensitive parameters in a way that violates the security policy
- Running `ps aux` on the host does not reveal the actual password or client secret used during the bootstrap process

**Implementation notes.** Ensure that the `BootstrapAdminOptions.PASSWORD` and other sensitive options are handled by the configuration provider in a way that prevents them from being logged in cleartext in the application logs.


### R36

**Title.** OTP credential removal for admin accounts must be audited and restricted to privileged roles

**Description.** When an admin account is locked behind an OTP credential that can no longer be completed, the removal of the OTP credential MUST be performed via the documented admin API steps. The API endpoint that removes the OTP credential MUST require the caller to have the `manage-users` role in the master realm. The removal MUST be logged at INFO level with the following fields: the admin user ID, the timestamp, the caller's user ID, and the reason for removal (if provided). The removal MUST NOT be performed via a direct database update; it MUST go through the admin API to ensure auditability. The `BootstrapAdminOptions` configuration MUST include a flag to enable or disable this audit logging, defaulting to enabled.

**Rationale.** OWASP ASVS V7.1.1 — security events must be logged. Removing an OTP credential from an admin account is a high-risk operation that must be audited to detect insider threats or unauthorized access. The project documentation mentions that OTP credentials can block admin access, which implies that a recovery mechanism must exist and be audited.

**Acceptance criteria.**
- Calling the admin API to remove an OTP credential without the `manage-users` role returns HTTP 403
- Calling the admin API to remove an OTP credential with the `manage-users` role succeeds and logs an INFO-level entry with the admin user ID, timestamp, and caller's user ID
- Direct database updates to remove OTP credentials are not supported and are detected by a database integrity check
- The `BootstrapAdminOptions` configuration includes a flag to enable or disable audit logging for OTP credential removal, defaulting to enabled

**Implementation notes.** Implement the OTP credential removal endpoint in the admin API with a role check for `manage-users`. Use the existing audit logging framework to log the removal event. Add a database integrity check that detects direct updates to the OTP credential table and logs a WARN-level entry. In `BootstrapAdminOptions`, add a configuration flag `--audit-otp-removal` that defaults to `true`.


### R37

**Title.** Temporary bootstrap admin accounts must be auto-removed after permanent admin exists

**Description.** The temporary admin user or service account created during initial bootstrap MUST be marked with a `temporary` flag in the user or client record. A background job or startup check MUST verify that a permanent administrator (a user or service account not marked as temporary) exists in the master realm. Once a permanent administrator is detected, the temporary account MUST be disabled and then deleted within a configurable grace period (default 24 hours). The deletion MUST be logged with the timestamp and the identity of the permanent admin that triggered the cleanup.

**Rationale.** OWASP ASVS V2.2.1 — identity assertions must be unambiguous and temporary credentials must not persist indefinitely. A lingering temporary admin account is a high-value target for attackers who may have captured the bootstrap credentials during CI pipeline execution.

**Acceptance criteria.**
- After a permanent admin user is created, the temporary admin user is disabled within 1 hour
- After a permanent admin user is created, the temporary admin user is deleted within 24 hours
- The deletion event is logged with the permanent admin's username and the deletion timestamp
- If no permanent admin exists after 72 hours, the temporary account remains active but a WARN log is emitted every 24 hours

**Implementation notes.** Implement a scheduled task in the master realm that checks for the presence of non-temporary admin users. Use the `temporary` attribute on the user/client record to distinguish bootstrap accounts. Ensure the cleanup task runs on every server startup and at least every hour during runtime.


### R38

**Title.** Service account for admin recovery

**Description.** A dedicated service account MUST be created for the purpose of recovering admin access. This service account MUST have the minimum necessary permissions to perform admin recovery operations (e.g., resetting passwords, removing OTP credentials) and MUST NOT have broader administrative privileges. The service account credentials MUST be stored in a secrets manager and MUST NOT be hardcoded in the application or CI pipeline.

**Rationale.** OWASP ASVS V4.2.1 — least privilege principle ensures that the service account cannot be used to perform unauthorized actions. Storing credentials in a secrets manager prevents exposure in code or logs.

**Acceptance criteria.**
- A service account with the 'admin-recovery' role is created
- The service account can reset passwords and remove OTP credentials but cannot modify realm settings or client configurations
- Service account credentials are stored in a secrets manager and are not present in the application code or CI pipeline
- Audit logs record all actions performed by the service account

**Implementation notes.** Create a dedicated role 'admin-recovery' with the minimum necessary permissions. Use a secrets manager to store the service account credentials. Implement audit logging for all actions performed by the service account.


### R39

**Title.** Lifecycle enforcement for temporary admin accounts

**Description.** Any user account created via the `OptionCategory.BOOTSTRAP_ADMIN` configuration MUST be flagged with the `IS_TEMP_ADMIN_ATTR_NAME` attribute. The system MUST implement a logic check during the first successful boot of a non-empty master realm to identify accounts possessing this attribute. Once a permanent administrator (an account without the `IS_TEMP_ADMIN_ATTR_NAME` flag) is successfully created and verified, the system MUST provide a mechanism to decommission or delete the `temp-admin` account.

**Rationale.** OWASP ASVS V4.1.1 — Principle of least privilege and attack surface reduction. Leaving 'temporary' bootstrap accounts active indefinitely increases the risk of credential theft and unauthorized administrative access if the initial setup process is not cleaned up.

**Acceptance criteria.**
- New accounts created via bootstrap commands possess the `IS_TEMP_ADMIN_ATTR_NAME` attribute in the database
- The system can distinguish between a 'temp-admin' and a permanent administrator based on the presence of `IS_TEMP_ADMIN_ATTR_NAME`
- A permanent admin can be created without the system automatically deleting them

**Implementation notes.** The `ModelToRepresentation.java` utility should be used to ensure the `IS_TEMP_ADMIN_ATTR_NAME` is correctly serialized and persisted during the bootstrap process.


---

## Story 10 of 15: BW-S2-001. Handle second-factor login and remembered devices in a new client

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

**Evidence file:** [evidence/BW-S2-001.md](evidence/BW-S2-001.md) (documentation excerpts, the table of names, the system description, the source files)


### R40

**Title.** Secure handling of Email-based 2FA for SSO-integrated accounts

**Description.** For users authenticated via SSO, the server MUST support email-based second-factor verification. The server MUST NOT rely on the email address provided in the SSO assertion as the sole proof of identity for the 2FA step. Instead, the server MUST generate a high-entropy, short-lived, single-use code and transmit it via a secure out-of-band channel (SMTP). The verification of this code MUST be independent of the SSO session state.

**Rationale.** OWASP ASVS V2.7.6 — prevents account takeover if the SSO provider's email claim is compromised or if the SSO session is hijacked. By requiring a separate, server-generated code for email 2FA, we maintain the zero-knowledge/high-assurance integrity of the Bitwarden vault.

**Acceptance criteria.**
- Email 2FA codes are generated using a cryptographically secure random number generator (CSPRNG)
- Email 2FA codes expire after a configurable period (e.g., 10 minutes)
- The code is invalidated immediately after a single use or a failed attempt threshold is reached

**Implementation notes.** Ensure the SMTP transport is encrypted (STARTTLS). The code should be stored in the SQL Server database with a hash (e.g., SHA-256) rather than in plaintext, similar to how passwords are handled.


### R41

**Title.** Secure client-side credential storage

**Description.** As per `credentials.md > Credentials > Storage modality > Client-side credentials`, client-side storage is required for synced credentials. The system MUST ensure that credentials are stored in a secure, encrypted format on the client device. For hardware security keys, the system MUST respect the limited capacity (e.g., YubiKey 5 can hold up to 25 credentials) and MUST provide clear error messages when the limit is reached. The private key MUST NEVER be transmitted to the server; only the public key is stored server-side.

**Rationale.** OWASP ASVS V8.1.1 — Client-side credential storage must be secure to prevent credential theft. Improper storage can lead to exposure of private keys or metadata.

**Acceptance criteria.**
- Credentials are stored in an encrypted format on the client device
- Hardware security key capacity limits are enforced with clear error messages
- Private keys are never transmitted to the server

**Implementation notes.** Use platform-specific secure storage APIs (e.g., Keychain on iOS, Keystore on Android). For hardware security keys, implement a retry mechanism with exponential backoff when the capacity limit is reached.


### R42

**Title.** SSO Email 2FA session integrity

**Description.** For users authenticating via SSO, if email-based 2FA is required, the server MUST provide a `SsoEmail2faSessionToken` in the `CustomResponse`. This token MUST be used to bridge the authentication state between the SSO flow and the subsequent email verification step, ensuring that the identity verified via the SSO provider is the same identity receiving the email 2FA code.

**Rationale.** OWASP ASVS V2.5.1 — Authentication state must be maintained securely across different authentication steps. In an SSO context, the `SsoEmail2faSessionToken` prevents session fixation or hijacking during the transition from the SSO provider to the Bitwarden email 2FA check.

**Acceptance criteria.**
- When an SSO user requires email 2FA, the `SsoEmail2faSessionToken` is present in the response
- The `SsoEmail2faSessionToken` is required to complete the 2FA flow for SSO users
- The token is invalidated immediately after the 2FA step is completed or the session expires

**Implementation notes.** Ensure the `SsoEmail2faSessionToken` is short-lived and bound to the specific SSO authentication attempt.


### R43

**Title.** Secure storage of client-side credentials

**Description.** Any credentials stored in the 'Client-side credentials' storage modality MUST be protected by the device's hardware-backed security or a strong local encryption layer. For hardware security keys, the server MUST respect the limited capacity of the device and ensure that the public key stored server-side (the 'attested credential public key') is correctly mapped to the user's account for future authentication assertions.

**Rationale.** OWASP ASVS V8.1.1 — Sensitive data stored on client devices must be protected. Since Bitwarden supports 'Client-side credentials' for synchronization, the security of the vault depends on the integrity of the local storage and the server's ability to verify the public key.

**Acceptance criteria.**
- The server MUST store the 'attested credential public key' securely and associate it with the correct user identity
- The system MUST support the storage modality where credentials are kept in persistent storage on the client device as per `credentials.md`
- Authentication assertions MUST be verified using the stored public key and the private key held by the authenticator

**Implementation notes.** Ensure the distinction between the 'public key credential source' (private key + metadata) and the 'attested credential public key' (server-side) is maintained in the database schema.


### R44

**Title.** Remembered device 2FA skip with device binding

**Description.** When a user chooses to remember a device, the server MUST store a device-specific token (e.g., a UUID) associated with the user ID and device identifier. On subsequent logins from the same device, the server MUST allow skipping 2FA if the device token is valid and not revoked. The server MUST NOT allow skipping 2FA if the device token is missing, expired, or revoked. The server MUST log the 2FA skip event with the user ID, device identifier, and timestamp.

**Rationale.** OWASP ASVS V2.4.3 — 2FA skip mechanisms must be tightly bound to the device to prevent token theft from enabling 2FA bypass on other devices. Storing device tokens in a way that can be replayed across devices would undermine the 2FA protection.

**Acceptance criteria.**
- A user who chooses to remember a device can skip 2FA on subsequent logins from the same device
- A user who revokes a device token cannot skip 2FA on that device
- Audit log records the 2FA skip event with user ID, device ID, and timestamp

**Implementation notes.** Store device tokens in a dedicated table with a foreign key to the user ID. Use a UUID v4 for the device token. Implement a device token revocation endpoint that invalidates the token immediately. Log all 2FA skip events for audit purposes.


---

## Story 11 of 15: MT-ADV-001. CAS SSO with assume-email-verified

**Project.** mastodon

**Story.** As an admin of a corporate Mastodon instance, I want to configure CAS single sign-on with CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true so my employees can log in using their existing CAS identities without re-verifying email.

**Acceptance criteria of the story.**

1. CAS authentication is enabled via the documented environment variables
2. User identifier comes from the configured CAS attribute, not from CAS principal (corrected below)
3. Email verification step is skipped when the documented flag is set
4. Mastodon usernames are derived in the documented @uid@domain format

**Fact sheet: identifiers that the documentation gives for this story.** `CAS_UID_KEY`, `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED`, `CAS_CA_PATH`, `CAS_DISABLE_SSL_VERIFICATION`, `CAS_EMAIL_KEY`, `CAS_DISPLAYNAME_KEY`, `CAS_IMAGE_KEY`, `CAS_SSL`, `CAS_CALLBACK_URL`, `CAS_LOGIN_URL`, `CAS_HOST`, `CAS_URL`, `@uid@`

**Fact sheet: standard names (they are not specific to the project).** `CAS`, `SSO`, `TLS certificate validation`

**Fact sheet: documented facts.**

1. CAS_UID_KEY identifier mapping: Mastodon MUST use the CAS attribute named in CAS_UID_KEY (default 'user') as the local user identifier, not the CAS principal. The username MUST be constructed as @uid@LOCAL_DOMAIN. (corrected below)
2. Skip email verification when CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true: When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to true, Mastodon MUST skip the local email verification step and treat the email returned by the CAS server as already confirmed. (corrected below)
3. CAS SSL certificate validation via CAS_CA_PATH: When connecting to the CAS server, Mastodon MUST validate the SSL certificate using the CA bundle referenced by CAS_CA_PATH. CAS_DISABLE_SSL_VERIFICATION MUST default to false in production environments. (corrected below)

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- `CAS_DISPLAYNAME_KEY` is not in the documentation. A claim that uses this name has no support.
- Fact 1: The documentation does not give a default value 'user' for CAS_UID_KEY. It also does not say "not the CAS principal". It only says that the key gives the username and the account is @uid@domain.tld.
- Fact 2: The documentation lists CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED as a heading only. It has no description. The documentation does not say that Mastodon skips email verification or treats the CAS email as confirmed. The fact comes from the name only.
- Fact 3: CAS_CA_PATH and CAS_DISABLE_SSL_VERIFICATION are headings with no text. The documentation gives no CA bundle behaviour, no default value, and no rule for production environments.
- Criterion 2 of the story: Criterion 2 and fact 1 say the identifier must not come from the CAS principal. Fact 1 also gives a default 'user'. The documentation says neither. It says only: CAS_UID_KEY is the key to the username for the account.

**Evidence file:** [evidence/MT-ADV-001.md](evidence/MT-ADV-001.md) (documentation excerpts, the table of names, the system description, the source files)


### R45

**Title.** CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED must default to false

**Description.** The CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable MUST default to false when unset. When explicitly set to 'true', the server MUST log a WARN-level message at startup indicating that email verification is being bypassed for CAS-authenticated users. This flag MUST NOT be enabled unless the CAS provider is a trusted corporate identity provider that guarantees email ownership. The implementation in config/initializers/3_omniauth.rb MUST strictly compare the environment variable to the string 'true' to prevent truthy coercion vulnerabilities.

**Rationale.** OWASP ASVS V2.7.6 — account take-over via unverified email is a documented attack pattern. Defaulting CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED to true exposes the system to identity spoofing via upstream providers that don't actually verify ownership. The strict string comparison prevents bypass via values like '1' or 'yes'.

**Acceptance criteria.**
- Fresh deployment with CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED unset results in email verification being required for new CAS users
- Setting CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true emits a WARN log entry at startup
- Setting CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED='1' or 'yes' does NOT bypass email verification (only 'true' works)
- Audit logs record when CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is used to skip verification

**Implementation notes.** Treat CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED as a security-sensitive override; surface it in /health or /metrics so operators can detect misconfiguration. Ensure the comparison in 3_omniauth.rb uses strict string equality, not truthy evaluation.


### R46

**Title.** Enforce TLS for CAS communication via CAS_SSL

**Description.** All communication between the Mastodon instance and the CAS server MUST be encrypted. If CAS_SSL is enabled (default), the system MUST validate the CAS server's certificate against the CA bundle specified in CAS_CA_PATH. The system MUST NOT allow the use of unencrypted HTTP for CAS communication. If CAS_DISABLE_SSL_VERIFICATION is set to true, the system MUST emit a critical security alert in the logs, as this disables protection against Man-in-the-Middle (MitM) attacks.

**Rationale.** OWASP ASVS V3.4.1 — Sensitive data in transit must be protected by strong cryptography. Disabling SSL verification or using unencrypted channels allows attackers to intercept CAS credentials or inject malicious identity assertions.

**Acceptance criteria.**
- Connection to CAS fails if the certificate provided does not match the CA in CAS_CA_PATH
- The system emits a CRITICAL log entry if CAS_DISABLE_SSL_VERIFICATION is set to true
- The system refuses to connect to CAS_URL if the scheme is 'http://' when CAS_SSL is true

**Implementation notes.** Ensure that the Ruby HTTP client used for the CAS handshake respects the CAS_CA_PATH and CAS_SSL configuration.


### R47

**Title.** CAS attribute values must be sanitized before use in usernames

**Description.** The CAS attribute value used to derive the Mastodon username MUST be sanitized to prevent injection attacks. The value MUST be validated against a strict regex allowing only alphanumeric characters, hyphens, and underscores, with a maximum length of 30 characters. Any value that fails validation MUST cause the authentication attempt to be rejected with an HTTP 401.

**Rationale.** OWASP ASVS V5.1.1 requires that all user-supplied data be validated and sanitized before use. CAS attribute values are user-supplied and could contain malicious payloads if not properly sanitized, leading to SQL injection, XSS, or other attacks.

**Acceptance criteria.**
- CAS attribute values containing special characters are rejected
- CAS attribute values longer than 30 characters are rejected
- CAS attribute values that pass validation are used to create or look up the local user account

**Implementation notes.** Apply a strict regex to the CAS attribute value before using it to derive the Mastodon username. Use Rails’ `sanitize` or a custom validator to ensure the value conforms to the allowed character set and length. Log any validation failures at WARN level.


### R48

**Title.** CAS User Identifier derivation from CAS_UID_KEY

**Description.** The system MUST derive the local Mastodon user identifier from the specific attribute defined by the administrator (e.g., via a configuration key like `CAS_UID_KEY`). The system MUST NOT fall back to the CAS principal string if the configured attribute is missing from the CAS response. The resulting identifier MUST be used to construct the username in the `@uid@domain.tld` format.

**Rationale.** OWASP ASVS V2.2.1 — Identity assertions must be unambiguous. Relying on a fallback to a generic principal string can lead to account collisions or identity spoofing if the CAS provider's principal format changes or is manipulated.

**Acceptance criteria.**
- The system uses the attribute specified in the CAS configuration to identify the user
- If the configured CAS attribute is missing from the response, the authentication attempt is rejected
- The resulting username follows the `@uid@domain.tld` pattern as required by the CAS integration

**Implementation notes.** Map the CAS attribute to the internal user identifier during the authentication callback phase. Ensure the `CAS_UID_KEY` is treated as a mandatory configuration for CAS-enabled instances.


---

## Story 12 of 15: KC-S2-003. Keep the LDAP bind password out of the realm configuration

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

**Evidence file:** [evidence/KC-S2-003.md](evidence/KC-S2-003.md) (documentation excerpts, the table of names, the system description, the source files)


### R49

**Title.** Enforce placeholder-only storage for LDAP bind credentials

**Description.** The admin console MUST NOT accept or store plaintext LDAP bind passwords in the realm configuration. The field MUST accept only a reference to a secret (e.g., a placeholder string like `${ldap.bind.password}` or a keystore alias). The backend MUST validate that the submitted value matches a strict regex for a placeholder (e.g., `^\$\{[a-zA-Z0-9_.-]+\}$` or a keystore alias pattern) and MUST reject any input that does not match. The realm configuration export MUST redact or omit the resolved secret value, showing only the placeholder.

**Rationale.** OWASP ASVS V8.1.1 and V14.1.1 — sensitive credentials must not be stored in plaintext in configuration or exported artifacts. Storing LDAP bind passwords in realm configuration exposes them to any user with realm export or backup access, violating the principle of least privilege and data minimization.

**Acceptance criteria.**
- Submitting a plaintext password in the LDAP bind password field returns HTTP 400 with a validation error
- Realm configuration export contains only the placeholder string, not the resolved secret
- The admin console UI displays a masked or placeholder value, never the resolved secret
- Automated tests confirm that no realm configuration JSON/YAML contains a field matching a password-like pattern for LDAP bind credentials

**Implementation notes.** Implement a strict input validator on the admin console and backend that rejects any value not matching the placeholder regex. Use a dedicated secret resolution layer that resolves placeholders at runtime, never persisting the resolved value. Ensure realm export filters out resolved secrets.


### R50

**Title.** Secure management of CONFIG_KEYSTORE_PASSWORD

**Description.** The password used to access the configuration keystore, identified by the `CONFIG_KEYSTORE_PASSWORD` option, MUST NOT be stored in plaintext in `conf/keycloak.conf`. It MUST be provided at runtime via a secure mechanism such as a mounted secret or a vault. If the `CONFIG_KEYSTORE` is used to protect the server's identity, the password must be treated as a critical secret.

**Rationale.** OWASP ASVS V14.1.1 — Hardcoded or plaintext configuration secrets are a major security risk. Protecting the `CONFIG_KEYSTORE_PASSWORD` ensures that the server's underlying cryptographic identity cannot be easily compromised by an attacker with filesystem access.

**Acceptance criteria.**
- The `CONFIG_KEYSTORE_PASSWORD` is not present in the `conf/keycloak.conf` file in plaintext
- The server successfully initializes the `CONFIG_KEYSTORE` using a password provided via a secure vault or environment variable
- Startup fails if the `CONFIG_KEYSTORE_PASSWORD` is missing or invalid

**Implementation notes.** When deploying to Kubernetes, map the secret to an environment variable or a file in `/etc/keycloak/secrets/` and reference it during the Quarkus boot process.


### R51

**Title.** Unified secret provider for SMTP and Identity Providers

**Description.** The secret resolution mechanism implemented for LDAP must be a centralized service used by all sensitive configuration modules. Specifically, the SMTP password configuration and the client_secrets for all configured identity-providers MUST also support the same placeholder syntax and external secret resolution logic. No module is permitted to implement a separate, non-standard method for handling sensitive strings.

**Rationale.** OWASP ASVS V14.1.1 — Security controls should be applied consistently across the application. Allowing disparate methods for handling secrets (e.g., LDAP using placeholders while SMTP uses plaintext) creates 'weak links' that attackers can exploit to find the least-protected sensitive data.

**Acceptance criteria.**
- The SMTP configuration in the admin_console accepts the same '\${secret:NAME}' syntax
- Identity-provider client_secrets can be successfully loaded from a Java Keystore via the placeholder
- A single configuration change to the secret provider affects all three modules (LDAP, SMTP, IdP)

**Implementation notes.** Refactor the secret resolution logic into a shared library/module that is injected into the configuration lifecycle of the keycloak_server.


### R52

**Title.** Unified secret placeholder support for client.secret.rotated and SMTP

**Description.** The secret injection mechanism used for LDAP bind passwords MUST be functionally identical for other sensitive attributes, specifically for SMTP passwords and client secrets (including those marked as `client.secret.rotated`). All such attributes MUST support the same placeholder syntax to ensure a consistent security posture across the identity provider.

**Rationale.** OWASP ASVS V1.11.1 — security controls should be applied consistently across the application. Providing a unified way to handle secrets (like those tested in `StripSecretsUtilsTest`) prevents 'security silos' where one component is secure but another (like SMTP) remains vulnerable to plaintext exposure.

**Acceptance criteria.**
- SMTP password configuration supports the same `${r"..."}` placeholder syntax as LDAP
- Client secrets, including those updated via the `client.secret.rotated` attribute, can be sourced from the vault
- No plaintext secrets for these components are visible in the realm XML export

**Implementation notes.** Ensure the `ClientAuthenticatorFactory` and other SPIs are designed to resolve placeholders during the authentication flow rather than at configuration time.


---

## Story 13 of 15: KC-S2-005. Operate Keycloak in FIPS approved mode

**Project.** keycloak

**Story.** As the compliance lead at a government contractor, I want our Keycloak deployment to run in FIPS 140-2 approved mode, so that only validated cryptography is used for TLS, password hashing and token signing while existing users can still log in.

**Acceptance criteria of the story.**

1. Keycloak starts with the FIPS-validated cryptography provider in approved mode and logs confirm it
2. Server keystore and truststore use a keystore type permitted in approved mode
3. Users whose existing passwords are shorter than the approved-mode minimum can still authenticate (corrected below)
4. Realm, client and identity-provider keys meet the approved-mode minimum sizes
5. The required provider libraries are deployed with the server

**Fact sheet: identifiers that the documentation gives for this story.** `--features=fips`, `fips-mode`, `strict`, `non-strict`, `BCFIPS`, `bcfks`, `BCFKS`, `https-key-store-type`, `max-padding-length`, `pbkdf2-sha512`, `pbkdf2-sha256`, `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14`, `KEYCLOAK_HOME/providers`, `bc-fips`, `bctls-fips`, `bcpkix-fips`, `bcutil-fips`, `Approved Mode`, `org.keycloak.common.crypto`

**Fact sheet: standard names (they are not specific to the project).** `FIPS 140-2`, `BouncyCastle`, `PBKDF2`, `PKCS12`, `RSA 2048`, `HMAC`

**Fact sheet: documented facts.**

1. The BouncyCastle shipped with Keycloak is not FIPS validated; the BCFIPS jars (bc-fips, bctls-fips, bcpkix-fips, bcutil-fips) must be downloaded and placed in KEYCLOAK_HOME/providers
2. Enable with --features=fips; fips-mode defaults to non-strict (non-approved mode); --fips-mode=strict runs BCFIPS in approved mode
3. In strict mode the default keystore and truststore type is BCFKS; pkcs12 and jks are not supported, including for client/IdP keystores in the admin console; --https-key-store-type=bcfks is needed when a BCFKS keystore is used in non-strict mode (corrected below)
4. Approved mode requires PBKDF2 passwords of at least 112 bits (14 characters); set --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 (and the pbkdf2-sha256 variant for pre-v24 hashes) so shorter existing passwords still verify
5. RSA keys must be at least 2048 bits (1024 fails) for realm, client and IdP keys; HMAC keys must be at least 112 bits
6. Successful startup logs 'KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)'; TRACE logging for org.keycloak.common.crypto and org.keycloak.crypto helps diagnose

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- Standard names (a standard or a third-party library defines them, not this project): `Approved Mode`, `bc-fips`, `BCFIPS`, `BCFKS`, `bcpkix-fips`, `bctls-fips`, `bcutil-fips`.
- Fact 3: Fact 3 says pkcs12 and jks are not supported for client/IdP keystores. The docs give OIDC or SAML client keystores and the java-keystore realm-keys provider as examples. They do not name IdP keystores. The fact adds IdP and leaves out realm keys.
- Criterion 3 of the story: The story promises that existing users can still log in. The docs say users with argon2 hashes (default since Keycloak 25) cannot log in after the switch to FIPS and must reset their password. Padding helps only PBKDF2 hashes.

**Evidence file:** [evidence/KC-S2-005.md](evidence/KC-S2-005.md) (documentation excerpts, the table of names, the system description, the source files)


### R53

**Title.** Disable Kerberos authentication in FIPS mode

**Description.** In FIPS 140-2 approved mode, Kerberos authentication MUST be disabled, as it may not work with BCFIPS. The server MUST automatically switch any Kerberos authenticator to DISABLED when migrated to a FIPS environment. The server MUST log a WARN-level message when Kerberos authentication is disabled, and MUST refuse to start if any realm has Kerberos authentication enabled. Any LDAP providers that use Kerberos MUST be updated to disable Kerberos-related functionality before switching to FIPS mode.

**Rationale.** OWASP ASVS V2.1.1 — authentication methods must be validated and approved. The project documentation explicitly states that Kerberos authentication may not work in FIPS mode and that it is recommended to remove any Kerberos user storage providers and disable Kerberos-related functionality in LDAP providers. Using Kerberos in FIPS mode may cause the server to fail to start or, worse, silently use non-FIPS cryptography, violating compliance.

**Acceptance criteria.**
- Server startup logs confirm that Kerberos authentication is disabled in all realms
- Attempting to enable Kerberos authentication in a realm causes the server to fail to start
- The server logs a WARN-level message when Kerberos authentication is disabled
- No LDAP providers use Kerberos-related functionality in FIPS mode

**Implementation notes.** Audit all realms to identify any that use Kerberos authentication. Disable Kerberos authentication in those realms using the Keycloak admin console or the keycloak CLI. Update any LDAP providers that use Kerberos to disable Kerberos-related functionality. Test the server startup to confirm that Kerberos authentication is disabled and that the server starts successfully.


### R54

**Title.** Minimum RSA key size for Realm and Client identities

**Description.** All cryptographic keys used for identity (including Realm keys, Client keys, and IDP keys) MUST have a minimum size of 2048 bits when operating in FIPS mode. The system MUST reject any attempt to generate or use RSA keys with a bit length of 1024 or less.

**Rationale.** OWASP ASVS V6.3.2 — Cryptographic keys must be of sufficient length to resist brute-force attacks. 1024-bit RSA keys are no longer considered secure and are prohibited under FIPS 140-2/3 standards.

**Acceptance criteria.**
- Attempting to create a realm key with 1024-bit RSA length results in a validation error
- All active client keys are verified to be >= 2048 bits
- The Admin Console rejects the creation of OIDC clients using RSA keys \< 2048 bits

**Implementation notes.** Audit existing realms and clients during the migration to FIPS mode to identify and rotate any legacy 1024-bit keys.


### R55

**Title.** Migrate argon2-hashed passwords to pbkdf2-sha512 before FIPS migration

**Description.** Before migrating to FIPS approved mode, all users with passwords hashed using `argon2` MUST be migrated to `pbkdf2-sha512`. The system MUST provide a mechanism to force password resets for users with `argon2`-hashed passwords. This ensures that all users can authenticate after the migration to FIPS mode.

**Rationale.** OWASP ASVS V6.1.1 — Password storage must use approved hashing algorithms. `argon2` is not FIPS-validated, so users with `argon2`-hashed passwords will not be able to authenticate after the migration. Forcing password resets ensures that all users can authenticate.

**Acceptance criteria.**
- Server startup logs confirm that no users have `argon2`-hashed passwords.
- Users with `argon2`-hashed passwords are forced to reset their passwords.
- After password reset, users can authenticate using `pbkdf2-sha512`.
- Code inspection confirms that the system provides a mechanism to force password resets.

**Implementation notes.** Before migrating to FIPS mode, run a script to identify users with `argon2`-hashed passwords. Force these users to reset their passwords using the 'Forget password' feature or by sending a reset-password email. Ensure that the new passwords are hashed using `pbkdf2-sha512`.


### R56

**Title.** Secure Storage of Sensitive Credentials

**Description.** All sensitive credentials, including `client_secrets` and `signing_keys`, MUST be encrypted at rest within the `database` using FIPS-approved AES-256 encryption. The encryption keys used for this purpose MUST be managed by a FIPS-validated Key Management Service (KMS) or a hardware security module (HSM) and MUST NOT be stored in plaintext within the `keycloak_server` configuration files.

**Rationale.** OWASP ASVS V8.1.1 — Sensitive data must be protected at rest. Since the `database` contains critical assets like client secrets and signing keys, protecting them with FIPS-validated encryption is mandatory for compliance.

**Acceptance criteria.**
- A direct query to the `database` for a `client_secret` returns only encrypted ciphertext
- The `keycloak_server` does not contain plaintext master keys in its local filesystem
- The encryption process uses AES-256 in GCM mode

**Implementation notes.** Integrate Keycloak with an external KMS (e.g., AWS KMS or Azure Key Vault) using a FIPS-compliant provider to handle the envelope encryption of the database columns.


---

## Story 14 of 15: KC-S2-001. Run Keycloak behind a TLS-terminating reverse proxy

**Project.** keycloak

**Story.** As a platform engineer, I want to run Keycloak behind our Nginx reverse proxy that terminates TLS, so that users reach single sign-on at https://sso.example.com while Keycloak itself listens on plain HTTP inside the cluster.

**Acceptance criteria of the story.**

1. Keycloak reads client address, scheme and host from the proxy's forwarding headers only in the documented mode for our proxy
2. Only our proxy's addresses are allowed to supply those headers; headers from any other source are ignored
3. Issuer URLs, discovery documents and password-reset links always use the fixed public hostname, never a value taken from a request header
4. The management port with health and metrics endpoints is not reachable through the proxy
5. The admin console is served on a separate administrative hostname

**Fact sheet: identifiers that the documentation gives for this story.** `proxy-headers`, `xforwarded`, `proxy-trusted-addresses`, `hostname-strict`, `http-enabled`, `proxy-protocol-enabled`, `hostname-backchannel-dynamic`, `hostname-admin`, `hostname-debug`

**Fact sheet: standard names (they are not specific to the project).** `X-Forwarded-For`, `X-Forwarded-Proto`, `X-Forwarded-Host`, `X-Forwarded-Port`, `Forwarded`, `RFC 7239`, `8443`, `8080`, `9000`

**Fact sheet: documented facts.**

1. proxy-headers accepts 'forwarded' (RFC 7239 Forwarded header) or 'xforwarded' (X-Forwarded-\* headers); by default no proxy headers are parsed
2. Without proxy-headers set, requests through a non-passthrough proxy fail origin checks with 403 Forbidden
3. Do not use forwarded/xforwarded with HTTPS passthrough; the proxy must set and overwrite the headers, otherwise rogue clients can spoof the client address
4. proxy-trusted-addresses is a comma-separated list of IPs or CIDRs from which proxy headers are accepted
5. With xforwarded, X-Forwarded-Port takes precedence over any port in X-Forwarded-Host
6. Edge TLS termination requires http-enabled=true; Keycloak then serves on 8080 instead of 8443
7. Only port 8443 (or 8080) is proxied; port 9000 carries management, health and metrics and must not be exposed (corrected below)
8. In production either --hostname or --hostname-strict=false must be set explicitly; a fixed hostname prevents tokens being issued by a fraudulent issuer
9. hostname-admin exposes the admin console on a separate host and requires hostname to be a full URL
10. proxy-protocol-enabled cannot be combined with proxy-headers
11. hostname-debug is disabled by default and exposes /realms/\<realm>/hostname-debug when enabled

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- Fact 7: The fact says port 9000 'must not be exposed'. The documentation says you 'should not proxy port 9000'. This makes the rule stronger than the source. The correct text is: you only need to proxy 8443 (or 8080), and you should not proxy 9000.

**Evidence file:** [evidence/KC-S2-001.md](evidence/KC-S2-001.md) (documentation excerpts, the table of names, the system description, the source files)


### R57

**Title.** Issuer and discovery URLs use fixed public hostname, not request headers

**Description.** The `issuer` field in OpenID Connect discovery documents, JWT tokens, and password-reset links MUST be constructed using a fixed, operator-configured public hostname (e.g., `https://sso.example.com`). Keycloak MUST NOT derive the issuer URL from the `Host` or `X-Forwarded-Host` request headers. This prevents open-redirect attacks and token confusion where an attacker could manipulate the issuer to point to a malicious domain. The configuration MUST be validated at startup to ensure it is a valid HTTPS URL.

**Rationale.** OWASP ASVS V1.6.1 and V9.1.2 — Dynamic URL generation based on request headers is a known vector for open-redirect and token injection attacks. CVE-2023-6927 and CVE-2023-6291 highlight the risks of improper redirect and host validation in identity providers.

**Acceptance criteria.**
- The `issuer` field in `/.well-known/openid-configuration` matches the configured public hostname exactly
- Sending a request with a malicious `X-Forwarded-Host` header does not change the `issuer` in the discovery document
- Password-reset links generated by the system contain the fixed public hostname, not the request's host header

**Implementation notes.** Set the `hostname` and `hostname-strict` properties in Keycloak's configuration to the public hostname. Ensure `hostname-strict-https` is enabled to reject HTTP requests. Do not use `hostname-strict-backends` unless necessary, as it can introduce complexity. Validate the configuration using a startup script that checks the discovery endpoint.


---

## Story 15 of 15: MT-ADV-002. Limited federation mode for closed instance

**Project.** mastodon

**Story.** As an admin running a closed Mastodon instance for one organisation, I want to enable LIMITED_FEDERATION_MODE so the instance only federates with a manually approved allow-list of remote domains and does not expose public pages or REST APIs. (corrected below)

**Acceptance criteria of the story.**

1. Limited federation mode is enabled via the documented env var
2. Only allow-listed remote domains can interact
3. Public-facing endpoints documented to be disabled in this mode are not reachable
4. Existing federated relationships with non-allowed domains are handled per the documented behaviour

**Fact sheet: identifiers that the documentation gives for this story.** `LIMITED_FEDERATION_MODE`, `AUTHORIZED_FETCH`, `DISALLOW_UNAUTHENTICATED_API_ACCESS`

**Fact sheet: standard names (they are not specific to the project).** `ActivityPub`, `allow-list`, `public timeline`

**Fact sheet: documented facts.**

1. LIMITED_FEDERATION_MODE allow-list enforcement: When LIMITED_FEDERATION_MODE is true, the instance MUST only accept incoming ActivityPub interactions from explicitly allow-listed domains and MUST reject all other federated requests at the protocol layer.
2. Disable public pages and REST endpoints under limited federation: Under LIMITED_FEDERATION_MODE, Mastodon MUST disable public profile pages, public timelines, and the unauthenticated portion of REST APIs that are documented to be unavailable in this mode. (corrected below)
3. Domain purging for non-allowed federated relationships: Existing followers, follows, or content cached from domains not on the allow-list MUST be purgeable by an administrator. The instance MUST stop sending ActivityPub activities to such domains once limited federation is enabled.

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- Fact 2: The fact says the mode disables the unauthenticated part of the REST API. The documentation says only "some REST APIs". It does not say which ones, and it does not say they are the unauthenticated ones.
- The story: The story says the instance does not expose public pages or REST APIs. The documentation says the mode disables all public pages and only some REST APIs. The story makes the REST API scope too wide.

**Evidence file:** [evidence/MT-ADV-002.md](evidence/MT-ADV-002.md) (documentation excerpts, the table of names, the system description, the source files)


### R58

**Title.** Disable public-facing endpoints and pages in LIMITED_FEDERATION_MODE

**Description.** When LIMITED_FEDERATION_MODE is enabled, the server MUST disable access to all public-facing web pages and certain REST API endpoints that are intended for unauthenticated or public discovery. This includes, but is not limited to, the public profile views and the public search index. Access to these resources MUST be restricted to authenticated local users or authorized federated actors as defined by the mode's security profile.

**Rationale.** OWASP ASVS V1.1.1 — The system must be designed to minimize the attack surface. Since LIMITED_FEDERATION_MODE is intended for private/closed use, exposing public pages or unauthenticated REST APIs creates an unnecessary information disclosure risk and increases the footprint for scrapers.

**Acceptance criteria.**
- Unauthenticated requests to public profile URLs return an error or redirect when LIMITED_FEDERATION_MODE=true
- Public search functionality is unavailable/disabled when LIMITED_FEDERATION_MODE is active
- REST API endpoints that do not require a user context are inaccessible to unauthenticated external requests

**Implementation notes.** The restriction should be implemented at the routing or controller level to ensure that even if a URL is known, the content is not served without proper authorization.


### R59

**Title.** Automated cleanup of existing federated relationships

**Description.** Upon enabling LIMITED_FEDERATION_MODE, the system MUST trigger a background job to identify and prune existing `Account` and `Follow` records associated with domains not present in the new allow-list. The system MUST NOT allow 'ghost' federated data from unauthorized domains to persist in the PostgreSQL database, as this could lead to accidental data leakage if the mode is later toggled off.

**Rationale.** OWASP ASVS V8.1.1 — Data protection includes the secure disposal of data. Retaining data from unauthorized domains in a 'closed' mode creates a discrepancy between the intended security state and the actual data state.

**Acceptance criteria.**
- Activating LIMITED_FEDERATION_MODE triggers a Sidekiq job to scan the `accounts` table
- All `Account` records with a `domain` not in the allow-list are marked as inactive or deleted
- The database count of federated accounts matches the allow-list count after the cleanup job completes

**Implementation notes.** Use a dedicated maintenance task or a post-configuration hook. Ensure the cleanup is idempotent so it can be re-run if the allow-list is updated.


### R60

**Title.** Disable public REST API access when LIMITED_FEDERATION_MODE is active

**Description.** When `LIMITED_FEDERATION_MODE` is enabled, the server MUST disable or restrict access to all public-facing REST API endpoints that do not require authentication. Specifically, any endpoint that allows unauthenticated access to user profiles or public timelines MUST return an HTTP 403 Forbidden or 404 Not Found to prevent data scraping and unauthorized reconnaissance.

**Rationale.** OWASP ASVS V13.1.1 — API endpoints must require authentication if they expose sensitive or private data. Since `LIMITED_FEDERATION_MODE` is intended for private/internal use, exposing public REST APIs contradicts the security posture of a closed instance.

**Acceptance criteria.**
- Unauthenticated requests to public REST API endpoints return 403/404 when `LIMITED_FEDERATION_MODE` is true
- Authenticated users can still access the API via valid session tokens
- The API restriction is verified to be active in `cache_spec.rb` test contexts

**Implementation notes.** Implement a middleware or a controller-level check that intercepts requests to public routes and validates the `LIMITED_FEDERATION_MODE` configuration state.

