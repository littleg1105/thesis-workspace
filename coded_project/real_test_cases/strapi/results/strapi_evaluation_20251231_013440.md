# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 01:34:40
**Stories Evaluated:** 7

> **THESIS TARGET MET** - RAG shows significant improvement over baseline

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 8.33% | 21.43% | +13.10% | +157.1% |
| Recall | 5.56% | 15.79% | +10.23% | +184.2% |
| F1 Score | 6.67% | 18.18% | +11.52% | +172.7% |
| Hallucination Rate | 57.89% | 55.00% | -2.89% | - |

### Generation Summary

- **Baseline Requirements Generated:** 19
- **RAG Requirements Generated:** 20
- **Ground Truth Requirements:** 25

## Per-Story Results

### ST-US-001: User Registration via API

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 4 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Validate User Input for Registration** (V5: Validation, Sanitization and Encoding)
  - Ensure that all user input fields are validated to prevent malicious data from being submitted during registration....
- **Implement Secure Password Storage** (V6: Stored Cryptography)
  - Store user passwords securely using a strong hashing algorithm to prevent password disclosure....
- **Verify Email Verification Process** (V2: Authentication)
  - Implement an email verification process to ensure that users confirm their email addresses before being granted access....

### ST-US-002: Content API Access Control

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **API Endpoint Access Control** (V4: Access Control)
  - Implement access control for content API endpoints based on role and authentication status....
- **Content Type-Specific Permissions** (V4: Access Control)
  - Configure permissions for each content type to control CRUD operations based on role and authentication status....
- **Immediate Permission Changes** (V4: Access Control)
  - Implement permission changes to take effect immediately, without requiring a restart or re-deployment....

### ST-US-003: Admin Authentication

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |
| RAG | 3 | 1 | 1 | 2 | 50.00% | 33.33% | 40.00% |

**Sample RAG Requirements:**

- **Secure Admin Authentication** (V2: Authentication)
  - Implement secure authentication for admin users using email and password....
- **Rate Limiting for Failed Login Attempts** (V2: Authentication)
  - Implement rate limiting to prevent brute-force attacks on the admin login....
- **Session Management for Admin Users** (V3: Session Management)
  - Implement secure session management for admin users, including session expiration and termination....

### ST-US-004: File Upload API

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 1 | 1 | 2 | 50.00% | 33.33% | 40.00% |

**Sample RAG Requirements:**

- **File Upload API - Validate File Types** (V5: Validation, Sanitization and Encoding)
  - Validate file types to prevent malicious uploads and ensure only allowed file types are uploaded....
- **File Upload API - Enforce File Size Limits** (V5: Validation, Sanitization and Encoding)
  - Enforce file size limits to prevent large files from being uploaded, which could potentially cause performance issues or consume excessive storage....
- **File Upload API - Secure File Storage** (V8: Data Protection)
  - Ensure that uploaded files are stored securely to prevent unauthorized access or data breaches....

### ST-US-005: Content Field Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 1 | 0 | 1 | 100.00% | 50.00% | 66.67% |

**Sample RAG Requirements:**

- **Private Fields Protection** (V5: Validation, Sanitization and Encoding)
  - Ensure that private fields are not exposed in API responses....
- **Field Validation Rules Enforcement** (V5: Validation, Sanitization and Encoding)
  - Enforce field validation rules on create/update operations....

### ST-US-006: API Rate Limiting

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **API Rate Limiting Configuration** (V9: Communication)
  - Configure rate limits for API endpoints to prevent abuse and denial of service....
- **Rate Limiting Error Handling** (V7: Error Handling and Logging)
  - Handle rate limiting errors by returning a 429 response with relevant headers....

### ST-US-007: Role-Based User Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Role-Based User Management - Custom Role Creation** (V4: Access Control)
  - Implement custom role creation beyond default Public/Authenticated roles to ensure fine-grained access control....
- **Role-Based User Management - Permission Assignment** (V4: Access Control)
  - Implement permission assignment at the content type level for custom roles to ensure granular access control....
- **Role-Based User Management - Multi-Role Assignment** (V4: Access Control)
  - Implement multi-role assignment to allow users to be assigned to multiple custom roles, ensuring flexibility and scalability....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| ST-US-002 | API Endpoint Access Control. Implement access cont... | Authorization Check Per Request. Every API request... | 0.704 |
| ST-US-003 | Secure Admin Authentication. Implement secure auth... | Admin Session Security. Admin sessions must have s... | 0.642 |
| ST-US-004 | File Upload API - Validate File Types. Validate fi... | File Type Validation. Uploaded files must be valid... | 0.697 |
| ST-US-005 | Field Validation Rules Enforcement. Enforce field ... | Required Field Validation. Required fields must be... | 0.692 |
| ST-US-006 | API Rate Limiting Configuration. Configure rate li... | Non-Bypassable Rate Limiting. Rate limiting must b... | 0.648 |
| ST-US-007 | Role-Based User Management - Custom Role Creation.... | Role Assignment Authorization. Role assignment to ... | 0.608 |

## Configuration

```yaml
match_threshold: 0.75
partial_threshold: 0.6
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/strapi/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/strapi/ground_truth.json
```
