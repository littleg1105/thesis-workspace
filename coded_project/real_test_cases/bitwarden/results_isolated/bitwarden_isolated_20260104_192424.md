# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2026-01-04 19:24:24
**Stories Evaluated:** 8

> **THESIS TARGET MET** - RAG shows significant improvement over baseline

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 0.00% | 4.00% | +4.00% | +100.0% |
| Recall | 0.00% | 4.76% | +4.76% | +100.0% |
| F1 Score | 0.00% | 4.35% | +4.35% | +100.0% |
| Hallucination Rate | 75.00% | 77.42% | +2.42% | - |

### Generation Summary

- **Baseline Requirements Generated:** 24
- **RAG Requirements Generated:** 31
- **Ground Truth Requirements:** 27

## Per-Story Results

### BW-US-001: User Registration and Account Creation

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Master Password Derivation** (V5: Validation, Sanitization and Encoding)
  - Derive master key using PBKDF2-SHA256 with minimum 600,000 iterations....
- **Email Verification** (V3: Session Management)
  - Send email verification to the user's registered email address....
- **Vault Encryption** (V6: Stored Cryptography)
  - Encrypt the user's vault using AES-256-CBC with authenticated mode (GCM/CBC-HMAC)....

### BW-US-002: Vault Unlock with Master Password

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Master Password Derivation** (V6: Stored Cryptography)
  - Derive a vault decryption key from the user's master password using PBKDF2-SHA256 with at least 600,000 iterations....
- **Vault Decryption** (V6: Stored Cryptography)
  - Decrypt vault items client-side using the derived decryption key and AES-256-CBC encryption....
- **Failed Attempt Tracking** (V7: Error Handling and Logging)
  - Track and log failed master password attempts to detect potential brute-force attacks....

### BW-US-003: Biometric Unlock Setup

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 1 | 3 | 2 | 25.00% | 33.33% | 28.57% |

**Sample RAG Requirements:**

- **Biometric Unlock Storage Security** (V8: Data Protection)
  - The biometric key must be securely stored on the device using platform-specific secure storage (Keychain/DPAPI/Keystore)....
- **Biometric Unlock Authentication** (V2: Authentication)
  - The biometric unlock mechanism must authenticate the user's identity using a secure authentication protocol (e.g., OAuth2)....
- **Biometric Unlock Data Encryption** (V6: Stored Cryptography)
  - The biometric unlock mechanism must encrypt all data accessed through the interface using AES-256 encryption with authenticated mode (GCM/CBC-HMAC)....

### BW-US-004: Two-Factor Authentication Setup

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 4 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 4 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Two-Factor Authentication Setup - TOTP Authenticator** (V2: Authentication)
  - The system shall allow users to enable TOTP authenticators for additional security....
- **Two-Factor Authentication Setup - WebAuthn/FIDO2 Devices** (V2: Authentication)
  - The system shall allow users to register WebAuthn/FIDO2 devices for additional security....
- **Two-Factor Authentication Setup - Backup Codes** (V2: Authentication)
  - The system shall provide users with backup codes in case they lose access to their authenticators....

### BW-US-005: Credential Storage and Retrieval

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 0 | 3 | 1 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Credential Storage** (V6: Stored Cryptography)
  - Store credentials securely in the vault using AES-256 encryption with authenticated mode (GCM/CBC-HMAC)...
- **Custom Field Support** (V5: Validation, Sanitization and Encoding)
  - Allow users to add custom fields for storing additional information about their credentials...
- **Folder Organization** (V8: Data Protection)
  - Allow users to organize their credentials into folders for easier management and retrieval...

### BW-US-006: File Attachment Upload

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **File Attachment Encryption** (V6: Stored Cryptography)
  - Files uploaded to vault items must be encrypted using AES-256-CBC with authenticated mode (GCM/CBC-HMAC) before storage....
- **Unique File Encryption Keys** (V6: Stored Cryptography)
  - Each file uploaded to a vault item must have a unique encryption key generated using PBKDF2-SHA256 with minimum 600,000 iterations....
- **File Size Limits** (V9: Communication)
  - File size limits must be enforced to prevent excessive file uploads and potential denial-of-service attacks....

### BW-US-007: Organization Vault Sharing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 0 | 4 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Collection Sharing** (V4: Access Control)
  - When sharing credentials through collections, ensure that encryption keys are shared securely and access can be revoked....
- **Role-Based Access Control for Collections** (V4: Access Control)
  - Ensure that collection access is role-based, allowing administrators to control who can view or edit shared credentials....
- **Secure Item Storage and Retrieval** (V6: Stored Cryptography)
  - Ensure that stored credentials are encrypted using AES-256-CBC and securely retrieved using authenticated encryption....

### BW-US-008: API Token Authentication

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 0 | 0 | 0 | 3 | 0.00% | 0.00% | 0.00% |

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| BW-US-001 | Master Password Derivation. Derive master key usin... | Key Derivation Security. Master password must be p... | 0.736 |
| BW-US-002 | Vault Decryption. Decrypt vault items client-side ... | Client-Side Decryption Only. Vault decryption must... | 0.796 |
| BW-US-005 | Secure Credential Storage. Store credentials secur... | End-to-End Encryption for Vault Items. All vault i... | 0.718 |
| BW-US-005 | Secure Storage of Items. Store items securely in t... | Cryptographic Authentication of Ciphertext. All en... | 0.721 |
| BW-US-006 | File Attachment Encryption. Files uploaded to vaul... | File Attachment Individual Encryption. Each file a... | 0.723 |
| BW-US-007 | Role-Based Access Control for Collections. Ensure ... | Role-Based Collection Access Control. Collection a... | 0.746 |

## Configuration

```yaml
match_threshold: 0.8
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/ground_truth.json
```
