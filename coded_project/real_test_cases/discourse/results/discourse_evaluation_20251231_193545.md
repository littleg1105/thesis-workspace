# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 19:35:45
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 23.08% | 21.43% | -1.65% | -7.1% |
| Recall | 17.65% | 14.29% | -3.36% | -19.0% |
| F1 Score | 20.00% | 17.14% | -2.86% | -14.3% |
| Hallucination Rate | 47.62% | 61.11% | +13.49% | - |

### Generation Summary

- **Baseline Requirements Generated:** 21
- **RAG Requirements Generated:** 18
- **Ground Truth Requirements:** 25

## Per-Story Results

### DC-US-001: User Registration and Email Verification

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 0 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 1 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure User Registration and Email Verification** (V2: Authentication)
  - Implement user registration with secure password storage, email verification, and account activation....
- **Verify User Email Address** (V2: Authentication)
  - Verify the user's email address to prevent fake or compromised accounts....

### DC-US-002: Topic Creation with Category Access

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 2 | 0 | 1 | 100.00% | 66.67% | 80.00% |
| RAG | 2 | 2 | 0 | 1 | 100.00% | 66.67% | 80.00% |

**Sample RAG Requirements:**

- **Validate Category Access for Topic Creation** (V4: Access Control)
  - Ensure that only accessible categories are displayed to users when creating topics....
- **Sanitize Topic Title and Body Input** (V5: Validation, Sanitization and Encoding)
  - Validate and sanitize topic title and body input to prevent malicious code injection....

### DC-US-003: Private Message Sending

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Private Message Authentication** (V2: Authentication)
  - Verify the authenticity of private message senders to prevent impersonation attacks....
- **Private Message Encryption** (V6: Stored Cryptography)
  - Encrypt private messages to protect sensitive information and prevent eavesdropping attacks....
- **Private Message Storage and Retrieval** (V8: Data Protection)
  - Store private messages securely and retrieve them efficiently to prevent data breaches....

### DC-US-004: File Upload in Posts

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Validate File Types and Sizes** (V5: Validation, Sanitization and Encoding)
  - Ensure that only supported file types can be uploaded, and enforce size limits to prevent potential attacks....
- **Store Files Securely** (V8: Data Protection)
  - Ensure that uploaded files are stored securely to prevent unauthorized access or tampering....

### DC-US-005: Login-Required Site Access

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Verify User Authentication for Site Access** (V2: Authentication)
  - Ensure that only authenticated users can access site content....
- **Protect Site Content from Anonymous Access** (V4: Access Control)
  - Ensure that site content is not accessible to anonymous users....

### DC-US-006: Moderator Post Flagging Review

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Moderator Flag Review Authentication** (V2: Authentication)
  - Ensure moderators are authenticated and authorized to review flagged posts....
- **Flagged Post Data Protection** (V8: Data Protection)
  - Ensure flagged posts are stored securely and protected from unauthorized access....
- **Flag Resolution Logging** (V7: Error Handling and Logging)
  - Ensure flag resolutions are logged and auditable for security and compliance purposes....

### DC-US-007: Admin Screened Email Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 1 | 1 | 2 | 50.00% | 33.33% | 40.00% |
| RAG | 2 | 1 | 1 | 2 | 50.00% | 33.33% | 40.00% |

**Sample RAG Requirements:**

- **Screened Email Management - Admin Access Control** (V4: Access Control)
  - Only admins should have access to the screened email management feature....
- **Screened Email Management - Data Validation and Sanitization** (V5: Validation, Sanitization and Encoding)
  - Ensure that email addresses added to the blocked list are properly validated and sanitized....

### DC-US-008: User Group Permission Assignment

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 0 | 1 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Group Permission Assignment Validation** (V5: Validation, Sanitization and Encoding)
  - Validate user input for group creation and permission assignment to prevent malicious data injection....
- **Group Permission Assignment Authorization** (V4: Access Control)
  - Implement authorization checks to ensure only authorized users can create or modify groups with specific permissions....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| DC-US-001 | Secure User Registration and Email Verification. I... | Email Verification Enforcement. User accounts must... | 0.656 |
| DC-US-004 | Validate File Types and Sizes. Ensure that only su... | Upload File Type Validation. Uploaded files must b... | 0.613 |
| DC-US-008 | Group Permission Assignment Validation. Validate u... | Group Membership Authorization. Adding users to gr... | 0.665 |
| DC-US-008 | Group Permission Assignment Authorization. Impleme... | Permission Inheritance Safety. Group permissions m... | 0.611 |

## Configuration

```yaml
match_threshold: 0.75
partial_threshold: 0.6
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/discourse/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/discourse/ground_truth.json
```
