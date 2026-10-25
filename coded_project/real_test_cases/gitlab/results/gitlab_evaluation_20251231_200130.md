# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 20:01:30
**Stories Evaluated:** 8

> **THESIS TARGET MET** - RAG shows significant improvement over baseline

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 0.00% | 7.69% | +7.69% | +100.0% |
| Recall | 0.00% | 5.56% | +5.56% | +100.0% |
| F1 Score | 0.00% | 6.45% | +6.45% | +100.0% |
| Hallucination Rate | 44.44% | 63.16% | +18.71% | - |

### Generation Summary

- **Baseline Requirements Generated:** 18
- **RAG Requirements Generated:** 19
- **Ground Truth Requirements:** 24

## Per-Story Results

### GL-US-001: Repository Creation and Access

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 0 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 1 | 0 | 1 | 100.00% | 50.00% | 66.67% |

**Sample RAG Requirements:**

- **Repository Creation and Access Control** (V4: Access Control)
  - Implement repository creation with visibility level, initialize repository, set access permissions, and generate clone URL....
- **Repository Visibility and Permissions** (V4: Access Control)
  - Implement visibility levels for repositories (public, internal, private) and set permissions accordingly....

### GL-US-002: Merge Request Creation and Assignment

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 0 | 0 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **MR Creation and Assignment - Authentication** (V2: Authentication)
  - Ensure that only authenticated users can create and assign merge requests....
- **MR Creation and Assignment - Access Control** (V4: Access Control)
  - Ensure that only authorized users can approve or merge merge requests....
- **MR Creation and Assignment - Data Protection** (V8: Data Protection)
  - Ensure that sensitive data is properly protected during the merge request creation and assignment process....

### GL-US-003: CI/CD Pipeline Execution

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Pipeline Execution** (V7: Error Handling and Logging)
  - Pipelines must execute securely, without exposing sensitive data or allowing unauthorized access....
- **Secure Variable Injection** (V5: Validation, Sanitization and Encoding)
  - Variables must be injected securely, without exposing sensitive data or allowing unauthorized access....
- **Artifact Storage Security** (V8: Data Protection)
  - Artifacts must be stored securely, without exposing sensitive data or allowing unauthorized access....

### GL-US-004: Workspace File Operations

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Workspace File Operations - Secure File Editing** (V5: Validation, Sanitization and Encoding)
  - Implement secure file editing in workspaces, ensuring that edited files are validated and sanitized to prevent malicious code injection....
- **Workspace File Operations - Isolated Environment** (V8: Data Protection)
  - Ensure that workspaces run in an isolated environment to prevent unauthorized access or data leakage....

### GL-US-005: Project Variable Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Variable Masking and Injection** (V5: Validation, Sanitization and Encoding)
  - Variables must be masked to prevent unauthorized access, and injected into jobs securely....
- **Protected Variable Respect for Branch Protection** (V4: Access Control)
  - Protected variables must respect branch protection rules to prevent unauthorized access....

### GL-US-006: API Token Authentication

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 1 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **API Token Generation and Revocation** (V2: Authentication)
  - Implement API token generation with configurable scopes and revocation mechanisms to ensure secure access to GitLab programmatically....
- **API Token Scoping and Limitation** (V2: Authentication)
  - Implement API token scoping to limit the actions that can be performed by an API token, ensuring that sensitive data and functionality are not exposed unnecessarily....
- **API Token Logging and Auditing** (V7: Error Handling and Logging)
  - Implement API token logging and auditing to track and monitor API token usage, ensuring that any suspicious or malicious activity can be detected and responded to....

### GL-US-007: Issue Creation and Assignment

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Issue Creation and Assignment** (V4: Access Control)
  - Ensure that issue creation and assignment are implemented securely, considering potential threats from unauthorized access or manipulation....
- **Validate and Sanitize User Input** (V5: Validation, Sanitization and Encoding)
  - Ensure that user input for issue creation and assignment is validated and sanitized to prevent malicious data injection attacks....

### GL-US-008: Group Permission Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Group Permission Management - Role Inheritance Validation** (V4: Access Control)
  - Validate role inheritance for subgroup members to prevent unintended access....
- **Group Permission Management - Time-Limited Access Restriction** (V4: Access Control)
  - Implement time-limited access restrictions for group members to prevent prolonged unauthorized access....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| GL-US-001 | Repository Creation and Access Control. Implement ... | Clone Authorization Check. Repository clone operat... | 0.609 |
| GL-US-002 | MR Creation and Assignment - Authentication. Ensur... | MR Assignee Authorization. Merge request assignees... | 0.694 |
| GL-US-002 | MR Creation and Assignment - Access Control. Ensur... | MR Approval Permission Check. Only users with appr... | 0.733 |
| GL-US-004 | Workspace File Operations - Isolated Environment. ... | Workspace Sandbox Enforcement. Workspace operation... | 0.742 |
| GL-US-005 | Protected Variable Respect for Branch Protection. ... | Protected Variable Scope Enforcement. Protected va... | 0.718 |
| GL-US-006 | API Token Scoping and Limitation. Implement API to... | Token Scope Enforcement. API operations must verif... | 0.719 |

## Configuration

```yaml
match_threshold: 0.75
partial_threshold: 0.6
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/gitlab/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/gitlab/ground_truth.json
```
