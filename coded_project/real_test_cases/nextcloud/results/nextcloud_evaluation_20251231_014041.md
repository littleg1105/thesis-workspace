# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 01:40:41
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 5.88% | 0.00% | -5.88% | -100.0% |
| Recall | 4.55% | 0.00% | -4.55% | -100.0% |
| F1 Score | 5.13% | 0.00% | -5.13% | -100.0% |
| Hallucination Rate | 66.67% | 86.36% | +19.70% | - |

### Generation Summary

- **Baseline Requirements Generated:** 24
- **RAG Requirements Generated:** 22
- **Ground Truth Requirements:** 29

## Per-Story Results

### NC-US-001: File Sharing with Link

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 4 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 4 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Public Link Generation** (V4: Access Control)
  - The system shall generate public links for files and folders that can be shared with external collaborators....
- **Link Expiration Date** (V4: Access Control)
  - The system shall allow setting an expiration date for public links to ensure temporary access only....
- **Download/View Permissions** (V4: Access Control)
  - The system shall allow controlling download and view permissions for shared files....

### NC-US-002: External Storage Integration

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Storage Credentials Storage** (V2: Authentication)
  - Store connection credentials securely to prevent unauthorized access....
- **Validate External Storage Connections** (V5: Validation, Sanitization and Encoding)
  - Verify the integrity and authenticity of external storage connections to prevent man-in-the-middle attacks....
- **Limit Access to External Storage** (V4: Access Control)
  - Implement access controls and permissions to restrict unauthorized access to external storage....

### NC-US-003: Two-Factor Authentication

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 1 | 1 | 3 | 50.00% | 25.00% | 33.33% |
| RAG | 2 | 0 | 2 | 4 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Enforce Two-Factor Authentication for All Users** (V2: Authentication)
  - Implement two-factor authentication (2FA) for all users to strengthen account security....
- **Validate User Input for 2FA Enrollment** (V5: Validation, Sanitization and Encoding)
  - Implement input validation and sanitization for 2FA enrollment to prevent attacks....

### NC-US-004: OAuth2 Provider for Apps

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **OAuth2 Client Registration Validation** (V2: Authentication)
  - Validate OAuth2 client registrations to prevent unauthorized clients from accessing user data....
- **Authorization Code Flow Validation** (V2: Authentication)
  - Validate the authorization code flow to prevent unauthorized access to user data....
- **Scope Request Validation** (V4: Access Control)
  - Validate scope requests to prevent unauthorized access to user data....

### NC-US-005: File Upload via WebDAV

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **WebDAV File Upload Authentication** (V2: Authentication)
  - Verify user authentication for WebDAV file uploads to prevent unauthorized access....
- **WebDAV File Upload Authorization** (V4: Access Control)
  - Enforce proper authorization for WebDAV file uploads to prevent unauthorized access or modification....
- **WebDAV File Upload Data Protection** (V8: Data Protection)
  - Protect uploaded files from unauthorized access, modification, or exfiltration....

### NC-US-006: User and Group Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **User and Group Management Authentication** (V2: Authentication)
  - Implement multi-factor authentication for user and group management to prevent unauthorized access....
- **User and Group Management Authorization** (V4: Access Control)
  - Implement role-based access control (RBAC) for user and group management to ensure that only authorized personnel can perform specific actions....
- **User and Group Management Data Protection** (V8: Data Protection)
  - Implement data encryption for user and group management to protect sensitive information....

### NC-US-007: File Preview Generation

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure File Preview Generation** (V5: Validation, Sanitization and Encoding)
  - Implement file preview generation using a secure and sanitized approach to prevent potential attacks....
- **Validate File Formats for Preview Generation** (V5: Validation, Sanitization and Encoding)
  - Implement file format validation to ensure that only supported formats can be previewed, preventing potential attacks....

### NC-US-008: Server-Side Encryption

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Server-Side Encryption Implementation** (V6: Stored Cryptography)
  - Implement server-side encryption for files stored on the Nextcloud platform....
- **Encryption Key Management** (V2: Authentication)
  - Implement a key management system that allows users to control their encryption keys....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| NC-US-002 | Secure Storage Credentials Storage. Store connecti... | Storage Credential Encryption. External storage cr... | 0.691 |
| NC-US-004 | OAuth2 Client Registration Validation. Validate OA... | Scope Validation. OAuth scopes must be validated a... | 0.657 |
| NC-US-005 | WebDAV File Upload Authentication. Verify user aut... | WebDAV Path Canonicalization. WebDAV request paths... | 0.633 |

## Configuration

```yaml
match_threshold: 0.75
partial_threshold: 0.6
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/nextcloud/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/nextcloud/ground_truth.json
```
