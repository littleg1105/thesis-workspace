# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2026-01-04 19:35:27
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 5.00% | 3.57% | -1.43% | -28.6% |
| Recall | 4.55% | 5.56% | +1.01% | +22.2% |
| F1 Score | 4.76% | 4.35% | -0.41% | -8.7% |
| Hallucination Rate | 86.36% | 79.41% | -6.95% | - |

### Generation Summary

- **Baseline Requirements Generated:** 22
- **RAG Requirements Generated:** 34
- **Ground Truth Requirements:** 24

## Per-Story Results

### GR-US-001: Data Source Configuration

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 0 | 5 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Data Source Credential Storage** (V8: Data Protection)
  - Data source credentials must be stored securely using a platform-specific secure storage mechanism (e.g., Keychain/DPAPI/Keystore)....
- **Validate Data Source Connection Settings** (V5: Validation, Sanitization and Encoding)
  - Data source connection settings must be validated to ensure they are correct and secure....
- **Implement Secure Data Source Communication** (V9: Communication)
  - Data source communication must be implemented securely using a secure protocol (e.g., TLS) and encryption....

### GR-US-002: Dashboard Creation and Sharing

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 2 | 1 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Dashboard Creation and Sharing** (V4: Access Control)
  - Ensure dashboard creation and sharing are implemented securely, using authenticated and authorized access....
- **Validate User Input for Dashboard Panels** (V5: Validation, Sanitization and Encoding)
  - Implement input validation and sanitization for dashboard panel data to prevent malicious code injection....
- **Protect Dashboard Data with Encryption** (V6: Stored Cryptography)
  - Implement encryption for dashboard data to protect sensitive information and prevent unauthorized access....

### GR-US-003: Alert Rule Configuration

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Alert Rule Configuration - Authentication** (V2: Authentication)
  - Ensure authentication is implemented for alert rule configuration to prevent unauthorized changes....
- **Alert Rule Configuration - Authorization** (V4: Access Control)
  - Implement role-based access control to ensure only authorized users can create, edit, or delete alert rules....
- **Alert Rule Configuration - Data Protection** (V8: Data Protection)
  - Ensure alert rule configuration data is encrypted and stored securely....

### GR-US-004: User and Team Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure User Invitation** (V2: Authentication)
  - Ensure user invitations are sent securely, using a secure protocol (HTTPS) and authenticated mode....
- **Role-Based Access Control** (V4: Access Control)
  - Implement role-based access control to ensure that users are only granted the permissions and access they need....
- **Secure Team Creation and Management** (V2: Authentication)
  - Ensure that team creation and management are implemented securely, using a secure protocol (HTTPS) and authenticated mode....

### GR-US-005: Plugin Installation

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Plugin Installation Authentication** (V2: Authentication)
  - Verify that plugin installation requires authentication with a valid username and password....
- **Plugin Installation Authorization** (V4: Access Control)
  - Ensure that only authorized users (e.g., admins) can install plugins....
- **Plugin Installation Data Protection** (V8: Data Protection)
  - Protect plugin installation data (e.g., plugin metadata, settings) from unauthorized access and tampering....

### GR-US-006: API Token Generation

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 0 | 5 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **API Token Generation - Secure Token Storage** (V12: Files and Resources)
  - Store API tokens securely using platform-specific secure storage (Keychain/DPAPI/Keystore) to prevent unauthorized access....
- **API Token Generation - Token Scoping** (V4: Access Control)
  - Scope API token permissions to restrict access to specific Grafana features and data sources, ensuring that tokens do not grant excessive privileges....
- **API Token Generation - Revocation Mechanism** (V2: Authentication)
  - Implement a revocation mechanism to immediately invalidate API tokens in case of compromise or unauthorized use, ensuring that access is revoked promptly....

### GR-US-007: Dashboard Export and Import

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Dashboard Export and Import Authentication** (V2: Authentication)
  - Ensure authentication is implemented for dashboard export and import functionality to prevent unauthorized access....
- **Dashboard Export and Import Data Protection** (V8: Data Protection)
  - Ensure that dashboard export and import functionality protects sensitive data, such as credentials and encryption keys....
- **Dashboard Export and Import Validation** (V5: Validation, Sanitization and Encoding)
  - Ensure that dashboard export and import functionality validates user input to prevent malicious data from being imported or exported....

### GR-US-008: Explore Query Interface

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 1 | 3 | 2 | 25.00% | 33.33% | 28.57% |

**Sample RAG Requirements:**

- **Secure Query Interface Authentication** (V2: Authentication)
  - The Explore query interface must authenticate users using a secure authentication mechanism....
- **Data Source Permissions Enforcement** (V4: Access Control)
  - The Explore query interface must enforce data source permissions to prevent unauthorized access to sensitive data....
- **Query History Storage and Retention** (V8: Data Protection)
  - The Explore query interface must store query history securely and retain it for a reasonable period....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| GR-US-002 | Secure Dashboard Creation and Sharing. Ensure dash... | Dashboard Permission Enforcement. Dashboard access... | 0.779 |
| GR-US-002 | Validate User Input for Dashboard Panels. Implemen... | Dashboard Content Sanitization. Dashboard JSON con... | 0.743 |
| GR-US-003 | Alert Rule Configuration - Authentication. Ensure ... | Alert Creation Authorization. Alert rule creation ... | 0.769 |
| GR-US-004 | Secure User Invitation. Ensure user invitations ar... | User Invitation Security. User invitations must us... | 0.799 |
| GR-US-005 | Plugin Installation Authentication. Verify that pl... | Plugin Installation Authorization. Plugin installa... | 0.764 |
| GR-US-007 | Dashboard Export and Import Authentication. Ensure... | Import Permission Verification. Dashboard import m... | 0.753 |

## Configuration

```yaml
match_threshold: 0.8
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/grafana/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/grafana/ground_truth.json
```
