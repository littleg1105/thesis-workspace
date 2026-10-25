# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2026-01-04 19:47:45
**Stories Evaluated:** 8

> **THESIS TARGET MET** - RAG shows significant improvement over baseline

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 8.00% | 17.86% | +9.86% | +123.2% |
| Recall | 8.70% | 22.73% | +14.03% | +161.4% |
| F1 Score | 8.33% | 20.00% | +11.67% | +140.0% |
| Hallucination Rate | 85.19% | 74.19% | -10.99% | - |

### Generation Summary

- **Baseline Requirements Generated:** 27
- **RAG Requirements Generated:** 31
- **Ground Truth Requirements:** 25

## Per-Story Results

### MT-US-001: User Registration and Verification

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 1 | 1 | 50.00% | 50.00% | 50.00% |
| RAG | 4 | 1 | 3 | 2 | 25.00% | 33.33% | 28.57% |

**Sample RAG Requirements:**

- **Secure Password Storage** (V5: Validation, Sanitization and Encoding)
  - Store user passwords securely using a strong hashing algorithm....
- **Email Verification** (V2: Authentication)
  - Implement email verification using a secure token and one-time link....
- **Username Validation** (V5: Validation, Sanitization and Encoding)
  - Validate usernames to prevent malicious or harmful names....

### MT-US-002: Media Attachment Upload

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 4 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 1 | 3 | 3 | 25.00% | 25.00% | 25.00% |

**Sample RAG Requirements:**

- **Secure Media Attachment Upload** (V8: Data Protection)
  - Media attachments must be uploaded securely to prevent unauthorized access....
- **Validate Media File Types** (V5: Validation, Sanitization and Encoding)
  - Only allowed file types must be accepted for media uploads to prevent malicious code injection....
- **Store Media Attachments Securely** (V8: Data Protection)
  - Media attachments must be stored securely to prevent unauthorized access....

### MT-US-003: Post Visibility Control

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Post Visibility Control - Public Posts** (V4: Access Control)
  - Public posts must be visible on timelines for all users....
- **Post Visibility Control - Followers-only Posts** (V4: Access Control)
  - Followers-only posts must be restricted to only the user's followers....
- **Post Visibility Control - Direct Messages** (V4: Access Control)
  - Direct messages must be delivered only to the intended recipients....

### MT-US-004: oEmbed Preview Cards

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Link Fetching for oEmbed Preview Cards** (V5: Validation, Sanitization and Encoding)
  - Links must be fetched securely to prevent unauthorized access or data exfiltration....
- **Validate oEmbed Preview Card Data** (V5: Validation, Sanitization and Encoding)
  - oEmbed preview card data must be validated to prevent malicious content from being displayed....
- **Prevent Cross-Site Scripting (XSS) in oEmbed Preview Cards** (V5: Validation, Sanitization and Encoding)
  - oEmbed preview cards must not allow for cross-site scripting (XSS) attacks....

### MT-US-005: LDAP Authentication

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |

**Sample RAG Requirements:**

- **LDAP Authentication Configuration Security** (V2: Authentication)
  - Configure LDAP server settings securely, including binding credentials and search filters....
- **LDAP Attribute Mapping Security** (V5: Validation, Sanitization and Encoding)
  - Map LDAP attributes securely, ensuring sensitive information is not exposed....
- **LDAP Fallback Authentication Security** (V2: Authentication)
  - Implement a secure fallback authentication mechanism in case LDAP authentication fails....

### MT-US-006: OIDC Provider Integration

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 4 | 1 | 3 | 2 | 25.00% | 33.33% | 28.57% |
| RAG | 5 | 1 | 4 | 2 | 20.00% | 33.33% | 25.00% |

**Sample RAG Requirements:**

- **OIDC Provider Configuration Secure Storage** (V12: Files and Resources)
  - OIDC provider configurations must be stored securely using a platform-specific secure storage mechanism (e.g., Keychain/DPAPI/Keystore)....
- **OAuth Flow Secure Redirects** (V3: Session Management)
  - The OAuth flow must redirect users to the OIDC provider's authorization endpoint securely using HTTPS....
- **Token Validation Securely** (V2: Authentication)
  - OIDC tokens must be validated securely using a trusted token validation mechanism to prevent token tampering....

### MT-US-007: Federation with Remote Instances

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 4 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Verify Remote Instance Signatures** (V2: Authentication)
  - Verify the digital signature of remote instances to ensure authenticity and integrity of received posts....
- **Implement Secure ActivityPub Protocol** (V9: Communication)
  - Implement the ActivityPub protocol securely, using HTTPS and authenticated mode (e.g., JSON Web Tokens) for all interactions with remote instances....
- **Validate Remote Instance Information** (V5: Validation, Sanitization and Encoding)
  - Validate the information received from remote instances, including their instance ID and user IDs, to prevent attacks such as instance spoofing....

### MT-US-008: Admin Moderation Tools

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 1 | 3 | 2 | 25.00% | 33.33% | 28.57% |

**Sample RAG Requirements:**

- **Secure User Authentication for Moderation Tools** (V2: Authentication)
  - Ensure admin authentication uses a secure password hashing algorithm with sufficient iterations....
- **Moderation Action Logging and Auditing** (V7: Error Handling and Logging)
  - Implement secure logging and auditing for moderation actions to detect and respond to potential security incidents....
- **Secure Data Storage for Moderation Tools** (V8: Data Protection)
  - Store moderation data securely to prevent unauthorized access and ensure data integrity....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| MT-US-003 | Post Visibility Control - Direct Messages. Direct ... | Visibility Enforcement at API Level. Post visibili... | 0.730 |
| MT-US-004 | Validate oEmbed Preview Card Data. oEmbed preview ... | oEmbed Content Sanitization. oEmbed preview card c... | 0.790 |
| MT-US-004 | Prevent Cross-Site Scripting (XSS) in oEmbed Previ... | HTML Sanitization for Cards. HTML content in oEmbe... | 0.723 |

## Configuration

```yaml
match_threshold: 0.8
partial_threshold: 0.7
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mastodon/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mastodon/ground_truth.json
```
