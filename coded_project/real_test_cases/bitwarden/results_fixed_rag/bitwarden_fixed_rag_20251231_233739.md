# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 23:37:39
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 12.90% | 14.29% | +1.38% | +10.7% |
| Recall | 26.67% | 8.70% | -17.97% | -67.4% |
| F1 Score | 17.39% | 10.81% | -6.58% | -37.8% |
| Hallucination Rate | 62.79% | 66.67% | +3.88% | - |

### Generation Summary

- **Baseline Requirements Generated:** 43
- **RAG Requirements Generated:** 18
- **Ground Truth Requirements:** 27

## Per-Story Results

### BW-US-001: User Registration and Account Creation

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Master Password Handling During Registration** (V6: Stored Cryptography)
  - The system must derive the master password using PBKDF2-SHA256 with 600,000 iterations to generate the encryption key for the vault, ensuring zero-knowledge architecture is maintained....
- **Email Verification Process** (V2: Authentication)
  - The system must send a verification email with a time-limited token that expires after 24 hours to prevent account hijacking during registration....
- **Vault Encryption Initialization** (V6: Stored Cryptography)
  - The system must initialize a new vault with AES-256-CBC encryption using a randomly generated key that is never stored on the server....

### BW-US-002: Vault Unlock with Master Password

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 1 | 3 | 2 | 25.00% | 33.33% | 28.57% |
| RAG | 5 | 1 | 4 | 3 | 20.00% | 25.00% | 22.22% |

**Sample RAG Requirements:**

- **Master Password Derivation with PBKDF2** (V6: Stored Cryptography)
  - The master password must be used to derive the vault decryption key using PBKDF2-SHA256 with exactly 600,000 iterations as specified in the project security profile....
- **Client-Side Vault Decryption** (V8: Data Protection)
  - All vault decryption must occur client-side; the server must never have access to plaintext vault data or decryption keys....
- **Failed Authentication Attempt Tracking** (V2: Authentication)
  - Failed master password attempts must be tracked with a maximum of 5 attempts before account lockout, with a 15-minute cooldown period....

### BW-US-003: Biometric Unlock Setup

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 0 | 4 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 2 | 1 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Biometric Key Storage on Device** (V6: Stored Cryptography)
  - Biometric keys must be stored using platform-specific secure storage mechanisms to prevent unauthorized access....
- **Biometric Authentication Without Network Access** (V9: Communication)
  - Biometric unlock must function without requiring network connectivity to verify the biometric key....
- **Biometric Key Deletion on Disable** (V6: Stored Cryptography)
  - When biometric unlock is disabled, the biometric key must be securely deleted from device storage....

### BW-US-004: Two-Factor Authentication Setup

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 0 | 2 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 0 | 0 | 0 | 4 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**


### BW-US-005: Credential Storage and Retrieval

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 1 | 3 | 1 | 25.00% | 50.00% | 33.33% |
| RAG | 4 | 1 | 3 | 2 | 25.00% | 33.33% | 28.57% |

**Sample RAG Requirements:**

- **Client-Side Encryption for Vault Items** (V6: Stored Cryptography)
  - All vault items (passwords, notes, card details) must be encrypted using AES-256-CBC before being transmitted to the server and stored in the database, with decryption occurring exclusively on the cli...
- **Master Password Key Derivation** (V6: Stored Cryptography)
  - Master passwords must be processed using PBKDF2-SHA256 with 600,000 iterations to derive the encryption key for vault items....
- **Custom Field Encryption** (V6: Stored Cryptography)
  - Custom fields added to vault items must be encrypted using the same AES-256-CBC encryption as other vault items, with client-side encryption and decryption....

### BW-US-006: File Attachment Upload

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 6 | 0 | 4 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 0 | 0 | 0 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**


### BW-US-007: Organization Vault Sharing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 0 | 4 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 0 | 0 | 0 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**


### BW-US-008: API Token Authentication

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 7 | 2 | 4 | 0 | 33.33% | 100.00% | 50.00% |
| RAG | 0 | 0 | 0 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**


## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| BW-US-001 | Master Password Handling During Registration. The ... | Key Derivation Security. Master password must be p... | 0.741 |
| BW-US-001 | Vault Encryption Initialization. The system must i... | Secure Vault Initialization. New vault must be ini... | 0.838 |
| BW-US-003 | Biometric Key Storage on Device. Biometric keys mu... | Biometric Key OS-Level Protection. Biometric unloc... | 0.758 |
| BW-US-003 | Biometric Key Isolation from Other Applications. B... | Biometric Key Scope Restriction. Biometric keys mu... | 0.720 |

## Configuration

```yaml
match_threshold: 0.85
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/ground_truth.json
```
