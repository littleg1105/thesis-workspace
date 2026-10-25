# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2026-01-01 00:21:42
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 18.92% | 20.93% | +2.01% | +10.6% |
| Recall | 33.33% | 40.91% | +7.58% | +22.7% |
| F1 Score | 24.14% | 27.69% | +3.55% | +14.7% |
| Hallucination Rate | 69.77% | 70.83% | +1.07% | - |

### Generation Summary

- **Baseline Requirements Generated:** 43
- **RAG Requirements Generated:** 48
- **Ground Truth Requirements:** 27

## Per-Story Results

### BW-US-001: User Registration and Account Creation

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 6 | 3 | 3 | 1 | 50.00% | 75.00% | 60.00% |

**Sample RAG Requirements:**

- **Secure Master Password Handling During Registration** (V6: Stored Cryptography)
  - Master password must be processed using PBKDF2-SHA256 with 600,000 iterations to derive the encryption key, ensuring resistance to brute-force attacks....
- **Email Verification with Secure Token Generation** (V2: Authentication)
  - Email verification tokens must be generated using a cryptographically secure random number generator, with a minimum length of 128 bits and a 15-minute expiration window....
- **Password Strength Enforcement During Registration** (V2: Authentication)
  - Master password must meet minimum strength requirements: at least 12 characters, including at least one uppercase letter, one lowercase letter, one digit, and one special character....

### BW-US-002: Vault Unlock with Master Password

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 1 | 4 | 3 | 20.00% | 25.00% | 22.22% |
| RAG | 6 | 1 | 5 | 3 | 16.67% | 25.00% | 20.00% |

**Sample RAG Requirements:**

- **Master Password Derivation with PBKDF2-SHA256** (V6: Stored Cryptography)
  - The master password must be processed using PBKDF2-SHA256 with a minimum of 600,000 iterations to derive the encryption key for vault decryption....
- **Client-Side Vault Decryption** (V8: Data Protection)
  - All vault decryption must occur exclusively on the client device; the server must never have access to plaintext vault data or decryption keys....
- **Failed Authentication Attempt Tracking** (V2: Authentication)
  - Failed master password attempts must be tracked with rate limiting to prevent brute-force attacks, with a maximum of 5 failed attempts per 15 minutes per user account....

### BW-US-003: Biometric Unlock Setup

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 0 | 4 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 6 | 0 | 5 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Biometric Key Storage Security** (V6: Stored Cryptography)
  - Biometric keys must be stored using platform-specific secure storage mechanisms to prevent unauthorized access....
- **Biometric Key Derivation** (V6: Stored Cryptography)
  - Biometric keys must be derived using a strong key derivation function with sufficient iterations to resist brute-force attacks....
- **Biometric Authentication Without Network Access** (V9: Communication)
  - Biometric authentication must function without requiring network connectivity to prevent denial-of-service attacks and ensure usability....

### BW-US-004: Two-Factor Authentication Setup

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 6 | 0 | 5 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 6 | 0 | 4 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **TOTP Secret Generation and Storage** (V6: Stored Cryptography)
  - TOTP secrets must be generated using a cryptographically secure random number generator and stored securely in the database with encryption at rest....
- **WebAuthn/FIDO2 Device Registration Security** (V2: Authentication)
  - WebAuthn/FIDO2 device registration must enforce strict attestation and binding to the user's account, with cryptographic verification of the device's public key....
- **Backup Code Generation and Storage** (V6: Stored Cryptography)
  - Backup codes must be generated using a cryptographically secure random number generator, stored encrypted at rest, and invalidated after use....

### BW-US-005: Credential Storage and Retrieval

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 1 | 3 | 1 | 25.00% | 50.00% | 33.33% |
| RAG | 6 | 1 | 5 | 2 | 16.67% | 33.33% | 22.22% |

**Sample RAG Requirements:**

- **Client-Side Encryption for Vault Items** (V6: Stored Cryptography)
  - All vault items (passwords, notes, card details) must be encrypted using AES-256-CBC with authenticated encryption before being transmitted to the server....
- **Master Key Derivation with PBKDF2** (V6: Stored Cryptography)
  - Master password must be used to derive encryption keys via PBKDF2-SHA256 with 600,000 iterations....
- **Secure Storage of Vault Encryption Keys** (V6: Stored Cryptography)
  - Vault encryption keys must be stored in secure memory and never persisted to disk or transmitted over unencrypted channels....

### BW-US-006: File Attachment Upload

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 1 | 4 | 2 | 20.00% | 33.33% | 25.00% |
| RAG | 6 | 1 | 4 | 1 | 20.00% | 50.00% | 28.57% |

**Sample RAG Requirements:**

- **File Encryption Before Upload** (V6: Stored Cryptography)
  - All file attachments must be encrypted using AES-256-CBC with a unique key per file before being sent to the server....
- **File Size Limit Enforcement** (V12: Files and Resources)
  - File uploads must be restricted to a maximum size of 10MB per file to prevent resource exhaustion attacks....
- **Unique Key Derivation for File Encryption** (V6: Stored Cryptography)
  - Each file's encryption key must be derived using PBKDF2-SHA256 with 600,000 iterations from a secure random salt....

### BW-US-007: Organization Vault Sharing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 6 | 1 | 3 | 0 | 25.00% | 100.00% | 40.00% |
| RAG | 6 | 1 | 5 | 2 | 16.67% | 33.33% | 22.22% |

**Sample RAG Requirements:**

- **Secure Collection Key Exchange** (V6: Stored Cryptography)
  - When sharing a collection within an organization, the encryption keys must be securely exchanged using a zero-knowledge mechanism to prevent server-side exposure of plaintext keys....
- **Role-Based Access Control for Collections** (V4: Access Control)
  - Collection access must be enforced using the organization's role-based access control (RBAC) model with strict permission checks at every access point....
- **Secure Key Derivation for Collection Encryption** (V6: Stored Cryptography)
  - Collection encryption keys must be derived using PBKDF2-SHA256 with a minimum of 600,000 iterations to resist brute-force attacks....

### BW-US-008: API Token Authentication

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 6 | 3 | 3 | 0 | 50.00% | 100.00% | 66.67% |
| RAG | 6 | 2 | 3 | 0 | 40.00% | 100.00% | 57.14% |

**Sample RAG Requirements:**

- **API Token Generation with Secure Randomness** (V6: Stored Cryptography)
  - API tokens must be generated using a cryptographically secure random number generator with a minimum entropy of 128 bits to prevent predictability and brute-force attacks....
- **Token Expiration Configuration with Minimum Duration** (V3: Session Management)
  - API tokens must support configurable expiration times with a minimum duration of 1 hour and a maximum duration of 30 days to balance usability and security....
- **Token Revocation with Immediate Effect** (V3: Session Management)
  - API tokens must be revocable at any time, with revocation taking effect immediately upon request to prevent continued unauthorized access....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| BW-US-003 | Biometric Key Storage Security. Biometric keys mus... | Biometric Key OS-Level Protection. Biometric unloc... | 0.744 |
| BW-US-004 | TOTP Secret Generation and Storage. TOTP secrets m... | TOTP Seed Secure Storage. TOTP authenticator seeds... | 0.722 |
| BW-US-004 | Backup Code Generation and Storage. Backup codes m... | Backup Code Single-Use Enforcement. Recovery/backu... | 0.734 |
| BW-US-006 | File Type Validation. Only allowed file types (e.g... | File Type Validation. Uploaded file types must be ... | 0.796 |
| BW-US-008 | Rate Limiting for API Token Authentication. API to... | API Rate Limiting. API endpoints must enforce rate... | 0.777 |

## Configuration

```yaml
match_threshold: 0.8
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/ground_truth.json
```
