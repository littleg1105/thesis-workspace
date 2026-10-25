# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 01:48:28
**Stories Evaluated:** 8

> **THESIS TARGET MET** - RAG shows significant improvement over baseline

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 13.33% | 15.79% | +2.46% | +18.4% |
| Recall | 10.00% | 12.50% | +2.50% | +25.0% |
| F1 Score | 11.43% | 13.95% | +2.52% | +22.1% |
| Hallucination Rate | 59.09% | 72.73% | +13.64% | - |

### Generation Summary

- **Baseline Requirements Generated:** 22
- **RAG Requirements Generated:** 22
- **Ground Truth Requirements:** 27

## Per-Story Results

### KC-US-001: OIDC Authorization Code Flow

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure OIDC Client Registration** (V2: Authentication)
  - The application must register as an OIDC client with Keycloak using a secure protocol (HTTPS) and valid credentials....
- **Redirect Users to Keycloak for Authentication** (V2: Authentication)
  - The application must redirect users to the Keycloak login page for authentication, using a secure protocol (HTTPS) and valid authorization code....
- **Exchange Authorization Code for Tokens** (V2: Authentication)
  - The application must exchange the authorization code received from Keycloak for an access token and ID token, using a secure protocol (HTTPS) and valid client credentials....

### KC-US-002: Redirect URI Configuration

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 1 | 1 | 3 | 50.00% | 25.00% | 33.33% |

**Sample RAG Requirements:**

- **Validate Redirect URI Configuration** (V5: Validation, Sanitization and Encoding)
  - Ensure that redirect URIs are validated against a set of allowed patterns to prevent wildcard bypass attacks....
- **Implement Redirect URI Whitelisting** (V5: Validation, Sanitization and Encoding)
  - Maintain a whitelist of allowed redirect URIs for each OIDC client to prevent unauthorized access and data exfiltration....

### KC-US-003: OAuth2 Token Management

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **OAuth2 Token Validation** (V2: Authentication)
  - Validate OAuth2 tokens using public keys to ensure authenticity and integrity....
- **Token Introspection Endpoint** (V3: Session Management)
  - Implement a token introspection endpoint to retrieve token status and validate tokens....
- **Expired Token Rejection** (V2: Authentication)
  - Reject expired tokens to prevent unauthorized access to protected resources....

### KC-US-004: Multi-Factor Authentication Setup

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |
| RAG | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **MFA Enrollment and Registration** (V2: Authentication)
  - Implement multi-factor authentication (MFA) enrollment and registration for users, allowing them to add TOTP authenticators and WebAuthn/FIDO2 devices....
- **Conditional MFA Enforcement** (V2: Authentication)
  - Implement conditional MFA enforcement based on role or risk, allowing administrators to require MFA for specific users or groups....
- **Backup Code Generation and Storage** (V2: Authentication)
  - Implement backup code generation and storage for users, allowing them to recover their accounts in case of MFA device loss or failure....

### KC-US-005: User Federation with LDAP

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |

**Sample RAG Requirements:**

- **LDAP Bind Credentials Validation** (V2: Authentication)
  - Validate LDAP bind credentials to prevent unauthorized access and ensure secure authentication....
- **LDAP User Attribute Synchronization** (V8: Data Protection)
  - Synchronize user attributes from LDAP to ensure accurate and up-to-date information in Keycloak....
- **Group Membership Mapping to Keycloak Roles** (V4: Access Control)
  - Map group memberships from LDAP to Keycloak roles to ensure accurate and up-to-date role assignments....

### KC-US-006: Client Registration

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 0 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Client Registration** (V2: Authentication)
  - Ensure that client registration is secure and follows best practices for authentication and authorization....
- **Validate Client Configuration** (V5: Validation, Sanitization and Encoding)
  - Ensure that client configuration is validated to prevent unauthorized access and data breaches....

### KC-US-007: JWT Token Signing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Strong Cryptographic Algorithm for JWT Token Signing** (V2: Authentication)
  - Keycloak shall use a strong cryptographic algorithm (RS256 or stronger) to sign JWT tokens, ensuring they cannot be forged or tampered with....
- **Public Key Availability via JWKS Endpoint** (V2: Authentication)
  - Keycloak shall provide public keys for JWT token signing through a secure JWKS (JSON Web Key Set) endpoint....

### KC-US-008: Session Management

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 1 | 2 | 50.00% | 33.33% | 40.00% |
| RAG | 3 | 1 | 2 | 3 | 33.33% | 25.00% | 28.57% |

**Sample RAG Requirements:**

- **Session Management: Secure Session Storage** (V8: Data Protection)
  - Store user sessions securely to prevent unauthorized access and ensure compliance with data protection regulations....
- **Session Management: Secure Session Termination** (V3: Session Management)
  - Implement secure session termination mechanisms to prevent unauthorized access and ensure compliance with security policies....
- **Session Management: Concurrent Session Limits** (V4: Access Control)
  - Implement concurrent session limits to prevent unauthorized access and ensure compliance with security policies....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| KC-US-003 | Expired Token Rejection. Reject expired tokens to ... | Token Expiration Enforcement. Token expiration cla... | 0.676 |
| KC-US-003 | Revoked Token Invalidiation. Invalidiate revoked t... | Token Revocation Propagation. Token revocation mus... | 0.745 |
| KC-US-004 | Backup Code Generation and Storage. Implement back... | Backup Code Secure Storage. MFA backup codes must ... | 0.739 |

## Configuration

```yaml
match_threshold: 0.75
partial_threshold: 0.6
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/keycloak/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/keycloak/ground_truth.json
```
