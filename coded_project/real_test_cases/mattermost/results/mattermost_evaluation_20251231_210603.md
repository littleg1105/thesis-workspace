# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 21:06:03
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 35.71% | 25.00% | -10.71% | -30.0% |
| Recall | 31.25% | 18.75% | -12.50% | -40.0% |
| F1 Score | 33.33% | 21.43% | -11.90% | -35.7% |
| Hallucination Rate | 40.91% | 45.00% | +4.09% | - |

### Generation Summary

- **Baseline Requirements Generated:** 22
- **RAG Requirements Generated:** 20
- **Ground Truth Requirements:** 24

## Per-Story Results

### MM-US-001: User Authentication via OIDC

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **SSO Token Validation** (V2: Authentication)
  - Validate OIDC tokens received from identity providers to ensure they are valid and not tampered with....
- **SSO Token Storage and Handling** (V3: Session Management)
  - Store SSO tokens securely in the user's session and handle token revocation and expiration correctly....

### MM-US-002: Channel Search and Access

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Channel Search and Access - Authentication** (V2: Authentication)
  - Verify user authentication for channel search results to prevent unauthorized access....
- **Channel Search and Access - Data Protection** (V8: Data Protection)
  - Protect channel search results from unauthorized access, modification, or deletion....

### MM-US-003: SSO Mobile Login

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 1 | 0 | 1 | 100.00% | 50.00% | 66.67% |
| RAG | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **SSO Mobile Login Authentication** (V2: Authentication)
  - Implement SSO authentication for mobile users to ensure secure login and session management....
- **SSO Mobile Login Session Management** (V3: Session Management)
  - Manage mobile user sessions securely to prevent session hijacking and ensure secure access....

### MM-US-004: Boards Import/Export

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Board Data Export** (V8: Data Protection)
  - Ensure that board data exports are secure and tamper-evident....
- **Validate Imported Board Data** (V5: Validation, Sanitization and Encoding)
  - Ensure that imported board data is validated and sanitized to prevent malicious code injection....
- **Preserve Permissions During Import/Export** (V4: Access Control)
  - Ensure that permissions are preserved during board data import/export operations....

### MM-US-005: File Attachment Upload

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |
| RAG | 3 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |

**Sample RAG Requirements:**

- **File Attachment Validation** (V5: Validation, Sanitization and Encoding)
  - Validate file types and extensions to prevent malicious uploads....
- **Malware Scanning and Quarantine** (V10: Malicious Code)
  - Scan uploaded files for malware and quarantine or delete them if detected....
- **Secure File Storage and Retrieval** (V8: Data Protection)
  - Store uploaded files securely and provide secure retrieval mechanisms....

### MM-US-006: Team and Channel Creation

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 1 | 1 | 50.00% | 50.00% | 50.00% |
| RAG | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Team and Channel Creation** (V4: Access Control)
  - Implement secure team and channel creation to prevent unauthorized access....
- **Validate User Input for Team and Channel Creation** (V5: Validation, Sanitization and Encoding)
  - Implement input validation to prevent malicious data from being used in team and channel creation....

### MM-US-007: Bot and Integration Setup

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 1 | 0 | 1 | 100.00% | 50.00% | 66.67% |
| RAG | 3 | 1 | 1 | 1 | 50.00% | 50.00% | 50.00% |

**Sample RAG Requirements:**

- **Bot and Integration Authentication** (V2: Authentication)
  - Ensure bot accounts are authenticated using a secure authentication mechanism....
- **Webhook Configuration Security** (V9: Communication)
  - Configure webhooks to ensure secure communication and prevent unauthorized access....
- **Access Token Generation and Management** (V2: Authentication)
  - Generate access tokens securely and manage them effectively to prevent token abuse....

### MM-US-008: Guest Account Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 1 | 1 | 50.00% | 50.00% | 50.00% |
| RAG | 3 | 1 | 0 | 0 | 100.00% | 100.00% | 100.00% |

**Sample RAG Requirements:**

- **Guest Account Authentication** (V2: Authentication)
  - Verify guest accounts using a secure authentication mechanism....
- **Guest Account Session Management** (V3: Session Management)
  - Manage guest account sessions securely to prevent session hijacking and ensure revocation of access....
- **Guest Account Access Control** (V4: Access Control)
  - Control access to specific channels for invited guests....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| MM-US-001 | SSO Token Validation. Validate OIDC tokens receive... | OIDC Provider Validation. OIDC provider responses ... | 0.748 |
| MM-US-002 | Channel Search and Access - Authentication. Verify... | Private Channel Enumeration Prevention. Private ch... | 0.642 |
| MM-US-003 | SSO Mobile Login Session Management. Manage mobile... | Mobile Session Security. Mobile sessions must use ... | 0.628 |
| MM-US-004 | Secure Board Data Export. Ensure that board data e... | Export Content Filtering. Board exports must filte... | 0.612 |
| MM-US-006 | Secure Team and Channel Creation. Implement secure... | Team Creation Authorization. Team creation must ve... | 0.703 |
| MM-US-007 | Bot and Integration Authentication. Ensure bot acc... | Bot Token Scope Restriction. Bot access tokens mus... | 0.657 |
| MM-US-008 | Guest Account Authentication. Verify guest account... | Guest Action Limitation. Guest accounts must have ... | 0.632 |
| MM-US-008 | Guest Account Session Management. Manage guest acc... | Guest Session Management. Guest sessions must have... | 0.722 |

## Configuration

```yaml
match_threshold: 0.75
partial_threshold: 0.6
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mattermost/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mattermost/ground_truth.json
```
