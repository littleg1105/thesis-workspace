# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 20:10:42
**Stories Evaluated:** 8

> **THESIS TARGET MET** - RAG shows significant improvement over baseline

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 27.78% | 50.00% | +22.22% | +80.0% |
| Recall | 23.81% | 31.58% | +7.77% | +32.6% |
| F1 Score | 25.64% | 38.71% | +13.07% | +51.0% |
| Hallucination Rate | 56.52% | 31.58% | -24.94% | - |

### Generation Summary

- **Baseline Requirements Generated:** 23
- **RAG Requirements Generated:** 19
- **Ground Truth Requirements:** 26

## Per-Story Results

### JM-US-001: User Registration and Login

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 1 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure User Registration and Login** (V2: Authentication)
  - Implement secure user registration and login functionality to prevent unauthorized access....
- **Validate User Input** (V5: Validation, Sanitization and Encoding)
  - Validate user input to prevent common web application vulnerabilities....

### JM-US-002: Article Creation and Publishing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 1 | 0 | 1 | 100.00% | 50.00% | 66.67% |

**Sample RAG Requirements:**

- **Validate Article Input** (V5: Validation, Sanitization and Encoding)
  - Ensure that article title, content, and other input fields are validated to prevent malicious data injection attacks....
- **Secure Article Publishing** (V4: Access Control)
  - Implement secure publishing of articles to prevent unauthorized access or tampering....

### JM-US-003: Media File Upload

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 1 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Validate File Types for Media Upload** (V5: Validation, Sanitization and Encoding)
  - Ensure that only allowed file types (e.g., images, documents) can be uploaded to the media manager....
- **Organize Files in Folders for Media Upload** (V12: Files and Resources)
  - Implement a folder structure for uploaded files to prevent clutter and improve organization....

### JM-US-004: User Group Permission Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **User Group Permission Management - Access Control** (V4: Access Control)
  - Implement access control mechanisms to ensure that user groups can only access the assets and features assigned to them....
- **User Group Permission Management - Session Management** (V3: Session Management)
  - Implement secure session management to prevent unauthorized access to user group permissions....

### JM-US-005: Extension Installation

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 2 | 1 | 1 | 66.67% | 66.67% | 66.67% |
| RAG | 3 | 2 | 0 | 0 | 100.00% | 100.00% | 100.00% |

**Sample RAG Requirements:**

- **Extension Installation Authentication** (V2: Authentication)
  - Verify that extension installation requires authentication as a super admin....
- **Extension Installation Validation** (V5: Validation, Sanitization and Encoding)
  - Validate that installed extensions do not introduce vulnerabilities or malicious code....
- **Extension Installation File Handling** (V12: Files and Resources)
  - Ensure that installed extensions do not introduce file handling vulnerabilities....

### JM-US-006: Password Reset Flow

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |
| RAG | 2 | 1 | 0 | 1 | 100.00% | 50.00% | 66.67% |

**Sample RAG Requirements:**

- **Password Reset Token Validation** (V2: Authentication)
  - Verify the reset token sent to the user's email address before allowing password change....
- **Session Invalidation on Password Reset** (V3: Session Management)
  -  Invalidate all existing user sessions after a password reset to prevent unauthorized access....

### JM-US-007: Category-Based Content Access

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Category-Based Access Control** (V4: Access Control)
  - Implement category-based access control to restrict content visibility based on user group membership....
- **Error Handling for Unauthorized Access** (V7: Error Handling and Logging)
  - Implement error handling to display an appropriate message when a user attempts to access restricted content....

### JM-US-008: Admin Backend Access

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 2 | 1 | 0 | 66.67% | 100.00% | 80.00% |
| RAG | 4 | 2 | 1 | 0 | 66.67% | 100.00% | 80.00% |

**Sample RAG Requirements:**

- **Backend Authentication Required** (V2: Authentication)
  - The backend panel must require authentication to ensure only authorized administrators can access it....
- **Separate Admin Session** (V3: Session Management)
  - The admin session must be separate from the frontend to prevent unauthorized access and maintain session integrity....
- **Backend Actions Logging** (V7: Error Handling and Logging)
  - All backend actions must be logged to maintain audit trails and detect potential security incidents....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| JM-US-001 | Validate User Input. Validate user input to preven... | Registration Input Validation. All registration in... | 0.643 |
| JM-US-002 | Secure Article Publishing. Implement secure publis... | Content Authorship Validation. Article creation an... | 0.611 |
| JM-US-003 | Validate File Types for Media Upload. Ensure that ... | File Upload Type Validation. Uploaded files must b... | 0.612 |
| JM-US-005 | Extension Installation File Handling. Ensure that ... | Extension Integrity Verification. Extensions shoul... | 0.606 |
| JM-US-006 | Password Reset Token Validation. Verify the reset ... | Reset Email Enumeration Prevention. Password reset... | 0.661 |
| JM-US-007 | Error Handling for Unauthorized Access. Implement ... | Access Level Enforcement. Content access levels mu... | 0.607 |
| JM-US-008 | Backend Authentication Required. The backend panel... | Backend Session Isolation. Admin backend sessions ... | 0.684 |

## Configuration

```yaml
match_threshold: 0.75
partial_threshold: 0.6
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/joomla/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/joomla/ground_truth.json
```
