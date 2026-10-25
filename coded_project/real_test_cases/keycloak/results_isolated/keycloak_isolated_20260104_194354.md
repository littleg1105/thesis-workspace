# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2026-01-04 19:43:54
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 13.64% | 3.33% | -10.30% | -75.6% |
| Recall | 12.50% | 4.00% | -8.50% | -68.0% |
| F1 Score | 13.04% | 3.64% | -9.41% | -72.1% |
| Hallucination Rate | 76.00% | 90.62% | +14.62% | - |

### Generation Summary

- **Baseline Requirements Generated:** 25
- **RAG Requirements Generated:** 32
- **Ground Truth Requirements:** 27

## Per-Story Results

### KC-US-001: OIDC Authorization Code Flow

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure OIDC Client Registration** (V2: Authentication)
  - The application must register as an OIDC client with Keycloak using a secure protocol (HTTPS) and a unique client ID....
- **Redirect Users to Keycloak for Authentication** (V2: Authentication)
  - The application must redirect users to the Keycloak login page using a secure protocol (HTTPS) and a valid authorization code....
- **Exchange Authorization Code for Tokens** (V2: Authentication)
  - The application must exchange the authorization code for an access token and ID token using a secure protocol (HTTPS) and a valid client secret....

### KC-US-002: Redirect URI Configuration

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 2 | 3 | 33.33% | 25.00% | 28.57% |
| RAG | 5 | 1 | 3 | 2 | 25.00% | 33.33% | 28.57% |

**Sample RAG Requirements:**

- **Redirect URI Configuration Validation** (V5: Validation, Sanitization and Encoding)
  - Validate redirect URIs against a whitelist of allowed patterns to prevent wildcard bypass attacks....
- **Multi-Redirect URI Support** (V4: Access Control)
  - Allow administrators to specify multiple redirect URIs per client for flexibility and scalability....
- **Wildcard Redirect URI Support** (V5: Validation, Sanitization and Encoding)
  - Support wildcard characters in redirect URIs for subdomain matching and flexibility....

### KC-US-003: OAuth2 Token Management

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 4 | 4 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 4 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **OAuth2 Token Validation** (V2: Authentication)
  - Validate OAuth2 tokens locally using public keys to ensure authenticity and integrity....
- **Token Introspection Endpoint** (V3: Session Management)
  - Implement a token introspection endpoint that returns the status of an OAuth2 token, including whether it is valid, expired, or revoked....
- **Expired and Revoked Tokens Handling** (V2: Authentication)
  - Handle expired and revoked tokens by rejecting them and logging the event to prevent unauthorized access....

### KC-US-004: Multi-Factor Authentication Setup

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |
| RAG | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **MFA Enrollment for TOTP Authenticators** (V2: Authentication)
  - Users must be able to enroll TOTP authenticators for multi-factor authentication....
- **WebAuthn/FIDO2 Device Registration** (V2: Authentication)
  - Users must be able to register WebAuthn/FIDO2 devices for multi-factor authentication....
- **Conditional MFA Based on Role or Risk** (V2: Authentication)
  - MFA must be required conditionally based on role or risk....

### KC-US-005: User Federation with LDAP

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 1 | 1 | 50.00% | 50.00% | 50.00% |
| RAG | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **LDAP Connection Configuration** (V2: Authentication)
  - Configure LDAP connection with bind credentials to enable user federation....
- **User Authentication with LDAP Credentials** (V2: Authentication)
  - Enable users to authenticate using their LDAP credentials....
- **User Attribute Synchronization** (V8: Data Protection)
  - Synchronize user attributes from LDAP to ensure accurate and up-to-date information....

### KC-US-006: Client Registration

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Client Registration** (V2: Authentication)
  - During client registration, Keycloak must generate a unique client ID and secret to prevent unauthorized access....
- **Configure Client Settings Securely** (V4: Access Control)
  - During client registration, Keycloak must allow configuration of allowed grant types and token lifetimes to prevent unauthorized access....
- **Store Client Secrets Securely** (V6: Stored Cryptography)
  - During client registration, Keycloak must store the generated client secret securely to prevent unauthorized access....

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
  - Store user sessions securely in a platform-specific secure storage (Keychain/DPAPI/Keystore) to prevent unauthorized access....
- **Session Management: Secure Session Termination** (V3: Session Management)
  - Implement a secure mechanism to terminate user sessions individually or globally, ensuring that session data is properly cleaned up....
- **Session Management: Configurable Session Timeouts** (V3: Session Management)
  - Implement configurable session timeouts to ensure that user sessions are properly timed out and cleaned up....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| KC-US-002 | Redirect URI Whitelisting. Implement a whitelist o... | Redirect URI Scheme Restriction. Redirect URIs mus... | 0.750 |
| KC-US-008 | Session Management: Concurrent Session Limits. Imp... | Concurrent Session Limits. Administrators must be ... | 0.799 |

## Configuration

```yaml
match_threshold: 0.8
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/keycloak/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/keycloak/ground_truth.json
```
