# Manual reading: BW-S2-004 (113 requirements, mixed, the option is hidden)

**Story.** Unlock the vault with a passkey instead of the master password. As a user, I want to log in and unlock my vault with a passkey alone, without typing a master password, on platforms that support it, so that my vault stays end-to-end encrypted while login gets simpler.

**Criteria.**
1. Registration offers passkey-based decryption only when the authenticator and platform support it
2. The secret derived from the passkey never leaves the client
3. Rotating the account encryption key does not require touching every registered passkey
4. Login falls back to the master password when the passkey cannot supply the secret
5. Integrity of the stored key material is verified before any decryption

## R001

**Title.** Integrity verification of encrypted key material

**Description.** The client must perform MAC validation on the decrypted RSA private key before using it to decrypt the user's symmetric key.

**Rationale.** The documentation states that the 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first (passage 4).

**Acceptance criteria.**
- Verify that the MAC validation step occurs before the RSA private key is used for further decryption.
- Verify that decryption fails if the MAC validation does not pass.

**Implementation notes.** The second 32 bytes of the HKDF-stretched key serves as the message authentication code (MAC) (passage 3).

## R002

**Title.** Conditional Offer of Passkey Decryption

**Description.** The system must only offer passkey-based decryption during registration or login if the authenticator and platform support the PRF extension. The client must check for PRF support before presenting the passkey option for vault decryption.

**Rationale.** Passage 1 explains that the PRF extension is required for passkeys to be used for decryption. Passage 2 states that the client will receive the PRF key if the platform supports it. The user story requires that registration offers this only when supported.

**Acceptance criteria.**
- On platforms without PRF support, the passkey option for decryption is not presented or is disabled.
- On platforms with PRF support, the passkey option is available for decryption.
- The client correctly detects PRF support capability before enabling the passkey decryption flow.

**Implementation notes.** Use WebAuthn API capabilities to check for PRF extension support. Gate the UI elements for passkey decryption based on this capability check.

## R003

**Title.** Key rotation must not require access to PRF keys

**Description.** When a user rotates their account encryption key, the system must allow re-encryption of the symmetric key for all registered passkeys without requiring access to the PRF keys of those passkeys. This is achieved by using a per-credential RSA key pair where the public key is used for re-encryption.

**Rationale.** The documentation states that the use of a public/private key pair allows the user to re-encrypt the new symmetric key with the public key, without having to provide access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- Key rotation succeeds without prompting for passkey user verification on all devices
- Server-side key rotation logic uses only the stored RSA public keys
- No API endpoint requires PRF key input for key rotation

**Implementation notes.** Store the RSA public key encrypted with the user's symmetric key (UserSymmetricKey(PublicKey)) to allow retrieval during rotation.

## R004

**Title.** Key Rotation Independence from Passkey Credentials

**Description.** Rotating the account encryption key must not require access to or modification of the PRF keys for registered passkeys. The system must use an RSA key pair per credential to allow re-encryption of the symmetric key with the public key without exposing the private key or PRF key.

**Rationale.** The documentation states that the use of a public/private key pair allows the user to re-encrypt the new symmetric key with the public key, without having to provide access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- Key rotation process completes successfully without prompting for passkey user verification.
- Key rotation process does not require transmission of PRF keys to the server.

**Implementation notes.** Implement key rotation logic that uses the stored RSA public keys to re-encrypt the new symmetric key, leaving the PRF-encrypted RSA private keys unchanged.

## R005

**Title.** Fallback to Master Password When PRF is Unavailable

**Description.** If the passkey cannot supply the PRF secret during login (e.g., due to platform or authenticator limitations), the system must fall back to requiring the master password to unlock the vault.

**Rationale.** The documentation states that if a user registered a passkey with PRF support but is prompted for their master password on login, it is because the platform or authenticator does not support PRF in that context (passage 5).

**Acceptance criteria.**
- Login flow prompts for master password when PRF key is not present in the assertion response.
- Vault is successfully decrypted using the master password when PRF is unavailable.

**Implementation notes.** Detect the absence of the PRF key in the client-side assertion response and trigger the master password decryption flow.

## R006

**Title.** Passkey Login Integrity and Fallback

**Description.** During passkey login, the client must verify the integrity of the stored key material using MAC validation before decryption. If the platform does not support PRF, the system must prompt for the master password.

**Rationale.** The documentation states that MAC validation takes place during the decryption of the RSA private key (passage 4) and that if the platform does not support PRF, the user may be prompted for their master password (passage 5).

**Acceptance criteria.**
- MAC validation is performed before the RSA private key is decrypted.
- The user is prompted for a master password if the platform/authenticator does not support PRF.

**Implementation notes.** (none)

## R007

**Title.** Support for encryption key rotation via RSA

**Description.** The system must use an RSA public/private key pair to protect the user's symmetric key to allow for encryption key rotation without access to the original PRF keys.

**Rationale.** The documentation states that the use of a public/private key pair allows the user to re-encrypt the new symmetric key with the public key without having to provide access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- Verify that the user's symmetric key is encrypted with an RSA public key.
- Verify that the RSA private key is encrypted with the key derived from the PRF.

**Implementation notes.** The RSA private key is encrypted with the AES-256 encryption key derived from the PRF.

## R008

**Title.** Server returns encrypted key material in auth response

**Description.** Upon successful passkey authentication, the server must return the PRF-encrypted RSA private key and the RSA public key-encrypted user symmetric key in the authentication response. The server must not return any plaintext keys or the PRF key.

**Rationale.** The documentation states that as part of the authentication response, the PRF-encrypted RSA private key and the RSA public key-encrypted user symmetric key are returned to the client (passage 4).

**Acceptance criteria.**
- Authentication response contains EncryptionKey(PrivateKey) and PublicKey(UserSymmetricKey)
- Authentication response does not contain plaintext symmetric key
- Authentication response does not contain PRF key

**Implementation notes.** Ensure the Identity API response includes the encrypted key material fields for PRF-enabled passkeys.

## R009

**Title.** Conditional Offer of Passkey Decryption Based on PRF Support

**Description.** The system must only offer the option to enable passkey-based decryption during registration if the authenticator's attestation response indicates support for the PRF extension. If PRF is not supported, the option must not be presented.

**Rationale.** The documentation states that when a passkey is registered, the system interrogates the attestation response to see if PRF is supported, and only if so, allows the user to choose to enable encryption (passage 3).

**Acceptance criteria.**
- Registration UI displays the 'Enable Encryption' option only when the WebAuthn attestation response includes PRF support.
- Registration UI does not display the 'Enable Encryption' option when the WebAuthn attestation response lacks PRF support.

**Implementation notes.** Check the `prf` extension flag in the WebAuthn attestation response before rendering the encryption toggle.

## R010

**Title.** Integrity Verification of Decryption Material

**Description.** The system must perform MAC validation on the decrypted RSA private key before using it to decrypt the user's symmetric key.

**Rationale.** During decryption, the resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first (passage 4).

**Acceptance criteria.**
- The MAC is validated against the encrypted RSA private key.
- Decryption of the RSA private key is aborted if MAC validation fails.

**Implementation notes.** (none)

## R011

**Title.** Passkey-based Vault Decryption via RSA Key Pair

**Description.** To enable vault decryption via passkey, the client must use the stretched PRF key to decrypt an RSA private key, which is then used to decrypt the user's symmetric key. The system must use an RSA public/private key pair specific to the credential to allow for encryption key rotation without accessing the PRF key for every credential.

**Rationale.** The documentation states that the 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first, and the RSA private key is used to decrypt the user's symmetric key (passage 4). It also states that an RSA public/private key pair is used to support encryption key rotation (passage 3).

**Acceptance criteria.**
- The RSA private key is decrypted using the 32-bit encryption key derived from the PRF key.
- MAC validation is performed before RSA private key decryption.
- The user's symmetric key is decrypted using the RSA private key.
- The system supports re-encrypting the symmetric key with a new public key for rotation.

**Implementation notes.** (none)

## R012

**Title.** Master password fallback for passkey login

**Description.** If the platform or authenticator does not support the PRF extension during a passkey login attempt, the system must prompt the user for their master password to unlock the vault.

**Rationale.** The documentation states that if a passkey does not support encryption, Bitwarden will prompt the user to enter a password to unlock their vault (passage 6), and that support for PRF varies across platforms (passage 5).

**Acceptance criteria.**
- The user is prompted for a master password if the PRF key cannot be obtained from the authenticator.

**Implementation notes.** (none)

## R013

**Title.** Integrity verification during passkey decryption

**Description.** Before decrypting the RSA private key, the system must perform MAC validation using the derived MAC key.

**Rationale.** The documentation states that the 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first (passage 4).

**Acceptance criteria.**
- Verify that decryption of the RSA private key fails if the MAC validation fails.

**Implementation notes.** (none)

## R014

**Title.** Client-Side Only Storage of PRF Derived Secret

**Description.** The secret derived from the passkey via the PRF extension must never leave the client. The server must not receive, store, or process the raw PRF key or the secret it generates.

**Rationale.** The documentation states that the PRF key does not leave the client at any point, to ensure zero-knowledge encryption (passage 3).

**Acceptance criteria.**
- Network traffic analysis confirms no PRF key or derived secret is transmitted to the server
- Server logs and database records contain no trace of the PRF key or its derived secret

**Implementation notes.** Ensure the WebAuthn assertion response containing the PRF key is processed entirely in the client-side JavaScript/browser context and stripped before any API call to the server.

## R015

**Title.** Conditional Offer of Passkey Decryption Based on Platform Support

**Description.** The system must only offer passkey-based decryption during registration if the authenticator and platform support the PRF extension. If PRF is not supported, the option to enable encryption via passkey must not be presented.

**Rationale.** The documentation states that when a passkey is registered, the system interrogates the attestation response to see if PRF is supported, and only if so, allows the user to choose to enable encryption (passage 3).

**Acceptance criteria.**
- Registration UI displays passkey decryption option only when PRF support is detected in the attestation response.
- Registration UI hides passkey decryption option when PRF support is not detected.

**Implementation notes.** Check the attestation response for PRF extension support before enabling the decryption toggle in the registration flow.

## R016

**Title.** Decryption key hierarchy for passkey login

**Description.** The client must use the PRF-derived key to decrypt the RSA private key, which in turn decrypts the user symmetric key used for vault decryption.

**Rationale.** The documentation states that the PRF key is stretched with HKDF to a 32-bit key, which decrypts the RSA private key, which then decrypts the user symmetric key (passage 2).

**Acceptance criteria.**
- Verify the sequence: PRF key -> RSA private key -> User symmetric key -> Vault decryption.
- Confirm the user symmetric key is used for vault decryption (passage 2).

**Implementation notes.** (none)

## R017

**Title.** Passkey-based key derivation and encryption

**Description.** During registration, if encryption is enabled, the 32-byte key from the authenticator must be stretched to a 64-byte two-part key using HKDF to provide an AES-256 encryption key and a MAC.

**Rationale.** The documentation states that the 32-byte key returned from the authenticator is stretched to a 64-byte two-part key using HKDF, where the first 32 bytes serve as the AES-256 encryption key and the second 32 bytes serve as a MAC (passage 3).

**Acceptance criteria.**
- Verify HKDF is used to stretch the 32-byte PRF key.
- Verify the resulting key is 64 bytes.
- Verify the first 32 bytes are used for AES-256 and the second 32 bytes for MAC.

**Implementation notes.** (none)

## R018

**Title.** RSA key pair enables key rotation without passkey access

**Description.** The system must use a per-credential RSA key pair such that rotating the account encryption key only requires re-encrypting the symmetric key with the RSA public key, without requiring access to the PRF keys of registered passkeys.

**Rationale.** The documentation states that the use of a public/private key pair allows the user to re-encrypt the new symmetric key with the public key, without having to provide access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- Key rotation operation completes without prompting for passkey user verification
- All registered passkeys can decrypt the vault after key rotation
- The RSA public key is available to the client for re-encryption operations

**Implementation notes.** Store the RSA public key in a form accessible to the client during key rotation. Ensure the RSA private key remains encrypted with the PRF-derived key and is only decrypted on the client.

## R019

**Title.** Conditional Offer of Passkey Decryption Based on PRF Support

**Description.** The system must only offer passkey-based decryption during registration if the authenticator and platform support the WebAuthn PRF extension. If PRF is not supported, the option to enable encryption via passkey must not be presented.

**Rationale.** The documentation states that when a passkey is registered, the system interrogates the attestation response to see if PRF is supported, and only if so, allows the user to choose to enable encryption (passage 3).

**Acceptance criteria.**
- Registration UI displays passkey decryption option only when PRF capability is detected in attestation response
- Registration UI hides passkey decryption option when PRF capability is not detected

**Implementation notes.** Check for PRF extension support in the WebAuthn attestation response before enabling the decryption toggle in the registration flow.

## R020

**Title.** Conditional Offer of Passkey Decryption Based on Platform Support

**Description.** The system must only offer passkey-based decryption during registration if the authenticator and platform support the PRF extension. If support is not detected, the option must be hidden or disabled.

**Rationale.** The documentation states that when a passkey is registered, the system interrogates the attestation response to see if PRF is supported, and only then allows the user to choose to enable encryption (passage 3). It also notes that support for PRF varies greatly across authenticators and platforms (passage 5).

**Acceptance criteria.**
- Registration UI shows passkey decryption option only when PRF support is detected in the attestation response.
- Registration UI hides or disables passkey decryption option when PRF support is not detected.

**Implementation notes.** Check the WebAuthn attestation response for PRF extension support before enabling the decryption toggle in the UI.

## R021

**Title.** Integrity verification during passkey decryption

**Description.** The client must perform MAC validation before attempting to decrypt the RSA private key using the derived encryption key.

**Rationale.** The documentation states that the resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first (passage 4).

**Acceptance criteria.**
- Verify that the decryption process fails if the MAC validation of the encrypted RSA private key fails.

**Implementation notes.** (none)

## R022

**Title.** Offer passkey decryption only when PRF is supported

**Description.** During passkey registration, the system must interrogate the attestation response to determine if PRF is supported, and only offer the option to enable encryption if PRF is available.

**Rationale.** The documentation states that when a passkey is registered for use with Bitwarden, we interrogate the attestation response to see if PRF is supported. If so, we allow the user to choose to enable encryption (passage 3).

**Acceptance criteria.**
- Registration UI shows encryption option only when PRF is detected in attestation
- Registration UI does not show encryption option when PRF is not supported
- Passkeys registered without PRF do not have associated encryption key material

**Implementation notes.** Check the attestation response for PRF extension support before presenting the encryption option to the user.

## R023

**Title.** Passkey PRF Secret Must Remain Client-Side

**Description.** The system must ensure that the secret derived from the passkey via the PRF extension never leaves the client device. The server must not receive, store, or process the raw PRF output or the derived 32-byte encryption key.

**Rationale.** The documentation states that the PRF client extension specifies how a WebAuthn client can supply the output from a pseudo-random function, and the secret is hashed with a salt to produce a 32-byte value returned with the assertion, which is used to encrypt/decrypt the symmetric key (passage 1). It also states that the client submits the assertion without the PRF key to the server (passage 2).

**Acceptance criteria.**
- Network traffic analysis confirms no PRF-derived secrets are transmitted to the server.
- Server logs do not contain any PRF output or derived encryption keys.
- Client code review confirms PRF processing occurs locally before any network request.

**Implementation notes.** Ensure the WebAuthn assertion response containing the PRF output is processed in memory on the client and stripped before sending the authentication request to the server.

## R024

**Title.** Passkey Decryption Registration Requirements

**Description.** During passkey registration, the system must interrogate the attestation response to check for PRF support before allowing the user to enable encryption.

**Rationale.** The documentation states that when a passkey is registered, the system interrogates the attestation response to see if PRF is supported (passage 3).

**Acceptance criteria.**
- The system checks for PRF support in the attestation response.
- Encryption enablement is only offered if PRF is supported.

**Implementation notes.** (none)

## R025

**Title.** Fallback to Master Password When PRF Unavailable

**Description.** If a user attempts to log in with a passkey that supports decryption, but the current platform or authenticator cannot supply the PRF key (e.g., different OS/browser than registration), the system must fall back to requiring the master password to unlock the vault.

**Rationale.** The documentation states that if a user registered a passkey with PRF support but is prompted for their master password on login, it is because the platform does not support PRF, and they should use the same OS/browser as registration (passage 5). Passage 6 also states that if a passkey does not support encryption, Bitwarden will prompt for a password.

**Acceptance criteria.**
- Login with PRF-capable passkey on unsupported platform prompts for master password
- Login with non-PRF passkey prompts for master password
- Vault is successfully decrypted using master password in fallback scenarios

**Implementation notes.** Detect the absence of the PRF key in the assertion response during login. If absent, trigger the standard master password decryption flow instead of the passkey decryption flow.

## R026

**Title.** Server returns only encrypted key material in authentication response

**Description.** Upon successful passkey authentication, the server must return only the PRF-encrypted RSA private key and the RSA public key-encrypted user symmetric key, and must not return any plaintext key material.

**Rationale.** The documentation states that as a part of the authentication response the following PRF-encrypted key data is returned to the client: The PRF-encrypted RSA private key and The RSA public key-encrypted user symmetric key (passage 4).

**Acceptance criteria.**
- Authentication response contains only encrypted key material
- No plaintext symmetric keys or private keys are transmitted over the network
- Response payload structure matches the documented encrypted key format

**Implementation notes.** Ensure the API response schema strictly enforces encrypted key formats. Validate that no additional key material fields are included in the response.

## R027

**Title.** Client-side derivation of PRF key

**Description.** The secret derived from the passkey via the prf extension must be processed only on the client and must never be sent to the server.

**Rationale.** The documentation states that the prf extension allows a WebAuthn client to supply output from a pseudo-random function unique to each credential, which is then hashed with a salt to produce a 32-byte value (passage 1).

**Acceptance criteria.**
- Verify that the PRF key generated by the client is not included in the assertion submitted to the server.
- Confirm that the server only receives the assertion without the PRF key (passage 2).

**Implementation notes.** The client must perform the HKDF stretching and subsequent decryption steps locally.

## R028

**Title.** Key Rotation Independence from Passkeys

**Description.** Rotating the account encryption key (user symmetric key) must not require re-registration or modification of existing passkeys. The passkey's PRF secret must remain valid for decrypting the new key material without user intervention.

**Rationale.** The user story acceptance criteria state that rotating the account encryption key does not require touching every registered passkey. Passage 1 and 2 describe the PRF key as a unique, cryptographically-secure key used to encrypt/decrypt the user's symmetric key. Since the PRF key is derived from the passkey credential itself and not stored on the server, changing the symmetric key (which is encrypted by the PRF-derived key) should not affect the passkey credential.

**Acceptance criteria.**
- After rotating the user's symmetric key, existing passkeys can still successfully decrypt the new key material.
- No API calls or user actions are required to update passkeys after a key rotation.
- The PRF secret remains unchanged during key rotation events.

**Implementation notes.** Ensure the key rotation process re-encrypts the new symmetric key with the existing PRF-derived keys (or the RSA private key protected by them) without altering the WebAuthn credential data. The server should manage the re-encryption of the symmetric key using the existing public key infrastructure.

## R029

**Title.** Server-Side Storage of Encrypted Key Components

**Description.** The server must persist the PRF-encrypted RSA private key (`EncryptionKey(PrivateKey)`), the RSA public key-encrypted user symmetric key (`PublicKey(UserSymmetricKey)`), and the user symmetric key-encrypted RSA public key (`UserSymmetricKey(PublicKey)`) associated with the registered passkey.

**Rationale.** The documentation states that these three components are persisted on the server and associated with the registered passkey (passage 3).

**Acceptance criteria.**
- Database records for a PRF-enabled passkey contain the three specified encrypted components.
- The server does not store the plaintext RSA private key or the plaintext user symmetric key.

**Implementation notes.** Ensure the database schema supports storing these three encrypted blobs linked to the passkey credential ID.

## R030

**Title.** Integrity verification during passkey decryption

**Description.** The system must perform MAC validation on the decrypted RSA private key before using it to decrypt the user's symmetric key.

**Rationale.** The documentation states that during decryption, the resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first (passage 4).

**Acceptance criteria.**
- MAC validation is successfully performed on the RSA private key before the RSA private key is used to decrypt the user's symmetric key.

**Implementation notes.** (none)

## R031

**Title.** Fallback to Master Password on PRF Failure

**Description.** If the passkey cannot supply the PRF key during login (e.g., due to platform or authenticator limitations), the system must fall back to prompting the user for their master password to unlock the vault.

**Rationale.** The documentation states that if a passkey does not support encryption or if the platform does not support PRF, Bitwarden will prompt the user to enter a password to unlock the vault (passage 5, passage 6).

**Acceptance criteria.**
- Login flow detects absence of PRF key in assertion response
- Login flow triggers master password prompt when PRF key is absent
- Vault is successfully decrypted using master password after fallback

**Implementation notes.** Implement logic in the login strategy to check for PRF key presence. If missing, redirect to the standard master password unlock flow.

## R032

**Title.** Client-side derivation of decryption keys via PRF extension

**Description.** The client must use the WebAuthn prf extension to derive a unique, cryptographically-secure secret from the passkey. This secret must be hashed with a salt provided by the relying party to produce a 32-byte value used for decryption.

**Rationale.** The documentation states that the prf extension allows a WebAuthn client to supply output from a pseudo-random function unique to each credential, which can be used to encrypt and decrypt the user's symmetric key (passage 1).

**Acceptance criteria.**
- The 32-byte value derived from the PRF secret and salt is generated only on the client.
- The raw PRF secret is not transmitted to the server.

**Implementation notes.** The client should use the salt provided by the relying party to hash the PRF secret to produce the 32-byte value.

## R033

**Title.** Zero-Knowledge PRF Key Handling

**Description.** The PRF key derived from the passkey must never leave the client device.

**Rationale.** The documentation states that the PRF key does not leave the client at any point to ensure zero-knowledge encryption (passage 3).

**Acceptance criteria.**
- The PRF key is not transmitted to the server during registration or login.

**Implementation notes.** (none)

## R034

**Title.** Fallback to master password for decryption

**Description.** If the passkey/platform does not support the PRF extension or the secret cannot be obtained, the system must prompt the user for their master password to unlock the vault.

**Rationale.** The documentation states that if the passkey does not support encryption, Bitwarden will prompt the user to enter a password to unlock their vault (passage 6), and that if the platform does not support PRF, the user may be prompted for their master password (passage 5).

**Acceptance criteria.**
- Verify that the user is prompted for a master password when the WebAuthn assertion does not provide the PRF key.

**Implementation notes.** (none)

## R035

**Title.** Conditional Offer of Passkey-Based Decryption

**Description.** The system must only offer the option to enable passkey-based decryption during registration if the authenticator and platform support the WebAuthn PRF extension. If PRF is not supported, the option must not be presented.

**Rationale.** The documentation states that when a passkey is registered, the system interrogates the attestation response to see if PRF is supported, and only if so, allows the user to choose to enable encryption (passage 3).

**Acceptance criteria.**
- Registration UI displays passkey decryption option only when PRF support is detected in attestation response
- Registration UI hides passkey decryption option when PRF support is not detected

**Implementation notes.** Check the attestation response for PRF extension support before enabling the decryption toggle in the UI.

## R036

**Title.** Zero-knowledge PRF key handling

**Description.** The secret key derived from the passkey via the PRF extension must never leave the client device.

**Rationale.** The documentation states that the PRF key does not leave the client at any point to ensure zero-knowledge encryption (passage 3).

**Acceptance criteria.**
- Verify that the PRF key is not included in any network requests to the server during authentication or registration.
- Confirm the PRF key is only used locally on the client for key derivation and decryption.

**Implementation notes.** The PRF key is used to derive a 64-byte two-part key via HKDF (32-byte encryption key and 32-byte MAC) (passage 3).

## R037

**Title.** Passkey-based decryption key derivation

**Description.** The client must derive a 64-byte two-part key from the 32-byte PRF key using HKDF, where the first 32 bytes are the AES-256 encryption key and the second 32 bytes are the MAC.

**Rationale.** The documentation states that the 32-byte key returned from the authenticator is stretched to a 64-byte two-part key using HKDF for AES-256 encryption and MAC (passage 3).

**Acceptance criteria.**
- Confirm the use of HKDF to stretch the 32-byte PRF key.
- Verify the resulting key is 64 bytes and split correctly into a 32-byte AES key and a 32-byte MAC.

**Implementation notes.** (none)

## R038

**Title.** Integrity verification during passkey-based decryption

**Description.** The system must perform MAC validation on the decrypted RSA private key before using it to decrypt the user symmetric key.

**Rationale.** The documentation states that when using the 32-bit encryption key to decrypt the RSA private key, MAC validation must take place first (passage 2).

**Acceptance criteria.**
- Verify that MAC validation is successfully performed on the RSA private key before the user symmetric key is decrypted.
- Ensure decryption fails if MAC validation fails.

**Implementation notes.** (none)

## R039

**Title.** Zero-knowledge passkey decryption via PRF

**Description.** The system must use the WebAuthn PRF extension to derive a unique, cryptographically-secure key from the passkey to encrypt and decrypt the user's symmetric key, ensuring the PRF key never leaves the client.

**Rationale.** The documentation states that the PRF client extension allows a WebAuthn client to supply a secret from a pseudo-random function that is unique to each credential, and that the PRF key does not leave the client at any point to ensure zero-knowledge encryption (passage 2, passage 3).

**Acceptance criteria.**
- The PRF key is used to derive the encryption key on the client side.
- The PRF key is never transmitted to the server.

**Implementation notes.** The 32-byte key returned from the authenticator should be stretched to a 64-byte two-part key using HKDF, where the first 32 bytes serve as the AES-256 encryption key and the second 32 bytes serve as a MAC (passage 3).

## R040

**Title.** PRF key must never leave the client

**Description.** The 32-byte key derived from the passkey via the PRF extension must remain on the client device and must not be transmitted to the server or stored in any server-side database.

**Rationale.** The documentation states that the PRF key does not leave the client at any point, to ensure zero-knowledge encryption (passage 3). This is fundamental to the zero-knowledge architecture where the server never has plaintext access to encryption keys.

**Acceptance criteria.**
- Network traffic analysis shows no PRF key material in requests or responses
- Server-side database contains no fields storing the raw PRF key
- Client-side code review confirms PRF key is only used in local cryptographic operations

**Implementation notes.** Ensure the PRF key is generated in secure memory on the client and immediately used for HKDF stretching without being serialized or logged.

## R041

**Title.** Multi-step decryption process using PRF and RSA keys

**Description.** Upon successful authentication, the client must perform the following decryption sequence: 1. Stretch the PRF key from the credential with HKDF to create a 32-bit encryption key. 2. Use the 32-bit key to decrypt the RSA private key, performing MAC validation first. 3. Use the RSA private key to decrypt the user symmetric key. 4. Use the symmetric key for vault decryption.

**Rationale.** The documentation specifies the exact sequence of operations required to decrypt vault data using the PRF key and RSA keys (passage 2).

**Acceptance criteria.**
- MAC validation is performed before the RSA private key is decrypted.
- The user symmetric key is successfully decrypted using the RSA private key.
- The vault is decrypted using the resulting symmetric key.

**Implementation notes.** Ensure HKDF is used for stretching the PRF key.

## R042

**Title.** Client-Side Only Storage of PRF Derived Secret

**Description.** The secret derived from the passkey via the PRF extension must never leave the client. The server must not receive, store, or process the raw PRF key or the secret derived from it.

**Rationale.** The documentation states that the PRF key does not leave the client at any point, to ensure zero-knowledge encryption (passage 3).

**Acceptance criteria.**
- Network traffic analysis confirms no PRF key or derived secret is transmitted to the server
- Server-side logs and database records contain no trace of the PRF key or its derived values

**Implementation notes.** Ensure the client-side WebAuthn assertion handling strips the PRF key before submitting the assertion to the server for authentication.

## R043

**Title.** Master password fallback for decryption

**Description.** If the platform or authenticator does not support the PRF extension, the system must prompt the user for their master password to perform decryption.

**Rationale.** The documentation states that if a passkey does not support encryption, Bitwarden will prompt the user to enter a password to unlock their vault (passage 6), and that support for PRF varies across platforms (passage 5).

**Acceptance criteria.**
- Verify that the user is prompted for a master password when the PRF extension is unavailable during the passkey ceremony.

**Implementation notes.** (none)

## R044

**Title.** Conditional Offer of Passkey Decryption Based on Platform Support

**Description.** The system must only offer passkey-based decryption during registration if the authenticator and platform support the PRF extension.

**Rationale.** The documentation states that the client needs to be able to derive a key from the passkey using the PRF extension (passage 1) and that the platform must support it for the client to receive the PRF key (passage 2).

**Acceptance criteria.**
- On unsupported platforms, the passkey decryption option is hidden or disabled in the UI.
- On supported platforms, the option is available during passkey registration.
- Feature detection logic correctly identifies PRF support before enabling the option.

**Implementation notes.** Use WebAuthn capabilities API or similar mechanism to detect PRF extension support before presenting the option to the user.

## R045

**Title.** Fallback to Master Password When PRF is Unavailable

**Description.** If the passkey cannot supply the PRF secret during login (due to platform or authenticator limitations), the system must fall back to prompting the user for their master password to unlock the vault.

**Rationale.** The documentation states that if a passkey does not support encryption or if the platform does not support PRF during login, Bitwarden will prompt the user to enter a password to unlock the vault (passage 6, passage 5).

**Acceptance criteria.**
- Login with a PRF-enabled passkey on a non-PRF-supporting platform prompts for master password.
- Login with a non-PRF passkey prompts for master password.

**Implementation notes.** Detect the absence of the PRF key in the assertion response during login and trigger the master password unlock flow.

## R046

**Title.** Fallback to Master Password When Passkey PRF Unavailable

**Description.** If the passkey cannot supply the PRF secret (e.g., platform does not support it), the login flow must fall back to requiring the master password for vault decryption.

**Rationale.** The documentation states that if the passkey is registered for encryption, and the platform supports it, the Bitwarden client will receive the PRF key (passage 2). The user story acceptance criteria explicitly require fallback to master password when the passkey cannot supply the secret.

**Acceptance criteria.**
- On a platform without PRF support, the user is prompted for their master password after passkey authentication.
- The vault is not unlocked until the master password is provided and verified.
- Error handling gracefully transitions from passkey-only flow to password-assisted flow.

**Implementation notes.** Detect PRF support during the WebAuthn registration or assertion request. If not supported, set a flag to require master password input in the client UI.

## R047

**Title.** Passkey decryption key management via RSA

**Description.** To support encryption key rotation without accessing every registered passkey, the system must use an RSA public/private key pair specific to the credential to protect the user's symmetric key.

**Rationale.** The documentation states that using an RSA public/private key pair allows the user to re-encrypt the symmetric key with the public key for key rotation without needing access to the PRF keys for each registered credential (passage 3).

**Acceptance criteria.**
- The RSA private key is encrypted with the derived encryption key.
- The user's symmetric key is encrypted with the RSA public key.
- The RSA public key is encrypted with the user's symmetric key.
- The encrypted components are persisted on the server and associated with the passkey.

**Implementation notes.** (none)

## R048

**Title.** PRF Key Confidentiality and Zero-Knowledge Preservation

**Description.** The secret derived from the passkey (PRF key) must never leave the client. The server must not receive, store, or process the PRF key at any point during registration or login.

**Rationale.** The documentation states that the PRF key does not leave the client at any point, to ensure zero-knowledge encryption (passage 3).

**Acceptance criteria.**
- Network traffic analysis confirms no PRF key data is transmitted from client to server.
- Server-side logs and database records contain no PRF key material.

**Implementation notes.** Ensure the WebAuthn assertion response containing the PRF key is processed entirely client-side and stripped before submission to the server.

## R049

**Title.** Passkey decryption fallback to master password

**Description.** If the platform or authenticator does not support the PRF extension during the WebAuthn ceremony, the system must prompt the user for their master password to unlock the vault.

**Rationale.** If the passkey does not support encryption, Bitwarden will prompt the user to enter a password to unlock their vault (passage 6). Support for PRF varies, and if the platform does not support it, the user is prompted for the master password (passage 5).

**Acceptance criteria.**
- Verify that if the PRF key cannot be obtained from the assertion, the user is prompted for a master password.
- Verify that vault decryption can proceed via master password if passkey decryption fails.

**Implementation notes.** (none)

## R050

**Title.** Conditional registration offer based on PRF support

**Description.** The passkey registration flow must interrogate the attestation response to determine if PRF is supported. Only if PRF is supported should the option to enable passkey-based decryption be presented to the user.

**Rationale.** The documentation states that when a passkey is registered, the system interrogates the attestation response to see if PRF is supported, and only if so, allows the user to choose to enable encryption (passage 3).

**Acceptance criteria.**
- Registration UI shows decryption option only when attestation indicates PRF support
- Registration UI hides decryption option when attestation indicates no PRF support
- User cannot enable decryption for a passkey that does not support PRF

**Implementation notes.** Parse WebAuthn attestation response for PRF extension support before presenting UI options.

## R051

**Title.** Passkey Decryption Key Derivation and Security

**Description.** The client must use the WebAuthn PRF extension to derive a unique, cryptographically-secure 32-byte key from the passkey. This key must be hashed with a salt provided by the relying party to produce a 32-byte value. The PRF key must never leave the client to ensure zero-knowledge encryption.

**Rationale.** The documentation states that the PRF extension provides a unique, cryptographically-secure key that is hashed with a salt provided by the relying party to produce a 32-byte value (passage 2), and that the PRF key does not leave the client at any point to ensure zero-knowledge encryption (passage 3).

**Acceptance criteria.**
- The 32-byte PRF key is used only on the client side.
- The key is derived using the WebAuthn PRF extension.
- The PRF key is hashed with the salt provided by the relying party.

**Implementation notes.** The 32-byte key returned from the authenticator is stretched to a 64-byte two-part key using HKDF, where the first 32 bytes serve as the AES-256 encryption key and the second 32 bytes serve as a MAC (passage 3).

## R052

**Title.** PRF Key Stretching and MAC Validation

**Description.** During login, the client must stretch the PRF key using HKDF to produce a 64-byte two-part key. The first 32 bytes must be used as the AES-256 encryption key, and the second 32 bytes as a Message Authentication Code (MAC). The MAC must be validated before decrypting the RSA private key.

**Rationale.** The documentation states that the 32-byte key is stretched to a 64-byte two-part key using HKDF, with the first 32 bytes as the AES-256 key and the second 32 bytes as a MAC. During login, MAC validation takes place first before decrypting the RSA private key (passage 3, passage 4).

**Acceptance criteria.**
- Client uses HKDF to stretch PRF key to 64 bytes
- Client validates MAC before attempting RSA private key decryption
- Decryption fails if MAC validation fails

**Implementation notes.** Ensure the HKDF implementation correctly splits the output into encryption key and MAC key. Implement strict MAC verification logic.

## R053

**Title.** Key Rotation Independence from Passkeys

**Description.** Rotating the account encryption key must not require re-registration or modification of existing passkeys. The passkey-derived key should remain valid for decrypting the new key material.

**Rationale.** The user story acceptance criteria states that rotating the account encryption key does not require touching every registered passkey. The documentation describes the PRF key as a unique, cryptographically-secure key used to encrypt/decrypt the symmetric key (passage 1).

**Acceptance criteria.**
- After key rotation, existing passkeys can still decrypt the new user symmetric key.
- No user action is required to update passkeys after key rotation.
- Vault access remains functional via passkey after key rotation.

**Implementation notes.** Ensure the PRF-derived key is used to encrypt the new symmetric key during rotation, maintaining the same encryption relationship.

## R054

**Title.** Support for encryption key rotation via RSA

**Description.** The system must use an RSA public/private key pair to protect the user's symmetric key to allow for encryption key rotation without accessing the PRF key for every credential.

**Rationale.** The documentation states that using an RSA key pair allows the user to re-encrypt the symmetric key with a new key without having to provide access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- Verify that the user's symmetric key is encrypted with an RSA public key.
- Verify that the RSA private key is encrypted with the derived encryption key.

**Implementation notes.** (none)

## R055

**Title.** Integrity Verification of Stored Key Material

**Description.** The integrity of the stored key material (specifically the PRF-encrypted RSA private key) must be verified using a Message Authentication Code (MAC) before any decryption operations are performed.

**Rationale.** The documentation states that the 32-byte key is stretched to a 64-byte two-part key using HKDF, where the second 32 bytes serve as a MAC, and MAC validation takes place first during decryption (passage 3, passage 4).

**Acceptance criteria.**
- Decryption fails and an error is raised if the MAC validation of the RSA private key fails.
- Decryption proceeds only after successful MAC validation.

**Implementation notes.** Implement MAC verification logic in the client-side decryption routine before attempting to decrypt the RSA private key.

## R056

**Title.** Verify integrity of stored key material before decryption

**Description.** Before using the decrypted RSA private key to decrypt the user's symmetric key, the client must verify the integrity of the stored key material using the Message Authentication Code (MAC) derived from the PRF key. Decryption must not proceed if MAC validation fails.

**Rationale.** The documentation states that the 32-byte key is stretched to a 64-byte two-part key using HKDF, where the second 32 bytes serve as a MAC (passage 3). It also states that MAC validation takes place first before decrypting the RSA private key (passage 4).

**Acceptance criteria.**
- Decryption fails and an error is shown if the MAC does not match
- MAC validation occurs before any use of the RSA private key
- Tampered key material on the server results in a failed login attempt

**Implementation notes.** Use the second 32 bytes of the HKDF output as the MAC key to verify the integrity of EncryptionKey(PrivateKey).

## R057

**Title.** PRF key must never leave the client

**Description.** The secret derived from the passkey via the PRF extension must remain on the client device and must not be transmitted to the server or stored in any server-accessible location.

**Rationale.** The documentation states that the PRF key does not leave the client at any point, to ensure zero-knowledge encryption (passage 3). This is fundamental to the zero-knowledge architecture where the server never has plaintext access to encryption keys.

**Acceptance criteria.**
- Network traffic analysis shows no PRF key material in requests or responses
- Server-side logs contain no PRF key values or derivations
- Client-side memory inspection confirms PRF key is not persisted to disk

**Implementation notes.** Ensure the PRF key is held only in volatile memory during the decryption ceremony and is zeroized after use. Do not include the PRF key in any API request body or header.

## R058

**Title.** Zero-knowledge PRF key handling

**Description.** The secret key derived from the passkey via the PRF extension must never leave the client device.

**Rationale.** To ensure zero-knowledge encryption, the PRF key must not leave the client at any point (passage 3).

**Acceptance criteria.**
- Verify that the PRF key is not included in any network requests to the server.
- Confirm that the server only receives the assertion and not the PRF key (passage 4).

**Implementation notes.** The client performs the PRF operation and uses the resulting key locally.

## R059

**Title.** Client-side derivation of decryption keys via PRF extension

**Description.** The client must use the WebAuthn prf extension to derive a unique, cryptographically-secure secret from the passkey. This secret must be hashed with a salt provided by the relying party to produce a 32-byte value used for decryption.

**Rationale.** The documentation states that the prf extension allows a WebAuthn client to supply output from a pseudo-random function unique to each credential, which can be used to encrypt and decrypt the user's symmetric key (passage 1).

**Acceptance criteria.**
- The 32-byte value derived from the PRF secret and salt is used for decryption.
- The PRF secret is never transmitted to the server.

**Implementation notes.** The secret generated by the PRF function must be hashed with the salt provided by the relying party to produce the 32-byte value.

## R060

**Title.** PRF key must never leave the client

**Description.** The 32-byte key derived from the passkey via the PRF extension must remain on the client device and must not be transmitted to the server or any other external system. The server must only receive the assertion without the PRF key.

**Rationale.** The documentation states that the PRF key does not leave the client at any point, to ensure zero-knowledge encryption (passage 3). It also states that the client submits the assertion without the PRF key to the server (passage 4).

**Acceptance criteria.**
- Network traffic analysis shows no PRF key material in requests to the server
- Server logs do not contain PRF key values
- Client code does not serialize or transmit the PRF key

**Implementation notes.** Ensure the PRF key is held in memory only and never written to disk or included in any HTTP request body or header.

## R061

**Title.** Zero-knowledge PRF key handling

**Description.** The secret key derived from the passkey via the PRF extension must never leave the client device.

**Rationale.** The documentation states that the PRF key does not leave the client at any point, to ensure zero-knowledge encryption (passage 3).

**Acceptance criteria.**
- Verify that the 32-byte key generated by the PRF extension is not included in any network requests to the server.

**Implementation notes.** The PRF key is used locally to derive the encryption and MAC keys.

## R062

**Title.** Separation of authentication and decryption operations

**Description.** The system must distinguish between the authentication operation (verifying the user) and the decryption operation (unlocking the vault) when using passkeys.

**Rationale.** The documentation states that when using passkeys, authentication and decryption are two related but distinct operations (passage 4).

**Acceptance criteria.**
- The authentication assertion is submitted to the server without the PRF key (passage 2).
- The decryption process is handled locally by the client using the PRF key (passage 2).

**Implementation notes.** (none)

## R063

**Title.** Key Rotation Independence from Passkey Registration

**Description.** Rotating the account encryption key must not require re-registration or modification of existing passkeys. The passkey should continue to work with the new key material.

**Rationale.** The user story acceptance criteria states that rotating the account encryption key does not require touching every registered passkey. The documentation describes the PRF key as a unique, cryptographically-secure key used to encrypt and decrypt the user's symmetric key (passage 1), implying the passkey itself is a stable identifier while the encrypted key material it protects can change.

**Acceptance criteria.**
- After a server-side key rotation, existing passkeys can still successfully decrypt the new symmetric key.
- No user action is required to update passkeys after key rotation.
- The PRF-derived key is used to decrypt the new encrypted key material provided in the token response.

**Implementation notes.** Ensure the server sends the new symmetric key encrypted with the same PRF-derived key structure during key rotation events.

## R064

**Title.** Separation of authentication and decryption operations

**Description.** The system must treat authentication (verifying the user) and decryption (unlocking the vault) as two distinct operations when using passkeys.

**Rationale.** The documentation states that when using passkeys, authentication and decryption are two related but distinct operations (passage 4).

**Acceptance criteria.**
- The authentication assertion submitted to the server does not contain the PRF key.
- The server validates the assertion for authentication without needing the decryption secret.

**Implementation notes.** The client must submit the assertion without the PRF key to the server for authentication (passage 2).

## R065

**Title.** MAC validation before decryption

**Description.** Before using the decrypted RSA private key to decrypt the user's symmetric key, the client must validate the message authentication code (MAC) of the PRF-encrypted RSA private key. Decryption must not proceed if MAC validation fails.

**Rationale.** The documentation states that the 32-byte key is stretched to a 64-byte two-part key where the second 32 bytes serve as a MAC, and during login, MAC validation takes place first before decrypting the RSA private key (passages 3 and 4).

**Acceptance criteria.**
- Tampered EncryptionKey(PrivateKey) results in MAC validation failure
- No decryption of symmetric key occurs when MAC validation fails
- User is notified of integrity check failure

**Implementation notes.** Use the second 32 bytes of the HKDF-stretched key as the HMAC key for MAC validation of the encrypted RSA private key.

## R066

**Title.** Fallback to Master Password When PRF Unavailable

**Description.** If a user attempts to log in with a passkey that supports encryption, but the current platform or authenticator cannot supply the PRF secret (e.g., different OS/browser than registration), the system must fall back to prompting the user for their master password to unlock the vault.

**Rationale.** The documentation states that if a user registered a passkey with PRF support but is prompted for their master password on login, it is because the platform does not support PRF in that context, and the user must use the same OS/browser as registration (passage 5). Passage 6 also states that if a passkey does not support encryption, Bitwarden will prompt for a password.

**Acceptance criteria.**
- Login with a PRF-enabled passkey on an unsupported platform prompts for the master password.
- Login with a PRF-enabled passkey on a supported platform does not prompt for the master password.

**Implementation notes.** Detect the absence of the PRF key in the assertion response and trigger the master password unlock flow.

## R067

**Title.** Key Rotation Support via RSA Key Pair

**Description.** The system must use an RSA public/private key pair specific to the passkey credential to allow for account encryption key rotation without requiring access to the PRF keys of every registered credential.

**Rationale.** The use of a public/private key pair allows the user to re-encrypt the new symmetric key with the public key without having to provide access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- A unique RSA public/private key pair is created for each credential.
- The RSA private key is encrypted with the encryption key derived from the PRF.
- The user's symmetric key can be re-encrypted with the RSA public key.

**Implementation notes.** The following items are persisted on the server and associated with the registered passkey: EncryptionKey(PrivateKey), PublicKey(UserSymmetricKey), and UserSymmetricKey(PublicKey) (passage 3).

## R068

**Title.** Integrity verification during passkey decryption

**Description.** The system must perform MAC validation before decrypting the RSA private key during the passkey login decryption process.

**Rationale.** The documentation states that during passkey login, the resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first (passage 4).

**Acceptance criteria.**
- MAC validation is successfully performed before the RSA private key is decrypted.

**Implementation notes.** (none)

## R069

**Title.** Zero-Knowledge PRF Key Handling

**Description.** The PRF key generated from the passkey must never leave the client device.

**Rationale.** To ensure zero-knowledge encryption, the PRF key does not leave the client at any point (passage 3).

**Acceptance criteria.**
- No network requests contain the raw PRF key.
- The PRF key is only accessible within the client-side memory during the decryption process.

**Implementation notes.** (none)

## R070

**Title.** Integrity Verification of Decryption Keys

**Description.** The system must verify the integrity of the RSA private key before using it to decrypt the user's symmetric key. This verification must occur after decrypting the RSA private key with the PRF-derived key and before the RSA private key is used to decrypt the user's symmetric key.

**Rationale.** Passage 2 states that the resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first. This ensures that the key material has not been tampered with or corrupted before being used for vault decryption.

**Acceptance criteria.**
- Decryption process fails and raises an error if the MAC validation of the RSA private key fails.
- The RSA private key is not used to decrypt the user's symmetric key if integrity checks fail.
- Audit logs record integrity check failures without exposing the key material.

**Implementation notes.** Implement MAC validation logic in the client-side decryption routine. Ensure that the MAC is calculated over the encrypted RSA private key or the decrypted key as specified by the security protocol, and that failure halts the decryption chain.

## R071

**Title.** Passkey Authentication Fallback

**Description.** If the platform or authenticator does not support the PRF extension required for decryption, the system must prompt the user to enter their master password to unlock the vault.

**Rationale.** The documentation states that if a passkey does not support encryption, Bitwarden will prompt the user to enter a password to unlock their vault (passage 6), and that if the platform does not support PRF, the user may be prompted for their master password (passage 5).

**Acceptance criteria.**
- The system detects if the WebAuthn assertion ceremony supports PRF.
- If PRF is not supported, the user is prompted for the master password.

**Implementation notes.** (none)

## R072

**Title.** Key Rotation via RSA Key Pair

**Description.** The system must use an RSA public/private key pair specific to the credential to allow for encryption key rotation without accessing the PRF key.

**Rationale.** The documentation states that using an RSA key pair allows for encryption key rotation because the user can re-encrypt the symmetric key with the public key without needing access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- A unique RSA public/private key pair is created for the credential.
- The user can re-encrypt the symmetric key using the RSA public key.

**Implementation notes.** (none)

## R073

**Title.** RSA key pair for key rotation support

**Description.** During passkey registration, a credential-specific RSA public/private key pair must be generated. The RSA private key must be encrypted with the PRF-derived key, and the user's symmetric key must be encrypted with the RSA public key. This structure must allow re-encryption of the symmetric key with a new public key without accessing the PRF key.

**Rationale.** The documentation states that an RSA key pair is used to support encryption key rotation, allowing the user to re-encrypt the symmetric key with the public key without providing access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- Registration creates a unique RSA key pair per passkey credential
- Key rotation operation succeeds without requiring user to re-authenticate with each passkey
- New symmetric key can be encrypted with existing RSA public keys

**Implementation notes.** Store EncryptionKey(PrivateKey), PublicKey(UserSymmetricKey), and UserSymmetricKey(PublicKey) on the server associated with the passkey credential.

## R074

**Title.** Offer passkey decryption only when supported

**Description.** During passkey registration, the system must interrogate the attestation response to determine if PRF is supported. Only if PRF is supported should the user be offered the option to enable passkey-based decryption. If not supported, the option must not be presented.

**Rationale.** The documentation states that when a passkey is registered, the system interrogates the attestation response to see if PRF is supported, and if so, allows the user to choose to enable encryption (passage 3).

**Acceptance criteria.**
- Registration UI shows decryption option only for PRF-capable authenticators
- Registration UI hides decryption option for non-PRF-capable authenticators
- Server-side validation confirms PRF support before storing decryption-related keys

**Implementation notes.** Check the attestation response for PRF extension support before enabling the decryption toggle in the UI.

## R075

**Title.** Fallback to Master Password on PRF Failure

**Description.** The system must allow the user to fall back to master password authentication if the passkey cannot supply the PRF secret or if the platform does not support the PRF extension. The client must detect the absence of PRF support or failure to retrieve the secret and prompt for the master password.

**Rationale.** Passage 2 mentions that if the platform supports it, the client receives the PRF key. The user story acceptance criteria require fallback to master password when the passkey cannot supply the secret. Passage 3 describes the 'Password and Login with Device strategies' where the master key is used to decrypt the user key, providing the mechanism for this fallback.

**Acceptance criteria.**
- If the WebAuthn assertion does not include PRF data, the client prompts for the master password.
- If the PRF decryption of the RSA private key fails, the client prompts for the master password.
- The user can successfully unlock the vault using the master password after a failed passkey PRF attempt.

**Implementation notes.** Implement error handling in the passkey login flow that catches PRF-related exceptions or missing data and redirects the user to the master password input field. Ensure the state machine allows switching from passkey to password authentication seamlessly.

## R076

**Title.** Passkey Decryption Fallback to Master Password

**Description.** If the platform or authenticator does not support the PRF extension during the passkey login ceremony, the system must prompt the user for their master password to unlock the vault.

**Rationale.** If a user's passkey does not support encryption, Bitwarden will prompt the user to enter a password to unlock their vault (passage 6). Support for PRF varies across authenticators and platforms (passage 5).

**Acceptance criteria.**
- The system detects if the WebAuthn assertion ceremony supports PRF.
- If PRF is not supported, the user is presented with a master password prompt.

**Implementation notes.** (none)

## R077

**Title.** Zero-Knowledge Preservation of PRF Secret

**Description.** The secret derived from the passkey (PRF key) must never leave the client device. The server must only receive the assertion without the PRF key and the encrypted key material.

**Rationale.** The documentation explicitly states that the PRF key does not leave the client at any point to ensure zero-knowledge encryption (passage 3). During login, the client submits the assertion without the PRF key to the server (passage 4).

**Acceptance criteria.**
- Network traffic analysis confirms no PRF key material is transmitted from client to server.
- Server logs and database records do not contain the raw PRF key.

**Implementation notes.** Ensure the WebAuthn assertion submission to the server excludes the PRF extension output. The PRF key is used only locally to decrypt the RSA private key.

## R078

**Title.** RSA Key Pair for Key Rotation Support

**Description.** During passkey registration with decryption enabled, the system must generate a credential-specific RSA public/private key pair. The user's symmetric key must be encrypted with the RSA public key, and the RSA private key must be encrypted with the PRF-derived key. This structure must allow re-encryption of the symmetric key with the public key during key rotation without accessing the PRF key.

**Rationale.** The documentation states that an RSA key pair is used to support encryption key rotation, allowing the user to re-encrypt the new symmetric key with the public key without providing access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- Registration stores EncryptionKey(PrivateKey), PublicKey(UserSymmetricKey), and UserSymmetricKey(PublicKey) on the server
- Key rotation process re-encrypts the new symmetric key with the existing RSA public key
- Key rotation process does not require access to the PRF key

**Implementation notes.** Implement the specific encryption chain: 1. Generate RSA pair. 2. Encrypt RSA private key with PRF-derived AES key. 3. Encrypt user symmetric key with RSA public key. 4. Encrypt RSA public key with user symmetric key.

## R079

**Title.** Zero-knowledge passkey decryption via PRF

**Description.** The system must use the WebAuthn PRF extension to derive a unique, cryptographically-secure key from the passkey to enable vault decryption without the PRF key ever leaving the client.

**Rationale.** The documentation states that the PRF client extension allows a WebAuthn client to supply a secret from a pseudo-random function that is unique to each credential, and that the PRF key does not leave the client at any point to ensure zero-knowledge encryption (passage 2, passage 3).

**Acceptance criteria.**
- The PRF key is used to derive the decryption key on the client side.
- The PRF key is never transmitted to the server.

**Implementation notes.** The 32-byte key returned from the authenticator must be stretched to a 64-byte two-part key using HKDF, where the first 32 bytes are the AES-256 encryption key and the second 32 bytes are the MAC (passage 3).

## R080

**Title.** Key Rotation Independence from Passkey Secrets

**Description.** Rotating the account encryption key must not require access to the PRF keys of registered passkeys. The system must use an RSA key pair per credential to allow re-encryption of the symmetric key using only the public key.

**Rationale.** The documentation explains that an RSA key pair is used specifically to support encryption key rotation. This allows the user to re-encrypt the new symmetric key with the public key without needing access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- Key rotation process completes successfully without prompting for passkey user verification or accessing PRF keys.
- Vault remains accessible via passkey after key rotation.

**Implementation notes.** Implement key rotation logic that re-encrypts the user's symmetric key with the RSA public key associated with each passkey, rather than re-deriving the PRF key.

## R081

**Title.** Decryption fallback to master password

**Description.** If the passkey/platform does not support the PRF extension or cannot supply the necessary secret, the system must prompt the user for their master password to unlock the vault.

**Rationale.** The documentation states that if the platform does not support PRF, Bitwarden will prompt the user to enter a password to unlock their vault (passage 6). It also notes that if a user is prompted for a master password when using a PRF-enabled passkey, it is because all members of the WebAuthn assertion ceremony do not support PRF (passage 5).

**Acceptance criteria.**
- Verify that the user is prompted for a master password when the PRF key is unavailable in the assertion response.
- Verify that vault decryption can proceed using the master password when passkey decryption fails.

**Implementation notes.** (none)

## R082

**Title.** Integrity Verification of Decrypted Key Material

**Description.** Before using the decrypted RSA private key to decrypt the user's symmetric key, the system must verify the integrity of the key material using a Message Authentication Code (MAC). The PRF-derived key must be stretched to 64 bytes, with the second 32 bytes serving as the MAC.

**Rationale.** The documentation states that the 32-byte key is stretched to 64 bytes using HKDF, where the second 32 bytes serve as a MAC, and that MAC validation takes place first before decrypting the RSA private key (passage 3, passage 4).

**Acceptance criteria.**
- Decryption process calculates and verifies the MAC before attempting RSA decryption
- Decryption fails securely if the MAC verification fails
- No plaintext key material is processed if integrity check fails

**Implementation notes.** Use HKDF to expand the 32-byte PRF output to 64 bytes. Use the first 32 bytes as the AES-256 key and the second 32 bytes as the HMAC key. Verify the HMAC of the encrypted RSA private key before decryption.

## R083

**Title.** RSA Key Pair for Encryption Key Rotation Support

**Description.** During passkey registration with decryption enabled, the system must generate a credential-specific RSA public/private key pair. The user's symmetric key must be encrypted with the RSA public key, and the RSA private key must be encrypted with the PRF-derived key. This structure must allow key rotation without accessing the PRF key for each passkey.

**Rationale.** The documentation states that an RSA key pair is used to support encryption key rotation, allowing the user to re-encrypt the new symmetric key with the public key without providing access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- Registration stores EncryptionKey(PrivateKey), PublicKey(UserSymmetricKey), and UserSymmetricKey(PublicKey) on the server
- Key rotation process successfully re-encrypts the symmetric key using the stored RSA public keys without requiring PRF keys

**Implementation notes.** Implement the specific encryption chain: 1. Generate RSA pair. 2. Encrypt RSA private key with PRF-derived AES key. 3. Encrypt user symmetric key with RSA public key. 4. Encrypt RSA public key with user symmetric key. Store all three encrypted artifacts.

## R084

**Title.** Verify Integrity of Stored Key Material Before Decryption

**Description.** Before using the RSA private key to decrypt the user's symmetric key, the client must verify the integrity of the stored key material using MAC validation.

**Rationale.** The documentation states that during passkey login, the resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first (passage 2).

**Acceptance criteria.**
- Decryption fails if the MAC validation of the RSA private key fails.
- A tampered key material file results in an error message and no vault access.
- Unit tests confirm MAC verification occurs before RSA decryption.

**Implementation notes.** Implement HMAC or similar MAC verification on the encrypted RSA private key blob before attempting RSA decryption.

## R085

**Title.** Fallback to master password when PRF unavailable

**Description.** If the passkey assertion does not include the PRF key (due to platform or authenticator limitations), the client must fall back to prompting the user for their master password to unlock the vault. The login must not fail completely if PRF is unavailable.

**Rationale.** The documentation states that if a passkey does not support encryption, Bitwarden will prompt the user to enter a password to unlock the vault, and if PRF support varies across platforms, the user may be prompted for their master password (passages 5 and 6).

**Acceptance criteria.**
- Login with PRF-capable passkey on unsupported platform prompts for master password
- Vault unlocks successfully after master password entry following passkey authentication
- No error is thrown when PRF key is absent from assertion

**Implementation notes.** Detect absence of PRF key in assertion response and trigger master password unlock flow.

## R086

**Title.** Verify integrity of stored key material before decryption

**Description.** Before using the decrypted RSA private key to decrypt the user's symmetric key, the system must validate the message authentication code (MAC) to ensure the integrity of the stored key material.

**Rationale.** The documentation states that the resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first (passage 4). The 32-byte key is stretched to a 64-byte two-part key using HKDF, where the second 32 bytes serve as a message authentication code (passage 3).

**Acceptance criteria.**
- Decryption fails if the MAC validation does not pass
- Tampered stored key material is detected and rejected
- MAC validation occurs before any use of the decrypted private key

**Implementation notes.** Use the second 32 bytes of the HKDF-stretched key as the HMAC key for MAC validation. Reject the decryption process if the MAC check fails.

## R087

**Title.** Support for encryption key rotation via RSA

**Description.** The system must use an RSA public/private key pair to protect the user's symmetric key to allow for encryption key rotation without requiring access to the original PRF keys.

**Rationale.** The documentation states that using an RSA key pair allows for encryption key rotation because a user can re-encrypt the symmetric key with a new public key without needing access to the PRF keys for each registered credential (passage 3).

**Acceptance criteria.**
- Verify that the user's symmetric key is encrypted with an RSA public key.
- Verify that the RSA private key is encrypted with the PRF-derived encryption key.
- Verify that the symmetric key can be re-encrypted with a new key using the existing RSA public key.

**Implementation notes.** The process involves: 1. Encrypting RSA private key with the encryption key; 2. Encrypting user symmetric key with RSA public key; 3. Encrypting RSA public key with user symmetric key (passage 3).

## R088

**Title.** RSA Key Pair for Encryption Key Rotation Support

**Description.** The system must use a credential-specific RSA public/private key pair to protect the user's symmetric key. The RSA private key must be encrypted with the PRF-derived key, and the user's symmetric key must be encrypted with the RSA public key. This structure must allow re-encryption of the symmetric key with a new public key without accessing the PRF key for each passkey.

**Rationale.** The documentation states that an RSA key pair is used to support encryption key rotation, allowing the user to re-encrypt the new symmetric key with the public key without providing access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- Key rotation operation successfully re-encrypts the symmetric key for all passkeys without requiring PRF key access
- Stored key material includes EncryptionKey(PrivateKey), PublicKey(UserSymmetricKey), and UserSymmetricKey(PublicKey)

**Implementation notes.** Implement the key wrapping logic where the RSA private key is wrapped by the PRF-derived key, and the symmetric key is wrapped by the RSA public key.

## R089

**Title.** Fallback to Master Password on Passkey Failure

**Description.** If the passkey cannot supply the PRF secret (e.g., platform does not support it or user cancels), the system must allow the user to fall back to master password authentication to unlock the vault.

**Rationale.** The user story acceptance criteria states that login falls back to the master password when the passkey cannot supply the secret. The documentation notes that the PRF extension is used when the platform supports it (passage 2).

**Acceptance criteria.**
- User can successfully log in with master password if passkey PRF is unavailable.
- UI clearly indicates fallback option when passkey decryption is not possible.
- Vault decryption works correctly via master password derivation in fallback scenario.

**Implementation notes.** Ensure the authentication flow detects missing PRF data in the assertion and prompts for master password entry.

## R090

**Title.** Fallback to Master Password When PRF Unavailable

**Description.** If the passkey cannot supply the PRF secret during login (due to platform or authenticator limitations), the system must fall back to prompting the user for their master password to unlock the vault.

**Rationale.** The documentation states that if a passkey does not support encryption or if the platform does not support PRF during login, Bitwarden will prompt the user to enter a password to unlock the vault (passage 5, passage 6).

**Acceptance criteria.**
- Login flow detects missing PRF key in assertion response
- Login flow prompts for master password when PRF key is missing
- Vault is successfully unlocked using master password after fallback

**Implementation notes.** Implement logic in the client to check for the presence of the PRF key in the assertion response. If absent, trigger the master password unlock flow.

## R091

**Title.** Integrity Verification of Decrypted Key Material

**Description.** Before using the decrypted RSA private key to decrypt the user's symmetric key, the system must verify the integrity of the decrypted data using the Message Authentication Code (MAC) derived from the PRF key. Decryption must fail if the MAC validation does not pass.

**Rationale.** The documentation states that the PRF key is stretched to a 64-byte two-part key, where the second 32 bytes serve as a MAC, and that MAC validation takes place first before using the RSA private key (passage 3, passage 4).

**Acceptance criteria.**
- Decryption process validates the MAC of the RSA private key before proceeding.
- If the MAC validation fails, the decryption process aborts and an error is reported.

**Implementation notes.** Use the second 32 bytes of the HKDF-stretched PRF key as the HMAC key to verify the integrity of the decrypted RSA private key.

## R092

**Title.** Integrity Verification of Stored Key Material

**Description.** The system must verify the integrity of the stored key material (specifically the PRF-encrypted RSA private key) using the MAC before any decryption operations are performed. If integrity verification fails, the decryption process must be aborted.

**Rationale.** The documentation states that MAC validation takes place first during the decryption process to ensure the integrity of the key material (passage 4).

**Acceptance criteria.**
- MAC verification is performed on EncryptionKey(PrivateKey) before decryption
- Decryption is aborted if MAC verification fails
- User is notified of integrity failure

**Implementation notes.** Ensure the MAC check is a hard gate before any cryptographic operations on the private key.

## R093

**Title.** Passkey-based decryption key derivation

**Description.** The client must use the PRF extension to derive a cryptographically-secure key from the passkey to encrypt and decrypt the user's symmetric key.

**Rationale.** The documentation states that the PRF client extension allows a WebAuthn client to supply a unique secret that is hashed with a salt provided by the relying party to produce a 32-byte value (passage 2). This key is used to encrypt and decrypt the user's symmetric key (passage 2).

**Acceptance criteria.**
- Verify that the 32-byte value returned from the PRF extension is used to derive the encryption key.
- Verify that the symmetric key is successfully decrypted using the RSA private key which was itself decrypted by the PRF-derived key.

**Implementation notes.** The 32-byte key is stretched to a 64-byte two-part key using HKDF (passage 3).

## R094

**Title.** Client-Side Only PRF Key Handling

**Description.** The PRF key derived from the passkey must never leave the client. The server must not receive, store, or process the PRF key at any point during registration or login.

**Rationale.** The documentation explicitly states that the PRF key does not leave the client at any point to ensure zero-knowledge encryption (passage 3).

**Acceptance criteria.**
- Network traffic analysis shows no PRF key data transmitted to server during registration
- Network traffic analysis shows no PRF key data transmitted to server during login
- Server database contains no records of PRF keys

**Implementation notes.** Ensure the WebAuthn assertion response containing the PRF key is processed locally in the client and stripped before sending the assertion to the server.

## R095

**Title.** Fallback to master password when PRF is unavailable

**Description.** If the passkey cannot supply the PRF secret due to platform or authenticator limitations, the system must fall back to prompting the user for their master password to unlock the vault.

**Rationale.** The documentation states that if you registered a passkey with PRF support, but you are prompted for your master password on login, make sure you are using the same operating system and browser that you used during registration (passage 5). It also states that if your passkey does not support encryption, Bitwarden will prompt you to enter a password to unlock your vault (passage 6).

**Acceptance criteria.**
- Login with a PRF-capable passkey on an unsupported platform prompts for master password
- Login with a non-PRF passkey prompts for master password
- Vault is successfully unlocked using master password after fallback

**Implementation notes.** Detect PRF support during the assertion ceremony. If the PRF key is not present in the assertion response, trigger the master password unlock flow.

## R096

**Title.** Passkey-based decryption key derivation and usage

**Description.** When a passkey is used for decryption, the client must derive a 64-byte two-part key from the 32-byte PRF secret using HKDF, where the first 32 bytes are the AES-256 encryption key and the second 32 bytes are the MAC.

**Rationale.** The documentation states that the 32-byte key returned from the authenticator is stretched to a 64-byte two-part key using HKDF for AES-256 encryption and MAC (passage 3).

**Acceptance criteria.**
- Confirm that the key used for AES-256 is the first 32 bytes of the HKDF output.
- Confirm that the MAC is the second 32 bytes of the HKDF output.

**Implementation notes.** (none)

## R097

**Title.** Support for encryption key rotation via RSA

**Description.** The system must use an RSA public/private key pair to protect the user's symmetric key to allow for encryption key rotation without access to the original PRF keys.

**Rationale.** The use of a public/private key pair allows the user to re-encrypt the new symmetric key with the public key without having to provide access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- Verify that the user's symmetric key is encrypted with an RSA public key.
- Verify that the RSA private key is encrypted with the derived encryption key.
- Verify that rotating the account encryption key can be performed using the stored RSA public key.

**Implementation notes.** (none)

## R098

**Title.** Integrity Verification of Stored Key Material

**Description.** Before decrypting the RSA private key using the PRF-derived key, the system must verify the integrity of the stored key material using a Message Authentication Code (MAC). The PRF-derived key must be stretched to 64 bytes, with the second 32 bytes used as the MAC.

**Rationale.** The documentation states that the 32-byte key is stretched to 64 bytes using HKDF, with the second 32 bytes serving as a MAC, and that MAC validation takes place first before decrypting the RSA private key (passage 3, passage 4).

**Acceptance criteria.**
- Decryption process validates MAC before attempting RSA private key decryption
- Decryption fails securely if MAC validation fails
- HKDF stretching produces 64 bytes: 32 for AES-256 key, 32 for MAC

**Implementation notes.** Implement HKDF expansion of the PRF key to 64 bytes. Use the first 32 bytes as the AES-256 key and the second 32 bytes as the HMAC key for MAC validation.

## R099

**Title.** Zero-knowledge PRF key handling

**Description.** The secret key generated by the PRF client extension must never leave the client device.

**Rationale.** The documentation states that the PRF key does not leave the client at any point to ensure zero-knowledge encryption (passage 3).

**Acceptance criteria.**
- Verify that the PRF key is not included in any network requests sent to the server.

**Implementation notes.** The PRF key is used locally to derive the encryption key and decrypt the RSA private key.

## R100

**Title.** Passkey Decryption via PRF Extension

**Description.** The system shall use the WebAuthn PRF client extension to derive a unique, cryptographically-secure key from the passkey to enable account decryption.

**Rationale.** The PRF client extension specifies how a WebAuthn client can supply the output from a pseudo-random function that is unique to each credential, which can be used to encrypt and decrypt the user's symmetric key (passage 2).

**Acceptance criteria.**
- The client derives a 32-byte key from the PRF extension.
- The derived key is hashed with a salt provided by the relying party to produce a 32-byte value.
- The key is used to protect the user's symmetric key.

**Implementation notes.** The 32-byte key returned from the authenticator must be stretched to a 64-byte two-part key using HKDF, where the first 32 bytes serve as the AES-256 encryption key and the second 32 bytes serve as a MAC (passage 3).

## R101

**Title.** Multi-step decryption process using PRF and RSA keys

**Description.** Upon successful authentication, the client must perform the following decryption sequence: 1. Stretch the PRF key from the credential with HKDF to create a 32-bit encryption key. 2. Use this key to decrypt the RSA private key, performing MAC validation first. 3. Use the RSA private key to decrypt the user symmetric key. 4. Use the symmetric key for vault decryption.

**Rationale.** The documentation specifies the exact sequence for decrypting vault data using the PRF key, RSA private key, and user symmetric key (passage 2).

**Acceptance criteria.**
- MAC validation is performed before attempting to decrypt the RSA private key.
- The user symmetric key is only accessible after the RSA private key is successfully decrypted.
- Vault decryption is only possible after the user symmetric key is obtained.

**Implementation notes.** Ensure HKDF is used for stretching the PRF key to a 32-bit encryption key.

## R102

**Title.** Conditional Passkey Decryption Registration

**Description.** The system must only offer passkey-based decryption registration if the authenticator and platform support the PRF extension. If support is not detected, passkey registration should proceed without decryption capabilities or prompt for master password setup.

**Rationale.** The user story acceptance criteria states that registration offers passkey-based decryption only when the authenticator and platform support it. The documentation mentions that the client needs to be able to derive a key from the passkey using the PRF extension (passage 1).

**Acceptance criteria.**
- Passkey decryption option is hidden or disabled if PRF support is not detected.
- Passkey registration succeeds without PRF if platform does not support it, requiring master password for decryption.
- User is informed if their passkey cannot be used for decryption.

**Implementation notes.** Check WebAuthn capabilities for PRF extension support before enabling passkey decryption registration.

## R103

**Title.** PRF Secret Must Remain Client-Side

**Description.** The secret derived from the passkey via the PRF extension must never be transmitted to the server. The client must use this secret locally to derive the encryption key for decrypting the user's symmetric key.

**Rationale.** The documentation states that the PRF client extension specifies how a WebAuthn client can supply the output from a pseudo-random function that is unique to each credential, and that the secret is hashed with a salt provided by the relying party to produce a 32-byte value returned with the WebAuthn assertion (passage 1). It further states that the client will submit the assertion (without the PRF key) to the server (passage 2).

**Acceptance criteria.**
- Network traffic analysis shows no PRF secret or derived key material sent to the server during passkey login.
- Server logs do not contain any PRF-derived values.
- Client code review confirms PRF output is only used in local cryptographic operations.

**Implementation notes.** Ensure the WebAuthn assertion response handling in the client isolates the PRF output and does not include it in the HTTP request body to the authentication endpoint.

## R104

**Title.** Fallback to master password for decryption

**Description.** If the platform or authenticator does not support the PRF extension during a passkey login, the system must prompt the user for their master password to perform vault decryption.

**Rationale.** The documentation states that if a passkey does not support encryption, Bitwarden will prompt the user to enter a password to unlock their vault (passage 6), and that if the platform does not support PRF during the ceremony, the user may be prompted for their master password (passage 5).

**Acceptance criteria.**
- The system detects when the PRF key cannot be obtained from the WebAuthn assertion.
- The system prompts for the master password when PRF support is unavailable.

**Implementation notes.** (none)

## R105

**Title.** RSA Key Pair for Key Rotation Support

**Description.** During passkey registration with encryption, the system must generate a unique RSA public/private key pair for the credential. The user's symmetric key must be encrypted with the RSA public key, and the RSA private key must be encrypted with the PRF-derived key. This structure must allow the user to re-encrypt the symmetric key with the public key during key rotation without accessing the PRF secret.

**Rationale.** The documentation states that an RSA key pair is used to support encryption key rotation, allowing the user to re-encrypt the new symmetric key with the public key without providing access to the PRF key for each registered credential (passage 3).

**Acceptance criteria.**
- Registration stores `EncryptionKey(PrivateKey)`, `PublicKey(UserSymmetricKey)`, and `UserSymmetricKey(PublicKey)` on the server.
- Key rotation process successfully re-encrypts the symmetric key using the stored RSA public key without requiring the PRF secret.

**Implementation notes.** Implement the specific encryption chain: RSA key pair generation, encrypt private key with PRF-derived AES key, encrypt symmetric key with RSA public key, encrypt RSA public key with symmetric key.

## R106

**Title.** Fallback to master password when PRF is unavailable

**Description.** If the passkey cannot supply the PRF key during login (e.g., due to platform or authenticator limitations), the system must fall back to requiring the master password to unlock the vault. The user must be prompted for the master password in this case.

**Rationale.** The documentation states that if the passkey does not support encryption, Bitwarden will prompt you to enter a password to unlock your vault (passage 6). It also states that if you registered a passkey with PRF support but are prompted for your master password, it is because the platform does not support PRF (passage 5).

**Acceptance criteria.**
- Login with a PRF-capable passkey on a non-PRF-supporting platform prompts for master password
- Login with a non-PRF passkey prompts for master password
- Vault is successfully decrypted using the master password in fallback scenarios

**Implementation notes.** Detect PRF support in the assertion response. If absent, trigger the master password unlock flow.

## R107

**Title.** Integrity Verification of Encrypted Key Material

**Description.** The integrity of the stored key material (specifically the RSA private key encrypted with the PRF key) must be verified using a Message Authentication Code (MAC) before any decryption is attempted.

**Rationale.** The documentation states that the 32-byte key from the PRF is stretched to 64 bytes, with the second 32 bytes serving as a MAC. During login, MAC validation takes place first before the RSA private key is decrypted (passage 3, passage 4).

**Acceptance criteria.**
- Decryption fails securely if the MAC validation of the encrypted RSA private key fails.
- No plaintext key material is exposed if integrity check fails.

**Implementation notes.** Use the second 32 bytes of the HKDF-stretched PRF key as the HMAC key to verify the integrity of the encrypted RSA private key before attempting decryption.

## R108

**Title.** Client-Side Only Storage of PRF Secret

**Description.** The secret key derived from the passkey via the PRF extension must never be transmitted to the server or stored in any server-side database. It must remain exclusively on the client device.

**Rationale.** The documentation states that the PRF key does not leave the client at any point, to ensure zero-knowledge encryption (passage 3).

**Acceptance criteria.**
- Network traffic analysis shows no transmission of the raw PRF secret to the server.
- Server-side logs and database records contain no trace of the PRF secret.

**Implementation notes.** Ensure the PRF output is processed locally in the client's secure context and only the resulting encrypted key material is sent to the server.

## R109

**Title.** Integrity verification during passkey decryption

**Description.** The system must perform MAC validation before using the decrypted RSA private key.

**Rationale.** During decryption, the resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first (passage 4).

**Acceptance criteria.**
- Verify that a MAC validation step occurs before the RSA private key is used for decryption.
- Ensure decryption fails if MAC validation fails.

**Implementation notes.** (none)

## R110

**Title.** PRF Secret Must Remain Client-Side

**Description.** The system must ensure that the pseudo-random function (PRF) secret derived from the passkey credential is generated and processed exclusively on the client side. The server must never receive, store, or process the raw PRF secret or the derived 32-byte encryption key used to protect the user's symmetric key.

**Rationale.** Passage 1 states that the PRF client extension allows the client to derive a key from the passkey, and the secret is hashed with a salt to produce a 32-byte value returned with the WebAuthn assertion. Passage 2 explicitly states that the client submits the assertion to the server *without* the PRF key. This ensures the zero-knowledge architecture is maintained.

**Acceptance criteria.**
- Network traffic analysis confirms no PRF secret or derived key is transmitted from client to server.
- Server logs and database records contain no trace of the PRF secret or the specific 32-byte derived key.
- Client-side code review confirms the PRF output is used locally to decrypt the RSA private key before any network transmission of key material.

**Implementation notes.** Ensure the WebAuthn assertion response handling in the client isolates the PRF output. The server endpoint for authentication must validate the assertion but must not accept or process any additional fields containing the PRF secret.

## R111

**Title.** Verify Integrity of Decryption Keys Before Use

**Description.** The client must verify the integrity of the RSA private key and the user's symmetric key using MAC validation before attempting to decrypt the vault data. Decryption must not proceed if integrity checks fail.

**Rationale.** The documentation states that during passkey login, the resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first (passage 2).

**Acceptance criteria.**
- Decryption fails gracefully if the MAC validation of the RSA private key fails.
- Decryption fails gracefully if the MAC validation of the user symmetric key fails.
- No plaintext vault data is exposed if integrity checks fail.

**Implementation notes.** Implement HMAC or similar MAC verification for the encrypted key material before RSA decryption operations.

## R112

**Title.** Passkey decryption key management and rotation

**Description.** The system must use an RSA public/private key pair to protect the user's symmetric key during passkey-based decryption to allow for encryption key rotation.

**Rationale.** The documentation states that to support encryption key rotation, the user must be able to re-encrypt the symmetric key for all registered passkeys using an RSA public key, without needing access to the PRF keys for each credential (passage 3).

**Acceptance criteria.**
- The user's symmetric key is encrypted with an RSA public key.
- The RSA private key is encrypted with the derived encryption key.
- The user can rotate the account encryption key without accessing the PRF key of every registered credential.

**Implementation notes.** The server must persist EncryptionKey(PrivateKey), PublicKey(UserSymmetricKey), and UserSymmetricKey(PublicKey) associated with the registered passkey (passage 3).

## R113

**Title.** Conditional Offer of Passkey Decryption Based on Platform Support

**Description.** The system must only offer passkey-based decryption during registration if the authenticator and platform support the PRF extension. If support is not detected, the option must be hidden or disabled.

**Rationale.** The documentation states that when a passkey is registered, the system interrogates the attestation response to see if PRF is supported, and only then allows the user to choose to enable encryption (passage 3).

**Acceptance criteria.**
- Registration UI shows passkey decryption option only when PRF support is detected in attestation response
- Registration UI hides or disables passkey decryption option when PRF support is not detected

**Implementation notes.** Check the attestation response for PRF extension support before enabling the decryption toggle in the registration flow.
