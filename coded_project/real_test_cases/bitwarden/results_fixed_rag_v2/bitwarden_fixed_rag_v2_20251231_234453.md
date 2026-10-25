# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 23:44:53
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 13.79% | 14.63% | +0.84% | +6.1% |
| Recall | 26.67% | 30.00% | +3.33% | +12.5% |
| F1 Score | 18.18% | 19.67% | +1.49% | +8.2% |
| Hallucination Rate | 60.98% | 72.92% | +11.94% | - |

### Generation Summary

- **Baseline Requirements Generated:** 41
- **RAG Requirements Generated:** 48
- **Ground Truth Requirements:** 27

## Per-Story Results

### BW-US-001: User Registration and Account Creation

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 6 | 0 | 4 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Master Password Handling During Registration** (V6: Stored Cryptography)
  - Master password must be processed using PBKDF2-SHA256 with 600,000 iterations to derive the encryption key, ensuring resistance to brute-force attacks....
- **Email Verification with Secure Token Generation** (V2: Authentication)
  - Email verification tokens must be generated using a cryptographically secure random number generator with a minimum entropy of 128 bits and expire after 24 hours....
- **Password Hint Storage with Encryption** (V8: Data Protection)
  - Password hints must be encrypted using AES-256-GCM with a unique per-user key derived from the master password, ensuring hints are never stored in plaintext....

### BW-US-002: Vault Unlock with Master Password

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 1 | 3 | 2 | 25.00% | 33.33% | 28.57% |
| RAG | 6 | 1 | 5 | 3 | 16.67% | 25.00% | 20.00% |

**Sample RAG Requirements:**

- **Master Password Derivation with PBKDF2-SHA256** (V6: Stored Cryptography)
  - The master password must be used to derive a key using PBKDF2-SHA256 with a minimum of 600,000 iterations to ensure sufficient computational cost against brute-force attacks....
- **Client-Side Vault Decryption** (V8: Data Protection)
  - All vault decryption must occur client-side using the derived key from the master password, ensuring the server never has access to plaintext vault data....
- **Failed Authentication Attempt Tracking** (V2: Authentication)
  - Failed master password attempts must be tracked with rate limiting to prevent brute-force attacks, with a maximum of 5 attempts per 5 minutes per user account....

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
  - Biometric keys must be derived using a strong key derivation function with sufficient iterations....
- **Biometric Authentication Without Network Access** (V3: Session Management)
  - Biometric authentication must function without requiring network connectivity to verify the user's identity....

### BW-US-004: Two-Factor Authentication Setup

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 6 | 0 | 4 | 2 | 0.00% | 0.00% | 0.00% |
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
  - All vault items (passwords, notes, card details) must be encrypted using AES-256-CBC with authenticated encryption before being sent to the server for storage....
- **Master Key Derivation with PBKDF2** (V6: Stored Cryptography)
  - Master password must be used to derive encryption keys via PBKDF2-SHA256 with 600,000 iterations and a unique salt per user....
- **Secure Storage of Vault Encryption Keys** (V6: Stored Cryptography)
  - Vault encryption keys must be stored in a secure, platform-specific key store (Keychain, DPAPI, Keystore) on the client device....

### BW-US-006: File Attachment Upload

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 0 | 3 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 6 | 1 | 4 | 1 | 20.00% | 50.00% | 28.57% |

**Sample RAG Requirements:**

- **File Encryption Before Upload** (V6: Stored Cryptography)
  - All file attachments must be encrypted using AES-256-CBC with a unique key per file before being uploaded to the server....
- **File Size Limit Enforcement** (V12: Files and Resources)
  - The system must enforce a maximum file size limit of 10MB per attachment to prevent resource exhaustion attacks....
- **Secure Key Storage for File Encryption** (V6: Stored Cryptography)
  - File encryption keys must be stored encrypted using the user's master key derived via PBKDF2-SHA256 (600,000 iterations) and RSA-2048 asymmetric encryption....

### BW-US-007: Organization Vault Sharing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 1 | 2 | 0 | 33.33% | 100.00% | 50.00% |
| RAG | 6 | 1 | 5 | 2 | 16.67% | 33.33% | 22.22% |

**Sample RAG Requirements:**

- **Secure Collection Key Exchange** (V6: Stored Cryptography)
  - When sharing a collection within an organization, the encryption keys must be securely exchanged using a zero-knowledge mechanism to prevent server-side exposure of plaintext keys....
- **Role-Based Access Control for Collections** (V4: Access Control)
  - Collection access must be enforced based on the user's role within the organization, with permissions validated at the time of access....
- **Secure Key Derivation for Collection Encryption** (V6: Stored Cryptography)
  - Collection encryption keys must be derived using PBKDF2-SHA256 with a minimum of 600,000 iterations to resist brute-force attacks....

### BW-US-008: API Token Authentication

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 1 | 2 | 0 | 33.33% | 100.00% | 50.00% |
| RAG | 6 | 2 | 3 | 0 | 40.00% | 100.00% | 57.14% |

**Sample RAG Requirements:**

- **API Token Generation with Secure Randomness** (V6: Stored Cryptography)
  - API tokens must be generated using a cryptographically secure random number generator with a minimum entropy of 128 bits to prevent predictability....
- **API Token Expiration Configuration** (V3: Session Management)
  - API tokens must support configurable expiration times with a minimum default of 1 hour and maximum of 30 days....
- **API Token Revocation Mechanism** (V3: Session Management)
  - API tokens must be revocable via an immediate invalidation mechanism with no delay in token deactivation....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| BW-US-001 | Secure Master Password Handling During Registratio... | Key Derivation Security. Master password must be p... | 0.802 |
| BW-US-001 | Secure Account Creation with Zero-Knowledge Vault ... | Secure Vault Initialization. New vault must be ini... | 0.770 |
| BW-US-003 | Biometric Key Storage Security. Biometric keys mus... | Biometric Key OS-Level Protection. Biometric unloc... | 0.744 |
| BW-US-004 | TOTP Secret Generation and Storage. TOTP secrets m... | TOTP Seed Secure Storage. TOTP authenticator seeds... | 0.722 |
| BW-US-004 | Backup Code Generation and Storage. Backup codes m... | Backup Code Single-Use Enforcement. Recovery/backu... | 0.734 |
| BW-US-006 | File Type Validation. The system must validate fil... | File Type Validation. Uploaded file types must be ... | 0.738 |
| BW-US-008 | API Token Rate Limiting. API token authentication ... | API Rate Limiting. API endpoints must enforce rate... | 0.829 |

## Configuration

```yaml
match_threshold: 0.85
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/ground_truth.json
```
