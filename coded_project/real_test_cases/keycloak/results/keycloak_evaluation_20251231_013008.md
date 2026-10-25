# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 01:30:08
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 0.00% | 0.00% | +0.00% | +0.0% |
| Recall | 0.00% | 0.00% | +0.00% | +0.0% |
| F1 Score | 0.00% | 0.00% | +0.00% | +0.0% |
| Hallucination Rate | 75.00% | 81.82% | +6.82% | - |

### Generation Summary

- **Baseline Requirements Generated:** 24
- **RAG Requirements Generated:** 22
- **Ground Truth Requirements:** 27

## Per-Story Results

### KC-US-001: OIDC Authorization Code Flow

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure OIDC Client Registration** (V2: Authentication)
  - The application must register as an OIDC client with Keycloak using a secure protocol (HTTPS) and valid credentials....
- **Redirect Users to Keycloak for Authentication** (V2: Authentication)
  - The application must redirect users to the Keycloak login page for authentication using a secure protocol (HTTPS)....
- **Validate Authorization Code Flow** (V2: Authentication)
  - The application must validate the authorization code flow by verifying that the authorization code is valid and can be exchanged for an access token....

### KC-US-002: Redirect URI Configuration

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 0 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Validate Redirect URI Configuration** (V5: Validation, Sanitization and Encoding)
  - Ensure that redirect URIs are validated against a set of allowed patterns to prevent wildcard bypass attacks....
- **Implement Whitelisting for Redirect URIs** (V5: Validation, Sanitization and Encoding)
  - Maintain a whitelist of allowed redirect URIs to prevent unauthorized access and data exfiltration....

### KC-US-003: OAuth2 Token Management

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 4 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **OAuth2 Token Validation** (V2: Authentication)
  - Validate OAuth2 tokens using public keys to ensure authenticity and prevent token tampering....
- **Token Introspection Endpoint** (V3: Session Management)
  - Implement a token introspection endpoint to retrieve token status, including expiration and revocation....
- **Token Revocation and Expiration** (V2: Authentication)
  - Implement token revocation and expiration mechanisms to ensure tokens are properly invalidated when revoked or expired....

### KC-US-004: Multi-Factor Authentication Setup

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **MFA Enrollment and Registration** (V2: Authentication)
  - Implement TOTP authenticator enrollment and WebAuthn/FIDO2 device registration for users....
- **Conditional MFA Enforcement** (V2: Authentication)
  - Implement conditional MFA enforcement based on user role or risk level....
- **Backup Code Generation** (V2: Authentication)
  - Implement backup code generation for users to recover their accounts in case of MFA failure....

### KC-US-005: User Federation with LDAP

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **LDAP Connection Configuration** (V2: Authentication)
  - Configure LDAP connection with bind credentials to ensure secure authentication....
- **User Attribute Synchronization** (V8: Data Protection)
  - Synchronize user attributes from LDAP to ensure accurate and up-to-date information....
- **Group Membership Mapping** (V4: Access Control)
  - Map LDAP group memberships to Keycloak roles to ensure accurate authorization....

### KC-US-006: Client Registration

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Client Registration** (V2: Authentication)
  - Ensure that client registration is secure and follows best practices for generating client IDs and secrets....
- **Validate Client Configuration** (V5: Validation, Sanitization and Encoding)
  - Ensure that client configuration is validated to prevent unauthorized access and data breaches....

### KC-US-007: JWT Token Signing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Strong Token Signing Algorithm** (V2: Authentication)
  - Keycloak shall use a strong cryptographic algorithm for signing JWT tokens, such as RS256 or stronger....
- **Public Key Availability** (V2: Authentication)
  - Keycloak shall provide public keys for JWT token signing via a JWKS endpoint....
- **Key Rotation Support** (V2: Authentication)
  - Keycloak shall support key rotation for JWT token signing without service interruption....

### KC-US-008: Session Management

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 4 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Session Management: Secure Session Storage** (V3: Session Management)
  - Store user sessions securely in a dedicated database to prevent unauthorized access and ensure data integrity....
- **Session Management: Secure Session Termination** (V3: Session Management)
  - Implement a secure mechanism to terminate user sessions, including the ability to terminate individual or global sessions....
- **Session Management: Configurable Session Timeouts** (V3: Session Management)
  - Implement configurable session timeouts to ensure that user sessions are properly cleaned up and removed from memory after a specified period of inactivity....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| KC-US-002 | Validate Redirect URI Configuration. Ensure that r... | Exact Redirect URI Matching. Redirect URIs must be... | 0.832 |
| KC-US-002 | Implement Whitelisting for Redirect URIs. Maintain... | Redirect URI Scheme Restriction. Redirect URIs mus... | 0.731 |
| KC-US-003 | Token Revocation and Expiration. Implement token r... | Token Expiration Enforcement. Token expiration cla... | 0.736 |
| KC-US-005 | LDAP Connection Configuration. Configure LDAP conn... | LDAP Bind Credential Protection. LDAP bind credent... | 0.781 |

## Configuration

```yaml
match_threshold: 0.85
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/keycloak/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/keycloak/ground_truth.json
```
