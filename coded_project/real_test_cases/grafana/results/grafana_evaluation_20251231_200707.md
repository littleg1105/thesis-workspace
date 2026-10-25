# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 20:07:07
**Stories Evaluated:** 8

> **THESIS TARGET MET** - RAG shows significant improvement over baseline

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 14.29% | 20.00% | +5.71% | +40.0% |
| Recall | 12.50% | 16.67% | +4.17% | +33.3% |
| F1 Score | 13.33% | 18.18% | +4.85% | +36.4% |
| Hallucination Rate | 54.55% | 57.14% | +2.60% | - |

### Generation Summary

- **Baseline Requirements Generated:** 22
- **RAG Requirements Generated:** 21
- **Ground Truth Requirements:** 24

## Per-Story Results

### GR-US-001: Data Source Configuration

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 1 | 0 | 0 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Data Source Configuration** (V8: Data Protection)
  - Implement secure data source configuration with credential storage and connection testing....

### GR-US-002: Dashboard Creation and Sharing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 1 | 1 | 50.00% | 50.00% | 50.00% |
| RAG | 2 | 2 | 0 | 1 | 100.00% | 66.67% | 80.00% |

**Sample RAG Requirements:**

- **Dashboard Panel Security** (V5: Validation, Sanitization and Encoding)
  - Ensure that dashboard panels are properly sanitized and validated to prevent malicious code injection....
- **Dashboard Sharing Security** (V4: Access Control)
  - Implement secure sharing mechanisms for dashboards to prevent unauthorized access....

### GR-US-003: Alert Rule Configuration

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 0 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Alert Rule Configuration - Secure Condition Definition** (V5: Validation, Sanitization and Encoding)
  - The system shall ensure that alert conditions are defined securely, using a whitelist approach to prevent unauthorized condition definitions....
- **Alert Rule Configuration - Secure Notification Channel Selection** (V5: Validation, Sanitization and Encoding)
  - The system shall ensure that notification channels are selected securely, using a whitelist approach to prevent unauthorized channel selection....
- **Alert Rule Configuration - Secure Alert Triggering** (V2: Authentication)
  - The system shall ensure that alert triggering is secure, using a secure authentication mechanism to prevent unauthorized alert triggering....

### GR-US-004: User and Team Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **User and Team Management Authentication** (V2: Authentication)
  - Implement secure authentication for user and team management to prevent unauthorized access....
- **Role-Based Access Control** (V4: Access Control)
  - Implement role-based access control to ensure that users can only perform actions based on their assigned roles....
- **Data Encryption for User and Team Management** (V8: Data Protection)
  - Implement data encryption for user and team management to protect sensitive information....

### GR-US-005: Plugin Installation

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 1 | 1 | 50.00% | 50.00% | 50.00% |
| RAG | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Plugin Installation Authentication** (V2: Authentication)
  - Verify the identity of users installing plugins to prevent unauthorized access....
- **Plugin Installation Input Validation** (V5: Validation, Sanitization and Encoding)
  - Validate plugin installation inputs to prevent malicious code injection....
- **Plugin Installation File Handling** (V12: Files and Resources)
  - Ensure secure file handling during plugin installation to prevent data breaches....

### GR-US-006: API Token Generation

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **API Token Generation - Secure Token Creation** (V5: Validation, Sanitization and Encoding)
  - The API token generation process must ensure that tokens are generated securely, using a cryptographically strong random number generator....
- **API Token Generation - Token Scoping** (V4: Access Control)
  - The API token generation process must ensure that tokens are scoped to specific permissions, limiting the impact of a compromised token....
- **API Token Generation - Token Revocation** (V4: Access Control)
  - The API token generation process must ensure that tokens can be revoked in case of compromise or unauthorized use....

### GR-US-007: Dashboard Export and Import

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 1 | 0 | 0 | 100.00% | 100.00% | 100.00% |

**Sample RAG Requirements:**

- **Dashboard Export and Import Authentication** (V2: Authentication)
  - Ensure that dashboard export and import functionality is authenticated to prevent unauthorized access....
- **Dashboard Export Data Protection** (V8: Data Protection)
  - Protect dashboard configurations and data source credentials during export and import operations....
- **Dashboard Import Validation** (V5: Validation, Sanitization and Encoding)
  - Validate dashboard configurations and data source credentials during import operations to prevent malicious or unauthorized imports....

### GR-US-008: Explore Query Interface

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Validate User Input in Query Interface** (V5: Validation, Sanitization and Encoding)
  - Ensure that user input is validated and sanitized to prevent SQL injection attacks....
- **Implement Secure Storage for Query History** (V8: Data Protection)
  - Store query history in a secure manner to prevent unauthorized access or tampering....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| GR-US-001 | Secure Data Source Configuration. Implement secure... | Credential Access Restriction. Data source credent... | 0.606 |
| GR-US-003 | Alert Rule Configuration - Secure Alert Triggering... | Alert Creation Authorization. Alert rule creation ... | 0.615 |
| GR-US-005 | Plugin Installation Authentication. Verify the ide... | Plugin Installation Authorization. Plugin installa... | 0.734 |
| GR-US-005 | Plugin Installation Input Validation. Validate plu... | Plugin Signature Verification. Plugins must be cry... | 0.650 |
| GR-US-007 | Dashboard Export Data Protection. Protect dashboar... | Export Credential Stripping. Dashboard exports mus... | 0.738 |
| GR-US-007 | Dashboard Import Validation. Validate dashboard co... | Dashboard JSON Schema Validation. Imported dashboa... | 0.642 |

## Configuration

```yaml
match_threshold: 0.75
partial_threshold: 0.6
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/grafana/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/grafana/ground_truth.json
```
