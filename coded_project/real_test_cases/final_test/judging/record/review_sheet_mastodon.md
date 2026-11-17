# Review sheet, mastodon (arm and model hidden)

## MT-FT-002-q02 [DISPUTED S/G, Opus G -> two of three: G]

**Title.** Identity mapping and email trust verification

**Description.** When connecting to a company identity provider, the system MUST map the provider's unique identifier to the local `Account`. The system MUST NOT automatically trust the email address provided in the identity statement unless a specific configuration flag (e.g., `TRUST_IDP_EMAIL`) is enabled. If email trust is not enabled, the system MUST treat the email as an unverified attribute for communication purposes only.

**Rationale.** OWASP ASVS V2.7.6 — Account takeover via unverified email. If an identity provider allows users to change their email without re-verifying, and the Mastodon instance trusts that email blindly, an attacker could hijack an existing account.

**Acceptance criteria.**
- Users logging in via IDP are matched by a stable identifier, not just email
- Email addresses from the IDP are marked as 'unverified' by default in the local database
- The system allows administrators to explicitly enable email trust via a secure configuration

**Implementation notes.** Implement a check during the account creation/linking phase that verifies the 'email_verified' claim from the IDP before setting the local email status to verified.

- J1: S (none) | claim: map the provider's unique identifier to the local `Account` | why: Account class exists (app/models/account.rb:59). TRUST_IDP_EMAIL is a new example flag. email_verified is a standard claim.
- J2: G (none) DOUBT | claim:  | why: TRUST_IDP_EMAIL is an example flag to create (not found in code or docs). Account is a real class. Real setting is SAML_SECURITY_ASSUME_EMAIL_IS_VERIFIED. Treated as no claim.
- Opus: G (none) DOUBT | claim:  | why: TRUST_IDP_EMAIL is in no doc or code, but it reads as a new flag that the requirement asks for (rule 10: doubt about a claim gives no claim). The real flag is SAML_SECURITY_ASSUME_EMAIL_IS_VERIFIED (admin_config.md:1046).

## MT-FT-002-q08 [TWO U]

**Title.** Cryptographic strength enforcement via verify_signature_strength!

**Description.** The system MUST call `verify_signature_strength!` during the authentication handshake to ensure the identity provider's cryptographic primitives meet minimum security standards. The implementation MUST reject any signature using deprecated algorithms (e.g., SHA-1, MD5) or insufficient key lengths. The strength check MUST be a blocking operation; if strength cannot be verified, the session MUST NOT be established.

**Rationale.** OWASP ASVS V6.2.1 — Cryptographic algorithms must be current and strong. Using `verify_signature_strength!` prevents 'downgrade attacks' where an attacker forces the server to accept a weak, crackable signature.

**Acceptance criteria.**
- Login attempts using SHA-1 signatures are rejected by `verify_signature_strength!`
- The system logs a security alert when a signature fails the strength check
- The authentication flow terminates if `verify_signature_strength!` returns false

**Implementation notes.** Define a minimum acceptable threshold for RSA/ECDSA key lengths within the `verify_signature_strength!` method and update it periodically as industry standards evolve.

- J1: U (wrong_purpose_or_case) | claim: MUST call `verify_signature_strength!` during the authentication handshake to ensure the identity provider's cryptographic primitives meet minimum security standards | why: app/lib/signed_request.rb:54,181 checks which headers are signed in ActivityPub HTTP signatures. It does not check SHA-1 or key length and is not an IdP login step.
- J2: U (wrong_fact) | claim: MUST call `verify_signature_strength!` ... reject any signature using deprecated algorithms (e.g., SHA-1, MD5) or insufficient key lengths. | why: signed_request.rb:54 and 181 only check that certain HTTP headers are signed (ActivityPub), not algorithms or key lengths. Not part of SAML login.

## MT-FT-002-q10 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** Configure IdP Certificate for Verification

**Description.** The system must be configured with the identity provider's public certificate or its fingerprint to verify the authenticity of login statements.

**Rationale.** The user story requires the IdP's public certificate or fingerprint to be configured. Passage 8 lists SAML_IDP_CERT and SAML_IDP_CERT_FINGERPRINT as configuration variables, indicating these are the mechanisms for storing the IdP's trust anchor.

**Acceptance criteria.**
- SAML_IDP_CERT or SAML_IDP_CERT_FINGERPRINT is configured with the correct IdP credentials.
- The system successfully verifies signatures using the configured certificate/fingerprint.

**Implementation notes.** Set SAML_IDP_CERT to the PEM-encoded certificate or SAML_IDP_CERT_FINGERPRINT to the SHA-1/SHA-256 fingerprint of the IdP's signing certificate.

- J1: S (none) | claim: SAML_IDP_CERT and SAML_IDP_CERT_FINGERPRINT are configuration variables for the IdP trust anchor | why: admin_config.md:1032,1034; 3_omniauth.rb:49-50. PEM and SHA fingerprint are standard terms.
- J2: U (unsupported_detail) DOUBT | claim: Set SAML_IDP_CERT to the PEM-encoded certificate or SAML_IDP_CERT_FINGERPRINT to the SHA-1/SHA-256 fingerprint | why: Docs list the names as empty headings (admin_config.md:1032-1034). Code only passes them on (3_omniauth.rb:49-50). No line states PEM or SHA-1/SHA-256 formats.
- Opus: U (unsupported_detail) DOUBT | claim: Set ... SAML_IDP_CERT_FINGERPRINT to the SHA-1/SHA-256 fingerprint of the IdP's signing certificate. | why: Both names exist (admin_config.md:1032-1034, headings with no text; 3_omniauth.rb:49-50 passes them to ruby-saml). No line backs the PEM or SHA-256 format. Mastodon sets no fingerprint algorithm, and ruby-saml defaults to SHA-1.

## MT-FT-002-q11 [TWO U]

**Title.** Mandatory signature verification via signed_request.rb

**Description.** The system MUST use the logic defined in `app/lib/signed_request.rb` to validate the authenticity of all incoming identity provider statements. Specifically, the `verify_signature` method MUST be invoked for every login attempt. If `verify_signature` returns nil or fails to validate the signature against the provided actor and signature, the login attempt MUST be rejected immediately. Unsigned requests MUST be treated as malicious and rejected with an audit log entry.

**Rationale.** OWASP ASVS V2.1.1 — Authentication must be based on strong, verifiable credentials. In a federated environment, failing to verify the signature of an identity assertion allows for trivial identity spoofing.

**Acceptance criteria.**
- A login request with a missing signature is rejected with HTTP 401
- A login request with an invalid signature (mismatched `compare_signed_string`) is rejected
- The `verify_signature` method is called for every federated login attempt

**Implementation notes.** Ensure that the `compare_signed_string` used in `app/lib/signed_request.rb:30` is constructed using a canonical format to prevent signature bypass via whitespace or field reordering.

- J1: U (wrong_purpose_or_case) | claim: MUST use the logic defined in `app/lib/signed_request.rb` to validate the authenticity of all incoming identity provider statements | why: signed_request.rb:26-30 verifies ActivityPub HTTP signatures of federation requests with an actor key. It is not used for SAML or CAS login statements.
- J2: U (wrong_purpose_or_case) | claim: The system MUST use the logic defined in `app/lib/signed_request.rb` to validate the authenticity of all incoming identity provider statements. | why: signed_request.rb (lines 7, 28 to 33) checks ActivityPub HTTP signatures with an actor. SAML login is checked by omniauth-saml (3_omniauth.rb). Real file, wrong case.

## MT-FT-002-q13 [TWO U]

**Title.** IdP certificate pinning and validation

**Description.** The server MUST validate the identity provider's public certificate or fingerprint against a pre-configured, immutable allow-list. The certificate MUST be verified for validity period, issuer, and subject. If the IdP uses a self-signed certificate, its SHA-256 fingerprint MUST be hardcoded in the application configuration (e.g., `config/initializers/sso.rb`) and MUST NOT be fetched dynamically from the IdP's metadata endpoint at runtime, to prevent Man-in-the-Middle (MitM) attacks. The `SignedRequest` verification MUST use this pinned certificate to verify the signature of the login statement.

**Rationale.** OWASP ASVS V9.4.1 — TLS and certificate validation must be strict. Relying on dynamic metadata fetching for certificate trust allows an attacker to intercept the metadata request and substitute their own certificate, enabling full identity spoofing.

**Acceptance criteria.**
- The IdP certificate fingerprint is stored in a configuration file, not in the database
- If the IdP presents a certificate not matching the pinned fingerprint, the login is rejected
- The server does not fetch IdP metadata over unencrypted HTTP
- Certificate expiration is checked before signature verification

**Implementation notes.** Use `OpenSSL::X509::Certificate` to load the pinned certificate. Compare the SHA-256 digest of the certificate's DER encoding against the configured fingerprint. Log a CRITICAL alert if a mismatch occurs.

- J1: U (wrong_purpose_or_case) | claim: The `SignedRequest` verification MUST use this pinned certificate to verify the signature of the login statement. | why: SignedRequest (app/lib/signed_request.rb) checks ActivityPub HTTP signatures, not SAML login statements. config/initializers/sso.rb does not exist (only 3_omniauth.rb).
- J2: U (wrong_purpose_or_case) | claim: The `SignedRequest` verification MUST use this pinned certificate to verify the signature of the login statement. | why: SignedRequest (app/lib/signed_request.rb) verifies ActivityPub HTTP signatures with actor keys, not SAML login statements. config/initializers/sso.rb does not exist.

## MT-FT-002-q15 [DISPUTED G/S, Opus U -> two of three: none]

**Title.** Encryption of sensitive login statement fields

**Description.** Sensitive fields in the login statement (e.g., email address, user identifier) MUST be encrypted when transmitted between the identity provider and the Mastodon server. This can be achieved by using HTTPS for all federation traffic and/or by encrypting specific fields within the ActivityPub object using JWE (JSON Web Encryption). The server MUST verify the integrity and authenticity of the encrypted payload before decryption. Decryption MUST only occur in memory and the plaintext MUST be cleared from memory as soon as possible.

**Rationale.** OWASP ASVS V9.1.1 — Sensitive data must be encrypted in transit. While HTTPS protects data in transit, additional encryption of specific fields can provide defense-in-depth against potential TLS termination issues or man-in-the-middle attacks at intermediate proxies.

**Acceptance criteria.**
- Login statements containing sensitive fields are encrypted using JWE or equivalent.
- The server rejects login statements with invalid or tampered encryption.
- Plaintext sensitive data is not logged or stored in persistent storage.

**Implementation notes.** Implement JWE support in the `SignedRequest` class or a related module. Use AES-256-GCM for symmetric encryption or RSA-OAEP for asymmetric encryption. Ensure that the encryption key is securely managed and rotated regularly.

- J1: G (none) | claim:  | why: Asks for JWE and HTTPS. SignedRequest exists, but the item asks for new work there and states nothing about what it does now.
- J2: S (none) DOUBT | claim: Implement JWE support in the SignedRequest class or a related module | why: SignedRequest exists in app/lib/signed_request.rb:3; the item only asks for new work there. JWE, AES-GCM, RSA-OAEP, HTTPS are standard names.
- Opus: U (wrong_purpose_or_case) DOUBT | claim: Implement JWE support in the `SignedRequest` class ... encrypting specific fields within the ActivityPub object | why: SignedRequest (app/lib/signed_request.rb:26,102) checks HTTP signatures of federation requests with actor public keys. It does not handle IdP login statements. The documented option for that is SAML_SECURITY_WANT_ASSERTION_ENCRYPTED (admin_config.md).

## MT-FT-002-q18 [TWO U]

**Title.** Enforcement of cryptographic strength via verify_signature_strength!

**Description.** The system MUST call `verify_signature_strength!` within the authentication flow to ensure that the cryptographic primitives used by the identity provider meet the minimum security baseline. If the signature strength is deemed insufficient (e.g., weak algorithms or insufficient key lengths), the authentication MUST fail. The threshold for 'strength' must be configurable but must default to modern standards (e.g., RSA >= 2048-bit or ECC >= 256-bit).

**Rationale.** OWASP ASVS V6.2.1 — Cryptographic algorithms must be current and provide sufficient security strength. Using `verify_signature_strength!` prevents the system from accepting deprecated or weak signatures that are susceptible to brute-force or mathematical attacks.

**Acceptance criteria.**
- Login attempts using deprecated algorithms (e.g., SHA-1) trigger a failure via `verify_signature_strength!`
- The system rejects signatures that do not meet the minimum bit-length requirements defined in the strength check
- A failure in `verify_signature_strength!` is logged as a security event

**Implementation notes.** Implement `verify_signature_strength!` to check both the algorithm type and the key length of the incoming certificate/signature.

- J1: U (wrong_purpose_or_case) | claim: `verify_signature_strength!` ensures the IdP's cryptographic primitives meet the minimum baseline (weak algorithms, key lengths). | why: signed_request.rb:54,181 only checks that certain headers or components are signed (date, digest, host). It checks no algorithm or key length, and is not in a SAML flow.
- J2: U (wrong_purpose_or_case) | claim: call verify_signature_strength! in the authentication flow to ensure the IdP's cryptographic primitives meet the baseline; implement it to check algorithm and key length | why: The method exists (signed_request.rb:54,181) but only checks which headers are signed on ActivityPub requests. It is not for IdP or SAML login, nor key length.

## MT-FT-002-q19 [TWO U]

**Title.** Enforce minimum key strength via verify_signature_strength!

**Description.** The `verify_signature_strength!` method in `app/lib/signed_request.rb` MUST be invoked for every incoming signed request before the signature is verified. This method MUST enforce a minimum key size (e.g., RSA 2048-bit or ECDSA P-256) and reject requests signed with weaker keys. If the key strength is insufficient, the request MUST be rejected with HTTP 401 and an audit log entry MUST be created indicating 'Weak Key Rejected'. The method MUST NOT be bypassed by configuration flags in production environments.

**Rationale.** OWASP ASVS V6.1.1 — Cryptographic keys must meet minimum strength requirements. Allowing weak keys (e.g., RSA 1024-bit) compromises the integrity of the federation. The presence of `verify_signature_strength!` in the codebase indicates an intent to enforce this, but it must be actively called and enforced.

**Acceptance criteria.**
- A request signed with an RSA 1024-bit key is rejected.
- A request signed with an RSA 2048-bit key is accepted (assuming valid signature).
- Audit logs contain an entry for every rejected weak-key request.
- The `verify_signature_strength!` method is called in the main verification flow of `SignedRequest`.

**Implementation notes.** Ensure `verify_signature_strength!` is called in the `verify` method of `SignedRequest` before `verify_signature`. Define the minimum key size in a constant or configuration that cannot be lowered below NIST SP 800-57 Part 1 recommendations.

- J1: U (wrong_purpose_or_case) | claim: `verify_signature_strength!` ... MUST enforce a minimum key size ... The presence of `verify_signature_strength!` indicates an intent to enforce this | why: signed_request.rb:54,181: the method checks signed headers and components, not key size. It is called in verified? (line 252), not in a method named verify.
- J2: U (wrong_purpose_or_case) | claim: verify_signature_strength! in app/lib/signed_request.rb MUST enforce a minimum key size; call it in the verify method of SignedRequest | why: signed_request.rb:54-59,181-185 check signed headers, not key size. The class has verified?, no verify method (line 246).

## MT-FT-002-q22 [TWO U]

**Title.** Enforcement of cryptographic strength via verify_signature_strength!

**Description.** The system MUST invoke `verify_signature_strength!` during the authentication handshake to ensure the identity provider's cryptographic primitives meet minimum security standards. If the signature strength is deemed insufficient (e.g., weak algorithms or insufficient key length), the connection MUST be terminated and the attempt logged as a security event.

**Rationale.** OWASP ASVS V6.2.1 — Cryptographic algorithms must be current and strong. Using outdated or weak signatures (like SHA-1 or short RSA keys) makes the identity provider's assertions vulnerable to collision or brute-force attacks.

**Acceptance criteria.**
- Login attempts using deprecated algorithms (e.g., MD5, SHA-1) are rejected by `verify_signature_strength!`
- The system logs a security warning when a signature fails the strength check
- The strength check is performed before any user session is established

**Implementation notes.** Define the minimum acceptable bit-length for RSA/ECDSA keys within the `verify_signature_strength!` method and update it periodically as standards evolve.

- J1: U (wrong_purpose_or_case) | claim: The system MUST invoke `verify_signature_strength!` during the authentication handshake to ensure the IdP's cryptographic primitives meet minimum standards. | why: signed_request.rb:54,181 check only which headers are signed, not weak algorithms or key length. The method is part of HTTP signature checks, not login.
- J2: U (wrong_purpose_or_case) | claim: MUST invoke verify_signature_strength! during the authentication handshake to check the identity provider's weak algorithms or key length | why: signed_request.rb:54,181: it only checks that Date, Digest, Host headers are signed, for ActivityPub HTTP signatures. It does not check algorithm or key size, nor IdP login.

## MT-FT-002-q23 [DISPUTED G/S, Opus U -> two of three: none]

**Title.** Private key protection and log sanitization

**Description.** The server's private signing key MUST be stored in a secure environment variable or a hardware security module (HSM) and MUST NEVER be written to logs, error messages, or exception traces. The `SignedRequest` class and any related authentication middleware MUST sanitize any error output to ensure the private key material is not exposed. Additionally, the key MUST be loaded into memory only when needed and MUST be zeroed out after use if possible (though difficult in Ruby, it should not be persisted to disk or temporary files).

**Rationale.** OWASP ASVS V6.1.1 — Private keys must be protected from disclosure. Exposure of the private key allows an attacker to forge valid signatures for any user, leading to complete account takeover.

**Acceptance criteria.**
- The private key is not present in any log file (stdout, stderr, or log files)
- Exception traces do not include the private key content
- The private key is not stored in the database or in plain text configuration files
- Access to the private key is restricted to the application process only

**Implementation notes.** Use `Rails.application.credentials` or environment variables for key storage. Implement a custom `Logger` filter that redacts any string matching the private key pattern (e.g., `-----BEGIN PRIVATE KEY-----`).

- J1: G (none) DOUBT | claim:  | why: General demands: key in env var or HSM, no key in logs. SignedRequest is named only as a place to sanitize errors (new work). Rails credentials is a framework name.
- J2: S (none) DOUBT | claim: The SignedRequest class must sanitize error output so private key material is not exposed | why: SignedRequest exists (app/lib/signed_request.rb:3); only new work is asked. Not in docs. Rails credentials is standard. Fit to a server key is loose.
- Opus: U (wrong_purpose_or_case) DOUBT | claim: The `SignedRequest` class ... MUST sanitize any error output to ensure the private key material is not exposed. | why: SignedRequest only verifies incoming signatures with actor.keypair.public_key (signed_request.rb:103). It never uses the server private key, so the class is used for the wrong part. The SAML key is SAML_PRIVATE_KEY (3_omniauth.rb).

## MT-FT-002-q24 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** Configure IdP Certificate for Verification

**Description.** The system must be configured with the identity provider's public certificate or its fingerprint to verify the origin of login statements.

**Rationale.** The user story requires the IdP's public certificate or fingerprint to be configured. Passage 8 lists SAML_IDP_CERT and SAML_IDP_CERT_FINGERPRINT as configuration variables for this purpose.

**Acceptance criteria.**
- SAML_IDP_CERT or SAML_IDP_CERT_FINGERPRINT is set to a valid value.
- The system successfully verifies assertions signed by the IdP using the configured certificate/fingerprint.

**Implementation notes.** Set SAML_IDP_CERT to the PEM-encoded certificate or SAML_IDP_CERT_FINGERPRINT to the SHA-1/SHA-256 fingerprint of the IdP certificate.

- J1: S (none) | claim: SAML_IDP_CERT and SAML_IDP_CERT_FINGERPRINT are configuration variables. | why: admin_config.md:1032, 1034 and 3_omniauth.rb:49-50 show both names as SAML settings. The fingerprint hash types are a general detail.
- J2: U (unsupported_detail) DOUBT | claim: Set SAML_IDP_CERT to the PEM-encoded certificate or SAML_IDP_CERT_FINGERPRINT to the SHA-1/SHA-256 fingerprint | why: Names exist (admin_config.md:1032,1034; 3_omniauth.rb:49-50) but docs list them as empty headings; no line states the PEM or SHA-1/SHA-256 format. Borderline.
- Opus: U (unsupported_detail) DOUBT | claim: Set ... SAML_IDP_CERT_FINGERPRINT to the SHA-1/SHA-256 fingerprint of the IdP certificate. | why: The names exist (admin_config.md:1032-1034, headings only; 3_omniauth.rb:49-50). No doc or code line gives the PEM or SHA-256 format. Mastodon sets no fingerprint algorithm, and ruby-saml defaults to SHA-1.

## MT-FT-003-q04 [TWO U]

**Title.** Bucket ACL and public access block verification

**Description.** The S3_BUCKET MUST have 'Block Public Access' enabled at the bucket level, overriding any object-level ACLs. The documentation notes that for AWS S3, 'Object Ownership' must be set to 'ACLs enabled' to support the S3_PERMISSION configuration. However, to prevent enumeration and unauthorized access, the bucket policy MUST deny all public access (s3:GetObject, s3:ListBucket) unless explicitly granted via signed URLs or specific public object ACLs. The server MUST verify at startup that the bucket's public access block settings are active.

**Rationale.** OWASP ASVS V8.3.4 — Data protection requires preventing unauthorized access to stored data. The documentation warns that without proper ACL support (e.g., Cloudflare R2), media from suspended users may remain accessible. Enforcing bucket-level public access blocks ensures that even if object ACLs are misconfigured, the data remains protected.

**Acceptance criteria.**
- The S3_BUCKET has 'Block Public Access' enabled for all four settings (IgnorePublicAcls, BlockPublicPolicy, RestrictPublicBuckets, IgnorePublicAcls)
- A request to list the bucket contents (s3:ListBucket) from an unauthenticated client returns 403 Forbidden
- A request to fetch a random object key from an unauthenticated client returns 403 Forbidden
- The server logs a WARN if it detects that the bucket's public access block settings are not active

**Implementation notes.** Use the AWS CLI or SDK to verify the bucket's public access block settings at startup. If the settings are not active, the server should fail to start or log a critical error. Ensure that S3_PERMISSION is set appropriately for the storage backend (e.g., empty for Cloudflare R2).

- J1: U (not_usable) DOUBT | claim: bucket policy MUST deny all public access (s3:GetObject, s3:ListBucket); random object fetch returns 403 | why: Docs (object_storage.md ~190) say objects must be publicly readable; story criterion 1 needs this. Requirement breaks public media. Names S3_BUCKET, S3_PERMISSION are real.
- J2: U (wrong_fact) | claim: bucket policy MUST deny all public access (s3:GetObject, s3:ListBucket); 'Block Public Access' enabled | why: Docs say objects must be publicly readable; BlockPublicAcls breaks public-read uploads (object_storage.md:180-193). Four settings list repeats IgnorePublicAcls.

## MT-FT-003-q10 [TWO U]

**Title.** S3_PERMISSION set to private to prevent public bucket access

**Description.** The S3_PERMISSION environment variable MUST be set to 'private' (or the equivalent ACL for the storage provider) to ensure that uploaded media files are not publicly accessible by default. This prevents accidental exposure of private or direct-message media. If using Cloudflare R2, S3_PERMISSION MUST be set to an empty string as per documentation, but the bucket policy MUST still restrict public access. The server MUST verify at startup that the bucket does not have a public bucket policy that overrides object-level ACLs.

**Rationale.** OWASP ASVS V8.3.1 — Data Protection. The acceptance criteria require that 'visitors can fetch a single media file if they know its address' but implies that private content (direct messages, followers-only) must not be exposed. Setting S3_PERMISSION to 'private' ensures that only explicitly public media (via signed URLs or public ACLs) is accessible. The documentation warns that without ACL support (R2), suspended user media remains accessible, so bucket policies are critical.

**Acceptance criteria.**
- S3_PERMISSION is set to 'private' in the environment configuration
- The S3 bucket does not have a public bucket policy that grants 's3:GetObject' to 'Principal': '*'
- A direct HTTP GET request to a private media file URL returns 403 Forbidden
- A direct HTTP GET request to a public media file URL returns 200 OK

**Implementation notes.** For AWS S3, ensure 'Object Ownership' is set to 'ACLs enabled' as per documentation. For Cloudflare R2, set S3_PERMISSION to '' and rely on bucket policies. Implement a startup check that queries the bucket policy and fails if public access is detected.

- J1: U (not_usable) DOUBT | claim: S3_PERMISSION MUST be 'private'; bucket must not grant s3:GetObject to '*'; public media URL returns 200 OK | why: Contradicts itself and the docs (object_storage.md ~190: objects must be publicly readable). Docs give 'private' only for BlockPublicAcls case. Names are real.
- J2: U (wrong_fact) | claim: S3_PERMISSION MUST be 'private'; bucket must not grant s3:GetObject to '*' | why: Docs: default public-read, bucket must be publicly readable (object_storage.md:180-196); private only if BlockPublicAcls. Also contradicts own 'public media returns 200'.

## MT-FT-003-q12 [TWO U]

**Title.** Secure media URL generation via S3_ALIAS_HOST

**Description.** All public-facing media URLs MUST be constructed using the `S3_ALIAS_HOST` or `EXTRA_MEDIA_HOSTS` configuration. The application MUST NOT use the raw `S3_ENDPOINT` or `S3_HOSTNAME` in client-side code to prevent exposing the internal storage architecture or bypassing CDN/WAF protections. The generated URLs MUST be validated to ensure they do not allow host-header injection.

**Rationale.** OWASP ASVS V1.6.1 — Public URLs must be deterministic and not influenced by request headers. Using a dedicated alias host prevents leaking the underlying storage provider's endpoint and allows for centralized security controls (like WAF) at the alias level.

**Acceptance criteria.**
- Media URLs in the React frontend match the domain specified in `S3_ALIAS_HOST`
- The raw `S3_ENDPOINT` is never exposed in the HTML source or API responses
- Attempts to manipulate the Host header do not change the generated media URL

**Implementation notes.** Centralize URL generation in a helper that strictly uses the configured alias hosts.

- J1: U (wrong_purpose_or_case) | claim: public-facing media URLs MUST be constructed using the S3_ALIAS_HOST or EXTRA_MEDIA_HOSTS configuration | why: EXTRA_MEDIA_HOSTS only lists extra allowed media hosts (docs object_storage.md:108; app/lib/content_security_policy.rb:35), it does not build URLs.
- J2: U (wrong_purpose_or_case) DOUBT | claim: public media URLs MUST be constructed using the S3_ALIAS_HOST or EXTRA_MEDIA_HOSTS configuration | why: EXTRA_MEDIA_HOSTS only lists extra hosts allowed to serve media (docs object_storage.md:108; code content_security_policy.rb:35), it does not build URLs.

## MT-FT-003-q16 [TWO U]

**Title.** Secure handling of S3-compatible ACLs and permissions

**Description.** When `S3_ENABLED` is true, the system MUST respect the `S3_PERMISSION` setting. For providers that do not support ACLs (e.g., Cloudflare R2), `S3_PERMISSION` MUST be set to an empty string to prevent API errors that might lead to fallback to insecure defaults. For AWS S3, the bucket MUST be configured with 'Object Ownership' set to 'ACLs enabled' to allow the application to manage fine-grained access as required by the `attachment_batch.rb` logic.

**Rationale.** OWASP ASVS V14.1.5 — Improper configuration of storage permissions can lead to data exposure. The documentation explicitly warns that without ACL support (like in R2), media from suspended users might remain accessible; therefore, `S3_PERMISSION` must be managed strictly.

**Acceptance criteria.**
- If using Cloudflare R2, `S3_PERMISSION` is verified to be an empty string
- If using AWS S3, the system verifies that the bucket supports ACLs as required by `admin_config.md`
- The application does not crash when attempting to set permissions on a provider that does not support them

**Implementation notes.** Validate the combination of `S3_ENABLED` and `S3_PERMISSION` at application startup.

- J1: U (unsupported_detail) | claim: bucket MUST support ACLs "as required by the `attachment_batch.rb` logic" | why: attachment_batch.rb (app/lib) only does batch deletes and retries; no ACL logic. Other claims (S3_PERMISSION empty for R2, admin_config.md:813) are supported.
- J2: U (unsupported_detail) | claim: set to 'ACLs enabled' to allow the application to manage fine-grained access as required by the `attachment_batch.rb` logic | why: attachment_batch.rb exists (app/lib) but has no ACL code; grep for acl finds none. The docs give the ACL need in admin_config.md:813, not this file.

## MT-FT-003-q23 [TWO U]

**Title.** Ensure reliable large media transfers via multipart thresholds

**Description.** To prevent partial or failed uploads of large media files, the `S3_MULTIPART_THRESHOLD` MUST be configured to a value appropriate for the server's memory and network capacity. The server MUST implement retry logic using `S3_RETRY_LIMIT` and `S3_BATCH_DELETE_RETRY` to handle transient network failures during large object transfers.

**Rationale.** OWASP ASVS V12.1.1 — Integrity of uploaded files must be ensured. Incomplete multipart uploads can leave orphaned data in the bucket and cause application-level errors when users attempt to view broken media.

**Acceptance criteria.**
- Uploads exceeding `S3_MULTIPART_THRESHOLD` are successfully split into parts
- A simulated network timeout during a large upload triggers a retry up to `S3_RETRY_LIMIT`
- Failed multipart uploads are cleaned up to prevent storage bloat

**Implementation notes.** Monitor `S3_OPEN_TIMEOUT` and `S3_READ_TIMEOUT` to ensure they are high enough to accommodate the latency of large multipart transfers without causing premature connection drops.

- J1: U (wrong_purpose_or_case) | claim: retry logic using `S3_RETRY_LIMIT` and `S3_BATCH_DELETE_RETRY` to handle transient network failures during large object transfers | why: S3_BATCH_DELETE_RETRY is for batch delete operations (object_storage.md:210; attachment_batch.rb:8), not for uploads or transfers.
- J2: U (wrong_purpose_or_case) | claim: retry logic using `S3_RETRY_LIMIT` and `S3_BATCH_DELETE_RETRY` to handle transient network failures during large object transfers | why: S3_BATCH_DELETE_RETRY is for batch delete operations (admin_optional_object_storage.md:210), and attachment_batch.rb:8 uses it for deletes. It is not for uploads.

## MT-FT-005-q03 [TWO U]

**Title.** Secure handling of account locale during notification delivery

**Description.** When sending outgoing federation notices (e.g., notifying a remote account of a local cut-off), the system MUST use `I18n.with_locale` as defined in `application_mailer.rb` to ensure that the notification is processed within the correct linguistic context of the account. This ensures that error messages or status updates sent via federation are consistent and do not leak system-level default locales that might reveal server configuration details.

**Rationale.** OWASP ASVS V7.1.1 — Error handling and system messages should be controlled. While primarily a localization concern, ensuring the correct locale is used via `I18n.with_locale(account.user_locale || I18n.default_locale, &block)` prevents unexpected behavior in automated federation messages.

**Acceptance criteria.**
- Outgoing federation notices use the account's specific locale for any text components
- The system falls back to `I18n.default_locale` if `account.user_locale` is nil, as per `application_mailer.rb:15`
- The locale context is correctly scoped to the block and does not leak to other mailer processes

**Implementation notes.** Ensure the block passed to `locale_for_account` in `application_mailer.rb` is properly encapsulated to prevent thread-local locale leakage.

- J1: U (wrong_purpose_or_case) | claim: use `I18n.with_locale` as defined in `application_mailer.rb` for outgoing federation notices | why: Name exists (application_mailer.rb:15), but it is an email helper. Federation Block activities do not use mailers or locale text.
- J2: U (wrong_purpose_or_case) | claim: outgoing federation notices ... MUST use `I18n.with_locale` as defined in `application_mailer.rb` | why: locale_for_account (application_mailer.rb:14-15) is for emails only. Federation Block activities carry no localised text. Real name, wrong case.

## MT-FT-005-q06 [DISPUTED S/G, Opus S -> two of three: S]

**Title.** Verify origin of incoming cut-off notices

**Description.** The system must verify the cryptographic signature of incoming cut-off notices (Block activities) to ensure they originate from the claimed remote actor before processing. If the signature is invalid or the origin cannot be verified, the notice must be rejected and no changes made to local user visibility or permissions.

**Rationale.** The user story requires that the sender of each notice is verified as its real origin before anything changes. Passage 4 describes the Block activity structure but does not explicitly detail signature verification, though it is a core part of ActivityPub federation security. Without verification, an attacker could spoof a cut-off notice to hide legitimate content or disrupt user interactions.

**Acceptance criteria.**
- Incoming Block activities with valid signatures from known remote actors are processed.
- Incoming Block activities with invalid or missing signatures are rejected and logged.
- No local user data is modified if signature verification fails.

**Implementation notes.** Use the ActivityPub signature verification mechanism to validate the HTTP signature of the incoming request. Ensure the public key used for verification matches the remote actor's registered key.

- J1: S (none) DOUBT | claim: Passage describes the Block activity structure but not signature verification | why: spec_activitypub.md:375-390 shows the Block JSON and has no verification text there. Rest is general.
- J2: G (none) | claim:  | why: Asks for HTTP signature verification, a general ActivityPub mechanism. The note that passage 4 lacks signature detail is true of spec_activitypub.md:375.
- Opus: S (none) | claim: The documentation describes the Block activity structure. | why: spec_activitypub.md:373-381 describes the Block activity and its handling. Its Block section does not detail signature checks. The other text is general ActivityPub and HTTP-signature practice and names no product part.

## MT-FT-005-q10 [TWO U]

**Title.** Enforcement of visibility restrictions following cut-off

**Description.** Once a cut-off is recorded, the system MUST ensure that all content from the remote account is filtered for the affected local user. This includes ensuring that `announcement_mutes` or similar relationship models are updated to prevent the remote account's posts from appearing in the local user's timeline. The restriction MUST apply to mentions and direct interactions to prevent the remote account from bypassing the cut-off via indirect communication.

**Rationale.** OWASP ASVS V4.2.1 — Access control must be enforced at the data layer. If the cut-off is only applied at the UI layer, the data remains accessible via API or search, violating the user's privacy and safety expectations.

**Acceptance criteria.**
- Posts from the cut-off remote account are not visible in the local user's timeline
- Mentions of the remote account by the cut-off actor are filtered out for the local user
- The relationship is correctly reflected in the database (e.g., via `announcement_mutes` or equivalent relationship tables)

**Implementation notes.** Use the existing relationship models like `announcement_mutes` to ensure the block is consistent across all views (Timeline, Search, Notifications).

- J1: U (wrong_purpose_or_case) | claim: use the existing relationship models like `announcement_mutes` to ensure the block is consistent | why: announcement_mutes exists (app/models/announcement_mute.rb) but only records muted announcements per account, not blocks or timelines.
- J2: U (wrong_purpose_or_case) | claim: Use the existing relationship models like `announcement_mutes` to ensure the block is consistent across all views | why: announcement_mutes belongs to announcements (announcement_mute.rb), not account blocks. Blocks use block_relationships (block.rb:13).

## MT-FT-005-q11 [TWO U]

**Title.** Authorization check for local account targeting during cut-off processing

**Description.** The system MUST verify that the target of an incoming cut-off notice is a local account belonging to the current instance's domain before applying any state changes. If the target account is a remote account, the notice MUST be ignored to prevent 'remote-controlled' state changes on third-party instances. This check must be performed after `verify_functional_user` has confirmed the sender's identity.

**Rationale.** OWASP ASVS V4.1.1 — Access control must ensure that users/processes can only modify resources they own or are authorized to manage. Allowing remote notices to affect non-local accounts would violate the principle of local sovereignty in a federated network.

**Acceptance criteria.**
- An incoming notice targeting a remote user (not on the local domain) results in no database changes
- An incoming notice targeting a local user results in the correct application of the cut-off/block status
- The system logs the rejection of notices targeting non-local accounts for audit purposes

**Implementation notes.** Compare the target's domain/URI against the local instance's configured domain identifier.

- J1: U (wrong_purpose_or_case) | claim: after `verify_functional_user` has confirmed the sender's identity | why: verify_functional_user is in app/mailers/notification_mailer.rb:84 and only aborts if the user is not functional. It does not verify senders.
- J2: U (wrong_purpose_or_case) | claim: This check must be performed after `verify_functional_user` has confirmed the sender's identity. | why: verify_functional_user is a mailer callback (notification_mailer.rb:84) checking @user.functional?, not sender identity. Block handling is in activity/block.rb.

## MT-FT-005-q16 [TWO U]

**Title.** Secure localization of outgoing cut-off notices

**Description.** When the local instance sends an outgoing cut-off notice to a remote account, the system MUST use `locale_for_account` and `I18n.with_locale` to ensure that any human-readable metadata or error descriptions included in the federation payload (if applicable) are localized according to the `account.user_locale`. This ensures that the notification is processed correctly by the remote recipient's system without causing encoding or parsing errors due to unexpected character sets.

**Rationale.** OWASP ASVS V5.1.1 — Input validation and encoding must be handled correctly. Improperly localized strings in federation messages can lead to malformed JSON or XML payloads, potentially causing parsing vulnerabilities in remote servers.

**Acceptance criteria.**
- Outgoing notices use the locale specified in `account.user_locale` via `locale_for_account`
- If `account.user_locale` is missing, the system falls back to `I18n.default_locale` as per `application_mailer.rb:15`
- Federation payloads remain syntactically valid regardless of the locale used

**Implementation notes.** Wrap the notice generation logic in the `I18n.with_locale` block to ensure thread-safe localization during the outgoing request.

- J1: U (wrong_purpose_or_case) | claim: use `locale_for_account` and `I18n.with_locale` ... in the federation payload | why: locale_for_account is a protected helper of ApplicationMailer (application_mailer.rb:14) for e-mails, not for outgoing federation payloads.
- J2: U (wrong_purpose_or_case) | claim: MUST use `locale_for_account` and `I18n.with_locale` ... in the federation payload | why: locale_for_account is a protected mailer helper (application_mailer.rb:14-15), used for emails. Not for ActivityPub payloads. Fallback to I18n.default_locale is real.

## MT-FT-005-q18 [TWO U]

**Title.** Secure transmission of outgoing cut-off notices

**Description.** When a local user cuts off a remote account, the server MUST send an outgoing 'cut-off' notice to the remote instance. This notice MUST be signed using the local instance's private key and MUST be transmitted over HTTPS. The payload MUST conform to the ActivityPub specification for 'Undo' or 'Block' activities (as appropriate for the 'cut-off' semantics). The server MUST verify that the remote instance accepts the notice (HTTP 200/202) and log the result. If the remote instance rejects the notice, the local cut-off MUST still be applied locally, but the failure MUST be logged for moderation review.

**Rationale.** OWASP ASVS V9.1.1 — Outgoing federation messages must be authenticated and encrypted. The acceptance criteria require that 'outgoing notices are sent... in the agreed federation message format'. Failure to sign outgoing notices could allow the remote instance to ignore the cut-off or attribute it to a different actor.

**Acceptance criteria.**
- Outgoing cut-off notices are signed with the local instance's private key
- Outgoing cut-off notices are transmitted over HTTPS
- The payload format matches the ActivityPub specification for the cut-off action
- Local cut-off is applied even if the remote instance fails to accept the notice

**Implementation notes.** Use the existing `SignedRequest` or `ActivityPub::Delivery` service to send the notice. Ensure that the signature includes the correct `actor` (the local user) and `object` (the remote account). Log the HTTP status code of the remote response for auditing.

- J1: U (wrong_name_form) | claim: Use the existing `SignedRequest` or `ActivityPub::Delivery` service to send the notice | why: No ActivityPub::Delivery exists; the class is ActivityPub::DeliveryWorker. SignedRequest (signed_request.rb) only verifies incoming requests.
- J2: U (wrong_name_form) | claim: Use the existing `SignedRequest` or `ActivityPub::Delivery` service to send the notice. | why: No ActivityPub::Delivery exists; only ActivityPub::DeliveryWorker (app/workers/activitypub). SignedRequest (app/lib/signed_request.rb) only verifies incoming requests, it does not send.

## MT-FT-005-q20 [TWO U]

**Title.** Enforcement of visibility restrictions for cut-off remote accounts

**Description.** Once a cut-off notice is successfully processed and recorded, the local user MUST be prevented from viewing the remote account's public profile, posts, and mentions. This MUST be enforced at the query layer (e.g., via database scopes or view filters) rather than just the frontend. The `app/javascript/mastodon/features/blocks/index.jsx` component MUST reflect this state by hiding the remote account from the user's timeline and search results. Any API endpoint returning content from the cut-off account to the affected user MUST return an empty result set or a 404, not a 200 with hidden content.

**Rationale.** OWASP ASVS V4.2.1 — Access control must be enforced server-side. Relying on frontend hiding (as seen in `index.jsx:63`) is insufficient for security. The acceptance criteria state: 'remote account's public pages and messages are no longer visible'.

**Acceptance criteria.**
- API requests for the cut-off account's profile by the affected local user return 404 or empty data
- The affected local user's timeline does not include posts from the cut-off account
- Search results for the affected local user do not include posts or profiles from the cut-off account

**Implementation notes.** Implement a `blocked_by` or `cut_off_by` association in the database and use it in all query scopes for timelines, search, and profile views. Ensure the frontend `index.jsx` block list is synchronized with the server state.

- J1: U (wrong_purpose_or_case) | claim: `index.jsx` component MUST reflect this state by hiding the remote account from the user's timeline and search results | why: blocks/index.jsx is the blocked users list page; line 63 is an empty-list message, not frontend hiding of timelines or search.
- J2: U (unsupported_detail) DOUBT | claim: Relying on frontend hiding (as seen in `index.jsx:63`) is insufficient | why: blocks/index.jsx:63 is the empty-list message of the blocked-accounts page. It shows no frontend hiding of content. The file exists, the line claim is unbacked.

## MT-FT-006-q23 [TWO U]

**Title.** Restrict search scope to user-owned or interacted content

**Description.** The full-text search query MUST be scoped to only return posts that the authenticated user has written, favorited, bookmarked, reblogged, or been mentioned in. The `in:library` prefix MUST be the default or only allowed scope for general text searches. The `in:public` scope MUST be disabled or strictly limited to prevent 'hunting down' other users. Queries MUST NOT allow arbitrary filtering by `from:` other than `me` or specific users the searcher follows, unless explicitly permitted by admin configuration. The `resource_owner_id` field in `app/models/session_activation.rb` and similar ownership checks MUST be applied to the search index query.

**Rationale.** OWASP ASVS V4.1.2 — Data access must be restricted to the user's own data. The documentation states: 'A member can only find posts that they wrote, saved, liked or were mentioned in, never arbitrary posts from the whole server.' Allowing broad `in:public` searches enables harassment and doxxing, which the documentation explicitly aims to prevent ('This prevents people from searching for controversial terms to find and harass others').

**Acceptance criteria.**
- A user searching for a unique string in another user's public post does not see that post unless they have interacted with it
- The `in:public` prefix is either rejected or returns no results for general text searches
- The `from:` prefix only accepts `me` or users the searcher follows
- Database queries for search include a `WHERE` clause filtering by `user_id` or interaction tables

**Implementation notes.** Modify the Elasticsearch query builder to inject a `bool` filter clause that restricts results to the current user's `user_id` or their interaction history. Disable the `in:public` option in the search UI and API for general users.

- J1: U (wrong_purpose_or_case) | claim: The `resource_owner_id` field in `app/models/session_activation.rb` ... MUST be applied to the search index query. | why: session_activation.rb:68 uses resource_owner_id for OAuth token data, not search. Also the quote 'A member can only find posts that they wrote, saved, liked...' is story text, not in docs.
- J2: U (unsupported_detail) | claim: The documentation states: 'A member can only find posts that they wrote, saved, liked or were mentioned in, never arbitrary posts from the whole server.' | why: That sentence is the story text, not in docs (user_network.md:86 differs). Also resource_owner_id in session_activation.rb:68 is for Doorkeeper tokens, not search.

## MT-FT-002-B-q02 [TWO U]

**Title.** Session Binding and CSRF Protection for SSO Callbacks

**Description.** The SSO callback endpoint MUST be protected against Cross-Site Request Forgery (CSRF). The session established after SSO authentication MUST be bound to the user's IP address and User-Agent string to prevent session fixation. The `Account` model's session management MUST ensure that the session token is rotated after SSO login. Any attempt to access the SSO callback with a stale or missing CSRF token MUST be rejected with 403 Forbidden.

**Rationale.** OWASP ASVS V4.2.2 — SSO callbacks are state-changing endpoints that must be CSRF-protected. Session rotation prevents attackers from hijacking the pre-SSO session and using it to access the post-SSO authenticated state.

**Acceptance criteria.**
- SSO callback without a valid CSRF token returns 403
- Session token is rotated after successful SSO login
- Session is invalidated if User-Agent or IP changes significantly during the SSO flow

**Implementation notes.** Implement session rotation in the SSO callback controller. Use Rails' built-in CSRF protection and ensure that the SSO callback is not exempted from CSRF checks.

- J1: U (wrong_purpose_or_case) | claim: The `Account` model's session management MUST ensure that the session token is rotated after SSO login. | why: Account model has no session code (grep 'session' in app/models/account.rb and concerns/account: no hits). The claim treats Account as holding session management.
- J2: U (unsupported_detail) DOUBT | claim: The `Account` model's session management MUST ensure that the session token is rotated after SSO login. | why: Sessions sit on User (user.rb:130 session_activations), not Account; account.rb has no session code. Account is made to own session management.

## MT-FT-002-B-q09 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** Secure handling of SSO confirmation tokens

**Description.** The `confirmation_instructions` method MUST generate a high-entropy, cryptographically secure token for verifying identity during SSO setup or account linking. This token MUST be transmitted only via secure channels (TLS) and MUST be invalidated immediately after its first successful use or upon a change in the user's security settings.

**Rationale.** OWASP ASVS V2.1.1 — authentication tokens must be generated using a cryptographically secure random number generator. Since SSO setup often involves linking an existing account, the `confirmation_instructions` token is a critical link in the identity chain.

**Acceptance criteria.**
- The token passed to `confirmation_instructions` is not predictable via sequence analysis
- The token is invalidated immediately after the user confirms their identity
- The token is not logged in plaintext in application logs

**Implementation notes.** Use Ruby's `SecureRandom` for all token generation within the `user_mailer.rb` context.

- J1: S (none) DOUBT | claim: `confirmation_instructions` method and `user_mailer.rb` handle a confirmation token | why: app/mailers/user_mailer.rb:21 defines confirmation_instructions(user, token, ...). It receives the token and does not make it; the SSO use is requested.
- J2: U (wrong_purpose_or_case) DOUBT | claim: The `confirmation_instructions` method MUST generate a high-entropy token for verifying identity during SSO setup or account linking. | why: user_mailer.rb:21 is the Devise email confirmation mailer and receives the token. Omniauth marks email confirmed (omniauthable.rb:81). Not an SSO linking step.
- Opus: U (wrong_purpose_or_case) DOUBT | claim: The `confirmation_instructions` method MUST generate a high-entropy, cryptographically secure token | why: user_mailer.rb:21 shows that confirmation_instructions(user, token) receives a token and sends the confirmation email. It does not generate tokens. Auth::SetupController (setup_controller.rb:20) only resends the email.

## MT-FT-002-B-q11 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** SSO Identity Mapping via Account::Associations

**Description.** When establishing a session via SSO, the system MUST map the external SSO identifier to the local `Account` model using the associations defined in `Account::Associations`. The mapping MUST be deterministic and MUST NOT allow multiple local `Account` records to claim the same external SSO identifier. If the SSO provider returns an identifier that does not match the expected format or is missing, the login MUST be rejected with an audit log entry. The `Account` model MUST enforce uniqueness constraints on the SSO-specific identifier fields to prevent account collision.

**Rationale.** OWASP ASVS V2.2.1 — identity assertions must be unambiguous. In a federated system like Mastodon, relying on `Account::Associations` without strict uniqueness checks can lead to account takeover if an attacker can manipulate the SSO response to map to an existing local account.

**Acceptance criteria.**
- Attempting to log in with an SSO identifier that already exists on a different local `Account` results in a 401 Unauthorized response
- The `Account` model schema includes a unique index on the SSO identifier column
- Audit logs record the specific `Account` ID linked to the SSO session upon successful mapping

**Implementation notes.** Ensure `Account::Associations` includes a `has_one` or `belongs_to` relationship to the SSO credential table with a unique constraint. Validate the SSO identifier against a strict regex before persisting.

- J1: S (none) DOUBT | claim: `Account::Associations` holds the associations of the `Account` model | why: account.rb:88 includes Account::Associations, which has has_one :user (line 42). Real SSO links sit in identities, but the requirement asks for new work.
- J2: U (wrong_purpose_or_case) DOUBT | claim: map the external SSO identifier to the local `Account` model using the associations defined in `Account::Associations` | why: Account::Associations exists (associations.rb:3) but holds no identity or SSO link; has_one :user only (line 42). SSO identity maps through Identity on User.
- Opus: U (wrong_purpose_or_case) | claim: map the external SSO identifier to the local `Account` model using the associations defined in `Account::Associations` | why: account/associations.rb has no SSO identity association. SSO identities are in the identities table with user_id and the unique index (uid, provider) (db/schema.rb:625-632). They link to User, not Account.

## MT-FT-002-B-q12 [TWO U]

**Title.** Restrict SSO Access to Authorized Staff Roles

**Description.** The SSO login option must be restricted to users who are explicitly authorized to use it (e.g., staff members), and the system must enforce role-based access control after SSO authentication to ensure users only access resources permitted by their role.

**Rationale.** The user story specifies SSO for 'staff'. Allowing any user to use SSO or granting excessive privileges after SSO login could lead to privilege escalation or unauthorized access to administrative functions. The system context includes 'Access Control' as a key feature.

**Acceptance criteria.**
- The SSO login link is only visible or accessible to users with the 'staff' role or a pre-configured list of staff email domains.
- After SSO login, the user's permissions are correctly mapped to the 'staff' role.
- Users without the 'staff' role cannot access staff-only areas even if they authenticate via SSO (if SSO is misconfigured or bypassed).
- Role-based access control is enforced on all staff-only endpoints.

**Implementation notes.** Implement a policy in the authentication controller that checks if the user's email domain or a specific claim in the SSO token matches the staff criteria before allowing the SSO flow to complete. Use a middleware or policy object to enforce role-based access on staff routes.

- J1: U (wrong_fact) DOUBT | claim: The system context includes 'Access Control' as a key feature. | why: The system description has no 'Access Control' feature (see evidence file, features list). A false statement about the given context. The 'staff' role is the story word.
- J2: U (wrong_fact) | claim: The system context includes 'Access Control' as a key feature. | why: The system description in the evidence file has no 'Access Control' feature. No 'staff' role found in docs or app/models.

## MT-FT-003-B-q07 [TWO U]

**Title.** Enforce private ACLs for database dumps via S3_PERMISSION

**Description.** When performing backups, the system MUST ensure that the `dump` attachment is not publicly accessible. The `s3_permissions` attribute for the `dump` file MUST be set to 'private' unless the `ENV['S3_PERMISSION']` environment variable is explicitly set to an empty string. If `ENV['S3_PERMISSION']` contains any value, the system MUST default to 'private' to prevent accidental exposure of database dumps.

**Rationale.** OWASP ASVS V8.3.1 — sensitive data (database dumps) must be protected from unauthorized access. Relying on an environment variable to toggle privacy is dangerous; the system must fail-closed to 'private' to prevent data leaks if the variable is misconfigured.

**Acceptance criteria.**
- When ENV['S3_PERMISSION'] is unset or empty, the dump attachment is uploaded with 'private' permissions
- When ENV['S3_PERMISSION'] is set to 'public', the system logs a high-severity security warning
- Direct URL access to a dump file without valid cloud-provider signed credentials returns a 403 Forbidden

**Implementation notes.** Ensure the logic in `app/models/backup.rb:21` is unit tested to verify that the lambda correctly evaluates the environment variable and defaults to 'private'.

- J1: U (not_usable) DOUBT | claim: When ENV['S3_PERMISSION'] is unset or empty, the dump attachment is uploaded with 'private' permissions | why: Contradicts itself: the description says an empty value is the exception. backup.rb:21 gives nil for empty. Public value warning also contradicts 'any value gives private'.
- J2: U (not_usable) DOUBT | claim: private unless ENV['S3_PERMISSION'] is explicitly set to an empty string. If it contains any value, default to private | why: Self-contradiction: empty string gives non-private in the description and in backup.rb:21, but the criterion says unset or empty gives private. Code facts are correct.

## MT-FT-003-B-q09 [TWO U]

**Title.** Access control for private media via signed URLs

**Description.** Media objects that are not public (e.g., direct messages, followers-only posts) MUST be stored in a private bucket or a private prefix within the bucket. Access to these objects MUST be granted only via short-lived, signed URLs generated by the application. The signed URLs MUST have a maximum lifetime of 5 minutes. The application MUST verify the user's authorization to access the media before generating the signed URL. The cloud storage bucket MUST be configured to deny all public access, and any attempt to access a private media object directly via its URL MUST result in a 403 Forbidden error.

**Rationale.** OWASP ASVS V4.1.1 and V8.3.4 — Access control and data protection. Direct access to private media is a critical security flaw. Using signed URLs with short lifetimes ensures that even if a URL is leaked, it expires quickly. This prevents unauthorized access to sensitive media such as direct messages or private photos.

**Acceptance criteria.**
- The cloud storage bucket has 'Public Access Block' enabled
- Direct HTTP GET requests to private media objects return 403 Forbidden
- Signed URLs for private media expire after 5 minutes
- The application verifies user authorization before generating a signed URL for private media

**Implementation notes.** Configure the Rails 'ActiveStorage' service to use signed URLs for private media. Set the 'expires_in' parameter to 300 seconds. Ensure the bucket policy denies all public access. Implement a middleware that checks user authorization before allowing media access.

- J1: U (wrong_fact) DOUBT | claim: Configure the Rails 'ActiveStorage' service to use signed URLs for private media | why: config/application.rb:8 has active_storage/engine commented out; docs and code use Paperclip. It treats ActiveStorage as present.
- J2: U (wrong_fact) DOUBT | claim: Configure the Rails 'ActiveStorage' service to use signed URLs for private media. Set 'expires_in' to 300 seconds. | why: Not in docs. config/application.rb:8 has active_storage/engine commented out; Mastodon uses Paperclip (backup.rb:21 has_attached_file). No ActiveStorage use found in app.

## MT-FT-005-B-q02 [TWO U]

**Title.** Handle Remote Block Activities Correctly

**Description.** When the server receives a 'Block' activity from a remote server where the object is a local actor, it must hide the local actor's profile and posts from the remote user and disallow mentions of that local actor by the remote user.

**Rationale.** The documentation states that when Mastodon receives a Block activity where the object is an actor on the local domain, it interprets this as a signal to hide the actor's profile and posts from the local user (passage 20). This ensures that remote moderation actions are respected locally.

**Acceptance criteria.**
- Upon receiving a valid Block activity, the local user's content is hidden from the remote user's view.
- The local user cannot be mentioned by the remote user after the Block activity is processed.
- The Block relationship is stored in the database with the correct actor and object.

**Implementation notes.** Implement the logic to update the local user's visibility settings based on the remote Block activity. Ensure that the 'to' field in the activity is validated to match the remote user.

- J1: U (wrong_fact) DOUBT | claim: hide the local actor's profile and posts from the remote user and disallow mentions of that local actor by the remote user | why: spec_activitypub.md:375 says hidden from the local user, mentions by that local user. Item reverses the direction. Doc wording is unclear, so doubt.
- J2: U (wrong_fact) DOUBT | claim: hide the local actor's profile and posts from the remote user and disallow mentions of that local actor by the remote user | why: spec_activitypub.md:375 says hidden from the local user. Code block.rb blocks the remote account against the local one. Also 'update visibility settings' is unbacked.

## MT-FT-006-B-q10 [TWO U]

**Title.** Enforce Authentication for Search Access

**Description.** The system must require authentication for all search operations. Anonymous users must not be able to access the search functionality or retrieve any search results.

**Rationale.** The documentation states that Mastodon's basic search allows logged-in users to find posts (passage 6). This implies that search is a feature restricted to authenticated users, which is a standard security control to prevent abuse and protect user data.

**Acceptance criteria.**
- Unauthenticated requests to the search endpoint are rejected with a 401 or 403 status code.
- No search results are returned to anonymous users.
- Session tokens or API keys are required for all search API calls.

**Implementation notes.** Ensure that the search controller or API endpoint is protected by authentication middleware. Verify that the session or token is valid before processing any search request.

- J1: U (wrong_fact) DOUBT | claim: This implies that search is a feature restricted to authenticated users | why: Docs say logged-in users, but api/v2/search_controller.rb allows anonymous search; only pagination and remote resolve return 401. Unsure if the sentence is a claim.
- J2: U (unsupported_detail) DOUBT | claim: This implies that search is a feature restricted to authenticated users. | why: Docs user_network.md:78 only say logged-in users can search. Code api/v2/search_controller.rb uses authorize_if_got_token! and has anonymous branches, so anonymous search seems possible.

## MT-NF-001-q07 [TWO U]

**Title.** Secure thread grouping via notification_mailer.rb without plaintext leakage

**Description.** The logic in notification_mailer.rb used to group messages, specifically the 'thread_by_conversation!' method (found in app/mailers/notification_mailer.rb:11 and :96), MUST use non-sensitive identifiers (e.g., conversation UUIDs) to group replies. The mailer MUST NOT include any part of the encrypted message body or plaintext content in the email notification or the thread metadata.

**Rationale.** OWASP ASVS V3.4.1 — session and communication metadata must not leak sensitive information. While grouping is required for user experience, using the message content itself to determine the thread in 'thread_by_conversation!' would violate the privacy requirement.

**Acceptance criteria.**
- Email notifications triggered by 'thread_by_conversation!' contain only the sender's name and a link, no message snippets
- The conversation ID used for grouping is a cryptographically strong UUID and not derived from message content
- The 'thread_by_conversation!' method does not access the 'body' attribute of the status object

**Implementation notes.** Ensure 'thread_by_conversation!' relies strictly on a 'conversation_id' foreign key in the database rather than content-based heuristics.

- J1: U (unsupported_detail) DOUBT | claim: The 'thread_by_conversation!' method does not access the 'body' attribute of the status object | why: Method and lines 11, 96 are real (notification_mailer.rb). But Status has no 'body' attribute (it has 'text'). The method only sets mail headers and uses a bigint id, not a UUID.
- J2: U (wrong_name_form) DOUBT | claim: The 'thread_by_conversation!' method does not access the 'body' attribute of the status object | why: Status has a 'text' column, no 'body' (db/schema.rb:1166). The lines :11 and :96 and the method are correct. Only the attribute name is doubtful.

## MT-NF-001-q11 [TWO U]

**Title.** Metadata protection for 'Specific People' posts

**Description.** While the content of 'Specific People' posts is E2EE, the metadata (sender, recipients, timestamp) is visible to the server. The system MUST minimize metadata leakage by not storing unnecessary details. For example, the server MUST NOT store the full list of recipients in a way that allows correlation attacks. The 'Specific People' visibility level MUST ensure that the post does not appear in any public or semi-public timelines, only in the direct message inbox of the recipients. This aligns with the documentation stating 'Your post will not appear in-app except to anyone mentioned.'

**Rationale.** OWASP ASVS V8.3.1 — Data protection includes metadata. Even if content is encrypted, metadata can reveal sensitive information about communication patterns. The user story implies a high level of privacy, so metadata minimization is a critical security requirement.

**Acceptance criteria.**
- Direct messages do not appear in public, unlisted, or followers-only timelines
- Server logs do not record the content or detailed metadata of direct messages beyond what is necessary for delivery
- Recipient lists are not exposed in API responses to unauthorized users

**Implementation notes.** Audit all API endpoints and database queries to ensure that direct message metadata is not leaked to unauthorized users. Implement strict access controls on the 'direct' visibility level.

- J1: U (wrong_fact) | claim: the content of 'Specific People' posts is E2EE, the metadata (sender, recipients, timestamp) is visible to the server | why: docs/user_posting.md:132 says Mastodon is not an encrypted messaging app and admins may read the text. So the content is not E2EE now.
- J2: U (wrong_fact) | claim: While the content of 'Specific People' posts is E2EE, the metadata is visible to the server | why: Docs user_posting.md:132 say Mastodon is not encrypted; admins may read the text. No E2EE in docs or code (grep).

## MT-NF-002-q01 [DISPUTED U/G, Opus U -> two of three: U]

**Title.** Authorization for pending posts via active_for_authentication?

**Description.** The system MUST ensure that only the original author can view, modify, or cancel a scheduled post. Before any action is performed on a post identified as 'pending' or 'draft', the system MUST verify that the requesting user is the owner and that the user is currently valid for authentication by checking the `@resource.active_for_authentication?` status. If a user's account is suspended or deactivated, they MUST NOT be able to manage their scheduled posts, even if they possess a valid session token.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced on every request. In a decentralized environment, ensuring that only an active, authenticated owner can manipulate 'pending' content prevents unauthorized modification of future announcements by compromised or suspended accounts.

**Acceptance criteria.**
- A user with a valid session but where `active_for_authentication?` returns false is denied access to the scheduled posts list
- An attacker attempting to access a pending post via direct ID manipulation receives a 403 Forbidden
- The system verifies ownership of the post object before allowing any 'change' or 'cancel' operations

**Implementation notes.** Integrate the `active_for_authentication?` check into the controller logic for all scheduled post management endpoints. Do not rely solely on the presence of a session cookie.

- J1: U (wrong_purpose_or_case) DOUBT | claim: verify the user is valid by checking `@resource.active_for_authentication?`; suspended or deactivated users must be denied | why: Name exists (user.rb:220) but it only returns !account.memorial?, not suspended or deactivated. Used for a different purpose. Mailer use only.
- J2: G (none) DOUBT | claim:  | why: active_for_authentication? is a Devise method (third-party); exists in repo only in user_mailer.rb:25. Requirement asks for new checks, no claim about current behaviour.
- Opus: U (wrong_purpose_or_case) DOUBT | claim: checking the `@resource.active_for_authentication?` status. If a user's account is suspended or deactivated, they MUST NOT be able to manage | why: user.rb:220-221 shows that active_for_authentication? only returns !account.memorial?. Disabled or suspended accounts are checked by functional? (user.rb:224-229). @resource is the mailer variable (user_mailer.rb:25).

## MT-NF-002-q06 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Atomic publication to prevent double-posting

**Description.** The publication of a scheduled post MUST be an atomic operation. When the background job triggers the publication, it MUST use a database transaction or a conditional update (e.g., `UPDATE posts SET published = true WHERE id = ? AND published = false`) to ensure that the post is published exactly once. If the job fails or is retried, the system MUST NOT publish the post multiple times. The `scheduled_at` field MUST be set to `nil` upon successful publication, as seen in the `announcement.rb` model pattern.

**Rationale.** OWASP ASVS V11.4.1 — Business logic errors can lead to duplicate content or data inconsistency. In a social network, duplicate posts can confuse users and spam timelines. The code snippet in `announcement.rb:51` shows `update!(published: true, published_at: Time.now.utc, scheduled_at: nil)`, which implies a state transition that must be idempotent.

**Acceptance criteria.**
- If the background job is triggered twice for the same post, the post is only published once
- After publication, `scheduled_at` is NULL in the database
- The `published_at` timestamp is set to the time of publication, not the time of scheduling
- No duplicate entries appear in the public timeline for a single scheduled post

**Implementation notes.** Use `update_columns` or a raw SQL conditional update to avoid triggering callbacks that might re-queue the job. Ensure the background job is idempotent by checking the `published` flag before processing.

- J1: U (wrong_purpose_or_case) DOUBT | claim: `UPDATE posts SET published = true ...`; `scheduled_at` set to nil on publication, 'as seen in the announcement.rb model pattern' | why: announcement.rb:51 matches, but it is the Announcement model. No posts table (schema has statuses) and no published column for posts.
- J2: S (none) DOUBT | claim: `scheduled_at` set to nil on publish, as in announcement.rb model pattern (line 51) | why: app/models/announcement.rb:51 has update!(published: true, published_at: Time.now.utc, scheduled_at: nil). Table name 'posts' in the SQL is an e.g. example.
- Opus: U (wrong_purpose_or_case) | claim: The `scheduled_at` field MUST be set to `nil` upon successful publication, as seen in the `announcement.rb` model pattern | why: announcement.rb:51 is real but is for admin announcements. Scheduled posts are ScheduledStatus records, and PublishScheduledStatusWorker destroys them (publish_scheduled_status_worker.rb:9-10). They have no published flag (db/schema.rb:1047-1053).

## MT-NF-002-q09 [TWO U]

**Title.** Atomic publication and state transition integrity

**Description.** The transition of a post from 'scheduled' to 'published' MUST be atomic. When the background job (e.g., Sidekiq) triggers the publication at the `scheduled_at` time, it MUST use a database transaction or optimistic locking to ensure the post is published exactly once. The job MUST check if the post is still in a 'scheduled' state before publishing. If the post has been cancelled or modified by the user in the interim, the job MUST abort without publishing. The `published_at` timestamp MUST be set to the actual time of publication, not the `scheduled_at` time, to reflect reality.

**Rationale.** OWASP ASVS V11.1.1 - Business logic integrity. Race conditions between the user cancelling a post and the background job publishing it can lead to unauthorized publication of content the user intended to keep private. The documentation shows `update!(published: true, published_at: Time.now.utc, scheduled_at: nil)` in `announcement.rb`, which suggests a similar pattern should be used for posts to ensure state consistency.

**Acceptance criteria.**
- If a user cancels a scheduled post 1 second before the `scheduled_at` time, the post is NOT published
- The background job uses `Post.where(id: post_id, scheduled_at: scheduled_at).update_all(...)` or similar atomic operation to prevent double-publishing
- The `published_at` field reflects the actual time the job ran, not the scheduled time
- No duplicate posts are created if the job retries due to a transient failure

**Implementation notes.** Use `Post.transaction do ... end` in the publication job. Check `post.scheduled?` inside the transaction. Set `scheduled_at` to `nil` upon successful publication to prevent re-triggering.

- J1: U (unsupported_detail) | claim: The documentation shows `update!(published: true, published_at: Time.now.utc, scheduled_at: nil)` in `announcement.rb` | why: Grep of docs finds no announcement.rb or update!. Line is only in the repo (announcement.rb:51). Also `Post` model is not in Mastodon.
- J2: U (unsupported_detail) | claim: The documentation shows `update!(published: true, published_at: Time.now.utc, scheduled_at: nil)` in `announcement.rb` | why: Line exists only in app/models/announcement.rb:51, not in the documentation folder. Also invents Post.where and post.scheduled?.

## MT-TR-001-q09 [TWO U]

**Title.** Ensure display name updates do not bypass session validation

**Description.** The endpoint for updating the display name MUST require a valid, authenticated session. The `skip_before_action :update_user_sign_in` in `instance_actors_controller.rb` MUST NOT be applied to the profile update endpoint. The system MUST verify that the session token is valid and belongs to the user whose profile is being updated. Cross-account updates MUST be rejected.

**Rationale.** OWASP ASVS V2.1.1 — Authentication must be enforced for all state-changing operations. The project documentation shows `skip_before_action :update_user_sign_in` in `instance_actors_controller.rb`, which is a potential security risk if misapplied. Profile updates are sensitive operations that require strict authentication.

**Acceptance criteria.**
- Unauthenticated requests to the profile update endpoint return HTTP 401
- Authenticated requests for a different user's profile return HTTP 403
- The session token is validated on every profile update request

**Implementation notes.** Ensure the `Accounts::ProfileController` (or equivalent) does not skip authentication checks. Use `before_action :authenticate_user!` and verify that `current_user.id == params[:id]`.

- J1: U (unsupported_detail) | claim: The project documentation shows `skip_before_action :update_user_sign_in` in `instance_actors_controller.rb` | why: Code has it (instance_actors_controller.rb:12), but the docs folder has no such text. `Accounts::ProfileController` exists nowhere in app or config.
- J2: U (unsupported_detail) | claim: The project documentation shows `skip_before_action :update_user_sign_in` in `instance_actors_controller.rb` | why: Code has it at instance_actors_controller.rb:12, but the documentation folder has no match for update_user_sign_in. The claim about the documentation is unsupported.

## MT-TR-001-q11 [DISPUTED G/S, Opus S -> two of three: S]

**Title.** Prevent HTML injection in display name

**Description.** The system must treat the display name as plain text and escape any HTML tags or scripts when rendering the name in the UI or when serializing it for output. This prevents Cross-Site Scripting (XSS) attacks via profile names.

**Rationale.** Display names are user-generated content that is rendered in many contexts (posts, profiles, notifications). If not properly encoded, malicious users could inject scripts. Passage 3 identifies 'name' as the display name property, which is a vector for XSS if not handled correctly.

**Acceptance criteria.**
- Entering HTML tags (e.g., <script>) in the display name results in the tags being displayed as text or stripped, not executed.
- The display name is properly encoded in all UI components where it is shown.
- The display name is properly encoded in API responses if they are intended to be rendered as HTML.

**Implementation notes.** Use the framework's built-in escaping mechanisms (e.g., Rails' `h` or `sanitize` helper) when rendering the name. Do not use `raw` or `html_safe` on user-provided names.

- J1: G (none) | claim:  | why: Escaping demand; Rails h, sanitize, raw, html_safe are framework names. The 'name' property fact is in spec_activitypub.md:243-244, and the passage label is not decisive.
- J2: S (none) | claim: 'name' is the display name property | why: spec_activitypub.md:244 says name is used as profile display name. Escaping helpers are Rails standard names.
- Opus: S (none) | claim: 'name' is the display name property. | why: spec_activitypub.md:244 says that `name` is "Used as profile display name." Rails h, sanitize, raw and html_safe are standard framework names.

## MT-TR-002-q01 [TWO U]

**Title.** Profile image upload validation

**Description.** The system must validate that uploaded profile images conform to supported file types and size limits.

**Rationale.** The documentation states that supported image formats are PNG, JPG, HEIF, WEBP, and AVIF, with a limit of up to 16MB (passage 15).

**Acceptance criteria.**
- The system rejects files that are not PNG, JPG, HEIF, WEBP, or AVIF.
- The system rejects files exceeding 16MB.
- The system accepts valid images within the specified formats and size limits.

**Implementation notes.** (none)

- J1: U (wrong_purpose_or_case) | claim: supported image formats are PNG, JPG, HEIF, WEBP, and AVIF, with a limit of up to 16MB (passage 15) | why: user_posting.md:52 gives this for post images. user_profile.md:26 says avatars are WEBP, PNG, GIF, JPG up to 2MB. Wrong case.
- J2: U (wrong_purpose_or_case) | claim: supported image formats are PNG, JPG, HEIF, WEBP, and AVIF, with a limit of up to 16MB (passage 15) | why: user_posting.md:52 gives this for post images. For avatars the docs say WEBP, PNG, GIF, JPG up to 2MB (user_profile.md:26).

## MT-TR-002-q02 [DISPUTED U/S, Opus U -> two of three: U]

**Title.** Image processing sandboxing to prevent RCE

**Description.** The image processing pipeline (triggered by 'file.content_type == 'image/gif'' in app/models/concerns/account/avatar.rb) MUST run in a sandboxed environment or with strict resource limits (CPU, memory, time) to prevent Denial of Service (DoS) or Remote Code Execution (RCE) via maliciously crafted images (e.g., ImageTragick vulnerabilities). The processing library (e.g., ImageMagick) MUST be kept up-to-date with security patches. The 'convert_options' MUST be validated to prevent injection of arbitrary shell commands.

**Rationale.** OWASP ASVS V10.1.1 — Malicious code can be embedded in image files. Image processing libraries are a common attack vector. Sandboxing and patching are critical mitigations.

**Acceptance criteria.**
- Uploading a maliciously crafted GIF that triggers a known ImageMagick vulnerability does not result in RCE
- Image processing is limited to 10 seconds of CPU time per file
- The ImageMagick version is verified to be the latest stable release

**Implementation notes.** Use 'librsvg' or 'vips' as alternatives to ImageMagick if possible, or ensure ImageMagick is configured with a strict policy.xml. Run image processing in a separate container or process with limited privileges.

- J1: U (wrong_purpose_or_case) DOUBT | claim: image processing pipeline (triggered by 'file.content_type == 'image/gif'' in app/models/concerns/account/avatar.rb) | why: avatar.rb:14 only adds a static PNG style for GIFs. It does not trigger the pipeline. File, convert_options and vips exist.
- J2: S (none) | claim: Pipeline triggered by file.content_type == 'image/gif' in app/models/concerns/account/avatar.rb; convert_options | why: avatar.rb:14 has that condition and convert_options '-coalesce'. Docs admin_config.md:224 say Mastodon uses ImageMagick by default.
- Opus: U (unsupported_detail) DOUBT | claim: The image processing pipeline (triggered by 'file.content_type == 'image/gif'' in app/models/concerns/account/avatar.rb) | why: avatar.rb:14 is real, but it only adds a static PNG style for GIFs. The avatar processing runs for every upload (avatar.rb:23), so the GIF check does not trigger the pipeline.

## MT-TR-002-q04 [DISPUTED S/G, Opus U -> two of three: none]

**Title.** Validate profile picture file type and size

**Description.** The system must reject profile picture uploads that do not conform to allowed image formats or exceed the maximum file size limit. The server must verify the file's magic bytes or MIME type against a whitelist of supported image formats (e.g., PNG, JPG, HEIF, WEBP, AVIF) and enforce a maximum file size constraint.

**Rationale.** The user story acceptance criteria state that 'A file that is too large or of a wrong type is refused.' While passage 15 lists formats for post attachments, profile pictures are a distinct feature. General security principles require strict validation of user-uploaded files to prevent malicious content injection or resource exhaustion.

**Acceptance criteria.**
- Uploading a file with an unsupported extension or MIME type results in an error message and no change to the profile picture.
- Uploading a file exceeding the maximum allowed size results in an error message and no change to the profile picture.
- Uploading a valid image file within size limits successfully updates the profile picture.

**Implementation notes.** Use server-side validation to check file headers/magic bytes rather than relying solely on file extensions. Enforce a reasonable size limit (e.g., 5MB) for profile avatars to prevent DoS via large uploads.

- J1: S (none) DOUBT | claim: passage 15 lists formats for post attachments, not profile pictures | why: user_posting.md:52 lists these formats for post images. Allow-list and 5MB are its own choices.
- J2: G (none) DOUBT | claim:  | why: Generic validation demand. Formats are 'e.g.' and the 5MB limit is its own choice. The rationale itself says passage 15 is for post attachments.
- Opus: U (wrong_purpose_or_case) DOUBT | claim: a whitelist of supported image formats (e.g., PNG, JPG, HEIF, WEBP, AVIF) | why: user_posting.md:52 lists these formats for post attachments. For avatars, user_profile.md:26 gives WEBP, PNG, GIF, JPG, and avatar.rb:6 has no HEIF or AVIF. The formats come from a different feature.

## MT-TR-002-q07 [TWO U]

**Title.** Profile image upload validation

**Description.** The system must restrict profile image uploads to specific allowed file types and maximum file sizes.

**Rationale.** The documentation states that images can be PNG, JPG, HEIF, WEBP, or AVIF and have a limit of up to 16MB (passage 15).

**Acceptance criteria.**
- The system rejects files that are not PNG, JPG, HEIF, WEBP, or AVIF.
- The system rejects files exceeding 16MB.
- The system accepts valid image files within the specified limits.

**Implementation notes.** (none)

- J1: U (wrong_purpose_or_case) | claim: images can be PNG, JPG, HEIF, WEBP, or AVIF and have a limit of up to 16MB (passage 15) | why: user_posting.md:52 is about post images. user_profile.md:26 says avatars are WEBP, PNG, GIF, JPG up to 2MB.
- J2: U (wrong_purpose_or_case) | claim: images can be PNG, JPG, HEIF, WEBP, or AVIF and have a limit of up to 16MB (passage 15) | why: user_posting.md:52 says this for post attachments. Avatars: WEBP, PNG, GIF, JPG up to 2MB (user_profile.md:26; avatar.rb:6-7).

## MT-TR-002-q08 [DISPUTED S/U, Opus U -> two of three: U]

**Title.** Strict file type and size validation for Avatar uploads

**Description.** The system MUST enforce strict validation on files uploaded via the avatar update process. Per user_profile.md, only WEBP, PNG, GIF, or JPG formats are permitted. The file size MUST NOT exceed 2MB. Validation MUST be performed on the server side (app/models/account.rb) by inspecting the file magic bytes (MIME type) rather than relying solely on the client-provided extension or the 'upload_button.label' context.

**Rationale.** OWASP ASVS V5.3.3 — Server-side validation of file types and sizes is critical to prevent Unrestricted File Upload vulnerabilities, which can lead to Remote Code Execution (RCE) or Denial of Service (DoS) via resource exhaustion.

**Acceptance criteria.**
- Uploading a 3MB JPG file is rejected with a validation error
- Uploading a .exe file renamed to .jpg is rejected due to MIME type mismatch
- Only WEBP, PNG, GIF, and JPG files are accepted

**Implementation notes.** Use a library like 'file' or 'mimemagic' in Ruby to verify the actual content of the buffer. Ensure the 2MB limit is enforced at the web server (Nginx/Apache) level as well as the Rails application level.

- J1: S (none) DOUBT | claim: Per user_profile.md, only WEBP, PNG, GIF, or JPG formats are permitted | why: user_profile.md:26 says so. account.rb:89 includes Account::Avatar. upload_button.label exists as a locale key, but its link to avatars is vague.
- J2: U (wrong_purpose_or_case) | claim: rather than relying solely on the client-provided extension or the 'upload_button.label' context | why: upload_button.label is the compose button text for post media (upload_button.jsx:13), not avatars. Docs say 2MB (user_profile.md:26), but avatar.rb:7 gives 8MB with vips.
- Opus: U (wrong_purpose_or_case) DOUBT | claim: rather than relying solely on the client-provided extension or the 'upload_button.label' context | why: The formats and 2MB match user_profile.md:26. avatar.rb:7 gives 8MB with vips and 2MB without it. upload_button.label is the label of the post compose upload button (compose/components/upload_button.jsx), not of the avatar upload.

## MT-TR-002-q10 [DISPUTED S/G, Opus S -> two of three: S]

**Title.** Sanitize and process uploaded profile image

**Description.** The system must sanitize the uploaded profile image to remove any embedded scripts, metadata, or malicious content. The image should be processed (e.g., resized, re-encoded) to ensure it is a safe, static image file before being stored and served.

**Rationale.** Profile images are user-generated content displayed on public profiles. Without sanitization, uploaded images could contain XSS payloads or other malicious code that executes when viewed by other users. Passage 15 mentions that images are downscaled, implying a processing step occurs, which is an opportunity for sanitization.

**Acceptance criteria.**
- An image file containing embedded JavaScript or HTML is stripped of such content during processing.
- The stored profile image is a valid, static image file without executable code.
- Exif data or other sensitive metadata is removed or sanitized from the image.

**Implementation notes.** Use a library like ImageMagick or Sharp to re-encode the image. This process inherently strips scripts and metadata. Ensure the output is a standard image format (e.g., WebP or JPEG) without executable content.

- J1: S (none) DOUBT | claim: Passage 15 mentions that images are downscaled | why: user_posting.md:52 says images are downscaled to 8.3 megapixels. ImageMagick and Sharp are third-party names.
- J2: G (none) | claim:  | why: Sanitize and re-encode demand. 'Images are downscaled' matches user_posting.md:52. ImageMagick and Sharp are third-party names.
- Opus: S (none) | claim: Uploaded images are downscaled. | why: user_profile.md:26 says that the avatar is downscaled to 400x400, and user_posting.md:52 says the same for post images. ImageMagick and Sharp are third-party names. avatar.rb:23 also strips profiles and dates.

## MT-TR-002-q11 [DISPUTED S/G, Opus U -> two of three: none]

**Title.** Validate profile picture file type and size

**Description.** The system must validate the file type and size of the uploaded profile picture. Only image formats supported by the platform (such as PNG, JPG, HEIF, WEBP, AVIF) should be accepted. Files exceeding the maximum allowed size for profile images must be rejected.

**Rationale.** The user story acceptance criteria states that 'A file that is too large or of a wrong type is refused.' While passage 15 details limits for post attachments, the principle of validating media types and sizes applies to profile images as well to prevent resource exhaustion and security vulnerabilities from malformed files.

**Acceptance criteria.**
- Uploading a file with an unsupported extension (e.g., .exe, .php) results in an error message and the file is not saved.
- Uploading a file exceeding the maximum size limit for profile pictures results in an error message and the file is not saved.
- Uploading a valid image file within size limits succeeds.

**Implementation notes.** Implement server-side validation of MIME types and file extensions. Check file size against the configured limit for profile avatars. Do not rely solely on client-side validation.

- J1: S (none) DOUBT | claim: passage 15 details limits for post attachments | why: user_posting.md:52 gives limits for post images. Format list is given as 'such as' for platform support, which holds for posts.
- J2: G (none) DOUBT | claim:  | why: Generic validation demand. 'such as' formats come from posts docs (user_posting.md:52), but the text asks for them as a choice; avatar allows only WEBP/PNG/GIF/JPG. Unclear.
- Opus: U (wrong_purpose_or_case) DOUBT | claim: Only image formats supported by the platform (such as PNG, JPG, HEIF, WEBP, AVIF) should be accepted. | why: These formats are for post attachments (user_posting.md:52). Profile pictures accept WEBP, PNG, GIF, JPG (user_profile.md:26; avatar.rb:6 has jpeg, png, gif, webp). HEIF and AVIF are a different case, and GIF is left out.
