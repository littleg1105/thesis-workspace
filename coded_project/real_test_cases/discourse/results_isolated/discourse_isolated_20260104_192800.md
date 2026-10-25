# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2026-01-04 19:28:00
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 0.00% | 0.00% | +0.00% | +0.0% |
| Recall | 0.00% | 0.00% | +0.00% | +0.0% |
| F1 Score | 0.00% | 0.00% | +0.00% | +0.0% |
| Hallucination Rate | 75.00% | 87.88% | +12.88% | - |

### Generation Summary

- **Baseline Requirements Generated:** 20
- **RAG Requirements Generated:** 33
- **Ground Truth Requirements:** 25

## Per-Story Results

### DC-US-001: User Registration and Email Verification

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Password Storage** (V5: Validation, Sanitization and Encoding)
  - Store user passwords securely using a strong hashing algorithm....
- **Email Verification Token Generation** (V6: Stored Cryptography)
  - Generate email verification tokens securely using a cryptographically strong random number generator....
- **Account Activation and Trust Level Assignment** (V4: Access Control)
  - Activate user accounts securely after email verification, assigning a default trust level of 0....

### DC-US-002: Topic Creation with Category Access

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 0 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Topic Creation** (V4: Access Control)
  - Ensure topic creation is secure by enforcing category permissions and validating user input....
- **Secure Topic Authorship** (V2: Authentication)
  - Ensure the author of a topic is securely identified and authenticated....
- **Data Protection for Topic Content** (V8: Data Protection)
  - Protect topic content from unauthorized access and tampering....

### DC-US-003: Private Message Sending

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 0 | 5 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Private Message Authentication** (V2: Authentication)
  - Ensure private messages are authenticated to prevent tampering and replay attacks....
- **Private Message Encryption** (V6: Stored Cryptography)
  - Encrypt private messages to protect their contents from unauthorized access....
- **Private Message Storage and Retrieval** (V8: Data Protection)
  - Store private messages securely and retrieve them only for authorized users....

### DC-US-004: File Upload in Posts

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure File Upload in Posts** (V5: Validation, Sanitization and Encoding)
  - Files uploaded in posts must be validated and sanitized to prevent malicious file types or content....
- **File Size Limit Enforcement** (V5: Validation, Sanitization and Encoding)
  - The file size limit for uploaded files must be enforced to prevent excessive data storage and potential denial-of-service attacks....
- **Secure File Storage and Retrieval** (V8: Data Protection)
  - Uploaded files must be stored securely and retrieved using secure protocols to prevent data breaches....

### DC-US-005: Login-Required Site Access

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Login-Required Site Access Authentication** (V2: Authentication)
  - Ensure that only registered users can access the site by implementing a secure authentication mechanism....
- **Secure Login Page Handling** (V3: Session Management)
  - Ensure that the login page is handled securely to prevent attacks and protect user credentials....
- **Data Protection for User Information** (V8: Data Protection)
  - Ensure that user information is protected from unauthorized access and disclosure....

### DC-US-006: Moderator Post Flagging Review

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Moderator Flag Review Authentication** (V2: Authentication)
  - Ensure moderators are authenticated and authorized to review flagged posts....
- **Flagged Post Data Protection** (V8: Data Protection)
  - Protect flagged post data from unauthorized access and modification....
- **Flag Resolution Logging** (V7: Error Handling and Logging)
  - Log flag resolutions to maintain a record of moderator actions....

### DC-US-007: Admin Screened Email Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Screened Email Management - Secure Storage** (V12: Files and Resources)
  - Store screened email addresses securely using a platform-specific secure storage mechanism (e.g., Keychain/DPAPI/Keystore)....
- **Screened Email Management - Authentication** (V2: Authentication)
  - Implement authentication for the screened email management feature to ensure only authorized admins can view and manage the list....
- **Screened Email Management - Data Validation** (V5: Validation, Sanitization and Encoding)
  - Validate user-input email addresses against the screened email list to prevent unauthorized registrations....

### DC-US-008: User Group Permission Assignment

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 0 | 4 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Group Permission Assignment Secure Storage** (V12: Files and Resources)
  - Store group permissions securely using a platform-specific secure storage mechanism (e.g., Keychain/DPAPI/Keystore)....
- **Group Permission Assignment Authentication** (V2: Authentication)
  - Implement authentication for group permission assignments to ensure only authorized administrators can create and manage groups....
- **Group Permission Assignment Authorization** (V4: Access Control)
  - Implement authorization for group permission assignments to ensure that only authorized administrators can assign permissions to groups....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| DC-US-001 | Secure Password Storage. Store user passwords secu... | Secure Password Storage. Passwords must be hashed ... | 0.773 |
| DC-US-002 | Secure Topic Creation. Ensure topic creation is se... | Category Permission Enforcement. Topic creation mu... | 0.733 |
| DC-US-007 | Screened Email Management - Authentication. Implem... | Admin-Only Screened Email Access. Screened emails ... | 0.751 |
| DC-US-008 | Group Permission Assignment Authentication. Implem... | Group Membership Authorization. Adding users to gr... | 0.718 |

## Configuration

```yaml
match_threshold: 0.8
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/discourse/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/discourse/ground_truth.json
```
