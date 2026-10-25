# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 02:09:45
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 12.50% | 11.76% | -0.74% | -5.9% |
| Recall | 9.52% | 9.52% | +0.00% | +0.0% |
| F1 Score | 10.81% | 10.53% | -0.28% | -2.6% |
| Hallucination Rate | 63.64% | 65.22% | +1.58% | - |

### Generation Summary

- **Baseline Requirements Generated:** 22
- **RAG Requirements Generated:** 23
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
  - The Keycloak server must securely register the application as an OIDC client, using a secure protocol and authenticating with the correct credentials....
- **Redirect User to Keycloak for Authentication** (V2: Authentication)
  - The application must redirect users to the Keycloak server for authentication, using a secure protocol and authenticating with the correct credentials....
- **Exchange Authorization Code for Tokens** (V2: Authentication)
  - The application must exchange the authorization code received from Keycloak for access and ID tokens, using a secure protocol and authenticating with the correct credentials....

### KC-US-002: Redirect URI Configuration

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 1 | 0 | 2 | 100.00% | 33.33% | 50.00% |
| RAG | 2 | 1 | 0 | 2 | 100.00% | 33.33% | 50.00% |

**Sample RAG Requirements:**

- **Validate Redirect URI Configuration** (V5: Validation, Sanitization and Encoding)
  - Ensure that redirect URIs are validated against a set of allowed patterns to prevent wildcard bypass attacks....
- **Implement Redirect URI Whitelisting** (V4: Access Control)
  - Configure the system to only allow redirect URIs that are explicitly whitelisted by administrators....

### KC-US-003: OAuth2 Token Management

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **OAuth2 Token Validation** (V2: Authentication)
  - Validate OAuth2 tokens locally using public keys to ensure authenticity and prevent token tampering....
- **Token Introspection Endpoint** (V3: Session Management)
  - Implement a token introspection endpoint to retrieve token status, including validity and revocation information....
- **Token Revocation Handling** (V2: Authentication)
  - Implement token revocation handling to invalidate revoked tokens across all services and prevent further access....

### KC-US-004: Multi-Factor Authentication Setup

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **MFA Enrollment and Registration** (V2: Authentication)
  - Implement multi-factor authentication (MFA) enrollment and registration for users, allowing them to add TOTP authenticators and WebAuthn/FIDO2 devices....
- **Conditional MFA Enforcement** (V2: Authentication)
  - Implement conditional MFA enforcement based on role or risk, ensuring that users are prompted to complete MFA when necessary....
- **Backup Code Generation** (V2: Authentication)
  - Implement backup code generation for users, allowing them to recover their accounts in case of MFA device loss or failure....

### KC-US-005: User Federation with LDAP

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 1 | 1 | 50.00% | 50.00% | 50.00% |
| RAG | 3 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |

**Sample RAG Requirements:**

- **LDAP Connection Configuration** (V2: Authentication)
  - Configure LDAP connection with bind credentials to ensure secure authentication....
- **User Attribute Synchronization** (V8: Data Protection)
  - Synchronize user attributes from LDAP to ensure accurate and up-to-date information....
- **Group Membership Mapping** (V4: Access Control)
  - Map group memberships from LDAP to Keycloak roles to ensure accurate authorization....

### KC-US-006: Client Registration

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Client Registration** (V2: Authentication)
  - Ensure client registration is secure and follows best practices to prevent unauthorized access....
- **Validate Client Configuration** (V5: Validation, Sanitization and Encoding)
  - Ensure that client configuration is validated to prevent misconfigured clients from causing security issues....

### KC-US-007: JWT Token Signing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Strong Token Signing Algorithm** (V2: Authentication)
  - Keycloak shall use a strong cryptographic algorithm for signing JWT tokens, such as RS256 or stronger....
- **Public Key Availability** (V2: Authentication)
  - Keycloak shall provide public keys via a JWKS endpoint for token validation....
- **Key Rotation Support** (V2: Authentication)
  - Keycloak shall support key rotation without service interruption....

### KC-US-008: Session Management

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Session Management: Session Visibility** (V3: Session Management)
  - The Keycloak admin console must display active user sessions for all applications....
- **Session Management: Session Termination** (V3: Session Management)
  - The Keycloak admin console must allow security administrators to terminate individual or global user sessions....
- **Session Management: Session Timeouts** (V3: Session Management)
  - The Keycloak admin console must allow security administrators to configure session timeouts for all applications....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| KC-US-002 | Implement Redirect URI Whitelisting. Configure the... | Redirect URI Scheme Restriction. Redirect URIs mus... | 0.652 |
| KC-US-003 | Token Introspection Endpoint. Implement a token in... | Token Revocation Propagation. Token revocation mus... | 0.607 |
| KC-US-004 | Backup Code Generation. Implement backup code gene... | Backup Code Secure Storage. MFA backup codes must ... | 0.706 |
| KC-US-007 | Key Rotation Support. Keycloak shall support key r... | Key Rotation Without Downtime. Key rotation must s... | 0.665 |
| KC-US-008 | Session Management: Session Timeouts. The Keycloak... | Session Timeout Configuration. Session idle timeou... | 0.619 |
| KC-US-008 | Session Management: Concurrent Session Limits. The... | Concurrent Session Limits. Administrators must be ... | 0.707 |

## Configuration

```yaml
match_threshold: 0.75
partial_threshold: 0.6
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/keycloak/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/keycloak/ground_truth.json
```
