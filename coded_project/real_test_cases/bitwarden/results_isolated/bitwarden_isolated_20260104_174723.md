# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2026-01-04 17:47:23
**Stories Evaluated:** 8

> **THESIS TARGET MET** - RAG shows significant improvement over baseline

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 0.00% | 16.67% | +16.67% | +100.0% |
| Recall | 0.00% | 21.74% | +21.74% | +100.0% |
| F1 Score | 0.00% | 18.87% | +18.87% | +100.0% |
| Hallucination Rate | 73.91% | 73.53% | -0.38% | - |

### Generation Summary

- **Baseline Requirements Generated:** 23
- **RAG Requirements Generated:** 34
- **Ground Truth Requirements:** 27

## Per-Story Results

### BW-US-001: User Registration and Account Creation

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Master Password Storage** (V2: Authentication)
  - Store master password securely using PBKDF2-SHA256 with a minimum of 600,000 iterations....
- **Email Verification** (V2: Authentication)
  - Send an email verification request to the user's registered email address after account creation....
- **Vault Encryption** (V6: Stored Cryptography)
  - Encrypt the user's vault with AES-256-CBC encryption....

### BW-US-002: Vault Unlock with Master Password

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 4 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 1 | 4 | 3 | 20.00% | 25.00% | 22.22% |

**Sample RAG Requirements:**

- **Master Password Derivation using PBKDF2-SHA256** (V6: Stored Cryptography)
  - The master password must be derived using PBKDF2-SHA256 with a minimum of 600,000 iterations to ensure secure key derivation....
- **Vault Decryption using Derived Key** (V6: Stored Cryptography)
  - The vault must be decrypted using the derived key to ensure secure access to stored credentials....
- **Failed Attempt Tracking for Master Password** (V2: Authentication)
  - The system must track failed master password attempts to detect and prevent brute-force attacks....

### BW-US-003: Biometric Unlock Setup

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 1 | 3 | 2 | 25.00% | 33.33% | 28.57% |

**Sample RAG Requirements:**

- **Biometric Unlock Storage** (V8: Data Protection)
  - The biometric key must be securely stored on the device using platform-specific secure storage (Keychain/DPAPI/Keystore)....
- **Biometric Unlock Authentication** (V2: Authentication)
  - The biometric unlock mechanism must authenticate the user using a secure authentication protocol (e.g., FIDO2)....
- **Biometric Unlock Session Management** (V3: Session Management)
  - The biometric unlock mechanism must manage sessions securely, ensuring that the user remains authenticated even after a period of inactivity....

### BW-US-004: Two-Factor Authentication Setup

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 4 | 4 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 4 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Two-Factor Authentication Setup - TOTP Authenticator** (V2: Authentication)
  - The system shall allow users to enable TOTP authenticators for additional security....
- **Two-Factor Authentication Setup - WebAuthn/FIDO2 Devices** (V2: Authentication)
  - The system shall allow users to register WebAuthn/FIDO2 devices for additional security....
- **Two-Factor Authentication Setup - Backup Codes** (V2: Authentication)
  - The system shall provide users with backup codes for emergency access....

### BW-US-005: Credential Storage and Retrieval

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Credential Storage** (V8: Data Protection)
  - Store credentials in a secure manner, ensuring that sensitive data is encrypted and protected from unauthorized access....
- **Client-Side Decryption** (V8: Data Protection)
  - Ensure that decryption of stored credentials occurs solely on the client-side, preventing unauthorized access to sensitive data....
- **Custom Field Support** (V8: Data Protection)
  - Implement custom field support for storing additional information about credentials, ensuring that this data is also encrypted and protected....

### BW-US-006: File Attachment Upload

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **File Attachment Encryption** (V6: Stored Cryptography)
  - Files uploaded to vault items must be encrypted using AES-256-CBC with authenticated mode (GCM/CBC-HMAC) before storage....
- **File Size Limit Enforcement** (V5: Validation, Sanitization and Encoding)
  - The system must enforce file size limits to prevent excessive data storage and potential security risks....
- **File Download and Decryption** (V6: Stored Cryptography)
  - Files must be decrypted before download to ensure secure transmission and prevent unauthorized access....

### BW-US-007: Organization Vault Sharing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 1 | 3 | 1 | 25.00% | 50.00% | 33.33% |

**Sample RAG Requirements:**

- **Secure Collection Sharing** (V4: Access Control)
  - When sharing credentials through collections, ensure that encryption keys are shared securely and access can be revoked....
- **Role-Based Access Control for Collections** (V4: Access Control)
  - Implement role-based access control to ensure that only authorized team members can access shared collections....
- **Secure Key Exchange for Collection Sharing** (V6: Stored Cryptography)
  - Implement secure key exchange mechanisms to ensure that encryption keys are shared securely and only with authorized team members....

### BW-US-008: API Token Authentication

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 0 | 0 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 2 | 2 | 1 | 50.00% | 66.67% | 57.14% |

**Sample RAG Requirements:**

- **API Token Generation Securely** (V6: Stored Cryptography)
  - Generate API tokens securely using a cryptographically strong random number generator....
- **Token Expiration and Revocation** (V3: Session Management)
  - Implement token expiration with configurable time-to-live (TTL) and revocation mechanisms to prevent unauthorized access....
- **Rate Limiting for API Tokens** (V9: Communication)
  - Implement rate limiting for API tokens to prevent brute-force attacks and excessive usage....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| BW-US-001 | Master Password Storage. Store master password sec... | Key Derivation Security. Master password must be p... | 0.755 |
| BW-US-001 | Email Verification. Send an email verification req... | Email Verification Required. Account activation mu... | 0.703 |
| BW-US-006 | File Attachment Encryption. Files uploaded to vaul... | File Attachment Individual Encryption. Each file a... | 0.723 |
| BW-US-007 | Secure Key Exchange for Collection Sharing. Implem... | Secure Key Exchange for Sharing. Shared item encry... | 0.732 |

## Configuration

```yaml
match_threshold: 0.8
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/ground_truth.json
```
