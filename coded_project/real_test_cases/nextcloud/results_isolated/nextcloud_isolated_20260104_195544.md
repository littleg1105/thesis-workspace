# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2026-01-04 19:55:44
**Stories Evaluated:** 8

> **THESIS TARGET MET** - RAG shows significant improvement over baseline

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 0.00% | 3.23% | +3.23% | +100.0% |
| Recall | 0.00% | 3.70% | +3.70% | +100.0% |
| F1 Score | 0.00% | 3.45% | +3.45% | +100.0% |
| Hallucination Rate | 88.46% | 90.91% | +2.45% | - |

### Generation Summary

- **Baseline Requirements Generated:** 26
- **RAG Requirements Generated:** 33
- **Ground Truth Requirements:** 29

## Per-Story Results

### NC-US-001: File Sharing with Link

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 4 | 4 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 4 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Public Link Generation** (V2: Authentication)
  - Public links for file sharing must be generated securely to prevent unauthorized access....
- **Password Protection for Public Links** (V3: Session Management)
  - Public links must be password protected to prevent unauthorized access....
- **Link Expiration Date Control** (V4: Access Control)
  - The expiration date for public links must be controllable to prevent unauthorized access....

### NC-US-002: External Storage Integration

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 4 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Storage Backend Configuration** (V8: Data Protection)
  - Configure external storage backends (S3, SMB) securely to prevent unauthorized access....
- **Secure Credential Storage** (V2: Authentication)
  - Store connection credentials securely to prevent unauthorized access....
- **Secure File Upload and Download** (V8: Data Protection)
  - Implement secure file upload and download mechanisms to prevent unauthorized access....

### NC-US-003: Two-Factor Authentication

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 5 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Two-Factor Authentication Enforced** (V2: Authentication)
  - Enforce two-factor authentication for all users to strengthen account security....
- **Backup Codes Available for Recovery** (V2: Authentication)
  - Provide backup codes for users to recover their accounts in case of two-factor authentication issues....
- **Two-Factor Authentication Enforced for Specific Groups** (V4: Access Control)
  - Enforce two-factor authentication for specific groups to ensure secure access and prevent unauthorized access....

### NC-US-004: OAuth2 Provider for Apps

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 4 | 4 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 4 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **OAuth2 Client Registration** (V4: Access Control)
  - Register OAuth2 clients with valid redirect URIs to prevent unauthorized access....
- **Authorization Code Flow Security** (V2: Authentication)
  - Implement the authorization code flow securely to prevent token theft and unauthorized access....
- **Scope Request and Validation** (V4: Access Control)
  - Request and validate scopes for file access levels to prevent unauthorized access....

### NC-US-005: File Upload via WebDAV

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 4 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 1 | 3 | 3 | 25.00% | 25.00% | 25.00% |

**Sample RAG Requirements:**

- **Secure File Upload via WebDAV** (V2: Authentication)
  - Verify that file uploads via WebDAV are secure and do not expose sensitive data....
- **Confidentiality of File Uploads** (V6: Stored Cryptography)
  - Ensure that file uploads are properly encrypted and stored securely....
- **Quota Enforcement for File Uploads** (V8: Data Protection)
  - Verify that file uploads are properly quota-enforced to prevent excessive data storage....

### NC-US-006: User and Group Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 0 | 5 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure User Creation and Management** (V2: Authentication)
  - Ensure that user creation, disabling, and deletion are implemented securely to prevent unauthorized access....
- **Group Management and Authorization** (V4: Access Control)
  - Ensure that group creation, management, and assignment are implemented securely to prevent unauthorized access....
- **Secure Storage of User Data** (V8: Data Protection)
  - Ensure that user data is stored securely to prevent unauthorized access and maintain the integrity of user information....

### NC-US-007: File Preview Generation

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure File Preview Generation** (V4: Access Control)
  - Ensure file preview generation is implemented securely to prevent unauthorized access and data exposure....
- **File Permission Enforcement for Previews** (V4: Access Control)
  - Enforce file permissions to ensure that only authorized users can access and view file previews....
- **Secure Storage of File Previews** (V6: Stored Cryptography)
  - Store file previews securely to prevent unauthorized access and data exposure....

### NC-US-008: Server-Side Encryption

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 0 | 5 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Server-Side Encryption Key Generation** (V6: Stored Cryptography)
  - The encryption key generation process must ensure that keys are randomly generated and of sufficient length to prevent brute-force attacks....
- **Encryption Key Storage and Management** (V6: Stored Cryptography)
  - The encryption key storage and management process must ensure that keys are stored securely and can be recovered in case of loss or compromise....
- **Data Encryption at Rest** (V6: Stored Cryptography)
  - The data encryption process must ensure that all user files are encrypted before storage to prevent unauthorized access....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| NC-US-003 | Backup Codes Available for Recovery. Provide backu... | Backup Code Single Use. 2FA backup codes must be m... | 0.751 |
| NC-US-007 | File Permission Enforcement for Previews. Enforce ... | Preview Permission Check. Preview generation and a... | 0.734 |

## Configuration

```yaml
match_threshold: 0.8
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/nextcloud/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/nextcloud/ground_truth.json
```
