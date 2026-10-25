# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2026-01-04 19:51:32
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 15.79% | 7.41% | -8.38% | -53.1% |
| Recall | 15.79% | 10.53% | -5.26% | -33.3% |
| F1 Score | 15.79% | 8.70% | -7.09% | -44.9% |
| Hallucination Rate | 66.67% | 78.12% | +11.46% | - |

### Generation Summary

- **Baseline Requirements Generated:** 24
- **RAG Requirements Generated:** 32
- **Ground Truth Requirements:** 24

## Per-Story Results

### MM-US-001: User Authentication via OIDC

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **OIDC Token Exchange Security** (V2: Authentication)
  - The OIDC token exchange process must ensure that the received token is valid and not tampered with....
- **OIDC Token Storage Security** (V8: Data Protection)
  - The OIDC token must be stored securely to prevent unauthorized access....
- **OIDC Token Validation Security** (V2: Authentication)
  - The OIDC token must be validated to ensure it is valid and not tampered with....

### MM-US-002: Channel Search and Access

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 1 | 3 | 2 | 25.00% | 33.33% | 28.57% |

**Sample RAG Requirements:**

- **Channel Search Authentication** (V2: Authentication)
  - The channel search functionality must authenticate users to prevent unauthorized access....
- **Channel Search Authorization** (V4: Access Control)
  - The channel search results must respect team membership and only show channels that the user has access to....
- **Channel Search Data Protection** (V8: Data Protection)
  - The channel search functionality must protect sensitive data, such as private channel messages and file attachments....

### MM-US-003: SSO Mobile Login

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **SSO Mobile Login Authentication** (V2: Authentication)
  - The SSO mobile login process must authenticate users securely using a secure authentication protocol....
- **SSO Mobile Login Session Management** (V3: Session Management)
  - The SSO mobile login process must create a secure session for the user after successful authentication....
- **SSO Mobile Login Data Protection** (V8: Data Protection)
  - The SSO mobile login process must protect user data and credentials securely....

### MM-US-004: Boards Import/Export

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 5 | 0 | 5 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Board Data Export** (V8: Data Protection)
  - Exported board data must be encrypted using AES-256 in GCM/CBC-HMAC mode....
- **Validate Imported Board Data** (V5: Validation, Sanitization and Encoding)
  - Imported board data must be validated to prevent malicious or corrupted data from being injected into the system....
- **Preserve Permissions During Import/Export** (V4: Access Control)
  - Imported and exported board data must preserve the original permissions and access controls....

### MM-US-005: File Attachment Upload

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **File Attachment Upload Authentication** (V2: Authentication)
  - Verify user authentication for file attachment upload functionality....
- **File Attachment Upload Authorization** (V4: Access Control)
  - Verify user authorization for file attachment upload functionality....
- **File Attachment Upload Data Protection** (V8: Data Protection)
  - Protect file attachments from unauthorized access and data breaches....

### MM-US-006: Team and Channel Creation

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Team and Channel Creation: Authentication** (V2: Authentication)
  - As a team admin, I want to create teams and channels so I can organize my workspace without compromising authentication....
- **Team and Channel Creation: Authorization** (V4: Access Control)
  - As a team admin, I want to create teams and channels so I can organize my workspace without compromising authorization....
- **Team and Channel Creation: Data Protection** (V8: Data Protection)
  - As a team admin, I want to create teams and channels so I can organize my workspace without compromising sensitive data....

### MM-US-007: Bot and Integration Setup

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 2 | 1 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Bot Account Creation Securely** (V2: Authentication)
  - Bot accounts must be created with secure password storage and hashing....
- **Access Token Generation Securely** (V2: Authentication)
  - Access tokens must be generated securely and validated for each bot account....
- **Webhook Configuration Securely** (V9: Communication)
  - Webhooks must be configured securely to prevent unauthorized access....

### MM-US-008: Guest Account Management

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 2 | 1 | 1 | 66.67% | 66.67% | 66.67% |
| RAG | 4 | 1 | 2 | 1 | 33.33% | 50.00% | 40.00% |

**Sample RAG Requirements:**

- **Guest Account Invitation Security** (V2: Authentication)
  - Ensure guest account invitations are secure and cannot be tampered with....
- **Guest Account Channel Access Control** (V4: Access Control)
  - Implement access control to restrict guest account access to specific channels....
- **Guest Account Session Management** (V3: Session Management)
  - Implement secure session management for guest accounts to prevent unauthorized access....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| MM-US-001 | OIDC Token Validation Security. The OIDC token mus... | OIDC Provider Validation. OIDC provider responses ... | 0.736 |
| MM-US-006 | Team and Channel Creation: Authorization. As a tea... | Team Creation Authorization. Team creation must ve... | 0.736 |
| MM-US-007 | Access Token Generation Securely. Access tokens mu... | Bot Token Scope Restriction. Bot access tokens mus... | 0.713 |
| MM-US-007 | Webhook Configuration Securely. Webhooks must be c... | Webhook Secret Protection. Webhook URLs must be tr... | 0.799 |
| MM-US-008 | Guest Account Session Management. Implement secure... | Guest Session Management. Guest sessions must have... | 0.734 |

## Configuration

```yaml
match_threshold: 0.8
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mattermost/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mattermost/ground_truth.json
```
