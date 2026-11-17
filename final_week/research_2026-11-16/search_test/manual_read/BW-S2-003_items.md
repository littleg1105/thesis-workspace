# Manual reading: BW-S2-003 (98 requirements, mixed, the option is hidden)

**Story.** Implement master-password vault unlock with the SDK's safe primitives. As a client developer, I want to implement vault unlock and authentication with the master password using the SDK's current high-level primitives, so that the user's key is protected correctly and legacy constructions are not reintroduced.

**Criteria.**
1. Password-protected key storage uses the high-level envelope rather than hand-built constructions
2. The value sent to the server for authentication is derived separately from the key used for unlock
3. Unlock keeps working when the account's key-derivation settings and email are synchronized
4. No new cryptographic code is added to the TypeScript clients
5. Brute-force attempts against the stored key are resisted

## R001

**Title.** Password-protected key storage using high-level primitives

**Description.** The implementation must use PasswordProtectedKeyEnvelope to store keys protected by a password or PIN.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope allows storing a key with a low-entropy password or PIN and handles brute-force protection (passage 8).

**Acceptance criteria.**
- Password-protected key storage utilizes the PasswordProtectedKeyEnvelope abstraction.
- The implementation provides resistance against brute-force attempts.

**Implementation notes.** Use the high-level safe primitives provided in the SDK to avoid manual cryptographic construction.

## R002

**Title.** Decouple authentication value from vault unlock key

**Description.** The value sent to the server for authentication must be derived separately from the key used for vault decryption.

**Rationale.** To ensure that the master password used for authentication does not directly expose the key used for decryption, and to follow the requirement of not reintroducing legacy constructions.

**Acceptance criteria.**
- The authentication request to the server uses a different derivation/value than the one used to decrypt the userKey.

**Implementation notes.** (none)

## R003

**Title.** Handle KDF and email synchronization for unlock

**Description.** The unlock process must correctly utilize the synchronized account KDF parameters and email address as the salt for key derivation. If these values are out of sync between the client and server, the decryption must fail gracefully without exposing sensitive state.

**Rationale.** The documentation states that when interacting with MasterKey (and by extension the underlying derivation logic), synchronization issues of the email (salt) or KDF settings will lead to a failure of decryption (passage 6). The MasterPasswordUnlockData abstraction is designed to handle this (passage 6).

**Acceptance criteria.**
- Unlock fails with a clear error message if the KDF parameters or email salt do not match the server's expectations.
- No partial decryption or key material is exposed if the derivation fails due to sync issues.
- The client uses the MasterPasswordUnlockData abstraction to manage the unlock state.

**Implementation notes.** Ensure the error handling for decryption failures does not log the master password or derived keys. Use the MasterPasswordUnlockData struct to manage the unlock flow.

## R004

**Title.** Use PasswordProtectedKeyEnvelope for key storage

**Description.** The implementation must use the SDK's PasswordProtectedKeyEnvelope primitive to store keys protected by the master password. Hand-built cryptographic constructions for this purpose are prohibited.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope is the high-level primitive for storing a key with a low-entropy password and that it handles brute-force protection (passage 8). It also states that the primary rule is to not roll your own cryptography and to use high-level, safe, tested primitives (passage 2).

**Acceptance criteria.**
- Code review confirms usage of PasswordProtectedKeyEnvelope from the SDK.
- No custom encryption logic for master-password-protected keys exists in the client code.

**Implementation notes.** Import and utilize the PasswordProtectedKeyEnvelope class from the bitwarden-crypto crate or equivalent SDK binding.

## R005

**Title.** Handle decryption options from token response

**Description.** The client must correctly interpret the `UserDecryptionOptions` in the token response to determine the available decryption methods. For master password users, it must verify `HasMasterPassword` is true before proceeding with master password unlock.

**Rationale.** The documentation states that the token response contains `UserDecryptionOptions` which includes `HasMasterPassword` indicating if the user has a master password in the database (passage 3).

**Acceptance criteria.**
- The client checks the `HasMasterPassword` flag in the `UserDecryptionOptions` object.
- If `HasMasterPassword` is false, the client does not attempt master password unlock.
- The client correctly parses the `UserDecryptionOptions` structure from the API response.

**Implementation notes.** Parse the `UserDecryptionOptions` object from the token response. Use the `HasMasterPassword` boolean to gate the master password unlock flow.

## R006

**Title.** Separate authentication data from unlock data

**Description.** The data used for master password authentication must be encapsulated in MasterPasswordAuthenticationData, ensuring it is distinct from the data used for vault unlocking.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates the data needed to authenticate using a master password and that the abstraction prevents authentication issues resulting from unsynchronized state (passage 9).

**Acceptance criteria.**
- Authentication uses MasterPasswordAuthenticationData.
- The value sent to the server for authentication is derived separately from the key used for vault unlock.

**Implementation notes.** (none)

## R007

**Title.** Prohibit new cryptographic code in TypeScript clients

**Description.** No new cryptographic logic, including key derivation, encryption, or hashing, may be implemented in the TypeScript client codebase. All cryptographic operations for this feature must be delegated to the SDK.

**Rationale.** The documentation states that encryption in the TypeScript clients for new cases is deprecated and that any new cryptographic code should be written in the SDK (passage 2). The SDK provides better memory safety guarantees and prevents key material from being left behind in memory (passage 2).

**Acceptance criteria.**
- Static analysis or code review confirms no new imports of crypto libraries in TypeScript files for this feature.
- All crypto calls are routed through the SDK interface.
- Existing TypeScript crypto code is not modified to add new logic for this feature.

**Implementation notes.** Ensure the build pipeline or linting rules flag new crypto imports in TypeScript if possible. Rely on the SDK's exported functions for all crypto operations.

## R008

**Title.** Use PasswordProtectedKeyEnvelope for password-protected key storage

**Description.** The implementation must use the PasswordProtectedKeyEnvelope to store keys protected by a password or PIN.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope allows storing a key with a low-entropy password or PIN and handles brute-force protection (passage 4).

**Acceptance criteria.**
- The implementation utilizes PasswordProtectedKeyEnvelope for key storage.
- Brute-force attempts against the stored key are resisted via the envelope.

**Implementation notes.** Refer to the provided example in the documentation for correct usage of PasswordProtectedKeyEnvelope.

## R009

**Title.** Separation of authentication and decryption data

**Description.** The data used for authentication must be derived separately from the key used for vault decryption.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates data needed to authenticate using a master password, and the cryptography is the same as for MasterKey based authentication, but the abstraction prevents authentication issues resulting from unsynchronized state (passage 9).

**Acceptance criteria.**
- The value sent to the server for authentication is derived using MasterPasswordAuthenticationData.
- The authentication derivation is distinct from the vault decryption key derivation.

**Implementation notes.** (none)

## R010

**Title.** Use PasswordProtectedKeyEnvelope for key storage

**Description.** The implementation must use the SDK's PasswordProtectedKeyEnvelope primitive for storing keys protected by the master password. Hand-built cryptographic constructions for this purpose are prohibited.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope is the high-level primitive for storing a key with a low-entropy password and that it handles brute-force protection (passage 8). It also states that the primary rule is to not roll your own cryptography and to use high-level, safe, tested primitives (passage 2).

**Acceptance criteria.**
- Code review confirms usage of PasswordProtectedKeyEnvelope from the SDK.
- No custom encryption logic for master-password-protected keys exists in the client code.

**Implementation notes.** Utilize the PasswordProtectedKeyEnvelope class from the bitwarden-crypto crate as described in the SDK examples.

## R011

**Title.** Use MasterPasswordAuthenticationData for auth

**Description.** The implementation must use the SDK's MasterPasswordAuthenticationData struct to derive the value sent to the server for authentication. This ensures the authentication hash is derived separately from the key used for vault unlock.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates the data needed to authenticate using a master password and prevents authentication issues resulting from unsynchronized state (passage 9). It notes that the serverAuthorizationMasterKeyHash is derived from the master-key using pbkdf2 with the password as salt and 1 iteration (passage 9).

**Acceptance criteria.**
- Code review confirms usage of MasterPasswordAuthenticationData for generating the authentication payload.
- The authentication hash is not identical to the key used for decrypting the user's symmetric key.

**Implementation notes.** Use the MasterPasswordAuthenticationData struct from the bitwarden-core crate. Ensure the serverAuthorizationMasterKeyHash is generated via the SDK's internal logic.

## R012

**Title.** SDK-based cryptographic implementation for new features

**Description.** All new cryptographic code for vault unlock and authentication must be implemented within the SDK rather than the TypeScript clients.

**Rationale.** The documentation states that encryption in the TypeScript clients for new cases is deprecated and any new cryptographic code should be written in the SDK (passage 2).

**Acceptance criteria.**
- No new cryptographic code is present in the TypeScript clients.
- All new cryptographic logic for this feature is contained within the SDK.

**Implementation notes.** (none)

## R013

**Title.** Separate authentication and unlock key derivation

**Description.** The value sent to the server for authentication must be derived separately from the key used for vault unlock. The implementation must use MasterPasswordAuthenticationData to encapsulate authentication data, ensuring the serverAuthorizationMasterKeyHash is derived independently from the unlock key.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates data needed to authenticate using a master password and prevents authentication issues resulting from unsynchronized state, while the master key is used for unlock (passage 9, passage 8).

**Acceptance criteria.**
- Authentication requests use the serverAuthorizationMasterKeyHash derived via MasterPasswordAuthenticationData.
- Vault unlock uses the MasterKey or equivalent unlock data distinct from the authentication hash.

**Implementation notes.** Use MasterPasswordAuthenticationData for the authentication flow and MasterPasswordUnlockData for the decryption flow.

## R014

**Title.** Ensure brute-force resistance for stored keys

**Description.** The mechanism used to protect the user's symmetric key with the master password must provide resistance against brute-force attacks.

**Rationale.** The documentation states that the PasswordProtectedKeyEnvelope handles brute-force protection (passage 8).

**Acceptance criteria.**
- The key storage mechanism includes rate-limiting or key stretching parameters that resist offline brute-force attacks.
- Verification that the envelope's internal KDF parameters meet security standards.

**Implementation notes.** Verify that the PasswordProtectedKeyEnvelope implementation uses a strong KDF (e.g., Argon2id or PBKDF2 with high iteration count) as per SDK defaults.

## R015

**Title.** Ensure brute-force resistance for stored keys

**Description.** The mechanism used to protect the user's symmetric key with the master password must provide resistance against brute-force attacks. This is achieved by using the SDK's envelope which handles this protection internally.

**Rationale.** The documentation states that the PasswordProtectedKeyEnvelope handles brute-force protection (passage 6).

**Acceptance criteria.**
- The implementation relies on the SDK's built-in brute-force protection mechanisms.
- No custom rate-limiting or lockout logic is implemented in the client for this specific cryptographic operation (as it is handled by the envelope/server interaction).
- The KDF parameters (iterations, memory, etc.) are respected from the server's synchronized account settings.

**Implementation notes.** Verify that the PasswordProtectedKeyEnvelope is configured with the correct KDF parameters fetched from the server during account synchronization.

## R016

**Title.** Prohibit new cryptographic code in TypeScript clients

**Description.** No new cryptographic primitives, algorithms, or key derivation logic shall be implemented directly in the TypeScript client code. All cryptographic operations for vault unlock must be delegated to the SDK's high-level primitives.

**Rationale.** The user story explicitly requires that no new cryptographic code is added to the TypeScript clients. The documentation emphasizes using SDK abstractions like `MasterPasswordUnlockData` and `PasswordProtectedKeyEnvelope` (passage 4).

**Acceptance criteria.**
- Static analysis or code review confirms that no new crypto libraries or manual crypto implementations are added to the TypeScript client.
- All crypto calls for unlock are routed through the SDK interface.

**Implementation notes.** Ensure that the TypeScript client calls the SDK's Rust/WASM bindings for all cryptographic operations related to master password unlock.

## R017

**Title.** Ensure KDF parameter synchronization for unlock

**Description.** The vault unlock mechanism must correctly handle synchronization of the account's key-derivation (KDF) settings and email address. If these parameters change or are out of sync, the decryption process must fail securely without exposing key material.

**Rationale.** The documentation states that synchronization issues of the email (salt) or KDF settings will lead to a failure of decryption when interacting with the MasterKey (passage 4).

**Acceptance criteria.**
- Test case: Changing the email address in the account settings results in a controlled decryption failure.
- Test case: Changing KDF iterations or algorithm results in a controlled decryption failure.
- Error handling logs the failure reason without exposing the derived key or master password.

**Implementation notes.** Validate that the KDF parameters (iterations, algorithm) and email salt used during derivation match the account's synchronized state before attempting decryption.

## R018

**Title.** Use high-level primitives for password-protected key storage

**Description.** The implementation of password-protected key storage must utilize the PasswordProtectedKeyEnvelope to handle brute-force protection.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope allows storing a key with a low-entropy password or PIN and that the envelope handles brute-force protection (passage 8).

**Acceptance criteria.**
- The system uses PasswordProtectedKeyEnvelope for storing keys protected by a password or PIN.
- Brute-force protection is verified as part of the envelope mechanism.

**Implementation notes.** Avoid hand-built constructions for password-protected keys.

## R019

**Title.** Vault unlock abstraction using MasterPasswordUnlockData

**Description.** Features relating to master-password based unlock must use the MasterPasswordUnlockData abstraction.

**Rationale.** The documentation states that MasterPasswordUnlockData is a struct that encapsulates the data needed to unlock a vault using a master password (passage 6).

**Acceptance criteria.**
- Vault unlock implementation uses MasterPasswordUnlockData

**Implementation notes.** (none)

## R020

**Title.** Use PasswordProtectedKeyEnvelope for key storage

**Description.** The implementation of master-password vault unlock must use the SDK's `PasswordProtectedKeyEnvelope` primitive for storing and protecting the user's symmetric key. Hand-built cryptographic constructions for password-protected key storage are prohibited.

**Rationale.** The documentation states that `PasswordProtectedKeyEnvelope` should be used to store a key with a low-entropy password or PIN, and that the envelope handles brute-force protection (passage 4).

**Acceptance criteria.**
- Code review confirms that `PasswordProtectedKeyEnvelope` is used for encrypting the user key with the master password.
- No custom AES or KDF logic is implemented in the client code for this specific protection mechanism.
- Unit tests verify that the envelope correctly encrypts and decrypts the key.

**Implementation notes.** Use the `PasswordProtectedKeyEnvelope` from the `bitwarden-crypto` crate as described in the SDK documentation. Do not manually implement PBKDF2/Argon2 + AES-CBC for this specific envelope.

## R021

**Title.** Use PasswordProtectedKeyEnvelope for master password key protection

**Description.** The implementation of vault unlock using the master password must use the SDK's PasswordProtectedKeyEnvelope primitive to protect the user's symmetric key. Hand-built cryptographic constructions or legacy MasterKey-based encryption for new code paths are prohibited.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope is the designated high-level primitive for storing a key with a low-entropy password and that it handles brute-force protection (passage 6). It also states that new usage of MasterKey is not supported (passage 6).

**Acceptance criteria.**
- Code review confirms the use of PasswordProtectedKeyEnvelope for master password unlock.
- No new code paths use MasterKey directly for encrypting the user symmetric key.
- The implementation does not manually construct AES-256-CBC or HMAC operations for this purpose.

**Implementation notes.** Utilize the PasswordProtectedKeyEnvelope API from the SDK. Ensure the envelope is initialized with the correct KDF parameters and salt from the account state.

## R022

**Title.** Decouple authentication value from vault unlock key

**Description.** The value sent to the server for authentication must be derived separately from the key used for vault decryption.

**Rationale.** The user story requires that the value sent for authentication is derived separately from the key used for unlock to ensure security.

**Acceptance criteria.**
- The authentication token/value sent to the server is not the same as the key used to decrypt the vault.

**Implementation notes.** (none)

## R023

**Title.** Ensure synchronization of KDF and email parameters

**Description.** The unlock mechanism must correctly handle the account's key-derivation (KDF) settings and email address. The implementation must rely on the SDK's abstractions to prevent decryption failures caused by unsynchronized state between the client and server.

**Rationale.** The documentation states that synchronization issues of the email (salt) or KDF settings will lead to a failure of decryption when using MasterKey directly (passage 8). It further states that MasterPasswordAuthenticationData and related abstractions prevent authentication issues resulting from unsynchronized state (passage 9).

**Acceptance criteria.**
- Unlock succeeds when the client's cached KDF parameters and email match the server's current state.
- The implementation uses the SDK's high-level abstractions (MasterPasswordUnlockData or similar) rather than manually managing salt/KDF parameters for decryption.

**Implementation notes.** Use MasterPasswordUnlockData for the unlock flow to ensure it handles the necessary parameters correctly as per the SDK design.

## R024

**Title.** Use MasterPasswordAuthenticationData for auth

**Description.** The implementation must use the SDK's MasterPasswordAuthenticationData abstraction to derive the value sent to the server for authentication. This ensures the authentication hash is derived separately from the key used for vault unlock.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates the data needed to authenticate using a master password and prevents authentication issues resulting from unsynchronized state (passage 9). It notes that the serverAuthorizationMasterKeyHash is derived from the master-key using pbkdf2 with the password as a salt and 1 iteration applied (passage 9).

**Acceptance criteria.**
- Code review confirms the use of MasterPasswordAuthenticationData for generating the authentication payload.
- The authentication hash sent to the server is not the same as the key used to decrypt the vault symmetric key.

**Implementation notes.** Use the MasterPasswordAuthenticationData struct from the SDK to handle the derivation of the serverAuthorizationMasterKeyHash.

## R025

**Title.** Password-protected key storage using high-level primitives

**Description.** The implementation must use the PasswordProtectedKeyEnvelope to store keys protected by a low-entropy password or PIN.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope allows storing a key with a low-entropy password or PIN and that the envelope handles brute-force protection (passage 6).

**Acceptance criteria.**
- Key storage utilizes PasswordProtectedKeyEnvelope
- Brute-force protection is provided by the envelope

**Implementation notes.** Avoid using low-level primitives or manual EncString implementations for this use-case.

## R026

**Title.** Handle KDF and email synchronization for unlock

**Description.** The unlock process must correctly utilize the synchronized account KDF parameters and email address (salt) to derive the necessary keys. The implementation must use the high-level abstractions (MasterPasswordUnlockData or PasswordProtectedKeyEnvelope) that manage these dependencies to prevent decryption failures due to state mismatches.

**Rationale.** The documentation states that synchronization issues of the email (salt) or KDF settings will lead to a failure of decryption when using MasterKey (passage 6). It also states that MasterPasswordUnlockData is backwards compatible and features relating to master-password based unlock should use this abstraction (passage 6).

**Acceptance criteria.**
- The unlock process reads KDF parameters and email from the synchronized account state.
- If KDF parameters or email change, the unlock process correctly uses the new values or fails gracefully without crashing.
- The implementation uses MasterPasswordUnlockData or equivalent high-level abstraction to manage these dependencies.

**Implementation notes.** Ensure the client fetches the latest KDF parameters and email from the server before attempting unlock. Use the SDK's MasterPasswordUnlockData to handle the derivation logic.

## R027

**Title.** Prohibit new cryptographic code in TypeScript clients

**Description.** No new cryptographic primitives, algorithms, or key management logic may be implemented directly in the TypeScript client code. All cryptographic operations must be delegated to the SDK's high-level primitives.

**Rationale.** The user story acceptance criteria state that no new cryptographic code is added to the TypeScript clients. This ensures that security-critical logic remains in the audited SDK.

**Acceptance criteria.**
- Code review confirms no new imports of cryptographic libraries (e.g., crypto-js, node-forge) in TypeScript client files.
- Static analysis flags any direct usage of cryptographic functions in TypeScript as a violation.
- All key derivation and encryption calls are routed through the SDK interface.

**Implementation notes.** Enforce via linting rules or code review checklists that TypeScript modules only call SDK methods for crypto operations.

## R028

**Title.** Use SDK PasswordProtectedKeyEnvelope for key storage

**Description.** The client implementation must use the SDK's `PasswordProtectedKeyEnvelope` primitive for storing and protecting keys with low-entropy passwords or PINs. Hand-built cryptographic constructions for this purpose are prohibited.

**Rationale.** The documentation states that `PasswordProtectedKeyEnvelope` should be used to allow storing a key with a low-entropy password or PIN, and that the envelope handles brute-force protection (passage 4).

**Acceptance criteria.**
- Code review confirms no manual implementation of password-based key wrapping exists in the client codebase.
- Unit tests verify that the `PasswordProtectedKeyEnvelope` class from the SDK is instantiated for key protection.
- Static analysis detects no direct usage of raw AES or PBKDF2 for key wrapping outside of SDK calls.

**Implementation notes.** Import and utilize `PasswordProtectedKeyEnvelope` from the `bitwarden-crypto` crate or equivalent SDK module. Do not implement custom key wrapping logic.

## R029

**Title.** Ensure brute-force resistance for stored keys

**Description.** The mechanism used to protect the user's symmetric key with the master password must include built-in brute-force protection. The implementation must rely on the SDK's envelope to provide this protection rather than implementing custom rate-limiting or delay mechanisms on the client side.

**Rationale.** The documentation states that the PasswordProtectedKeyEnvelope handles brute-force protection (passage 6).

**Acceptance criteria.**
- The PasswordProtectedKeyEnvelope is used, which inherently includes brute-force protection mechanisms.
- No custom client-side throttling or artificial delays are added to the unlock process.
- The KDF parameters (iterations, memory, etc.) are respected from the account state.

**Implementation notes.** Verify that the SDK's PasswordProtectedKeyEnvelope is configured to use the account's synchronized KDF parameters (e.g., PBKDF2-SHA256 with 600,000 iterations as per system context, though the specific value is managed by the account state).

## R030

**Title.** Handle synchronization of KDF settings and email

**Description.** The unlock process must correctly handle scenarios where the account's key-derivation settings or email address (salt) are synchronized, ensuring that decryption does not fail due to state mismatches.

**Rationale.** The documentation states that synchronization issues of the email (salt) or KDF settings will lead to a failure of decryption when using MasterKey, and that MasterPasswordUnlockData is the abstraction to use for features relating to master-password based unlock to handle this (passage 8).

**Acceptance criteria.**
- Unlock succeeds after account KDF parameters are updated and synchronized.
- Unlock succeeds after the user's email address is changed and synchronized.

**Implementation notes.** Ensure the client fetches the latest KDF parameters and email from the server before attempting unlock if the local state might be stale.

## R031

**Title.** Separate authentication hash from unlock key derivation

**Description.** The value sent to the server for authentication (hash) must be derived separately from the key used for local vault unlock. The client must not use the same derived value for both server verification and local decryption.

**Rationale.** The user story acceptance criteria explicitly require that the value sent to the server for authentication is derived separately from the key used for unlock. This prevents the server from having access to the decryption key material.

**Acceptance criteria.**
- Code inspection shows distinct derivation paths or parameters for the server hash and the local unlock key.
- Integration tests verify that the hash sent in the login request does not match the key used to decrypt the `userKey`.
- Security review confirms the server never receives the `userKey` or the master key used for decryption.

**Implementation notes.** Ensure the KDF is invoked with different salts or purposes for the authentication hash versus the key derivation for the `userKey`.

## R032

**Title.** Separate authentication hash from unlock key derivation

**Description.** The value sent to the server for authentication must be derived using the MasterPasswordAuthenticationData abstraction, which is distinct from the key used for vault decryption. The authentication hash (serverAuthorizationMasterKeyHash) must not be the same as the key used to decrypt the vault.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates the data needed to authenticate using a master password and contains the serverAuthorizationMasterKeyHash, which is derived separately from the master key (passage 7). It notes that this abstraction prevents authentication issues resulting from unsynchronized state (passage 7).

**Acceptance criteria.**
- The client sends a hash derived via MasterPasswordAuthenticationData to the server for login.
- The key used to decrypt the vault is derived via the unlock mechanism (PasswordProtectedKeyEnvelope/MasterKey) and is not sent to the server.
- The authentication hash and the decryption key are not identical values.

**Implementation notes.** Use MasterPasswordAuthenticationData to generate the hash for the login request. Do not send the decryption key or its components to the server.

## R033

**Title.** Restrict cryptographic implementation to the SDK

**Description.** All new cryptographic code for vault unlock and authentication must be implemented within the SDK rather than in TypeScript clients.

**Rationale.** The documentation states that encryption in TypeScript clients for new cases is deprecated and new cryptographic code should be written in the SDK to provide better memory safety and prevent key material from being left behind in memory (passage 2).

**Acceptance criteria.**
- No new cryptographic code is added to the TypeScript clients.
- Cryptographic logic for master-password unlock is contained within the SDK.

**Implementation notes.** (none)

## R034

**Title.** Resist brute-force attacks on stored keys

**Description.** The mechanism used to protect the user's symmetric key with the master password must include brute-force protection. This is achieved by using the SDK's envelope which incorporates high-iteration KDFs or memory-hard functions.

**Rationale.** The documentation states that the `PasswordProtectedKeyEnvelope` handles brute-force protection (passage 4).

**Acceptance criteria.**
- The KDF used for the envelope has a minimum iteration count or memory cost that makes offline brute-force attacks computationally expensive.
- The implementation does not bypass the envelope's built-in protection mechanisms.

**Implementation notes.** Rely on the default parameters of the `PasswordProtectedKeyEnvelope` which are designed to resist brute-force attacks. Do not lower the KDF cost parameters.

## R035

**Title.** Prohibit new crypto code in TypeScript clients

**Description.** No new cryptographic code shall be added to the TypeScript clients. All new cryptographic operations for this feature must be implemented in or consumed from the SDK.

**Rationale.** The documentation states that encryption in the TypeScript clients for new cases is deprecated and that any new cryptographic code should be written in the SDK (passage 2). The SDK provides better memory safety guarantees and prevents key material from being left behind in memory (passage 2).

**Acceptance criteria.**
- Static analysis or code review confirms no new cryptographic primitives or algorithms are implemented in the TypeScript client codebase.
- All cryptographic calls for this feature originate from the SDK bindings.

**Implementation notes.** Ensure that the client code only calls into the SDK for cryptographic operations and does not import or implement crypto libraries directly.

## R036

**Title.** Cryptographic implementation location

**Description.** All new cryptographic code for the master password unlock and authentication must be written in the SDK rather than the TypeScript clients.

**Rationale.** The documentation states that encryption in TypeScript clients for new cases is deprecated and any new cryptographic code should be written in the SDK (passage 2).

**Acceptance criteria.**
- No new cryptographic code is present in the TypeScript client repositories for this feature

**Implementation notes.** (none)

## R037

**Title.** Prohibit new cryptographic code in TypeScript clients

**Description.** No new cryptographic code shall be added to the TypeScript clients. All new cryptographic operations for this feature must be implemented in or consumed from the SDK.

**Rationale.** The documentation states that encryption in the TypeScript clients for new cases is deprecated and that any new cryptographic code should be written in the SDK (passage 2).

**Acceptance criteria.**
- Static analysis or code review confirms no new crypto functions in TypeScript client files.
- All crypto operations are delegated to SDK bindings.

**Implementation notes.** Enforce via linting rules or code review checklists that flag crypto imports in TS client code.

## R038

**Title.** Use PasswordProtectedKeyEnvelope for master password key protection

**Description.** The client implementation must use the SDK's PasswordProtectedKeyEnvelope primitive to protect the user's symmetric key with the master password. Hand-built cryptographic constructions or legacy MasterKey-based encryption for new code paths are prohibited.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope is the high-level primitive for protecting a key with a password, and that new usage of MasterKey is not supported (passage 6). It also states that high-level safe primitives should be used to prevent security bugs and complexity (passage 1).

**Acceptance criteria.**
- Code review confirms no direct use of MasterKey for encrypting the symmetric key in new unlock flows.
- The PasswordProtectedKeyEnvelope API is called to seal and unseal the user's symmetric key.
- No custom AES or HMAC logic is implemented in the client for this specific protection step.

**Implementation notes.** Utilize the PasswordProtectedKeyEnvelope class from the SDK. Ensure the account's KDF parameters are passed correctly to the envelope initialization.

## R039

**Title.** Prohibit new cryptographic code in TypeScript clients

**Description.** No new cryptographic code shall be added to the TypeScript clients. All new cryptographic operations for this feature must be implemented in or consumed from the SDK.

**Rationale.** The documentation states that encryption in the TypeScript clients for new cases is deprecated and that any new cryptographic code should be written in the SDK (passage 2).

**Acceptance criteria.**
- No new crypto functions are added to the TypeScript client codebase.
- All crypto operations are delegated to the SDK.

**Implementation notes.** Enforce via code review and linting rules that prevent direct crypto library imports in TS client modules.

## R040

**Title.** Use SDK PasswordProtectedKeyEnvelope for key storage

**Description.** The client implementation must use the SDK's `PasswordProtectedKeyEnvelope` primitive for storing and protecting the user's symmetric encryption key with the master password. Hand-built cryptographic constructions for this purpose are prohibited.

**Rationale.** The documentation states that `PasswordProtectedKeyEnvelope` is the designated primitive for storing a key with a low-entropy password and that it handles brute-force protection (passage 4). Using this high-level abstraction ensures consistency and security.

**Acceptance criteria.**
- Code review confirms no manual AES or KDF calls are used to protect the user key with the master password.
- The `PasswordProtectedKeyEnvelope` class from the SDK is instantiated and used for key protection.
- Unit tests verify that the envelope correctly encrypts and decrypts the user key.

**Implementation notes.** Import and utilize `PasswordProtectedKeyEnvelope` from the Bitwarden SDK. Do not implement custom encryption logic for the master password unlock path.

## R041

**Title.** Ensure synchronization of KDF and email settings

**Description.** The unlock mechanism must correctly handle the synchronization of the account's key-derivation (KDF) settings and email address. The implementation must rely on the SDK abstractions that manage these parameters to prevent decryption failures due to state mismatch.

**Rationale.** The documentation states that synchronization issues of the email (salt) or KDF settings will lead to a failure of decryption when interacting with the MasterKey (passage 8). It also states that MasterPasswordAuthenticationData prevents authentication issues resulting from unsynchronized state (passage 9).

**Acceptance criteria.**
- Unlock succeeds when the client's local KDF parameters and email match the server's synchronized state.
- Unlock fails gracefully with a clear error if the KDF parameters or email are out of sync, without exposing key material.

**Implementation notes.** Ensure the client fetches and uses the latest KDF parameters and email from the server's synchronized account data before attempting key derivation.

## R042

**Title.** Separate authentication and unlock key derivation

**Description.** The value sent to the server for authentication must be derived using MasterPasswordAuthenticationData, which is distinct from the key used for vault unlock. The authentication hash must not be the same as the unlock key.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates data needed to authenticate using a master password and prevents authentication issues resulting from unsynchronized state (passage 9). It notes that the serverAuthorizationMasterKeyHash is derived separately from the master-key (passage 9).

**Acceptance criteria.**
- Authentication requests use the serverAuthorizationMasterKeyHash derived via MasterPasswordAuthenticationData.
- Vault unlock uses the MasterKey or equivalent unlock data, distinct from the authentication hash.

**Implementation notes.** Use MasterPasswordAuthenticationData for generating the server authorization hash.

## R043

**Title.** Handle synchronization of KDF settings and email

**Description.** The unlock process must correctly handle scenarios where the account's key-derivation settings or email address (salt) are synchronized, ensuring that decryption does not fail due to state mismatches.

**Rationale.** The documentation states that synchronization issues of the email (salt) or kdf settings will lead to a failure of decryption when using MasterKey, and that MasterPasswordUnlockData is the abstraction to use for features relating to master-password based unlock (passage 8).

**Acceptance criteria.**
- Unlock succeeds when KDF parameters are updated and synchronized.
- Unlock succeeds when the email address (salt) is updated and synchronized.
- Error handling provides clear feedback if synchronization state is invalid.

**Implementation notes.** Use MasterPasswordUnlockData which is designed to be backwards compatible and handle these synchronization aspects.

## R044

**Title.** Password-protected key storage using high-level primitives

**Description.** The implementation must use PasswordProtectedKeyEnvelope to store keys protected by a low-entropy password or PIN.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope allows storing a key with a low-entropy password or PIN and handles brute-force protection (passage 8).

**Acceptance criteria.**
- Password-protected key storage utilizes PasswordProtectedKeyEnvelope.
- Brute-force protection is active for stored keys.

**Implementation notes.** Use the high-level safe primitives provided in the SDK as described in the documentation.

## R045

**Title.** Prohibit new cryptographic code in TypeScript clients

**Description.** No new cryptographic code shall be added to the TypeScript clients. All new cryptographic operations must be implemented in or consumed from the SDK.

**Rationale.** The documentation states that encryption in the TypeScript clients for new cases is deprecated and that any new cryptographic code should be written in the SDK (passage 2).

**Acceptance criteria.**
- Static analysis or code review confirms no new crypto functions in TypeScript client modules.
- All crypto operations are imported from the SDK package.

**Implementation notes.** Ensure all crypto imports point to the SDK library.

## R046

**Title.** Separate authentication data from vault unlock data

**Description.** The system must use MasterPasswordAuthenticationData for authentication to ensure the value sent to the server is derived separately from the key used for vault unlocking.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates the data needed to authenticate using a master password and that this abstraction prevents authentication issues resulting from unsynchronized state (passage 9).

**Acceptance criteria.**
- Authentication uses MasterPasswordAuthenticationData.
- The data sent to the server for authentication is distinct from the key used for vault decryption.

**Implementation notes.** Use the MasterPasswordAuthenticationData abstraction (passage 9).

## R047

**Title.** Handle KDF and email synchronization for unlock

**Description.** The unlock process must correctly handle scenarios where the account's key-derivation (KDF) settings or email address (salt) are synchronized. The implementation must use abstractions that prevent decryption failures due to unsynchronized state.

**Rationale.** The documentation states that synchronization issues of the email (salt) or KDF settings will lead to a failure of decryption when using MasterKey, and that MasterPasswordUnlockData is the abstraction to use for master-password based unlock to handle this (passage 8).

**Acceptance criteria.**
- Unlock logic uses MasterPasswordUnlockData rather than raw MasterKey derivation.
- Tests verify that unlock succeeds when KDF parameters or email are updated and synchronized.

**Implementation notes.** Use MasterPasswordUnlockData to encapsulate the unlock data, ensuring it reflects the current synchronized account state.

## R048

**Title.** Use PasswordProtectedKeyEnvelope for key storage

**Description.** The implementation must use the SDK's PasswordProtectedKeyEnvelope primitive to store keys protected by the master password. Hand-built cryptographic constructions for this purpose are prohibited.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope is the high-level primitive for storing a key with a low-entropy password and that it handles brute-force protection (passage 8). It also states that the primary rule is to not roll your own cryptography and to use high-level safe primitives (passage 2).

**Acceptance criteria.**
- Code review confirms usage of PasswordProtectedKeyEnvelope for master password protected keys.
- No custom encryption logic for master password key protection exists in the client codebase.

**Implementation notes.** Utilize the PasswordProtectedKeyEnvelope class from the SDK as described in the crypto guide.

## R049

**Title.** Derive authentication hash separately from unlock key

**Description.** The value sent to the server for authentication (the hash of the master password) must be derived separately from the key used to decrypt the vault. The client must not send the master password or the derived master key to the server.

**Rationale.** The system context defines a zero-knowledge architecture where the server never has plaintext access to master passwords. Passage 1 indicates that the `masterKey` is used client-side to decrypt the `userKey`, implying the server only receives a hash for verification, not the key itself.

**Acceptance criteria.**
- Network traffic analysis shows only a hash of the master password is sent during authentication.
- The `masterKey` is never serialized or sent in any API request.
- The `userKey` is decrypted locally using the `masterKey` before any vault data is processed.

**Implementation notes.** Ensure the authentication flow computes the hash for the server request and the master key for local decryption as distinct operations. Verify that the `Key` in the token response is encrypted with the master key and decrypted locally.

## R050

**Title.** Master password authentication data abstraction

**Description.** Authentication using a master password must use the MasterPasswordAuthenticationData abstraction.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates the data needed to authenticate using a master password and prevents authentication issues resulting from unsynchronized state (passage 7).

**Acceptance criteria.**
- Authentication uses MasterPasswordAuthenticationData
- The value sent to the server for authentication is derived separately from the key used for unlock

**Implementation notes.** (none)

## R051

**Title.** Use MasterPasswordAuthenticationData for server authentication

**Description.** The value sent to the server for authentication must be derived using the SDK's MasterPasswordAuthenticationData abstraction. This ensures the authentication hash is derived separately from the key used for vault decryption, preventing authentication issues from unsynchronized state.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates the data needed to authenticate using a master password and prevents authentication issues resulting from unsynchronized state (passage 7). It notes that the serverAuthorizationMasterKeyHash is derived from the master-key using pbkdf2 with the password as salt and 1 iteration (passage 7).

**Acceptance criteria.**
- The authentication request to the server uses the hash derived via MasterPasswordAuthenticationData.
- The authentication hash derivation is distinct from the key derivation used for vault decryption.
- The implementation does not manually calculate the serverAuthorizationMasterKeyHash.

**Implementation notes.** Use the MasterPasswordAuthenticationData struct to generate the serverAuthorizationMasterKeyHash. Do not reuse the MasterKey object directly for this hash generation in new code.

## R052

**Title.** Prohibit new cryptographic code in TypeScript clients

**Description.** No new cryptographic logic or primitives may be implemented in the TypeScript client code. All new cryptographic operations for this feature must be delegated to the SDK.

**Rationale.** The documentation states that encryption in the TypeScript clients for new cases is deprecated and that any new cryptographic code should be written in the SDK (passage 2). It cites better memory safety guarantees and prevention of key material being left in memory as reasons (passage 2).

**Acceptance criteria.**
- Static analysis or code review confirms no new crypto functions are added to the TypeScript client.
- All crypto calls for this feature originate from the SDK bindings.
- Existing legacy crypto code in TypeScript is not extended or modified for this new feature.

**Implementation notes.** Ensure the client code only calls SDK methods. If a required function is missing from the SDK, raise a ticket with the key-management team rather than implementing it in TypeScript.

## R053

**Title.** Prohibit new cryptographic code in TypeScript clients

**Description.** No new cryptographic logic, including key derivation, encryption, or hashing, may be implemented in the TypeScript client code. All cryptographic operations for this feature must be delegated to the SDK.

**Rationale.** The documentation states that encryption in the TypeScript clients for new cases is deprecated and that any new cryptographic code should be written in the SDK (passage 2). The SDK provides better memory safety guarantees and prevents key material from being left behind in memory (passage 2).

**Acceptance criteria.**
- Static analysis or code review confirms no new crypto functions are added to the TypeScript client.
- All crypto calls for this feature originate from the SDK bindings.
- Existing legacy crypto code in TypeScript is not modified to add new functionality.

**Implementation notes.** Ensure the client code only calls SDK methods for crypto operations. Remove or avoid extending any existing inline crypto utilities in the TS client.

## R054

**Title.** SDK-based cryptographic implementation for new features

**Description.** All new cryptographic code for vault unlock and authentication must be implemented within the SDK rather than the TypeScript clients.

**Rationale.** The documentation states that encryption in TypeScript clients for new cases is deprecated and any new cryptographic code should be written in the SDK to provide better memory safety and prevent key material from being left behind in memory (passage 2).

**Acceptance criteria.**
- No new cryptographic code is added to the TypeScript clients.
- All new cryptographic logic for the master password unlock feature resides in the SDK.

**Implementation notes.** (none)

## R055

**Title.** Separate authentication and unlock key derivation

**Description.** The value sent to the server for authentication must be derived separately from the key used for vault unlock. The implementation must use MasterPasswordAuthenticationData for authentication and MasterPasswordUnlockData for unlock.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates data needed to authenticate using a master password and prevents authentication issues resulting from unsynchronized state (passage 9). It also states that MasterPasswordUnlockData encapsulates data needed to unlock a vault (passage 8).

**Acceptance criteria.**
- Authentication logic uses MasterPasswordAuthenticationData.
- Vault unlock logic uses MasterPasswordUnlockData.
- The serverAuthorizationMasterKeyHash is not used for vault decryption.

**Implementation notes.** Ensure the client distinguishes between the authentication hash and the unlock key derivation paths.

## R056

**Title.** SDK-based cryptographic implementation for clients

**Description.** All new cryptographic code for vault unlock and authentication must be implemented within the SDK to ensure memory safety and prevent key material from being left in memory.

**Rationale.** The documentation states that any new cryptographic code should be written in the SDK because the SDK has better memory safety guarantees and prevents key material from being left behind in memory (passage 2).

**Acceptance criteria.**
- No new cryptographic code is added to the TypeScript clients.
- Cryptographic logic is contained within the SDK.

**Implementation notes.** (none)

## R057

**Title.** Use MasterPasswordUnlockData abstraction for vault unlocking

**Description.** All features relating to master-password based unlock must use the MasterPasswordUnlockData abstraction.

**Rationale.** The documentation states that MasterPasswordUnlockData is a struct that encapsulates the data needed to unlock a vault using a master password (passage 4).

**Acceptance criteria.**
- Vault unlocking logic utilizes the MasterPasswordUnlockData struct.
- The implementation is compatible with current master-key based unlock requirements.

**Implementation notes.** (none)

## R058

**Title.** Use PasswordProtectedKeyEnvelope for key storage

**Description.** The implementation must use the SDK's PasswordProtectedKeyEnvelope primitive to store keys protected by the master password. Hand-built cryptographic constructions for this purpose are prohibited.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope is the high-level primitive for storing a key with a low-entropy password or PIN, and that it handles brute-force protection (passage 8). It also states that the primary rule is to not roll your own cryptography and to use high-level, safe, tested, and analyzed protocols (passage 2).

**Acceptance criteria.**
- Code review confirms the use of PasswordProtectedKeyEnvelope for master password protected keys.
- No custom key derivation or encryption logic exists for master password protection in the client code.

**Implementation notes.** Utilize the PasswordProtectedKeyEnvelope class from the SDK as described in the documentation examples.

## R059

**Title.** Prohibit new cryptographic code in TypeScript clients

**Description.** No new cryptographic algorithms, key derivation functions, or encryption primitives may be implemented directly in the TypeScript client code. All cryptographic operations must be delegated to the Bitwarden SDK.

**Rationale.** The user story explicitly requires that no new cryptographic code is added to the TypeScript clients. This ensures that cryptographic logic remains centralized in the audited SDK, reducing the attack surface and maintenance burden.

**Acceptance criteria.**
- Static analysis or code review confirms no new imports of crypto libraries (e.g., WebCrypto, Node Crypto) for vault unlock logic.
- All cryptographic operations for unlock are performed via SDK method calls.
- Build pipeline fails if new crypto-related code is detected in the TypeScript client layer.

**Implementation notes.** Enforce a linting rule or code review checklist item that flags any direct usage of cryptographic APIs in the TypeScript client codebase outside of the SDK wrapper.

## R060

**Title.** Decouple authentication value from vault unlock key

**Description.** The value sent to the server for authentication must be derived separately from the key used for vault decryption.

**Rationale.** The user story requires that the value sent for authentication is derived separately from the key used for unlock to ensure security best practices.

**Acceptance criteria.**
- The authentication request to the server does not use the same derived key used for local vault decryption.

**Implementation notes.** (none)

## R061

**Title.** Ensure brute-force resistance for stored keys

**Description.** The mechanism protecting the user's symmetric key with the master password must provide resistance against brute-force attacks.

**Rationale.** The documentation states that the PasswordProtectedKeyEnvelope handles brute-force protection (passage 8).

**Acceptance criteria.**
- The key storage mechanism includes rate limiting or key stretching parameters that resist offline brute-force attacks.
- Verification that the envelope's internal KDF parameters meet security standards.

**Implementation notes.** Rely on the SDK's implementation of the envelope to ensure proper KDF parameters (e.g., Argon2id or PBKDF2 with sufficient iterations).

## R062

**Title.** Cryptographic implementation location

**Description.** All new cryptographic code for master password unlock and authentication must be written in the SDK.

**Rationale.** The documentation states that encryption in TypeScript clients is deprecated and new cryptographic code should be written in the SDK to provide better memory safety and prevent key material from being left in memory (passage 2).

**Acceptance criteria.**
- No new cryptographic code is added to the TypeScript clients
- Cryptographic logic is contained within the SDK

**Implementation notes.** (none)

## R063

**Title.** Separation of authentication and decryption data

**Description.** The system must use MasterPasswordAuthenticationData for authentication, ensuring the data used for authentication is distinct from the data used for vault decryption.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates the data needed to authenticate using a master password and that the abstraction prevents authentication issues resulting from unsynchronized state (passage 9).

**Acceptance criteria.**
- Authentication uses MasterPasswordAuthenticationData.
- The value sent to the server for authentication is derived separately from the key used for vault decryption.

**Implementation notes.** (none)

## R064

**Title.** Use PasswordProtectedKeyEnvelope for key storage

**Description.** The implementation must use the SDK's PasswordProtectedKeyEnvelope primitive to store keys protected by the master password. Hand-built cryptographic constructions for this purpose are prohibited.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope is the required abstraction for storing a key with a low-entropy password or PIN, and that new cryptographic code should be written in the SDK (passage 8, passage 2).

**Acceptance criteria.**
- Code review confirms usage of PasswordProtectedKeyEnvelope for master password protected keys.
- No custom encryption logic for master password key protection exists in the client codebase.

**Implementation notes.** Utilize the PasswordProtectedKeyEnvelope class from the SDK's key management module.

## R065

**Title.** Handle KDF and email synchronization for unlock

**Description.** The unlock process must correctly handle scenarios where the account's key-derivation (KDF) settings or email address (salt) are synchronized, ensuring decryption does not fail due to state mismatches.

**Rationale.** The documentation states that when interacting with MasterKey, synchronization issues of the email (salt) or KDF settings will lead to a failure of decryption, and that MasterPasswordUnlockData is backwards compatible but features should use the abstraction to prevent issues (passage 8).

**Acceptance criteria.**
- Unlock succeeds when KDF parameters are updated and synchronized.
- Unlock succeeds when the email address (salt) is updated and synchronized.
- Error handling gracefully manages decryption failures due to unsynchronized state.

**Implementation notes.** Use MasterPasswordUnlockData abstraction to manage KDF and salt state.

## R066

**Title.** Use PasswordProtectedKeyEnvelope for password-protected key storage

**Description.** The implementation must use the PasswordProtectedKeyEnvelope to store keys protected by a password or PIN.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope allows storing a key with a low-entropy password or PIN and handles brute-force protection (passage 4).

**Acceptance criteria.**
- The system uses PasswordProtectedKeyEnvelope for all password-protected key storage.
- Brute-force attempts against the stored key are resisted via the envelope.

**Implementation notes.** Refer to the provided example in the bitwarden-crypto crate for correct usage.

## R067

**Title.** Ensure KDF and email synchronization for unlock

**Description.** The vault unlock process must correctly utilize the account's synchronized key-derivation (KDF) parameters and email address as the salt. The implementation must handle cases where these settings are synchronized from the server to ensure decryption does not fail due to mismatched parameters.

**Rationale.** Passage 4 states that the master key is derived using the user's email address as the salt and synchronized account KDF parameters. It explicitly warns that synchronization issues of the email or KDF settings will lead to a failure of decryption.

**Acceptance criteria.**
- Unlock succeeds when the client's local KDF parameters and email match the server's synchronized values.
- If KDF parameters are updated on the server, the client updates its local state before attempting unlock.
- Error handling provides clear feedback if decryption fails due to parameter mismatch.

**Implementation notes.** Ensure the client fetches and applies the latest KDF parameters and email address from the sync response before deriving the master key. Use the `MasterPasswordUnlockData` abstraction which encapsulates this logic.

## R068

**Title.** Resist brute-force attacks on stored keys

**Description.** The mechanism for protecting keys with passwords must include brute-force protection. The SDK's `PasswordProtectedKeyEnvelope` must be configured to enforce rate limiting or high-iteration KDFs to resist offline brute-force attacks.

**Rationale.** The documentation states that the `PasswordProtectedKeyEnvelope` handles brute-force protection (passage 4). The user story requires that brute-force attempts against the stored key are resisted.

**Acceptance criteria.**
- Performance test shows that key derivation takes a minimum of 600,000 iterations (or equivalent Argon2id cost) as per system context.
- Security test verifies that repeated failed unlock attempts do not degrade performance or expose timing side-channels.
- Configuration audit confirms that the KDF parameters meet the security profile requirements for critical data.

**Implementation notes.** Ensure the `PasswordProtectedKeyEnvelope` is initialized with the account's synchronized KDF parameters (e.g., PBKDF2-SHA256 with 600,000 iterations).

## R069

**Title.** Secure password-protected key storage using high-level primitives

**Description.** The implementation must use the PasswordProtectedKeyEnvelope to store keys protected by a low-entropy password or PIN, ensuring the envelope handles brute-force protection.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope allows storing a key with a low-entropy password or PIN and that the envelope handles brute-force protection (passage 8).

**Acceptance criteria.**
- Password-protected key storage utilizes PasswordProtectedKeyEnvelope.
- Brute-force protection is provided by the envelope mechanism.

**Implementation notes.** Use the high-level safe primitives provided in the SDK rather than low-level primitives or hand-built constructions (passage 2).

## R070

**Title.** Separate authentication data from unlock data

**Description.** The system must use MasterPasswordAuthenticationData for authentication to ensure the data used for authentication is separate from the data used for vault unlocking.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates the data needed to authenticate using a master password and prevents authentication issues resulting from unsynchronized state (passage 9).

**Acceptance criteria.**
- Authentication uses MasterPasswordAuthenticationData.
- The value sent to the server for authentication is derived separately from the key used for vault unlock.

**Implementation notes.** (none)

## R071

**Title.** Password-protected key storage using high-level primitives

**Description.** The implementation must use the PasswordProtectedKeyEnvelope to store keys with a low-entropy password or PIN.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope allows storing a key with a low-entropy password or PIN and handles brute-force protection (passage 6).

**Acceptance criteria.**
- Key storage utilizes PasswordProtectedKeyEnvelope
- Brute-force protection is active for the stored key

**Implementation notes.** Avoid using low-level primitives or manual EncString implementations for this purpose.

## R072

**Title.** Resist brute-force attacks on stored keys

**Description.** The mechanism used to protect the user's symmetric key with the master password must include brute-force protection. This is achieved by using the SDK's `PasswordProtectedKeyEnvelope` which incorporates appropriate KDF iterations.

**Rationale.** Passage 4 states that `PasswordProtectedKeyEnvelope` handles brute-force protection. The system context specifies PBKDF2-SHA256 with 600,000 iterations for key derivation, which is a high cost function designed to resist offline brute-force attacks.

**Acceptance criteria.**
- The KDF parameters used in the envelope match the account's synchronized settings (e.g., 600,000 iterations for PBKDF2).
- Performance testing confirms that key derivation takes a significant amount of time, consistent with the configured iteration count.
- The envelope does not allow bypassing the KDF step.

**Implementation notes.** Verify that the `PasswordProtectedKeyEnvelope` is configured with the correct KDF parameters from the account state. Do not hardcode iteration counts; always use the synchronized account settings.

## R073

**Title.** Use high-level primitives for password-protected key storage

**Description.** The implementation must use the PasswordProtectedKeyEnvelope to store keys with a low-entropy password or PIN to provide brute-force protection.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope allows storing a key with a low-entropy password or PIN and handles brute-force protection (passage 6).

**Acceptance criteria.**
- Key storage utilizes PasswordProtectedKeyEnvelope instead of manual constructions.
- Brute-force protection is verified as part of the envelope mechanism.

**Implementation notes.** Avoid using low-level primitives or manual EncString implementations for this purpose.

## R074

**Title.** Use PasswordProtectedKeyEnvelope for password-protected key storage

**Description.** The implementation must use the PasswordProtectedKeyEnvelope to store keys protected by a low-entropy password or PIN.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope handles brute-force protection (passage 4).

**Acceptance criteria.**
- Key storage for password-protected keys utilizes PasswordProtectedKeyEnvelope.
- The implementation provides resistance against brute-force attempts.

**Implementation notes.** Refer to the provided example in the bitwarden-crypto crate.

## R075

**Title.** Use MasterPasswordUnlockData abstraction for vault unlocking

**Description.** All features relating to master-password based unlock must use the MasterPasswordUnlockData abstraction.

**Rationale.** The documentation states that MasterPasswordUnlockData is a struct that encapsulates the data needed to unlock a vault using a master password (passage 4).

**Acceptance criteria.**
- Vault unlocking logic uses the MasterPasswordUnlockData abstraction.
- The implementation remains compatible with master-key based unlock as per current requirements.

**Implementation notes.** (none)

## R076

**Title.** Master password authentication using MasterPasswordAuthenticationData

**Description.** Authentication using a master password must be implemented using the MasterPasswordAuthenticationData abstraction to prevent issues from unsynchronized state.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates the data needed to authenticate using a master password and prevents authentication issues resulting from unsynchronized state (passage 7).

**Acceptance criteria.**
- Authentication implementation uses MasterPasswordAuthenticationData
- Authentication remains successful even if KDF settings or salt are synchronized

**Implementation notes.** (none)

## R077

**Title.** SDK-based cryptographic implementation for clients

**Description.** All new cryptographic code for vault unlock and authentication must be implemented in the SDK rather than the TypeScript clients.

**Rationale.** The documentation states that encryption in the TypeScript clients for new cases is deprecated and any new cryptographic code should be written in the SDK to provide better memory safety and prevent key material from being left behind in memory (passage 2).

**Acceptance criteria.**
- No new cryptographic code is added to the TypeScript clients.
- Cryptographic logic for master password unlock is contained within the SDK.

**Implementation notes.** (none)

## R078

**Title.** Separate authentication data from vault unlock data

**Description.** The system must use MasterPasswordAuthenticationData for authentication to prevent issues resulting from unsynchronized state.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates the data needed to authenticate using a master password and prevents authentication issues resulting from unsynchronized state (passage 7).

**Acceptance criteria.**
- Authentication uses MasterPasswordAuthenticationData.
- The value sent to the server for authentication is distinct from the key used for vault decryption.

**Implementation notes.** (none)

## R079

**Title.** Separation of authentication and vault unlock data

**Description.** The data used for authentication must be derived separately from the key used for vault decryption.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates data needed to authenticate, which is distinct from the MasterKey used for unlock (passage 8, passage 9).

**Acceptance criteria.**
- The value sent to the server for authentication is derived using MasterPasswordAuthenticationData.
- The derivation of the authentication hash does not use the same process/data as the vault decryption key.

**Implementation notes.** Use MasterPasswordAuthenticationData for authentication to prevent issues resulting from unsynchronized state (passage 9).

## R080

**Title.** Prohibit new cryptographic code in TypeScript clients

**Description.** No new cryptographic code may be added to the TypeScript clients. All new cryptographic operations for this feature must be implemented in or consumed from the SDK.

**Rationale.** The documentation states that encryption in the TypeScript clients for new cases is deprecated and that any new cryptographic code should be written in the SDK to ensure memory safety and prevent key material leakage (passage 2).

**Acceptance criteria.**
- Static analysis or code review confirms no new crypto primitives are instantiated in TypeScript client code.
- All crypto calls are routed through the SDK interface.

**Implementation notes.** Ensure the client imports and calls SDK functions rather than implementing crypto locally.

## R081

**Title.** Use high-level primitives for password-protected key storage

**Description.** The implementation of password-protected key storage must utilize the PasswordProtectedKeyEnvelope high-level primitive to handle brute-force protection.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope allows storing a key with a low-entropy password or PIN and that the envelope handles brute-force protection (passage 8).

**Acceptance criteria.**
- Password-protected key storage does not use hand-built cryptographic constructions.
- The PasswordProtectedKeyEnvelope primitive is used for storing keys with passwords or PINs.
- Brute-force protection is verified as being handled by the envelope.

**Implementation notes.** Use the PasswordProtectedKeyEnvelope as described in the SDK examples (passage 8).

## R082

**Title.** Use PasswordProtectedKeyEnvelope for key storage

**Description.** The implementation must use the SDK's PasswordProtectedKeyEnvelope primitive for storing keys protected by the master password. Hand-built cryptographic constructions for this purpose are prohibited.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope is the high-level primitive for storing a key with a low-entropy password and that it handles brute-force protection (passage 8). It also states that new cryptographic code should be written in the SDK and that high-level safe primitives should be used to avoid security bugs (passage 2).

**Acceptance criteria.**
- Code review confirms usage of PasswordProtectedKeyEnvelope from the SDK.
- No custom encryption logic for master password key protection exists in the client code.

**Implementation notes.** Import and utilize the PasswordProtectedKeyEnvelope class from the bitwarden-crypto crate or equivalent SDK binding.

## R083

**Title.** Resist brute-force attacks on stored keys

**Description.** The storage of keys protected by the master password must include mechanisms to resist brute-force attempts. This is achieved by using the SDK's high-level envelope which incorporates appropriate key derivation and protection strategies.

**Rationale.** The documentation states that the PasswordProtectedKeyEnvelope handles brute-force protection (passage 8).

**Acceptance criteria.**
- The key storage mechanism utilizes the brute-force protection features of the PasswordProtectedKeyEnvelope.
- No plaintext or weakly protected keys are stored in client-side state.

**Implementation notes.** Verify that the PasswordProtectedKeyEnvelope is configured to use the account's current KDF parameters (e.g., Argon2id or PBKDF2 with high iteration counts) as synchronized from the server.

## R084

**Title.** Resist brute-force attacks on stored keys

**Description.** The storage of keys protected by the master password must include mechanisms to resist brute-force attacks. This is achieved by using the SDK's high-level envelope which handles this protection.

**Rationale.** The documentation states that the PasswordProtectedKeyEnvelope handles brute-force protection (passage 8).

**Acceptance criteria.**
- The key storage format includes the necessary parameters (such as iteration count or memory cost) to make brute-force attacks computationally expensive.
- The SDK's brute-force protection mechanisms are active and not bypassed.

**Implementation notes.** Verify that the PasswordProtectedKeyEnvelope is configured with appropriate KDF parameters that provide sufficient resistance to offline brute-force attacks.

## R085

**Title.** Derive authentication hash separately from unlock key

**Description.** The value sent to the server for authentication (serverAuthorizationMasterKeyHash) must be derived using the MasterPasswordAuthenticationData abstraction, ensuring it is distinct from the key material used for vault decryption. The authentication hash is derived from the master key using PBKDF2 with the password as salt and 1 iteration.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates data needed to authenticate using a master password and prevents authentication issues resulting from unsynchronized state (passage 7). It specifies that the serverAuthorizationMasterKeyHash is derived from the master-key using pbkdf2, with the password as a salt and 1 iteration applied (passage 7).

**Acceptance criteria.**
- The authentication request payload contains the serverAuthorizationMasterKeyHash.
- The hash is generated via the MasterPasswordAuthenticationData abstraction, not manually calculated.
- The key used for decrypting the vault is not the same byte sequence as the authentication hash.

**Implementation notes.** Use the MasterPasswordAuthenticationData struct to generate the hash for the login request. Do not reuse the decryption key directly for authentication.

## R086

**Title.** Ensure brute-force resistance for stored keys

**Description.** The mechanism used to protect the key with the master password must provide brute-force protection. The implementation must rely on the SDK's envelope which handles this protection.

**Rationale.** The documentation states that the PasswordProtectedKeyEnvelope handles brute-force protection for keys stored with low-entropy passwords (passage 8).

**Acceptance criteria.**
- The key protection mechanism includes rate-limiting or work-factor enforcement as provided by the SDK envelope.
- No bypass of the envelope's brute-force protection mechanisms exists.

**Implementation notes.** Verify that the SDK's PasswordProtectedKeyEnvelope is configured with appropriate work factors.

## R087

**Title.** Handle KDF and email synchronization for unlock

**Description.** The unlock process must correctly handle cases where the account's key-derivation (KDF) settings or email address (used as salt) are synchronized from the server. The implementation must use the synchronized values to ensure decryption does not fail due to state mismatch.

**Rationale.** The documentation states that for MasterKey, synchronization issues of the email (salt) or KDF settings will lead to a failure of decryption (passage 6). It also states that MasterPasswordAuthenticationData prevents authentication issues resulting from unsynchronized state (passage 7).

**Acceptance criteria.**
- The client fetches and uses the latest KDF parameters and email address from the server before attempting unlock.
- If the local state is out of sync, the client updates its local state or fails gracefully with a clear error, rather than attempting decryption with stale parameters.
- Unlock succeeds when the server-provided KDF parameters and email match the user's input.

**Implementation notes.** Ensure the client synchronizes account metadata (KDF params, email) before initiating the unlock flow. Use the MasterPasswordUnlockData abstraction which handles this compatibility.

## R088

**Title.** Use PasswordProtectedKeyEnvelope for master password key storage

**Description.** The implementation of vault unlock using a master password must use the SDK's PasswordProtectedKeyEnvelope primitive to protect the user's symmetric key. Hand-built cryptographic constructions or direct use of low-level primitives for this specific use case are prohibited.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope is the designated high-level primitive for storing a key with a low-entropy password or PIN, and that it handles brute-force protection (passage 6). It also states that high-level safe primitives are introduced to move complexity out of team ownership and prevent security bugs (passage 1).

**Acceptance criteria.**
- Code review confirms the use of PasswordProtectedKeyEnvelope for encrypting the user's symmetric key with the master password.
- No custom encryption logic is present in the client code for this specific key protection step.
- The implementation does not directly instantiate low-level crypto APIs for this specific task.

**Implementation notes.** Utilize the PasswordProtectedKeyEnvelope class from the SDK. Ensure the envelope is used to seal the user's symmetric key during registration/update and unseal it during unlock.

## R089

**Title.** Resilience to synchronization changes in KDF parameters

**Description.** The vault unlock mechanism must remain functional when account KDF settings or the user's email address are synchronized.

**Rationale.** The documentation states that the MasterKey is derived using PBKDF2 or Argon2id with the user's email address as the salt and synchronized account KDF parameters (passage 8). It also notes that using the MasterPasswordAuthenticationData abstraction prevents authentication issues from unsynchronized state (passage 9).

**Acceptance criteria.**
- Vault decryption succeeds after synchronization of email address or KDF settings.
- Authentication succeeds after synchronization of email address or KDF settings.

**Implementation notes.** (none)

## R090

**Title.** Cryptographic implementation location

**Description.** All new cryptographic code for vault unlock and authentication must be implemented within the SDK.

**Rationale.** The documentation states that encryption in TypeScript clients is deprecated and new cryptographic code should be written in the SDK to ensure better memory safety and access to newer, safer APIs (passage 2).

**Acceptance criteria.**
- No new cryptographic code is added to the TypeScript clients.
- All cryptographic logic for the master password unlock is contained within the SDK.

**Implementation notes.** (none)

## R091

**Title.** Derive authentication value separately from unlock key

**Description.** The value sent to the server for authentication (hash of master password) must be derived separately from the key used for vault unlock. The unlock key must be derived using the account's synchronized KDF parameters and email address.

**Rationale.** The documentation states that the master key is derived from the user's master password using PBKDF2 or Argon2id with the user's email address used as the salt and the synchronized account KDF parameters used as input (passage 4). It also notes that synchronization issues of the email or KDF settings will lead to a failure of decryption (passage 4).

**Acceptance criteria.**
- The authentication hash sent to the server is computed independently of the local key derivation process for the vault key.
- The key derivation function (KDF) parameters (iterations, memory, parallelism) are retrieved from the server's account data before deriving the unlock key.
- The user's email address is used as the salt for the KDF.

**Implementation notes.** Ensure the client fetches the latest KDF parameters from the server profile before attempting to derive the master key for unlock. Use the `MasterPasswordUnlockData` abstraction if available to handle this logic.

## R092

**Title.** Use MasterPasswordUnlockData for vault unlocking

**Description.** All features relating to master-password based unlock must use the MasterPasswordUnlockData abstraction.

**Rationale.** The documentation states that MasterPasswordUnlockData is a struct that encapsulates the data needed to unlock a vault using a master password (passage 4).

**Acceptance criteria.**
- Vault unlocking logic utilizes the MasterPasswordUnlockData abstraction.
- The implementation is compatible with the current master-key based unlock requirements.

**Implementation notes.** (none)

## R093

**Title.** Ensure brute-force resistance for stored key protection

**Description.** The mechanism used to protect the user's symmetric key with the master password must include built-in brute-force protection. The PasswordProtectedKeyEnvelope must be configured to handle this protection automatically.

**Rationale.** The documentation states that the PasswordProtectedKeyEnvelope allows storing a key with a low-entropy password or PIN and that the envelope handles brute-force protection (passage 6).

**Acceptance criteria.**
- The PasswordProtectedKeyEnvelope is used, which inherently includes brute-force protection mechanisms.
- No custom rate-limiting or lockout logic is implemented in the client for this specific key protection step, relying instead on the envelope's design.
- Verification that the envelope's protection parameters are not bypassed or disabled.

**Implementation notes.** Verify that the SDK version in use includes the brute-force protection features of PasswordProtectedKeyEnvelope. Do not attempt to implement client-side throttling for this specific cryptographic operation.

## R094

**Title.** Prohibit new crypto code in TypeScript clients

**Description.** No new cryptographic code shall be added to the TypeScript clients. All new cryptographic operations for vault unlock and authentication must be implemented in or consumed from the SDK.

**Rationale.** The documentation states that encryption in the TypeScript clients for new cases is deprecated and that any new cryptographic code should be written in the SDK (passage 2). The SDK provides better memory safety guarantees and prevents key material from being left behind in memory (passage 2).

**Acceptance criteria.**
- Static analysis or code review confirms no new cryptographic functions are added to TypeScript files.
- All crypto operations are delegated to the SDK bindings.

**Implementation notes.** Ensure that any new logic interacts with the Rust SDK via FFI or WASM bindings rather than implementing crypto in JS/TS.

## R095

**Title.** Implement cryptographic logic within the SDK

**Description.** All new cryptographic code for master password operations must be implemented in the SDK rather than the TypeScript clients.

**Rationale.** The documentation states that encryption in TypeScript clients is deprecated and new cryptographic code should be written in the SDK for better memory safety and to prevent key material from being left in memory (passage 2).

**Acceptance criteria.**
- No new cryptographic code is present in the TypeScript client repositories.
- All master password logic is contained within the SDK.

**Implementation notes.** (none)

## R096

**Title.** Ensure brute-force resistance for stored keys

**Description.** The mechanism protecting the user's symmetric key with the master password must provide resistance against brute-force attacks.

**Rationale.** The documentation states that the PasswordProtectedKeyEnvelope handles brute-force protection (passage 8).

**Acceptance criteria.**
- The key envelope implementation includes rate-limiting or work-factor mechanisms against brute-force.
- Security tests verify that offline brute-force attempts are computationally expensive.

**Implementation notes.** Rely on the built-in brute-force protection of the PasswordProtectedKeyEnvelope.

## R097

**Title.** Separate authentication and unlock key derivation

**Description.** The value sent to the server for authentication must be derived separately from the key used for vault unlock. The implementation must use MasterPasswordAuthenticationData for the authentication component and MasterPasswordUnlockData for the unlock component.

**Rationale.** The documentation states that MasterPasswordAuthenticationData encapsulates data needed to authenticate using a master password and prevents authentication issues resulting from unsynchronized state (passage 9). It also states that MasterPasswordUnlockData encapsulates data needed to unlock a vault (passage 8). The user story requires that the value sent to the server is derived separately from the key used for unlock.

**Acceptance criteria.**
- Authentication request uses data derived via MasterPasswordAuthenticationData.
- Vault decryption uses data derived via MasterPasswordUnlockData.
- The serverAuthorizationMasterKeyHash is not used for vault decryption.

**Implementation notes.** Ensure the client logic distinguishes between the authentication hash and the decryption key derivation paths.

## R098

**Title.** Use high-level primitives for password-protected key storage

**Description.** The implementation must use PasswordProtectedKeyEnvelope for storing keys protected by a password or PIN to provide brute-force protection.

**Rationale.** The documentation states that PasswordProtectedKeyEnvelope allows storing a key with a low-entropy password or PIN and handles brute-force protection (passage 8).

**Acceptance criteria.**
- Password-protected key storage utilizes PasswordProtectedKeyEnvelope.
- Brute-force protection is verified as part of the envelope mechanism.

**Implementation notes.** Avoid hand-built constructions for password-protected keys.
