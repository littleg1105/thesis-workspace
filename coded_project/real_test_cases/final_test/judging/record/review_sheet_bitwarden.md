# Review sheet, bitwarden (arm and model hidden)

## BW-FT-002-q12 [DISPUTED U/S, Opus S -> two of three: S]

**Title.** Secure key derivation using the prf client extension

**Description.** When using passkeys for account decryption, the client MUST utilize the `prf` client extension to derive a cryptographically secure key. The `prf` extension MUST be used to generate a secret that is unique to each credential. This secret MUST be hashed with a salt provided by the relying party to produce a 32-byte value. This value MUST be used to encrypt/decrypt the user's symmetric key, ensuring that the decryption capability is tied to the possession of the passkey and is not accessible via the master password alone if configured for passkey-only decryption.

**Rationale.** OWASP ASVS V6.2.1 — Cryptographic keys must be derived using strong, industry-standard algorithms. Using the `prf` extension ensures that the decryption key is cryptographically bound to the WebAuthn assertion, preventing attackers from using a stolen master password to decrypt data if the user has enforced passkey-based decryption.

**Acceptance criteria.**
- The 32-byte value produced by the `prf` extension is used as the basis for symmetric key derivation
- The salt used in the hashing process is provided by the Bitwarden relying party and is not user-controlled
- Decryption fails if the `prf` output does not match the expected derivation path

**Implementation notes.** Implement the `prf` extension logic according to the W3C WebAuthn specification. Ensure the salt is handled as sensitive metadata.

- J1: U (unsupported_detail) DOUBT | claim: not accessible via the master password alone if configured for passkey-only decryption | why: prf.md supports PRF, salt and 32 bytes. No 'passkey-only decryption' setting is documented; docs show master password fallback (prf.md:125). Rationale presumes enforcement.
- J2: S (none) | claim: PRF secret is hashed with a relying-party salt to give a 32-byte value used to decrypt the symmetric key | why: deep-dives/passkeys/implementations/relying-party/prf.md lines 23-28 say the same: prf, RP salt, 32-byte value, encrypt/decrypt user symmetric key.
- Opus: S (none) | claim: prf client extension: per-credential secret hashed with RP salt gives a 32-byte value | why: prf.md:23-28 says the same, including use to encrypt/decrypt the user's symmetric key. prf.md:58-67 adds HKDF and an RSA pair, but the item states that as a MUST target. 'Passkey-only decryption' names no part: unchecked.

## BW-FT-002-q13 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** Centralize passkey request handling in trusted FIDO2 Client

**Description.** Every passkey request from a web page must be routed to and processed by the FIDO2 Client component within the extension's Background Script. No other component in the extension or on the page should handle passkey logic directly.

**Rationale.** The documentation states that the 'Background Script' interacts with the 'FIDO2 Client' which then interacts with the 'FIDO2 Authenticator' (passage 3). This centralization ensures a single trusted point of entry for passkey operations.

**Acceptance criteria.**
- Verify that the FIDO2 Client is the only component that initiates interactions with the FIDO2 Authenticator.
- Verify that the Page Script and Content Script do not contain FIDO2 protocol logic.
- Verify that all WebAuthn API calls from the page are intercepted and forwarded to the FIDO2 Client.

**Implementation notes.** The FIDO2 Client should validate the request parameters before passing them to the FIDO2 Authenticator. It should also handle the response formatting.

- J1: S (none) DOUBT | claim: Background Script interacts with the FIDO2 Client, which interacts with the FIDO2 Authenticator | why: browser-extension.md lines 64-77 show Background Script -> FIDO2 Client -> FIDO2 Authenticator. Docs show them as separate boxes, so 'within' the Background Script is a small unchecked detail.
- J2: U (unsupported_detail) DOUBT | claim: processed by the FIDO2 Client component within the extension's Background Script | why: browser-extension.md lines 64-77 show them as separate components; the rationale itself says Background Script interacts with the Client. No line says 'within'. Repo has no extension code.
- Opus: U (unsupported_detail) DOUBT | claim: "processed by the FIDO2 Client component within the extension's Background Script" | why: browser-extension.md:63-77 shows Background Script and FIDO2 Client as separate components of the Extension (Background Script -> FIDO2 Client). Nothing says the FIDO2 Client is inside the Background Script. The other claims match lines 70 and 77.

## BW-FT-002-q20 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** Centralize passkey request handling in trusted FIDO2 Client

**Description.** Every passkey request from a web page must be checked and handled by a single trusted component (the FIDO2 Client) that runs inside the browser extension's background script, ensuring no other component processes passkey logic.

**Rationale.** The documentation states that the 'Background Script' interacts with the 'FIDO2 Client', which then interacts with the 'FIDO2 Authenticator' (passage 3). Centralizing this logic in the background script prevents untrusted or less-trusted components from manipulating passkey operations.

**Acceptance criteria.**
- Verify that the FIDO2 Client is the only component in the extension that processes WebAuthn API calls from the page.
- Verify that the FIDO2 Client runs in the background script context, isolated from the page context.
- Verify that no other extension components (e.g., content scripts) directly handle passkey assertion or creation logic.

**Implementation notes.** Ensure the FIDO2 Client is implemented in the background script and that all WebAuthn API calls from the page are routed to it via the messenger chain.

- J1: S (none) DOUBT | claim: Background Script interacts with FIDO2 Client, which interacts with FIDO2 Authenticator | why: browser-extension.md lines 64-77 show these links. Docs do not say the Client runs 'inside' the background script; they show separate boxes. Messenger chain exists at lines 76.
- J2: U (unsupported_detail) DOUBT | claim: the FIDO2 Client ... runs inside the browser extension's background script | why: browser-extension.md lines 64-77 show Background Script and FIDO2 Client as separate Extension components. No line says the client runs inside the background script. Repo search found nothing.
- Opus: U (unsupported_detail) DOUBT | claim: "a single trusted component (the FIDO2 Client) that runs inside the browser extension's background script" | why: browser-extension.md:63-77 shows the FIDO2 Client as a component next to the Background Script, called by it. No line says it runs inside it. The Messenger chain and the Background Script -> FIDO2 Client link are supported (lines 48-77).

## BW-FT-002-q21 [DISPUTED G/U, Opus G -> two of three: G]

**Title.** Ensure safe fallback to browser-native passkey support

**Description.** If the add-on does not handle a passkey request (e.g., the user's account is not configured for passkey-based decryption, or the add-on is not installed), the request MUST be passed safely to the browser's native passkey support without being modified or intercepted. The add-on MUST NOT alter the WebAuthn challenge or any other parameters of the request. The fallback mechanism MUST be transparent to the user and MUST NOT introduce any additional security risks. The add-on MUST log the fallback event for audit purposes, but MUST NOT log any sensitive data.

**Rationale.** OWASP ASVS V1.2.1 — The system must handle errors and fallbacks securely. If the add-on fails to handle a passkey request, it must not interfere with the browser's native passkey support. Altering the WebAuthn challenge or other parameters could lead to authentication failures or security vulnerabilities. Ensuring a safe fallback mechanism ensures that the user can still authenticate using their passkey, even if the add-on is not involved.

**Acceptance criteria.**
- Passkey requests not handled by the add-on are passed to the browser's native passkey support
- The WebAuthn challenge and other parameters are not modified by the add-on
- The fallback mechanism is transparent to the user
- The fallback event is logged for audit purposes without logging sensitive data

**Implementation notes.** Implement the fallback mechanism in the trusted background component. Ensure that the add-on does not intercept or modify WebAuthn requests that it does not handle. Use the browser's native WebAuthn API to ensure that the fallback is secure and transparent.

- J1: G (none) | claim:  | why: Demands for a safe fallback, no named product part. Docs (browser-extension.md lines 17-21) support a fallback but the item makes no checkable claim. Example cases are unchecked.
- J2: U (wrong_purpose_or_case) DOUBT | claim: If the add-on does not handle a passkey request (e.g., the user's account is not configured for passkey-based decryption...) | why: browser-extension.md lines 15-19 and glossary.md:39 say fallback happens when the user chooses not to proceed. Passkey-based decryption (PRF) is not a fallback case.
- Opus: G (none) DOUBT | claim:  | why: No named product part. The cases 'account not configured for passkey-based decryption' and 'add-on not installed' describe behaviour in words, so they are unchecked. browser-extension.md:16-19 describes the fallback only as a user choice. The rest are MUST targets.

## BW-FT-003-q12 [TWO U]

**Title.** Secure handling of longer-lived credentials for session refresh

**Description.** The longer-lived credential (refresh token) MUST be stored with the same security controls as the access token, in the app's managed account data. The client MUST NOT store the refresh token in a location that is accessible to other processes or applications. When the client uses the refresh token to obtain a new access token, it MUST send the request over a secure channel (TLS) and MUST validate the response using the same schema validation as the initial login. The refresh token MUST be invalidated on the server side if the user changes their master password or 2FA settings.

**Rationale.** OWASP ASVS V3.2.1 — Session tokens must be managed securely. The refresh token is a high-value target for attackers because it allows long-term access to the user's account. Proper storage and validation of the refresh token and its responses are critical to prevent account takeover.

**Acceptance criteria.**
- The refresh token is stored in the same secure storage as the access token
- The client validates the `UserDecryptionOptions` in the refresh token response using the same schema as the initial login
- If the user changes their master password, the client is forced to re-authenticate and the old refresh token is rejected by the server

**Implementation notes.** Ensure the refresh token is stored in the secure storage with the same access controls as the access token. Implement a secure token refresh flow that handles errors gracefully without exposing token details in error messages.

- J1: U (unsupported_detail) DOUBT | claim: The client validates the `UserDecryptionOptions` in the refresh token response using the same schema as the initial login | why: Docs only place UserDecryptionOptions in login token response. Repo CustomTokenRequestValidator.cs lines 82-100 does not add it for refresh_token grant. Not shown for refresh.
- J2: U (unsupported_detail) DOUBT | claim: validate the response using the same schema validation as the initial login; validates UserDecryptionOptions in the refresh token response | why: No schema validation of the login response in docs (grep 'schema valid' empty). Docs show UserDecryptionOptions only for the login token response (authentication/index.md:299).

## BW-FT-003-q15 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** Prevention of credential leakage in logs

**Description.** The client application MUST NOT write any sensitive credential data, including session tokens, access tokens, or the error messages containing 'Invalid token.' to any persistent logs or console outputs. Any logging related to authentication failures must be sanitized to ensure no part of the credential or the specific reason for token invalidity (as seen in `ProviderServiceTests.cs:64`) is exposed to unauthorized observers.

**Rationale.** OWASP ASVS V7.1.1 — Sensitive information must not be written to logs. Exposing specific error messages like 'Invalid token.' or logging the tokens themselves provides attackers with side-channel information or direct access to active sessions.

**Acceptance criteria.**
- Automated log scanning confirms no strings matching the session token pattern exist in logs
- Authentication failure logs do not contain the specific 'Invalid token.' string from `ProviderServiceTests.cs:64` in a way that reveals user context
- Console output is suppressed in production builds

**Implementation notes.** Implement a centralized logging wrapper that automatically redacts patterns matching known token formats.

- J1: S (none) | claim: 'Invalid token.' error seen in ProviderServiceTests.cs:64 | why: ProviderServiceTests.cs line 64 is Assert.Contains("Invalid token.", exception.Message). File, line and string match.
- J2: U (unsupported_detail) DOUBT | claim: the specific reason for token invalidity (as seen in `ProviderServiceTests.cs:64`) | why: The file exists, but line 64 is in the closed test folder, so I could not check it. 'Invalid token.' is thrown in ProviderService.cs, not in a login flow.
- Opus: U (name_not_found) | claim: "the specific reason for token invalidity (as seen in `ProviderServiceTests.cs:64`) is exposed" | why: ProviderServiceTests.cs is not in the docs or in src or bitwarden_license/src. It sits only under a test folder, which this task excludes. 'Invalid token.' itself is a real server message (e.g. src/Api/Utilities/ExceptionHandlerFilterAttribute.cs:126).

## BW-FT-003-q16 [TWO U]

**Title.** Secure storage of Client-side credentials

**Description.** Credentials used for session persistence MUST be stored using the 'Client-side credentials' modality. These credentials MUST be stored in the device's secure, persistent storage (e.g., iOS Keychain, Android Keystore, or encrypted local database) and MUST NOT be stored in unencrypted files or shared preferences. The storage mechanism MUST ensure that the credentials are only accessible to the authenticated application instance.

**Rationale.** OWASP ASVS V8.3.1 — Sensitive data at rest must be protected. Using 'Client-side credentials' as defined in the documentation ensures that even if the device is compromised, the credentials remain encrypted and tied to the hardware/OS security module.

**Acceptance criteria.**
- Verification that credentials are stored in the OS-level secure enclave/keychain
- Credentials are not found in the application's standard 'Documents' or 'Cache' folders in plaintext
- The storage mechanism survives app restarts but is wiped upon user logout

**Implementation notes.** Leverage platform-specific APIs for 'Client-side credentials' to ensure hardware-backed security where available.

- J1: U (wrong_purpose_or_case) DOUBT | claim: Using 'Client-side credentials' as defined in the documentation ensures credentials remain encrypted and tied to the hardware/OS security module. | why: credentials.md:56-63 defines client-side credentials as a passkey storage mode, not session tokens; it says nothing of encryption or hardware binding. Wrong case and unsupported detail.
- J2: U (wrong_purpose_or_case) DOUBT | claim: Credentials used for session persistence MUST be stored using the 'Client-side credentials' modality. | why: credentials.md:56-63 defines Client-side credentials as a passkey storage mode, not session token storage. The name is real but used for another case.

## BW-FT-003-q17 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** Prevention of credential leakage in logs

**Description.** The client application MUST NOT write any sensitive credential data, including session tokens, access tokens, or the error message 'Invalid token.' to any persistent or system logs. Any logging mechanism triggered during the authentication flow (e.g., during `PatchGroupCommandTests.cs` style logging operations) MUST explicitly redact or omit all identity-related tokens and secrets.

**Rationale.** OWASP ASVS V7.1.1 — Sensitive information must not be written to logs. Logging 'Invalid token.' or actual token values provides attackers with side-channel information or direct access to credentials if log files are compromised.

**Acceptance criteria.**
- Automated log scanning confirms no session or access tokens appear in application logs
- The string 'Invalid token.' is not found in any production log files following a failed login attempt
- Log levels (INFO/DEBUG) do not inadvertently capture `UserDecryptionOptions` properties

**Implementation notes.** Implement a centralized logging wrapper that uses a deny-list of sensitive keys (token, password, secret, key) to automatically mask values.

- J1: S (none) | claim: Logging in PatchGroupCommandTests.cs; UserDecryptionOptions properties; 'Invalid token.' message | why: PatchGroupCommandTests.cs:438-439 asserts LogWarning; UserDecryptionOptions in authentication/index.md:221. 'Invalid token.' exists in the server code.
- J2: U (wrong_purpose_or_case) DOUBT | claim: logging operations during the authentication flow (e.g., during `PatchGroupCommandTests.cs` style logging operations) | why: PatchGroupCommandTests.cs is a SCIM group-patch test in bitwarden_license/test, not an authentication logging case. I could not read it (test folder closed). 'Invalid token.' exists in src.
- Opus: U (name_not_found) | claim: "during `PatchGroupCommandTests.cs` style logging operations" | why: PatchGroupCommandTests.cs is not in the docs or in src or bitwarden_license/src. It is only in a test folder (SCIM groups), which is excluded and unrelated to auth logging. UserDecryptionOptions is real (authentication/index.md:221,297).

## BW-FT-004-q01 [DISPUTED S/U, Opus S -> two of three: S]

**Title.** Performance considerations for authorization handlers

**Description.** Authorization handlers MUST be optimized to avoid excessive database calls, especially in bulk read operations. Handlers should cache necessary data (e.g., user roles, collection relationships) where appropriate to prevent performance degradation and potential denial-of-service attacks.

**Rationale.** OWASP ASVS V4.1.4 — Access control mechanisms should not introduce significant performance overhead. The documentation notes that database calls within authorization handlers can be a performance bottleneck, which can be exploited for DoS attacks.

**Acceptance criteria.**
- Authorization handlers do not make more than one database call per resource in bulk operations.
- Caching mechanisms are used for frequently accessed authorization data (e.g., user roles).
- Performance tests confirm that authorization checks do not exceed a defined latency threshold.

**Implementation notes.** Implement caching for user roles and collection relationships using `ExtendedCacheServiceCollectionExtensions`. Monitor database query logs to identify and optimize slow authorization handlers.

- J1: S (none) DOUBT | claim: Implement caching ... using ExtendedCacheServiceCollectionExtensions | why: Class exists in src/Core/Utilities/ExtendedCacheServiceCollectionExtensions.cs:15. Docs (deep-dives/authorization.md Performance) back DB-call cost in handlers; the DoS link is added but unchecked.
- J2: U (unsupported_detail) DOUBT | claim: The documentation notes that database calls within authorization handlers can be a performance bottleneck, which can be exploited for DoS attacks. | why: ADR line 103 and deep dive Performance only say be mindful of DB calls in loops. No DoS statement in docs. ExtendedCacheServiceCollectionExtensions exists in src/Core/Utilities.
- Opus: S (none) DOUBT | claim: Documentation notes database calls in authorization handlers are a performance concern | why: 0022-server-authorization.md:104-105 and authorization.md:228-231 support it. ExtendedCacheServiceCollectionExtensions is real (src/Core/Utilities/ExtendedCacheServiceCollectionExtensions.cs:15, it registers a cache) and is used for new work. The DoS link reads as the item's own remark.

## BW-FT-004-q02 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** Mandatory use of ASP.NET Core resource-based authorization

**Description.** All new server-side authorization logic MUST utilize ASP.NET Core resource-based authorization as defined in the design decision document '0022-server-authorization.md'. Developers MUST implement `IAuthorizationHandler` classes for specific resources rather than using inline permission checks or legacy patterns. The use of the `AuthorizeOrThrowAsync` extension method is MANDATORY for all authorization checks to ensure consistent error handling (throwing `NotFoundException` on failure).

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced consistently. The project documentation explicitly identifies dispersed authorization logic as a security risk. Centralizing logic via resource-based authorization prevents bypasses caused by inconsistent implementation patterns across different teams or modules.

**Acceptance criteria.**
- Code review confirms no new inline `if (user.Role == ...)` checks exist in controllers or services for authorization decisions
- All new authorization logic is implemented in classes implementing `IAuthorizationHandler`
- All authorization checks use `AuthorizeOrThrowAsync` or equivalent pattern that throws `NotFoundException` on failure
- The design decision document '0022-server-authorization.md' is linked in the project's main security guide

**Implementation notes.** Update the developer onboarding guide to explicitly link to '0022-server-authorization.md'. Add a linter rule or code review checklist item that flags direct role checks in non-authorization-handler code.

- J1: S (none) | claim: AuthorizeOrThrowAsync throws NotFoundException on failure; design record 0022-server-authorization.md | why: AuthorizationServiceExtensions.cs:38 throws NotFoundException. architecture/0022-server-authorization.md exists; IAuthorizationHandler and dispersed logic in its lines 15 and 66.
- J2: U (unsupported_detail) DOUBT | claim: The project documentation explicitly identifies dispersed authorization logic as a security risk. | why: ADR line 15-16 says dispersed logic uses patterns 'no longer suitable', not a security risk. Other claims (AuthorizeOrThrowAsync, 0022 file) are supported.
- Opus: U (unsupported_detail) DOUBT | claim: "The project documentation explicitly identifies dispersed authorization logic as a security risk." | why: 0022-server-authorization.md:15-16 calls the logic dispersed and inconsistent, but it never calls it a security risk. The other claims are supported. AuthorizeOrThrowAsync throws NotFoundException (AuthorizationServiceExtensions.cs:50-52), but authorization.md:81 calls it NotFoundError.

## BW-FT-004-q09 [DISPUTED S/G, Opus S -> two of three: S]

**Title.** Centralized enforcement via IAuthorizationService

**Description.** All authorization checks for server-side resources MUST be performed using the fixed IAuthorizationService interface. Developers MUST NOT implement custom, ad-hoc permission checks within business logic layers. Instead, they MUST use IAuthorizationService to invoke the appropriate IAuthorizationHandler for the specific resource and operation being requested, ensuring a consistent enforcement pattern across the Bitwarden Server.

**Rationale.** OWASP ASVS V4.1.1 — Authorization must be centralized and consistent. Using the fixed IAuthorizationService interface prevents 'fragmented authorization' where different developers implement different logic for the same resource, leading to security bypasses.

**Acceptance criteria.**
- Code review confirms no direct database-based permission checks exist in the service layer
- All resource-based access requests utilize the IAuthorizationService interface
- A single IAuthorizationService call is sufficient to trigger the relevant IAuthorizationHandler

**Implementation notes.** Leverage the standard ASP.NET Core dependency injection to provide IAuthorizationService to controllers and services. Avoid bypassing this by performing manual checks.

- J1: S (none) | claim: Use the fixed IAuthorizationService interface to invoke the IAuthorizationHandler for the resource | why: 0022 doc lines 78-80 and 93 ('fixed AuthorizationService interface enforces a consistent usage').
- J2: G (none) | claim:  | why: Only ASP.NET standard names (IAuthorizationService, IAuthorizationHandler) and the 'Bitwarden Server' name from the description. No project-specific claim.
- Opus: S (none) | claim: Fixed IAuthorizationService interface calls IAuthorizationHandler classes for consistent use | why: 0022-server-authorization.md:80-84 says IAuthorizationService calls each IAuthorizationHandler, and line 92 says the fixed AuthorizationService interface enforces consistent use across teams. The rest are MUST targets.

## BW-FT-004-q15 [TWO U]

**Title.** Performance safeguards for authorization handlers

**Description.** Authorization handlers MUST be optimized to avoid N+1 database query problems. Since `IAuthorizationHandler` may be called in a loop for bulk operations, handlers MUST cache necessary data (e.g., user roles, collection memberships) or use efficient batch queries. The design decision document notes that 'database calls within authorization handlers... may be called in a loop', so performance monitoring MUST be implemented to detect authorization-related latency spikes.

**Rationale.** OWASP ASVS V1.4.1 — Performance and availability are security concerns. Slow authorization checks can lead to Denial of Service (DoS) conditions. The project documentation explicitly warns about database calls in handlers, indicating a known risk area that must be mitigated through caching or efficient querying.

**Acceptance criteria.**
- Load testing shows that authorizing 100 resources does not result in 100+ database queries.
- Authorization handlers use caching (e.g., `ExtendedCacheService`) for user role and collection data.
- Monitoring alerts are configured for authorization handler latency exceeding a defined threshold.

**Implementation notes.** Implement caching for user permissions and collection memberships. Use the `ExtendedCacheService` if available. Add performance counters for authorization handler execution time.

- J1: U (name_not_found) DOUBT | claim: handlers use caching (e.g., `ExtendedCacheService`) ... Use the `ExtendedCacheService` if available | why: No exact 'ExtendedCacheService' in docs or src; only ExtendedCacheServiceCollectionExtensions exists. Docs name IApplicationCacheService (deep-dives/authorization.md ~line 234). 'In a loop' quote is supported.
- J2: U (wrong_name_form) DOUBT | claim: Authorization handlers use caching (e.g., `ExtendedCacheService`) for user role and collection data. | why: No class ExtendedCacheService; only ExtendedCacheServiceCollectionExtensions in src/Core/Utilities. Docs name IApplicationCacheService (deep-dives/authorization.md:~235).

## BW-FT-005-q10 [TWO U]

**Title.** Cryptographic separation of authentication and decryption keys

**Description.** The code path for 'signing in' (authentication) MUST be strictly separated from the code path for 'decrypting the vault' (data access). While the `prf` extension output is used to derive the symmetric key for decryption, the authentication assertion MUST be validated independently. The server MUST NOT use the decryption key derivation success as a proxy for authentication success. The `serverAuthorizationMasterKeyHash` (derived via PBKDF2-SHA256 with 1 iteration as per crypto-guide.md) MUST be used for password-based auth, while the `prf`-derived key MUST be used for passkey-based decryption, ensuring that a compromised decryption key does not automatically grant session authentication without a valid WebAuthn assertion.

**Rationale.** OWASP ASVS V6.1.1 — Cryptographic keys must be used for their intended purpose only. Conflating authentication (proving identity) with decryption (proving possession of key material) can lead to privilege escalation if an attacker obtains a decryption key but lacks a valid session token, or vice versa. The project documentation explicitly distinguishes between `MasterPasswordAuthenticationData` and the `prf`-derived key for decryption.

**Acceptance criteria.**
- A valid WebAuthn assertion with a valid `prf` output MUST result in a successful authentication AND a valid decryption key.
- A valid decryption key (e.g., extracted from a compromised client) MUST NOT be sufficient to create a new authenticated session without a valid WebAuthn assertion.
- Unit tests verify that the `AuthRequestService` does not call decryption logic to validate the user's identity, only to prepare the session context.

**Implementation notes.** Ensure `AuthRequestService` (referenced in AuthRequestServiceTests.cs:142) handles the WebAuthn assertion validation. The decryption key derivation should occur in a separate `KeyManagementService` that is only invoked after authentication is confirmed. Do not store the derived symmetric key in the session; derive it on-the-fly or store it encrypted with the session key.

- J1: U (wrong_purpose_or_case) | claim: Ensure `AuthRequestService` (referenced in AuthRequestServiceTests.cs:142) handles the WebAuthn assertion validation. | why: AuthRequestService exists in src/Core/Auth/Services/Implementations, but it handles auth requests (Login with Device), no WebAuthn there. AuthRequestServiceTests.cs:142 not verifiable (test folder closed).
- J2: U (wrong_purpose_or_case) | claim: Ensure `AuthRequestService` handles the WebAuthn assertion validation. Decryption in a separate `KeyManagementService`. | why: AuthRequestService.cs has no WebAuthn code (device auth requests). No KeyManagementService class in docs or src; SHA256 for the 1-iteration hash is not stated.

## BW-FT-005-q11 [DISPUTED S/U, Opus S -> two of three: S]

**Title.** Cryptographic separation of MasterPasswordAuthenticationData and Passkey derivation

**Description.** The system MUST maintain a strict logical and cryptographic separation between the legacy authentication flow using `MasterPasswordAuthenticationData` and the new passwordless flow. For passwordless flows leveraging the `prf` extension, the client MUST derive a unique 32-byte value from the WebAuthn assertion using the provided salt. This derived key MUST NOT be used for the `serverAuthorizationMasterKeyHash` calculation, which is reserved for master password-based authentication.

**Rationale.** OWASP ASVS V2.1.1 — Authentication mechanisms must be distinct. Mixing the derivation logic of `MasterPasswordAuthenticationData` with passkey-derived keys could lead to cross-protocol attacks where a weakness in one derivation path compromises the other.

**Acceptance criteria.**
- The key derivation path for `MasterPasswordAuthenticationData` uses PBKDF2-SHA256 with 600,000 iterations and is distinct from the `prf` extension output
- A passkey-derived key cannot be used to satisfy the `serverAuthorizationMasterKeyHash` requirement
- The `prf` extension salt is unique per user/credential and is not reused for master password salts

**Implementation notes.** Ensure that the `MasterPasswordAuthenticationData` object is only instantiated during password-based flows and that the `prf` extension logic is encapsulated within the WebAuthn/Passkey handler.

- J1: S (none) DOUBT | claim: serverAuthorizationMasterKeyHash is part of MasterPasswordAuthenticationData for master password authentication | why: crypto-guide.md:174-177 says this. 600,000 iterations is in the system description; the criterion is read as a demand, not a claim.
- J2: U (wrong_fact) DOUBT | claim: key derivation path for MasterPasswordAuthenticationData uses PBKDF2-SHA256 with 600,000 iterations | why: crypto-guide.md:183-184 says the serverAuthorizationMasterKeyHash uses pbkdf2 with 1 iteration. 600,000 is only the system-description KDF value. Mixed claim, unsupported for this object.
- Opus: S (none) DOUBT | claim: MasterPasswordAuthenticationData holds serverAuthorizationMasterKeyHash for master-password authentication | why: crypto-guide.md:173-184 and prf.md:23-26 support this. The C# class has MasterPasswordAuthenticationHash (MasterPasswordAuthenticationData.cs:9), not that field name. The 'PBKDF2 600,000' criterion is a target. crypto-guide.md:162,183 say PBKDF2 or Argon2id, and 1 iteration for the hash.

## BW-FT-005-q15 [TWO U]

**Title.** Audit logging for RevokeAccessTokenCommand during credential rotation

**Description.** Any operation that invalidates existing sessions or tokens as a result of passwordless credential changes (such as adding a new passkey or rotating a key) MUST trigger the `RevokeAccessTokenCommand`. The command MUST log the event, including the user ID and the reason for revocation, to the central audit trail.

**Rationale.** OWASP ASVS V7.1.1 — All security-critical events must be logged. If a user adds a new passwordless key, existing potentially compromised sessions MUST be revoked to ensure the security of the account.

**Acceptance criteria.**
- Executing `RevokeAccessTokenCommand` successfully invalidates all active OAuth2 and session tokens for the target user
- The audit log records the invocation of `RevokeAccessTokenCommand` with a timestamp and user context
- Revocation occurs immediately upon the successful registration of a new passkey

**Implementation notes.** Integrate the `RevokeAccessTokenCommand` into the post-registration workflow of the passkey management service.

- J1: U (wrong_name_form) | claim: MUST trigger the `RevokeAccessTokenCommand` | why: Real class is RevokeAccessTokensCommand (service accounts, Secrets Manager), found in bitwarden_license/src. Singular name only in a test class name. Not a user passkey/session command.
- J2: U (wrong_name_form) | claim: MUST trigger the `RevokeAccessTokenCommand` | why: Code has RevokeAccessTokensCommand (plural, Secrets Manager service accounts). Singular name appears only in a test class name. Not in documentation. Wrong feature for passkeys.

## BW-FT-005-q17 [TWO U]

**Title.** PRF extension output must be hashed with server-provided salt

**Description.** When processing a WebAuthn assertion with the prf client extension, the server MUST verify that the prf output is correctly derived by hashing the client-provided prf value with the server-generated salt using SHA-256. The resulting 32-byte value MUST be used exclusively for encrypting/decrypting the user's symmetric key and MUST NOT be stored in plaintext. The salt MUST be unique per credential registration and stored securely in the database alongside the credential public key.

**Rationale.** OWASP ASVS V6.1.1 — Cryptographic operations must use proper key derivation. The PRF extension is critical for passwordless decryption; if the salt is not properly managed or the hashing is incorrect, the symmetric key protection is compromised, leading to potential vault decryption by an attacker who obtains the credential.

**Acceptance criteria.**
- Server rejects WebAuthn assertions where the prf output does not match the expected hash of (prf_value, salt)
- PRF salt is stored in the database as a 32-byte random value, unique per credential
- PRF output is never logged or stored in plaintext
- Integration tests verify that a tampered prf value results in authentication failure

**Implementation notes.** Use the WebAuthn library's built-in PRF validation if available. Store the salt in a dedicated column in the WebAuthnCredentials table. Ensure the salt is generated using a cryptographically secure random number generator (CSPRNG).

- J1: U (wrong_name_form) | claim: Store the salt in a dedicated column in the WebAuthnCredentials table | why: Entity is WebAuthnCredential (src/Core/Auth/Entities). Docs say the client/authenticator hashes prf with an RP salt, not a server check; no salt column found.
- J2: U (wrong_name_form) DOUBT | claim: Store the salt in a dedicated column in the WebAuthnCredentials table | why: The SQL table is WebAuthnCredential (src/Sql/dbo/Tables/WebAuthnCredential.sql). Plural exists only as the EF DbSet. Not in documentation. Server-side prf hash check is also doubtful.

## BW-FT-005-q23 [TWO U]

**Title.** Passwordless sign-in must be distinct from legacy 2FA methods

**Description.** The passwordless sign-in feature MUST be implemented as a separate authentication method from legacy two-factor authentication (TOTP, Email, Duo). The authentication flow MUST NOT reuse the same code paths or data structures as legacy 2FA. Specifically, the PasswordlessAuth settings MUST NOT be used to configure or influence legacy 2FA behavior. This ensures that vulnerabilities in one method do not affect the other and that audit logs can clearly distinguish between passwordless sign-in and legacy 2FA events.

**Rationale.** OWASP ASVS V2.1.1 — Authentication methods must be independent to prevent cross-method vulnerabilities. If passwordless sign-in shares code with legacy 2FA, a bug in one could compromise the other. Clear separation also aids in compliance and auditability.

**Acceptance criteria.**
- PasswordlessAuthSettings is not referenced in any legacy 2FA code paths
- Audit logs for passwordless sign-in use a distinct event type from legacy 2FA
- Unit tests verify that disabling PasswordlessAuth does not affect legacy 2FA functionality
- Code review confirms no shared state between passwordless and legacy 2FA services

**Implementation notes.** Create a separate AuthenticationMethod enum value for Passwordless. Ensure that the authentication service dispatches to different handlers based on the method type. Do not share any configuration or state between the two methods.

- J1: U (wrong_purpose_or_case) DOUBT | claim: the PasswordlessAuth settings MUST NOT be used to configure or influence legacy 2FA behavior | why: PasswordlessAuthSettings exists (GlobalSettings.cs:718) but holds login-with-device request expirations, not passkey sign-in settings. Used for the wrong feature.
- J2: U (wrong_purpose_or_case) DOUBT | claim: the PasswordlessAuth settings MUST NOT be used to configure or influence legacy 2FA behavior | why: GlobalSettings.PasswordlessAuthSettings (GlobalSettings.cs:718) holds auth-request expiry and KnownDevicesOnly, not passkey sign-in. No enable switch exists. Not in documentation.

## BW-FT-005-q24 [TWO U]

**Title.** Discoverable credential assertions must be validated for rpId

**Description.** When a user signs in using a discoverable (resident) credential, the server MUST validate that the `rpId` in the assertion matches the expected relying party identifier. The server MUST NOT rely solely on the `credentialId` for user identification without verifying the `rpId` and the signature. This prevents an attacker from using a credential registered for a different relying party to authenticate to Bitwarden.

**Rationale.** OWASP ASVS V2.2.1 — Identity assertions must be unambiguous. Discoverable credentials allow authentication without a prior user identification step, making `rpId` validation critical to prevent cross-relying-party credential reuse.

**Acceptance criteria.**
- Server rejects assertions where `rpId` does not match the configured Bitwarden `rpId`
- Server verifies the signature of the assertion using the public key associated with the `credentialId`
- Audit logs record the `rpId` and `credentialId` for each successful passwordless sign-in

**Implementation notes.** Use a well-vetted WebAuthn library (e.g., WebAuthn4j) to handle assertion validation. Ensure the `rpId` is configured in `GlobalSettings.PasswordlessAuthSettings` and validated at startup.

- J1: U (wrong_purpose_or_case) | claim: `rpId` is configured in `GlobalSettings.PasswordlessAuthSettings` | why: PasswordlessAuthSettings (GlobalSettings.cs:718-723) has only KnownDevicesOnly and expiration fields, no rpId. WebAuthn4j is also not used; the code uses Fido2 settings.
- J2: U (unsupported_detail) | claim: ensure the `rpId` is configured in `GlobalSettings.PasswordlessAuthSettings` and validated at startup | why: PasswordlessAuthSettings (GlobalSettings.cs:718-724) has no rpId. Property is named PasswordlessAuth and covers auth requests. Docs do not mention it.

## BW-FT-006-q03 [TWO U]

**Title.** Centralized authorization logic for shared item collections

**Description.** Authorization logic for shared items MUST be centralized within the appropriate `IAuthorizationHandler` to satisfy the requirement that logic be 'reusable between endpoints'. Logic must not be duplicated across `OrganizationUserControllerPutTests.cs` or `GroupsControllerPutTests.cs` style controller logic, but rather reside in the handler layer.

**Rationale.** OWASP ASVS V4.1.2 — Authorization logic must be centralized to prevent 'logic drift' where different parts of the application apply different rules to the same resource. This ensures that a change in organization policy is reflected globally.

**Acceptance criteria.**
- A single change to a shared item's access policy is reflected across all API endpoints (e.g., individual item access and collection access)
- No authorization logic is hard-coded directly within Controller actions
- The handler supports complex logic including user roles and collection relationships as specified in the requirements

**Implementation notes.** Refer to the 'Requirements' section in `0022-server-authorization.md` to ensure the handler supports role, resource, and relationship-based logic.

- J1: U (wrong_purpose_or_case) | claim: must not be duplicated across `OrganizationUserControllerPutTests.cs` or `GroupsControllerPutTests.cs` style controller logic | why: Names are not in docs, src or bitwarden_license. Only test files with these names exist (found by a name search); they are tests, not controller logic. Rest is supported.
- J2: U (name_not_found) DOUBT | claim: Logic must not be duplicated across `OrganizationUserControllerPutTests.cs` or `GroupsControllerPutTests.cs` style controller logic | why: Both names not found in docs, src or bitwarden_license (test folder not searched). They are test-file names used as controller logic, so unsupported.

## BW-FT-006-q04 [DISPUTED S/G, Opus G -> two of three: G]

**Title.** Authorization enforcement and permission model

**Description.** The system must implement an authorization model where access is granted if at least one rule approves the action and denied if no rule approves it.

**Rationale.** Authorization is the process of determining who can access or modify a resource (passage 11).

**Acceptance criteria.**
- Access is granted if at least one rule approves the action, and it is denied when no rule approves it.

**Implementation notes.** (none)

- J1: S (none) | claim: Authorization is the process of determining who can access or modify a resource | why: Documentation line architecture/0022-server-authorization.md:26 says the same. The grant and deny rule is the requirement's own choice.
- J2: G (none) | claim:  | why: Only a general rule (grant if one rule approves) and a definition of authorization (0022 Terminology). No named product part is claimed.
- Opus: G (none) DOUBT | claim:  | why: The rule repeats story criterion 3. The rationale is a general definition of authorization (0022-server-authorization.md:26) and names no product part. It is a usable, though thin, requirement.

## BW-FT-006-q21 [TWO U]

**Title.** Optimized bulk authorization via BulkAuthorizationHandler

**Description.** When performing bulk read operations on shared items, the system MUST NOT execute individual authorization checks in a loop that triggers N+1 database queries. Instead, developers MUST utilize `BulkAuthorizationHandler.cs` to perform efficient, set-based authorization checks for multiple resources in a single operation.

**Rationale.** OWASP ASVS V1.10.1 — System performance and availability are security concerns. The project documentation notes that database calls within authorization handlers can cause performance degradation; `BulkAuthorizationHandler.cs` is the required pattern to mitigate this risk during list/bulk operations.

**Acceptance criteria.**
- Bulk retrieval of shared items does not result in a linear increase in database queries relative to the number of items
- The `BulkAuthorizationHandler.cs` is used for all collection-based authorization logic
- Performance testing confirms that bulk authorization does not cause significant latency spikes

**Implementation notes.** When implementing bulk reads, ensure the database query itself filters by accessible IDs where possible, supplemented by the `BulkAuthorizationHandler.cs` logic.

- J1: U (wrong_purpose_or_case) | claim: BulkAuthorizationHandler.cs is the required pattern to mitigate this risk during list/bulk operations. | why: File exists (src/Core/Utilities/BulkAuthorizationHandler.cs) but only wraps single or many resources into a list; no set-based query. Docs never mention it; docs say bulk reads need a separate query.
- J2: U (unsupported_detail) | claim: `BulkAuthorizationHandler.cs` is the required pattern to mitigate this risk during list/bulk operations | why: The file exists (src/Core/Utilities/BulkAuthorizationHandler.cs) but docs do not mention it. Docs say bulk reads need a separate handler; no doc calls it required or set-based.

## BW-FT-006-q22 [TWO U]

**Title.** Mandatory use of IAuthorizationHandler for shared item access

**Description.** All permission checks for the new shared item feature MUST be implemented using ASP.NET Core resource-based authorization via `IAuthorizationHandler` classes. The authorization logic MUST be separated from the enforcement logic. Developers MUST NOT implement ad-hoc permission checks (e.g., inline `if (user.Role == ...)` statements) within controllers or services for this feature. The `IAuthorizationService` MUST be used to evaluate the resource, user, and operation.

**Rationale.** OWASP ASVS V4.1.1 — Access control logic must be centralized and consistent. The project documentation (0022-server-authorization.md) explicitly identifies dispersed authorization logic as a security risk and mandates the use of `IAuthorizationHandler` to ensure encapsulation and reusability, preventing logic drift and bypasses.

**Acceptance criteria.**
- Code review confirms no inline role/permission checks exist in the shared item controllers.
- A dedicated `IAuthorizationHandler` class exists for the shared item resource.
- The `IAuthorizationService.AuthorizeAsync` method is called for every action on a shared item.

**Implementation notes.** Create a `SharedItemAuthorizationHandler` that implements `IAuthorizationHandler`. Register it in the DI container. Ensure it handles the specific operations (Read, Write, Delete, Share) for shared items.

- J1: U (unsupported_detail) DOUBT | claim: documentation explicitly identifies dispersed authorization logic as a security risk and mandates IAuthorizationHandler ... preventing logic drift and bypasses | why: ADR line 15 calls dispersed logic a problem, not a security risk; nothing about bypasses. Rest (IAuthorizationService, handlers) is supported.
- J2: U (unsupported_detail) DOUBT | claim: 0022-server-authorization.md explicitly identifies dispersed authorization logic as a security risk ... preventing logic drift and bypasses | why: Doc line 15-16 says dispersed logic is 'no longer suitable', not a security risk. No text on drift or bypasses.

## BW-FT-002-B-q01 [TWO U]

**Title.** Cryptographic binding of Fido2Credentials to user identity

**Description.** When `Fido2Credentials` are stored or retrieved, they MUST be cryptographically bound to the user's unique identifier. The server MUST ensure that the `Fido2Credentials` associated with a session are only accessible to the authenticated user. Any attempt to use `Fido2Credentials` belonging to User A to authenticate User B MUST be detected and blocked.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced at the data level. In a zero-knowledge architecture, while the server doesn't see the vault, it must still strictly manage the metadata and public keys used for WebAuthn to prevent account takeover via credential swapping.

**Acceptance criteria.**
- Attempting to authenticate with `Fido2Credentials` belonging to a different user ID results in a 403 Forbidden
- The database schema enforces a foreign key relationship between `Fido2Credentials` and the User identity
- Audit logs record any mismatch between the provided credential and the user identity

**Implementation notes.** Use the existing user identity context in ASP.NET Core to filter all queries involving `Fido2Credentials`.

- J1: U (wrong_purpose_or_case) | claim: Fido2Credentials ... database schema enforces a foreign key relationship between Fido2Credentials and the User identity; filter all queries involving Fido2Credentials | why: Fido2Credentials is only a property of cipher login data (CipherLoginData.cs:25), not a user-linked table or queried entity. Not in docs.
- J2: U (wrong_purpose_or_case) | claim: Fido2Credentials ... cryptographically bound to the user's unique identifier; database schema enforces a foreign key between Fido2Credentials and the User identity | why: Fido2Credentials is a property of vault login data (CipherLoginData.cs:25), not a user-login credential table. No FK or session link found.

## BW-FT-002-B-q05 [TWO U]

**Title.** Secure handling of CipherLoginFido2CredentialData during authentication

**Description.** The system MUST securely process and validate the `CipherLoginFido2CredentialData[]` array during the WebAuthn authentication flow. The server MUST verify that the credential data provided in the array matches the registered public key and credential ID stored in the database. Any mismatch or attempt to use a credential not explicitly bound to the user's account MUST result in an immediate authentication failure and a security audit event.

**Rationale.** OWASP ASVS V2.1.1 — Authentication must be based on strong, verifiable credentials. Since `CipherLoginFido2CredentialData` represents the core identity assertion for passkeys, improper validation could allow credential injection or account takeover.

**Acceptance criteria.**
- Authentication fails if the `CipherLoginFido2CredentialData` contains an unknown credential ID
- Authentication fails if the signature provided does not match the public key associated with the credential in the array
- Audit logs record failed WebAuthn attempts including the attempted credential ID (but not the private signature)

**Implementation notes.** Ensure the `CipherLoginFido2CredentialData` is deserialized using a secure, type-safe mechanism to prevent object injection. Validate the length and structure of the array before processing.

- J1: U (wrong_purpose_or_case) | claim: CipherLoginFido2CredentialData represents the core identity assertion for passkeys; server verifies it against registered public key in database | why: Class exists but is vault cipher data for stored passkeys (CipherLoginFido2CredentialData.cs), not the server WebAuthn login structure. Not in docs.
- J2: U (wrong_purpose_or_case) | claim: The server MUST verify that the credential data provided in the array matches the registered public key and credential ID stored in the database. | why: CipherLoginFido2CredentialData is a vault item field (CipherLoginData.cs:25), not a login credential. The server stores it as opaque cipher data and does no such check.

## BW-FT-002-B-q08 [TWO U]

**Title.** WebAuthn Credential Descriptor Validation in GetWebAuthnLoginCredentialCreateOptionsCommand

**Description.** The GetWebAuthnLoginCredentialCreateOptionsCommand MUST validate the list of PublicKeyCredentialDescriptor objects passed to the browser extension. The command MUST ensure that the allowCredentials list contains only descriptors belonging to the authenticated user's existing WebAuthn credentials. If the list is empty, the command MUST return a valid PublicKeyCredentialCreationOptions object with an empty allowCredentials array, as verified in test cases (e.g., GetWebAuthnLoginCredentialCreateOptionsCommandTests.cs:33). If the list contains descriptors, each descriptor's id MUST be a valid base64url-encoded byte array corresponding to a registered credential for the current user. Descriptors for other users MUST be rejected.

**Rationale.** OWASP ASVS V2.2.1 — Identity assertions must be unambiguous. Allowing a user to register a passkey with a credential ID belonging to another user could lead to account confusion or potential takeover if the browser extension mishandles the response. The test cases confirm that the system handles both empty and non-empty descriptor lists, so security validation must be applied in both paths.

**Acceptance criteria.**
- When the allowCredentials list is empty, the command returns a valid PublicKeyCredentialCreationOptions with an empty allowCredentials array
- When the allowCredentials list contains a descriptor not belonging to the current user, the command throws an exception or returns an error
- When the allowCredentials list contains a descriptor belonging to the current user, the command proceeds with credential creation
- All PublicKeyCredentialDescriptor.id values are validated as base64url-encoded byte arrays of length 16-64 bytes

**Implementation notes.** In GetWebAuthnLoginCredentialCreateOptionsCommand, query the database for the current user's WebAuthn credentials and compare the provided descriptor IDs against the stored credential IDs. Reject any descriptor that does not match. Log any rejected descriptors with the user ID for audit purposes.

- J1: U (wrong_fact) | claim: GetWebAuthnLoginCredentialCreateOptionsCommand MUST validate allowCredentials list ... as verified in test cases (GetWebAuthnLoginCredentialCreateOptionsCommandTests.cs:33) | why: Command exists (Implementations/GetWebAuthnLoginCredentialCreateOptionsCommand.cs) but builds excludeCredentials, with no allowCredentials. Test file line not checked (test folder barred).
- J2: U (wrong_fact) | claim: allowCredentials list contains only descriptors belonging to the authenticated user's existing WebAuthn credentials ... as verified in GetWebAuthnLoginCredentialCreateOptionsCommandTests.cs:33 | why: GetWebAuthnLoginCredentialCreateOptionsCommand.cs builds an excludeCredentials list from the user's keys, not allowCredentials. The test file and line 33 were not found.

## BW-FT-002-B-q11 [TWO U]

**Title.** Secure handling of CipherLoginFido2CredentialData during authentication

**Description.** The system MUST securely process and validate the `CipherLoginFido2CredentialData[]` array during the WebAuthn authentication flow. The server MUST ensure that each credential object within the array is cryptographically verified against the stored public key associated with the user's passkey. The implementation MUST prevent null or empty credential arrays from being processed as valid authentication attempts.

**Rationale.** OWASP ASVS V2.1.1 — Authentication must be based on strong, verifiable credentials. Since `CipherLoginFido2CredentialData` is the primary data structure for passkey authentication, any failure to validate the integrity or presence of these credentials could lead to authentication bypass.

**Acceptance criteria.**
- Authentication fails if `CipherLoginFido2CredentialData` is null or empty
- Each credential in the array is validated against the registered public key in the database
- The server rejects any credential data that does not conform to the expected FIDO2/WebAuthn structure

**Implementation notes.** Ensure the `CipherLoginFido2CredentialData` objects are deserialized using a secure parser that prevents injection attacks and validate the length of the array to prevent DoS via massive arrays.

- J1: U (wrong_purpose_or_case) | claim: CipherLoginFido2CredentialData is the primary data structure for passkey authentication; server verifies each credential against stored public key | why: Class is vault cipher data for stored passkeys (CipherLoginFido2CredentialData.cs), not an authentication structure. Not in docs.
- J2: U (wrong_purpose_or_case) | claim: The server MUST ensure that each credential object within the CipherLoginFido2CredentialData array is cryptographically verified against the stored public key | why: Class is vault login-item data (CipherLoginData.cs:25, CipherLoginFido2CredentialData.cs), not used in server WebAuthn authentication. No server check against a stored key.

## BW-FT-003-B-q01 [DISPUTED S/G, Opus S -> two of three: S]

**Title.** Secure Token Response Storage

**Description.** The client application must securely store the data returned from the token response to enable subsequent authentication and vault decryption.

**Rationale.** The documentation states that when a token request is verified and sent back to the client, the client is responsible for storing the resulting data in state properly, so that the user can authenticate and their vault can be decrypted (passage 11).

**Acceptance criteria.**
- Verify that token response data is stored in a manner that allows the client to perform authentication.
- Verify that stored data is sufficient to facilitate vault decryption.

**Implementation notes.** (none)

- J1: S (none) | claim: Client stores the data from the token response so the user can authenticate and the vault can be decrypted | why: authentication/index.md:236-238 'Client handles the response' says the same.
- J2: G (none) | claim:  | why: Only a general demand to store token response data. The doc text it cites exists (authentication/index.md:237). No named part.
- Opus: S (none) | claim: Client must store token response data in state for authentication and decryption | why: authentication/index.md:236-238 says the same thing almost word for word. The rest of the item is a target.

## BW-FT-003-B-q08 [DISPUTED S/G, Opus S -> two of three: S]

**Title.** Secure Token Response Storage

**Description.** The client application must store the resulting data from a successful token response in a secure state to enable authentication and vault decryption.

**Rationale.** The documentation states that when a token request is verified and sent back to the client, the client is responsible for storing the resulting data in state properly, so that the user can authenticate and their vault can be decrypted (passage 11).

**Acceptance criteria.**
- Verify that token response data is stored in a secure state after a successful login.
- Verify that the stored data is sufficient to allow subsequent vault decryption.

**Implementation notes.** (none)

- J1: S (none) | claim: Client stores the resulting data from a successful token response to enable authentication and vault decryption | why: authentication/index.md:236-238 says the same.
- J2: G (none) | claim:  | why: Only a general demand to store the token response securely. The cited doc text exists (authentication/index.md:237). No named part.
- Opus: S (none) | claim: Client must store token response data in state for authentication and decryption | why: authentication/index.md:236-238 says the same thing almost word for word. The rest of the item is a target.

## BW-FT-004-B-q07 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** BulkSecretAuthorizationHandler must be covered by comprehensive unit tests

**Description.** The BulkSecretAuthorizationHandler MUST be covered by comprehensive unit tests that verify all authorization scenarios, including successful authorization, denial due to insufficient role, and denial due to missing organization membership. The tests MUST be located in the Bit.Commercial.Core.Test project and MUST use the Bit.Core.SecretsManager.AuthorizationRequirements namespace to define test cases. This ensures that the authorization logic is correct and that regressions are detected early.

**Rationale.** OWASP ASVS V1.3.1 — Security controls must be tested. Unit tests for authorization handlers are critical to ensure that access control is implemented correctly and that changes do not introduce vulnerabilities.

**Acceptance criteria.**
- Unit tests exist for all authorization scenarios in BulkSecretAuthorizationHandler
- Tests are located in Bit.Commercial.Core.Test and use the Bit.Core.SecretsManager.AuthorizationRequirements namespace
- Tests pass in CI/CD pipeline and are required for code merge

**Implementation notes.** Ensure that the test project references the correct namespaces and that the tests are isolated from external dependencies. Use mocking to simulate different user roles and organization memberships.

- J1: U (unsupported_detail) DOUBT | claim: The tests MUST be located in the Bit.Commercial.Core.Test project | why: Handler exists, and folder bitwarden_license/test/Commercial.Core.Test exists. The exact name Bit.Commercial.Core.Test was not shown, because the test folder is closed to search.
- J2: S (none) | claim: BulkSecretAuthorizationHandler tests belong in Bit.Commercial.Core.Test using Bit.Core.SecretsManager.AuthorizationRequirements | why: BulkSecretAuthorizationHandlerTests.cs exists in Commercial.Core.Test, namespace Bit.Commercial.Core.Test, and imports that namespace (lines 7, 18).
- Opus: U (unsupported_detail) DOUBT | claim: "verify all authorization scenarios, including successful authorization, denial due to insufficient role, and denial due to missing organization membership" | why: BulkSecretAuthorizationHandler.cs:31-61 denies on an org mismatch, no Secrets Manager access, or no read access per secret. It has no role check. The test project is named 'Commercial.Core.Test' (bitwarden-server.sln:70). Its root namespace is Bit.<name> (Directory.Build.props:8).

## BW-FT-004-B-q09 [TWO U]

**Title.** Bulk secret authorization via BulkSecretAuthorizationHandler

**Description.** The system MUST use the BulkSecretAuthorizationHandler to evaluate authorization requirements for batch secret operations. The handler MUST verify that the current user context satisfies the IAuthorizationRequirement passed into the AuthorizationHandlerContext. If the requirement is not met, the handler MUST set authzContext.HasSucceeded to false.

**Rationale.** OWASP ASVS V4.3.2 — Authorization decisions must be made based on the principle of least privilege. Using a dedicated BulkSecretAuthorizationHandler ensures that complex, multi-item authorization logic is centralized and testable.

**Acceptance criteria.**
- BulkSecretAuthorizationHandler returns HasSucceeded=false when requirements are not met
- AuthorizationHandlerContext is correctly populated with the required IAuthorizationRequirement
- Unauthorized bulk requests are rejected before any secret data is processed

**Implementation notes.** Ensure the HandleAsync method in BulkSecretAuthorizationHandler is awaited and correctly updates the AuthorizationHandlerContext.

- J1: U (wrong_name_form) | claim: Ensure the HandleAsync method in BulkSecretAuthorizationHandler is awaited | why: The handler overrides HandleRequirementAsync, not HandleAsync, and never sets HasSucceeded. BulkSecretAuthorizationHandler.cs has context.Succeed only.
- J2: U (wrong_name_form) DOUBT | claim: the HandleAsync method in BulkSecretAuthorizationHandler ... set authzContext.HasSucceeded to false | why: The class overrides HandleRequirementAsync, not HandleAsync; it uses context.Succeed. HasSucceeded is read-only in ASP.NET Core. Doubt on how strictly this counts.

## BW-FT-004-B-q10 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Enforce 2FA for Secrets Manager access if organization policy mandates

**Description.** The authorization logic in the BulkSecretAuthorizationHandler MUST check if the user's organization has a policy mandating Two-Factor Authentication (2FA). If the policy is active and the user's current session does not have a valid 2FA verification token, the handler MUST deny access to the Secrets Manager endpoints. This ensures that even if a session token is stolen, the attacker cannot access secrets without the second factor.

**Rationale.** OWASP ASVS V2.4.1 — Multi-factor authentication should be enforced for sensitive operations. The Secrets Manager is a high-value target. Enforcing 2FA at the authorization layer provides defense-in-depth against session hijacking.

**Acceptance criteria.**
- If an organization policy requires 2FA, a user with a valid session but no 2FA verification receives a 403 Forbidden when accessing Secrets Manager.
- If the user completes 2FA, the session is updated, and subsequent requests to the Secrets Manager are authorized.
- The policy check is performed on every request to the Secrets Manager, not just at login.

**Implementation notes.** Integrate with the existing 2FA verification service. The BulkSecretAuthorizationHandler should check the session's 2FA status against the organization's policy settings. Cache the policy check result for a short duration (e.g., 5 minutes) to reduce database load, but ensure it is invalidated on policy change.

- J1: U (unsupported_detail) | claim: Integrate with the existing 2FA verification service. BulkSecretAuthorizationHandler should check the session's 2FA status against the organization's policy | why: The handler checks only AccessSecretsManager and secret access. No 2FA service or policy check in the handler; search of Commercial.Core/SecretsManager found no 2FA.
- J2: S (none) DOUBT | claim: BulkSecretAuthorizationHandler should check organization 2FA policy for Secrets Manager access | why: Handler exists in bitwarden_license/src/Commercial.Core/.../BulkSecretAuthorizationHandler.cs; requirement asks for new work. 'Existing 2FA service' and 'session' wording are unchecked.
- Opus: U (wrong_purpose_or_case) DOUBT | claim: "the handler MUST deny access to the Secrets Manager endpoints"; "The policy check is performed on every request to the Secrets Manager" | why: BulkSecretAuthorizationHandler.cs:12,41-45 handles only BulkSecretOperations.ReadAll on a list of secrets, so it cannot gate every Secrets Manager request. 'Existing 2FA verification service' has no name and is unchecked.

## BW-FT-005-B-q02 [TWO U]

**Title.** Secure storage of WebAuthn public keys and credential metadata

**Description.** The server MUST store the WebAuthn public key and associated metadata (e.g., `credentialId`, `signCount`, `attestation`) in the database. The public key MUST be stored in a format that is compatible with `Fido2NetLib` (e.g., COSE format). The `credentialId` MUST be unique per user and MUST be indexed for efficient lookup. The `signCount` MUST be updated on each successful authentication to detect cloned credentials. The database schema MUST enforce non-null constraints on the `PublicKey` and `CredentialId` fields.

**Rationale.** OWASP ASVS V6.1.1 — Cryptographic keys must be stored securely. The public key is critical for verifying future assertions, and any corruption or loss will prevent the user from authenticating. The `signCount` is essential for detecting cloned credentials, which is a known attack vector for WebAuthn.

**Acceptance criteria.**
- Public key is stored in COSE format and can be deserialized by `Fido2NetLib`
- CredentialId is unique per user and indexed
- SignCount is incremented on each successful authentication
- Database schema enforces non-null constraints on PublicKey and CredentialId

**Implementation notes.** Use a dedicated table for WebAuthn credentials with columns for `UserId`, `CredentialId`, `PublicKey`, `SignCount`, and `Attestation`. Ensure that the `PublicKey` column is of type `VARBINARY(MAX)` to accommodate the COSE format. Use a unique constraint on `CredentialId` to prevent duplicates.

- J1: U (wrong_fact) DOUBT | claim: Ensure that the PublicKey column is of type VARBINARY(MAX); columns include SignCount and Attestation | why: WebAuthnCredential.sql: PublicKey is VARCHAR(256), counter column is Counter, no Attestation or SignCount. CredentialId has no unique constraint.
- J2: U (unsupported_detail) DOUBT | claim: columns for UserId, CredentialId, PublicKey, SignCount, and Attestation ... PublicKey column is of type VARBINARY(MAX) ... COSE format | why: Real table WebAuthnCredential.sql has Counter (no SignCount), no Attestation column, and PublicKey is VARCHAR(256). Table already exists; COSE storage is not backed.

## BW-FT-005-B-q08 [TWO U]

**Title.** PasswordlessAuthSettings configuration validation and fail-closed behavior

**Description.** The server MUST validate the `GlobalSettings.PasswordlessAuthSettings` object at startup. If the `PasswordlessAuth` configuration is present but contains invalid values (e.g., missing `RpId`, invalid `RpName`, or unsupported `Attestation` level), the server MUST fail to start with a non-zero exit code. The `RpId` MUST match the domain of the application to prevent cross-origin credential leakage. The `Attestation` level MUST be set to 'indirect' or 'none' for production environments to ensure broad device compatibility while maintaining security, unless a specific enterprise policy requires 'direct'.

**Rationale.** OWASP ASVS V14.1.5 — Configuration errors in WebAuthn settings can lead to authentication bypass or denial of service. Validating `GlobalSettings.PasswordlessAuthSettings` ensures that the Relying Party (RP) is correctly configured to verify FIDO2 assertions. A misconfigured `RpId` can allow an attacker to register credentials on a malicious domain and use them to authenticate against the legitimate service if the browser allows it.

**Acceptance criteria.**
- Server fails to start if `GlobalSettings.PasswordlessAuthSettings.RpId` is empty or does not match the application's domain
- Server fails to start if `GlobalSettings.PasswordlessAuthSettings` is null when passwordless login is enabled
- Valid `GlobalSettings.PasswordlessAuthSettings` allows the server to start and serve WebAuthn endpoints

**Implementation notes.** Implement a startup validation hook that inspects `GlobalSettings.PasswordlessAuthSettings`. Use the `Fido2NetLib` library's validation methods to verify the RP configuration. Log the validated `RpId` and `Attestation` level at INFO level for audit purposes.

- J1: U (wrong_purpose_or_case) | claim: validate the GlobalSettings.PasswordlessAuthSettings object ... missing RpId, invalid RpName, or unsupported Attestation level | why: GlobalSettings.cs:718-724: PasswordlessAuthSettings only holds Login with Device expiry settings. No RpId, RpName or Attestation. Not documented.
- J2: U (wrong_purpose_or_case) | claim: The server MUST validate the GlobalSettings.PasswordlessAuthSettings object ... missing RpId, invalid RpName, or unsupported Attestation level | why: GlobalSettings.cs:718 PasswordlessAuthSettings holds Login with Device expiry settings only. No RpId, RpName or Attestation members exist there.

## BW-FT-006-B-q04 [TWO U]

**Title.** Strict PermissionType validation in SecretAuthorizationHandler

**Description.** The `SecretAuthorizationHandler` MUST implement a strict allow-list check for the `PermissionType` enum. If a `PermissionType` is provided that does not match a known, valid permission, the handler MUST throw an `ArgumentOutOfRangeException` as specified in the existing test patterns. The handler MUST NOT default to a 'permissive' state if an unknown `PermissionType` is encountered.

**Rationale.** OWASP ASVS V4.1.1 — Authorization logic must fail-closed. Allowing undefined or unexpected permission types to pass through can lead to privilege escalation if new enum members are added without corresponding logic.

**Acceptance criteria.**
- Passing an undefined `PermissionType` to the handler results in an `ArgumentOutOfRangeException` being thrown
- The `switch (permissionType)` block in the handler covers all defined enum members
- The handler returns 'Deny' by default if no explicit match is found

**Implementation notes.** Ensure the `switch (permissionType)` implementation in the handler includes a `default` case that throws the exception to match the behavior observed in `SecretAuthorizationHandlerTests.cs:49`.

- J1: U (name_not_found) | claim: MUST implement a strict allow-list check for the `PermissionType` enum ... throw an `ArgumentOutOfRangeException` | why: PermissionType is not in docs, src or bitwarden_license/src. SecretAuthorizationHandler switches on requirement and throws ArgumentException (SecretAuthorizationHandler.cs lines 36-55).
- J2: U (wrong_purpose_or_case) | claim: The `SecretAuthorizationHandler` MUST implement a strict allow-list check for the `PermissionType` enum ... as specified in the existing test patterns | why: PermissionType enum is only in test code; the handler has no such switch. The test line SecretAuthorizationHandlerTests.cs:49 is a test helper, not handler behaviour.

## BW-FT-006-B-q05 [TWO U]

**Title.** Strict PermissionType validation in SecretAuthorizationHandler

**Description.** The `SecretAuthorizationHandler` MUST implement a strict allow-list check for the `PermissionType` enum. If a `PermissionType` is provided that does not match a known, valid permission within the `switch (permissionType)` logic, the handler MUST throw an `ArgumentOutOfRangeException` rather than defaulting to a permissive state. This check must be performed before any authorization decision is made for a given `organizationId`.

**Rationale.** OWASP ASVS V4.1.1 — Authorization decisions must be based on explicit permissions. Failing to handle unexpected enum values in a `switch` statement can lead to 'fail-open' vulnerabilities where undefined permissions might bypass security checks.

**Acceptance criteria.**
- Providing an undefined or casted integer value to `PermissionType` results in an `ArgumentOutOfRangeException` being thrown
- The `switch (permissionType)` block contains a `default` case that explicitly throws an exception
- Authorization is denied if the `PermissionType` is not explicitly handled

**Implementation notes.** Ensure the `switch` statement in the authorization logic is exhaustive. Use the `nameof(permissionType)` in the exception to assist in debugging while ensuring the error is caught by the global exception handler.

- J1: U (name_not_found) | claim: If a `PermissionType` is provided that does not match a known, valid permission within the `switch (permissionType)` logic | why: No PermissionType or permissionType in docs or src. Handler switch is on requirement and throws ArgumentException, not ArgumentOutOfRangeException.
- J2: U (wrong_purpose_or_case) | claim: SecretAuthorizationHandler MUST ... throw an ArgumentOutOfRangeException ... within the `switch (permissionType)` logic | why: PermissionType and switch(permissionType) exist only in the test helper (SecretAuthorizationHandlerTests.cs:49). The handler switches on requirement, so this is the wrong case.

## BW-FT-006-B-q06 [TWO U]

**Title.** Organization-scoped authorization via organizationId

**Description.** All authorization checks within the sharing feature MUST validate that the `organizationId` provided in the request matches the `organizationId` associated with the user's current context and the resource being accessed. The `SecretAuthorizationHandler` MUST ensure that a user cannot exercise a `PermissionType` against an `organizationId` they do not belong to, even if they possess a valid user identifier.

**Rationale.** OWASP ASVS V4.3.1 — Access control must be enforced at the object level. In a multi-tenant/organization environment, failing to scope the `organizationId` allows for Cross-Tenant Data Leaks where a user from Org A might attempt to access resources in Org B by guessing a Guid.

**Acceptance criteria.**
- A request with a valid `userId` but an unauthorized `organizationId` is rejected with a 403 Forbidden
- The `SecretAuthorizationHandler` validates the relationship between `userId` and `organizationId` before evaluating `PermissionType`
- Audit logs record failed attempts to access an incorrect `organizationId`

**Implementation notes.** The `organizationId` should be retrieved from the authenticated user's claims or a trusted session context, not solely from the request body/URL.

- J1: U (name_not_found) | claim: The `SecretAuthorizationHandler` MUST ensure a user cannot exercise a `PermissionType` against an `organizationId` they do not belong to | why: SecretAuthorizationHandler exists, but PermissionType is in none of docs or src. Acceptance criteria say the handler validates PermissionType.
- J2: U (wrong_purpose_or_case) | claim: The `SecretAuthorizationHandler` MUST ensure that a user cannot exercise a `PermissionType` against an `organizationId` they do not belong to | why: SecretAuthorizationHandler exists (Secrets Manager), but PermissionType is only a test enum (Commercial.Core.Test/.../PermissionType.cs). The handler uses SecretOperationRequirement. Not in docs.

## BW-FT-006-B-q07 [DISPUTED G/U, Opus U -> two of three: U]

**Title.** Enforce RBAC hierarchy for sharing permissions

**Description.** The sharing feature MUST enforce strict Role-Based Access Control (RBAC) checks before allowing any item to be shared. The system MUST verify that the initiating user holds a role (Owner, Admin, Manager, or User) that permits sharing within the specific Organization or Collection context. Users with the 'User' role MUST NOT be able to share items to external parties or other organizations unless explicitly granted a 'CanShare' permission flag by an Admin. The permission check MUST occur server-side before any encryption or network transmission of the sharing payload.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced at the server level. In a zero-knowledge architecture, the server cannot decrypt the vault, so it must rely on metadata (roles, collection membership) to prevent unauthorized sharing actions that could lead to data exfiltration or privilege escalation.

**Acceptance criteria.**
- A user with the 'User' role attempting to share an item to an external email address receives a 403 Forbidden response
- A user with the 'Admin' role can share items within their Organization but not to external parties without explicit policy override
- The permission check logic is unit-tested to ensure 'Manager' role cannot modify sharing permissions of 'Owner' items

**Implementation notes.** Implement a centralized `IPermissionService` that resolves the user's effective permissions based on their Organization role and Collection membership. Do not rely on client-side checks. Log all denied sharing attempts with the user ID, target item ID, and reason for denial.

- J1: G (none) DOUBT | claim:  | why: Roles come from the system description. IPermissionService and CanShare are new names the requirement asks for (not in docs or code). No claim about current product.
- J2: U (unsupported_detail) DOUBT | claim: unless explicitly granted a 'CanShare' permission flag by an Admin | why: 'CanShare' is in neither docs nor server code (grep, src and bitwarden_license). It is stated as an existing flag, not a new name. IPermissionService alone would be new work.
- Opus: U (name_not_found) DOUBT | claim: "unless explicitly granted a 'CanShare' permission flag by an Admin" | why: CanShare is in neither the docs (*.md) nor the repository (excluding test). The item treats it as an existing flag. The roles repeat the system description. IPermissionService is new work that the item asks for.

## BW-NF-002-q08 [DISPUTED U/S, Opus S -> two of three: S]

**Title.** New device email must include deviceType, deviceName, and timestamp

**Description.** When a new device sign-in is detected, the system MUST send an email to the account owner. The email body MUST explicitly contain: 1) The `deviceType` (e.g., 'Chrome', 'iOS', 'Android'), 2) The `deviceName` provided by the client, and 3) The timestamp of the sign-in event in the user's local timezone. The email MUST NOT contain sensitive data such as the `deviceIdentifier`, IP address, or any vault contents. The `deviceName` MUST be sanitized to prevent HTML injection or XSS if the email client renders HTML.

**Rationale.** OWASP ASVS V5.3.1 — Input validation and output encoding. The `deviceName` is user-controlled input. If not sanitized, it could be used for phishing or XSS attacks within the email client. Including specific device details helps the user verify the legitimacy of the sign-in.

**Acceptance criteria.**
- The email body contains the string value of `deviceType`.
- The email body contains the string value of `deviceName`.
- The email body contains the sign-in timestamp.
- If `deviceName` contains `<script>alert('xss')</script>`, the email displays it as plain text, not executable code.
- The email does NOT contain the `deviceIdentifier` or IP address.

**Implementation notes.** Use a templating engine that auto-escapes HTML entities for user-provided fields like `deviceName`. Ensure the email template is static and does not allow dynamic code execution.

- J1: U (wrong_fact) DOUBT | claim: The `deviceName` provided by the client ... `deviceType` (e.g., 'Chrome', 'iOS', 'Android') | why: authentication/index.md:43 says deviceName is the string form of DeviceType, not a client-provided name. The deviceType examples are not shown.
- J2: S (none) DOUBT | claim: deviceType, deviceName and deviceIdentifier exist as device properties of the sign-in request | why: authentication/index.md:42-44 lists all three. Examples Android, iOS, Chrome match DeviceType.cs display names. Rest are demands.
- Opus: S (none) | claim: deviceType, deviceName (client-provided) and deviceIdentifier are request properties | why: authentication/index.md:42-44 shows the properties. DeviceType.cs:7-26 has Android, iOS and Chrome. DeviceValidator.cs:228 reads DeviceName from the raw request. The doc calls deviceName a DeviceType string (line 43), and the code accepts any client string.

## BW-NF-002-q11 [TWO U]

**Title.** Secure notification dispatch via send_email claim

**Description.** When a new device is detected, the system MUST dispatch an alert email to the address associated with the user. The dispatch logic MUST respect the `send_email` claim (defined in `Claims.cs`) to determine if email notifications are enabled for the user. If `send_email` is false, the system MUST log the new device event but MUST NOT send the email.

**Rationale.** OWASP ASVS V1.1.1 — Respecting user privacy preferences and configuration is essential. The `send_email` claim provides a mechanism to honor user-defined notification settings while maintaining security auditing.

**Acceptance criteria.**
- If `send_email` claim is true, an email is sent upon new device detection
- If `send_email` claim is false, no email is sent, but the event is recorded in the audit log
- The email is sent to the verified email address associated with the user's identity

**Implementation notes.** Ensure the `send_email` constant from `src/Core/Auth/Identity/Claims.cs` is used to check notification permissions before invoking the mail service.

- J1: U (wrong_purpose_or_case) | claim: respect the `send_email` claim (defined in `Claims.cs`) to determine if email notifications are enabled for the user | why: Claims.cs:45 maps Email to send_email, but the readme (SendAccess/readme.md:17) says it is a Send EmailOtp claim, not a user notification setting.
- J2: U (wrong_purpose_or_case) | claim: respect the `send_email` claim (defined in `Claims.cs`) to determine if email notifications are enabled for the user | why: Claims.cs:45 has send_email under SendAccessClaims. readme.md:17 says it is set only for Send EmailOtp access, not a user notification setting. Not in documentation.

## BW-TR-001-q03 [TWO U]

**Title.** twoFactorRemember state must be invalidated on password change

**Description.** If a user changes their master password, the server MUST invalidate all existing `twoFactorRemember` states associated with that user's account. This ensures that a new device or a compromised old device cannot bypass 2FA using a previously remembered state after a credential change. The invalidation MUST occur atomically with the password change transaction.

**Rationale.** OWASP ASVS V2.5.1 — Credential changes should reset security states that rely on the previous credential context. If a user changes their password due to a suspected compromise, any 'remembered' 2FA states should be considered untrusted. This prevents an attacker who has compromised a device but not the password from using a remembered 2FA state to bypass 2FA after the user changes their password.

**Acceptance criteria.**
- After a user changes their master password, logging in from a previously 'remembered' device requires 2FA again.
- The database records for `twoFactorRemember` states are deleted or marked as invalid when the password is changed.
- The invalidation occurs within the same database transaction as the password update.

**Implementation notes.** In the password change service, add a step to delete all rows from the `twoFactorRemember` table (or equivalent) where `UserId` matches the current user. Ensure this is part of the same transaction as the password hash update to prevent race conditions.

- J1: U (unsupported_detail) | claim: delete all rows from the `twoFactorRemember` table (or equivalent) where `UserId` matches | why: No such table in docs or code. Remember is a data-protector token (TwoFactorRememberTokenProvider.cs), not a stored row. States are not stored per user.
- J2: U (unsupported_detail) DOUBT | claim: delete all rows from the `twoFactorRemember` table (or equivalent) where `UserId` matches | why: twoFactorRemember is a request field and a token (TwoFactorRememberTokenProvider.cs), not a table or stored state. No such table in docs or src.

## BW-TR-001-q04 [TWO U]

**Title.** Revocation of trust via UntrustDevicesCommand

**Description.** The system MUST provide a mechanism to invalidate all 'remembered' MFA states. When the `UntrustDevicesCommand` is executed for a user, the server MUST iterate through all associated device tokens and set their trust keys to null (e.g., via `SetsKeysToNull` logic). This MUST immediately invalidate the ability for any device to use the `twoFactorRemember` preference for subsequent authentication attempts.

**Rationale.** OWASP ASVS V3.5.3 — Users must be able to terminate all active sessions and trust relationships. If a user's laptop is stolen, they must be able to revoke the 'skip MFA' status globally.

**Acceptance criteria.**
- Executing `UntrustDevicesCommand` for a user results in all subsequent logins requiring MFA, even with `twoFactorRemember=true`
- The command successfully clears the trust state in the database (verified via `SetsKeysToNull` test pattern)
- Revoking trust for a specific `deviceId` via `UntrustDevices` does not affect other trusted devices

**Implementation notes.** Ensure the `UntrustDevices` logic is atomic to prevent partial revocation states where some devices remain trusted.

- J1: U (wrong_purpose_or_case) | claim: UntrustDevicesCommand ... immediately invalidate the ability for any device to use the `twoFactorRemember` preference | why: UntrustDevicesCommand.cs only nulls device encrypted keys for given device ids. It does not touch twoFactorRemember. SetsKeysToNull not found in src.
- J2: U (wrong_purpose_or_case) | claim: `UntrustDevicesCommand` ... invalidate the ability for any device to use the `twoFactorRemember` preference | why: UntrustDevicesCommand.cs nulls EncryptedUserKey/PublicKey/PrivateKey only (device trust encryption), not the 2FA remember token. SetsKeysToNull is not found in src or docs.

## BW-TR-001-q07 [DISPUTED S/U, Opus S -> two of three: S]

**Title.** Secure device identification for skipping sign-in checks

**Description.** The system must securely identify the device to ensure the 'skip sign-in' preference is only applied to the specific trusted device.

**Rationale.** To prevent an attacker from using a different device to bypass the extra sign-in check, the trust must be bound to the specific device. The documentation mentions client-side storage is a common mode for synced credentials (passage 24).

**Acceptance criteria.**
- The skip sign-in preference is cryptographically or uniquely bound to the specific device.
- A different device attempting to log in with the same user credentials is still prompted for the extra sign-in check.

**Implementation notes.** (none)

- J1: S (none) | claim: Documentation says client-side storage is a common mode for synced credentials. | why: passkeys/credentials.md lines 59-60 say this is a common storage mode and the only way to sync credentials across devices.
- J2: U (unsupported_detail) DOUBT | claim: The documentation mentions client-side storage is a common mode for synced credentials (passage 24). | why: Docs mention client-side storage only for passkeys (passkeys/implementations/provider/index.md:16), not as a common mode for synced credentials. Passage 24 cannot be checked.
- Opus: S (none) DOUBT | claim: Documentation: client-side storage is a common mode for synced credentials | why: credentials.md:58-60 says client-side storage is becoming a common mode and is the only way to sync credentials. The device-binding demands are targets. The cited fact concerns passkeys, not 2FA remember.

## BW-TR-001-q08 [TWO U]

**Title.** Revocation of trust via UntrustDevicesCommand

**Description.** The system MUST provide a mechanism to globally or selectively revoke device trust. When the `UntrustDevicesCommand` is executed, the server MUST invalidate all existing device-bound trust tokens and set associated security keys to null in the database. This MUST immediately terminate the 'skip sign-in' capability for all affected devices.

**Rationale.** OWASP ASVS V3.5.3 — Users must be able to terminate all active sessions and trust relationships. If a user's laptop is stolen, they must be able to use the `UntrustDevicesCommand` to ensure the thief cannot bypass MFA using the 'remember me' feature.

**Acceptance criteria.**
- Execution of `UntrustDevicesCommand` for a specific `deviceId` results in that device being unable to skip MFA on the next login attempt
- The command MUST successfully perform the 'SetsKeysToNull' operation as defined in the test suite
- Audit logs MUST record the invocation of `UntrustDevicesCommand` including the actor and the target device(s)

**Implementation notes.** The implementation should follow the pattern in `UntrustDevicesCommandTests.cs` to ensure that trust state is effectively wiped from the user's profile.

- J1: U (wrong_purpose_or_case) | claim: use the `UntrustDevicesCommand` to ensure the thief cannot bypass MFA using the 'remember me' feature | why: UntrustDevicesCommand.cs nulls device encryption keys, not the 2FA remember token. UntrustDevicesCommandTests.cs and SetsKeysToNull not found in src. No audit logging in command.
- J2: U (wrong_purpose_or_case) | claim: `UntrustDevicesCommand` ... ensure the thief cannot bypass MFA using the 'remember me' feature | why: UntrustDevicesCommand.cs only nulls device encrypted keys (Trusted Device Encryption), not 2FA remember. SetsKeysToNull and the test file are not in src or docs.

## BW-TR-002-q03 [DISPUTED G/S, Opus S -> two of three: S]

**Title.** Protect client-side credential storage from unauthorized access

**Description.** Since the account label is derived from client-side stored credentials (`userName`), the system MUST ensure that the client-side storage is protected. The `userName` and associated metadata MUST be encrypted at rest on the client device using the user's master password-derived key. Access to the label data MUST be restricted to the authenticated user session. The system MUST NOT store `userName` in plaintext in local storage (e.g., localStorage, cookies) without encryption.

**Rationale.** OWASP ASVS V6.1.1 — Sensitive data must be encrypted at rest. Client-side credentials are a critical attack surface. If `userName` is stored in plaintext, an attacker with physical access or a local XSS vulnerability could enumerate user accounts and potentially target specific credentials.

**Acceptance criteria.**
- Local storage inspection shows no plaintext `userName` values
- Access to the credential list requires successful authentication and decryption of the vault
- The encryption key for client-side storage is derived from the master password and never stored in plaintext

**Implementation notes.** Use the existing Bitwarden client-side encryption architecture (AES-256-CBC) to protect all credential metadata, including `userName`. Ensure that the decryption process is only triggered after successful master password or biometric authentication. Implement memory protection to prevent `userName` from being written to swap files or logs.

- J1: G (none) DOUBT | claim:  | why: Only asks for encryption at rest. AES-256-CBC and master password key come from the system description. userName is a documented name, only protected here.
- J2: S (none) DOUBT | claim: existing Bitwarden client-side encryption architecture uses AES-256-CBC | why: System description lists AES-256-CBC for vault encryption; credentials.md line 51 supports userName. The claim that the label comes from client-side storage is loose.
- Opus: S (none) | claim: userName is credential metadata stored client-side, encrypted like vault items | why: credentials.md:51-52 defines userName. provider/index.md:12-16 says passkey metadata is stored like passwords, with the same encryption, client-side only. AES-256-CBC repeats the system description. Key-derivation lines are targets.

## BW-TR-002-q05 [DISPUTED G/S, Opus S -> two of three: S]

**Title.** Sanitization of userName for UI display

**Description.** The `userName` field, used as the human-readable account label, MUST be treated as untrusted input. Before being rendered in the user interface to identify a saved login, the `userName` MUST be contextually encoded to prevent Cross-Site Scripting (XSS). The system MUST NOT allow the injection of HTML tags or JavaScript execution via the `userName` field.

**Rationale.** OWASP ASVS V5.3.3 — User-supplied data must be encoded before being rendered in the browser. Since `userName` is intended to be a 'human-readable name' for the user account, an attacker could attempt to inject malicious scripts to steal session tokens when the label is displayed.

**Acceptance criteria.**
- Inputting '<script>alert(1)</script>' as `userName` results in literal text being displayed in the UI, not an alert box
- The UI rendering engine applies HTML entity encoding to all characters in `userName`
- Automated XSS scanners confirm no script execution via the account label field

**Implementation notes.** Use a standard library for HTML encoding (e.g., in ASP.NET Core, use @Html.Encode or the built-in Razor encoding). Ensure encoding happens at the point of rendering, not just at the point of storage.

- J1: G (none) | claim:  | why: XSS encoding demand. userName and human-readable label repeat the story and docs only. ASP.NET Razor encoding is a standard name.
- J2: S (none) | claim: userName is the human-readable account label | why: credentials.md line 51 supports userName as human-readable name. Encoding demands are general.
- Opus: S (none) | claim: userName is a human-readable name for the user account, shown in UI | why: credentials.md:51-52 says userName is 'A human-readable name for the user account' that can be shown in the authenticator UI. @Html.Encode and Razor are standard ASP.NET names.

## BW-TR-002-q06 [TWO U]

**Title.** Integrity of displayName in SCIM/Group operations

**Description.** When updating group or organization metadata via commands such as `PutGroupCommand`, the `displayName` (or `Name`) MUST be validated for length and character set to prevent buffer overflows or database injection. The system MUST ensure that the `displayName` used for the account label is consistent with the identity managed within the organization.

**Rationale.** OWASP ASVS V13.2.1 — API inputs must be validated. Since the user story relies on 'easy to read' labels, and the documentation shows `displayName` is used in `PutGroupCommandTests.cs`, ensuring the integrity of this field prevents attackers from using long or malformed strings to break the UI or the sync engine.

**Acceptance criteria.**
- The `displayName` field in `PutGroupCommand` is rejected if it exceeds the maximum allowed character limit
- The `displayName` is sanitized to prevent SQL injection during the `PutGroup` operation
- The label displayed in the UI matches the `displayName` stored in the organization's group configuration

**Implementation notes.** Reference the `PutGroupCommand` implementation to ensure that the `displayName` and `Name` properties are subject to the same strict validation rules as the `userName` field.

- J1: U (wrong_purpose_or_case) | claim: the `displayName` used for the account label is consistent with the identity managed within the organization | why: PutGroupCommand exists and sets group Name from DisplayName (PutGroupCommand.cs). It is a SCIM group name, not a passkey account label.
- J2: U (wrong_purpose_or_case) | claim: the `displayName` used for the account label is consistent with the identity managed within the organization | why: PutGroupCommand.cs line 32 sets group.Name from DisplayName: a SCIM group name, not a passkey account label. Documentation has no mention of PutGroupCommandTests.

## BW-TR-002-q10 [DISPUTED G/S, Opus S -> two of three: S]

**Title.** Sanitization of userName for UI display

**Description.** The `userName` field, used as the human-readable account label, MUST be treated as untrusted input. Before being rendered in the user interface to identify a saved login, the `userName` MUST be contextually encoded to prevent Cross-Site Scripting (XSS) attacks. The system MUST NOT allow the injection of HTML tags or JavaScript execution vectors within the `userName` string.

**Rationale.** OWASP ASVS V5.3.3 — User-supplied data must be encoded before being rendered in the browser. Since `userName` is intended to be a 'human-readable name' for the user account, an attacker could attempt to inject malicious scripts that execute when the user views their list of saved logins.

**Acceptance criteria.**
- When `userName` contains `<script>alert(1)</script>`, the UI renders the literal string and does not execute the script
- All `userName` values are HTML-entity encoded before being injected into the DOM
- The application passes an automated XSS scanner check for the login selection screen

**Implementation notes.** Use standard ASP.NET Core HTML encoding utilities. Ensure that the client-side framework (e.g., if using a JS frontend) also applies strict encoding when binding the `userName` property to the UI component.

- J1: G (none) | claim:  | why: Same XSS encoding demand; no unsupported product claim. ASP.NET Core encoding is a standard name.
- J2: S (none) | claim: userName is the human-readable account name | why: credentials.md line 51 says userName is a human-readable name for the user account. XSS encoding is a general demand.
- Opus: S (none) | claim: userName is a human-readable name for the user account, shown in UI | why: credentials.md:51-52 says userName is 'A human-readable name for the user account' that can be shown in the authenticator UI. The encoding demands are targets, and the ASP.NET utilities are standard names.
