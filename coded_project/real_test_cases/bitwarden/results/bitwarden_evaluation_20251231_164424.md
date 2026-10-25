# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 16:44:24
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 38.46% | 25.00% | -13.46% | -35.0% |
| Recall | 27.78% | 20.00% | -7.78% | -28.0% |
| F1 Score | 32.26% | 22.22% | -10.04% | -31.1% |
| Hallucination Rate | 36.36% | 52.17% | +15.81% | - |

### Generation Summary

- **Baseline Requirements Generated:** 22
- **RAG Requirements Generated:** 23
- **Ground Truth Requirements:** 27

## Per-Story Results

### BW-US-001: User Registration and Account Creation

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 1 | 2 | 50.00% | 33.33% | 40.00% |
| RAG | 3 | 1 | 1 | 2 | 50.00% | 33.33% | 40.00% |

**Sample RAG Requirements:**

- **Secure Email and Master Password Storage** (V2: Authentication)
  - Store user-provided email and master password securely, using a secure hash function (e.g., Argon2) with sufficient computational overhead....
- **Email Verification and Account Creation** (V3: Session Management)
  - Implement email verification for new accounts to prevent account takeover and ensure the user has access to their account....
- **Vault Encryption and Key Derivation** (V6: Stored Cryptography)
  - Encrypt the user's vault using AES-256-CBC with a randomly generated key, derived from the master password using PBKDF2-SHA256....

### BW-US-002: Vault Unlock with Master Password

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 1 | 2 | 50.00% | 33.33% | 40.00% |
| RAG | 3 | 1 | 1 | 2 | 50.00% | 33.33% | 40.00% |

**Sample RAG Requirements:**

- **Master Password Storage and Derivation** (V6: Stored Cryptography)
  - Store master passwords securely using a key derivation function (KDF) to prevent plaintext storage....
- **Vault Decryption and Client-Side Encryption** (V6: Stored Cryptography)
  - Implement client-side encryption to decrypt vault items using the derived decryption key....
- **Failed Attempt Tracking and Rate Limiting** (V2: Authentication)
  - Track failed master password attempts and implement rate limiting to prevent brute-force attacks....

### BW-US-003: Biometric Unlock Setup

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Biometric Unlock Data Protection** (V8: Data Protection)
  - Ensure biometric data (fingerprint/face) is stored securely on the device, encrypted with AES-256-CBC....
- **Biometric Unlock Authentication** (V2: Authentication)
  - Verify the user's identity using a secure authentication mechanism (e.g., master password) before enabling biometric unlock....
- **Biometric Unlock Session Management** (V3: Session Management)
  - Manage biometric unlock sessions securely to prevent session hijacking or replay attacks....

### BW-US-004: Two-Factor Authentication Setup

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 4 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Two-Factor Authentication Setup - TOTP Authenticator Registration** (V2: Authentication)
  - The system shall allow users to register and manage TOTP authenticators for two-factor authentication....
- **Two-Factor Authentication Setup - WebAuthn/FIDO2 Device Registration** (V2: Authentication)
  - The system shall allow users to register and manage WebAuthn/FIDO2 devices for two-factor authentication....
- **Two-Factor Authentication Setup - Backup Code Generation** (V2: Authentication)
  - The system shall generate and provide backup codes for users to use in case they lose access to their TOTP authenticators or WebAuthn/FIDO2 devices....

### BW-US-005: Credential Storage and Retrieval

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Credential Storage** (V6: Stored Cryptography)
  - Store credentials in an encrypted manner to prevent unauthorized access....
- **Client-Side Decryption** (V6: Stored Cryptography)
  - Ensure that decryption happens client-side only to prevent unauthorized access to stored credentials....
- **Custom Field Security** (V6: Stored Cryptography)
  - Ensure that custom fields added to stored credentials are encrypted and secure....

### BW-US-006: File Attachment Upload

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **File Attachment Encryption** (V6: Stored Cryptography)
  - Files uploaded to vault items must be encrypted before storage....
- **File Size Limit Enforcement** (V5: Validation, Sanitization and Encoding)
  - The system must enforce file size limits to prevent excessive data storage....

### BW-US-007: Organization Vault Sharing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 2 | 0 | 1 | 100.00% | 66.67% | 80.00% |
| RAG | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Collection Sharing** (V4: Access Control)
  - Implement secure sharing of credentials through collections, ensuring only authorized team members can access shared items....
- **Revocation of Shared Access** (V4: Access Control)
  - Implement a mechanism to revoke access to shared credentials in case of team member changes or security breaches....

### BW-US-008: API Token Authentication

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 1 | 1 | 2 | 50.00% | 33.33% | 40.00% |
| RAG | 3 | 2 | 0 | 0 | 100.00% | 100.00% | 100.00% |

**Sample RAG Requirements:**

- **API Token Authentication - Secure Generation and Storage** (V2: Authentication)
  - API tokens must be generated securely, stored encrypted, and protected from unauthorized access....
- **API Token Authentication - Expiration and Revocation** (V2: Authentication)
  - API tokens must have configurable expiration dates and be revocable to prevent unauthorized access....
- **API Token Authentication - Rate Limiting and Throttling** (V9: Communication)
  - API tokens must be rate-limited to prevent brute-force attacks and excessive usage....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| BW-US-001 | Email Verification and Account Creation. Implement... | Email Verification Required. Account activation mu... | 0.727 |
| BW-US-002 | Failed Attempt Tracking and Rate Limiting. Track f... | Failed Unlock Attempt Throttling. Repeated failed ... | 0.724 |
| BW-US-003 | Biometric Unlock Data Protection. Ensure biometric... | Biometric Key OS-Level Protection. Biometric unloc... | 0.679 |
| BW-US-003 | Biometric Unlock Authentication. Verify the user's... | Master Password Fallback Requirement. Biometric un... | 0.648 |
| BW-US-006 | File Attachment Encryption. Files uploaded to vaul... | File Attachment Individual Encryption. Each file a... | 0.685 |
| BW-US-007 | Secure Collection Sharing. Implement secure sharin... | Role-Based Collection Access Control. Collection a... | 0.717 |
| BW-US-008 | API Token Authentication - Expiration and Revocati... | Token Scope Restriction. API tokens must be scopab... | 0.622 |

## Configuration

```yaml
match_threshold: 0.75
partial_threshold: 0.6
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/ground_truth.json
```
