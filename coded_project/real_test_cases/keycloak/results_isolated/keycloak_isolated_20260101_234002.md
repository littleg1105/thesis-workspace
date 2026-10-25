# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2026-01-01 23:40:02
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 4.55% | 0.00% | -4.55% | -100.0% |
| Recall | 4.55% | 0.00% | -4.55% | -100.0% |
| F1 Score | 4.55% | 0.00% | -4.55% | -100.0% |
| Hallucination Rate | 77.78% | 85.29% | +7.52% | - |

### Generation Summary

- **Baseline Requirements Generated:** 27
- **RAG Requirements Generated:** 34
- **Ground Truth Requirements:** 27

## Per-Story Results

### KC-US-001: OIDC Authorization Code Flow

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 0 | 5 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 0 | 5 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure OIDC Client Registration** (V2: Authentication)
  - The application must register as an OIDC client with Keycloak using a secure protocol (HTTPS) and a unique client ID....
- **Redirect Users to Keycloak for Authentication** (V2: Authentication)
  - The application must redirect users to the Keycloak login page using a secure protocol (HTTPS) and a valid authorization URL....
- **Validate Authorization Code Flow** (V2: Authentication)
  - The application must validate the authorization code flow by checking that the authorization code is valid and not tampered with....

### KC-US-002: Redirect URI Configuration

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Validated Redirect URI Configuration** (V5: Validation, Sanitization and Encoding)
  - Ensure that redirect URIs are validated against a whitelist of allowed patterns to prevent unauthorized redirects....
- **Secure Redirect URI Storage** (V6: Stored Cryptography)
  - Store redirect URIs securely using a platform-specific secure storage mechanism to prevent unauthorized access....
- **Redirect URI Whitelisting** (V5: Validation, Sanitization and Encoding)
  - Implement a whitelisting mechanism to ensure that only allowed redirect URIs are accepted during authorization....

### KC-US-003: OAuth2 Token Management

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 4 | 4 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **OAuth2 Token Validation** (V2: Authentication)
  - Validate OAuth2 tokens locally using public keys to ensure authenticity and integrity....
- **Token Introspection Endpoint Security** (V3: Session Management)
  - Implement a secure token introspection endpoint that returns the token's status and revocation information....
- **Expired and Revoked Token Handling** (V4: Access Control)
  - Implement mechanisms to detect, reject, and invalidate expired or revoked tokens....

### KC-US-004: Multi-Factor Authentication Setup

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **MFA Enrollment for TOTP Authenticators** (V2: Authentication)
  - Implement a secure mechanism for users to enroll TOTP authenticators, ensuring that the enrollment process is resistant to phishing attacks and tampering....
- **WebAuthn/FIDO2 Device Registration** (V2: Authentication)
  - Implement a secure mechanism for users to register WebAuthn/FIDO2 devices, ensuring that the registration process is resistant to tampering and replay attacks....
- **Conditional MFA Based on Role or Risk** (V2: Authentication)
  - Implement a mechanism to conditionally require MFA based on user role or risk level, ensuring that high-risk users or users with elevated privileges are required to provide additional authentication f...

### KC-US-005: User Federation with LDAP

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 1 | 1 | 50.00% | 50.00% | 50.00% |
| RAG | 5 | 0 | 4 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **LDAP Bind Credentials Storage** (V8: Data Protection)
  - Store LDAP bind credentials securely using a platform-specific secure storage mechanism....
- **LDAP Connection Configuration** (V9: Communication)
  - Configure the LDAP connection to use a secure protocol (e.g., LDAPS) and validate the server certificate....
- **LDAP Authentication** (V2: Authentication)
  - Implement LDAP authentication using a secure binding mechanism (e.g., SASL) and validate the user credentials....

### KC-US-006: Client Registration

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Client Registration** (V2: Authentication)
  - Ensure client registration is implemented securely, using a secure random number generator to generate client IDs and secrets....
- **Configure Client Options Securely** (V4: Access Control)
  - Ensure that client configuration options are implemented securely, allowing for customization of allowed grant types and token lifetimes....
- **Validate Client Registration Inputs** (V5: Validation, Sanitization and Encoding)
  - Ensure that client registration inputs are validated securely to prevent malicious data injection....

### KC-US-007: JWT Token Signing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **RS256 Algorithm for JWT Token Signing** (V6: Stored Cryptography)
  - Keycloak shall use RS256 algorithm to sign JWT tokens, ensuring strong cryptographic protection against tampering and forgery....
- **Public Key Availability via JWKS Endpoint** (V6: Stored Cryptography)
  - Keycloak shall provide public keys for JWT token verification through a secure JWKS endpoint, ensuring easy integration with clients....
- **Key Rotation for JWT Token Signing** (V6: Stored Cryptography)
  - Keycloak shall support key rotation for JWT token signing without service interruption, ensuring the security of tokens and minimizing potential impact....

### KC-US-008: Session Management

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Session Management: Secure Session Storage** (V8: Data Protection)
  - Store user sessions securely using a platform-specific secure storage mechanism (e.g., Keychain/DPAPI/Keystore) to prevent unauthorized access....
- **Session Management: Secure Session Termination** (V3: Session Management)
  - Implement a secure mechanism to terminate user sessions individually or globally, ensuring that session data is properly cleaned up and removed....
- **Session Management: Configurable Session Timeouts** (V3: Session Management)
  - Implement configurable session timeouts to ensure that user sessions are properly cleaned up and removed after a specified period of inactivity....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| KC-US-002 | Validated Redirect URI Configuration. Ensure that ... | Redirect URI Scheme Restriction. Redirect URIs mus... | 0.749 |
| KC-US-002 | Redirect URI Whitelisting. Implement a whitelistin... | URL Canonicalization Before Redirect Validation. R... | 0.733 |
| KC-US-003 | Expired and Revoked Token Handling. Implement mech... | Token Expiration Enforcement. Token expiration cla... | 0.713 |
| KC-US-005 | LDAP Bind Credentials Storage. Store LDAP bind cre... | LDAP Bind Credential Protection. LDAP bind credent... | 0.722 |
| KC-US-008 | Session Management: Concurrent Session Limits. Imp... | Concurrent Session Limits. Administrators must be ... | 0.791 |

## Configuration

```yaml
match_threshold: 0.8
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/keycloak/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/keycloak/ground_truth.json
```
