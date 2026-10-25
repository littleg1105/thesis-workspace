# Evaluation Report: RAG vs Baseline Comparison

**Generated:** 2025-12-31 21:02:04
**Stories Evaluated:** 8

> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold

## Aggregate Metrics

| Metric | Baseline | RAG | Delta | Improvement |
|--------|----------|-----|-------|-------------|
| Precision | 11.76% | 11.76% | +0.00% | +0.0% |
| Recall | 10.53% | 10.00% | -0.53% | -5.0% |
| F1 Score | 11.11% | 10.81% | -0.30% | -2.7% |
| Hallucination Rate | 65.22% | 68.18% | +2.96% | - |

### Generation Summary

- **Baseline Requirements Generated:** 23
- **RAG Requirements Generated:** 22
- **Ground Truth Requirements:** 25

## Per-Story Results

### MT-US-001: User Registration and Verification

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure User Registration and Verification** (V2: Authentication)
  - Implement secure user registration and verification to prevent unauthorized account creation....
- **Password Storage and Hashing** (V6: Stored Cryptography)
  - Store user passwords securely using a strong hashing algorithm....

### MT-US-002: Media Attachment Upload

**Ground Truth:** 4 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 2 | 0 | 2 | 4 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 1 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Media Attachment Upload** (V5: Validation, Sanitization and Encoding)
  - Implement secure media attachment upload functionality to prevent unauthorized file uploads and ensure proper processing of uploaded files....
- **Media Processing Security** (V8: Data Protection)
  - Implement secure media processing to prevent unauthorized access or manipulation of uploaded files....

### MT-US-003: Post Visibility Control

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 4 | 0 | 3 | 2 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Post Visibility Control - Public Posts** (V4: Access Control)
  - Public posts must be visible on timelines, ensuring users can share content publicly....
- **Post Visibility Control - Followers-only Posts** (V4: Access Control)
  - Followers-only posts must be restricted to only the user's followers, ensuring sensitive content is not publicly accessible....
- **Post Visibility Control - Direct Messages** (V4: Access Control)
  - Direct messages must be restricted to only the intended recipients, ensuring sensitive communication is secure....

### MT-US-004: oEmbed Preview Cards

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |
| RAG | 2 | 0 | 2 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure Link Fetching** (V5: Validation, Sanitization and Encoding)
  - When fetching link metadata, ensure that the request is made securely using HTTPS and validate the server's SSL/TLS certificate....
- **Input Validation for Link Metadata** (V5: Validation, Sanitization and Encoding)
  - Validate the input link metadata to prevent malicious data injection attacks....

### MT-US-005: LDAP Authentication

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 1 | 1 | 1 | 50.00% | 50.00% | 50.00% |

**Sample RAG Requirements:**

- **LDAP Authentication Configuration** (V2: Authentication)
  - Implement a secure configuration for LDAP server settings, including encryption and authentication mechanisms....
- **LDAP Attribute Mapping** (V5: Validation, Sanitization and Encoding)
  - Map LDAP attributes to Mastodon user attributes, ensuring that sensitive information is not exposed....
- **Fallback to Local Authentication** (V3: Session Management)
  - Implement a fallback mechanism to local authentication if LDAP login fails, ensuring that users can still access the system....

### MT-US-006: OIDC Provider Integration

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 1 | 2 | 2 | 33.33% | 33.33% | 33.33% |

**Sample RAG Requirements:**

- **OIDC Provider Configuration Security** (V2: Authentication)
  - Configure OIDC providers securely to prevent unauthorized access and ensure token validation....
- **OAuth Flow Security** (V2: Authentication)
  - Implement the OAuth flow securely to prevent unauthorized access and ensure token validation....
- **Token Validation Security** (V2: Authentication)
  - Validate OIDC tokens securely to prevent unauthorized access and ensure the security of user authentication....

### MT-US-007: Federation with Remote Instances

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 0 | 2 | 2 | 0.00% | 0.00% | 0.00% |
| RAG | 3 | 0 | 3 | 3 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Verify Remote Instance Identity** (V2: Authentication)
  - Verify the identity of remote instances to prevent man-in-the-middle attacks and ensure only trusted instances are federated with....
- **Validate Remote User Requests** (V2: Authentication)
  - Validate remote user requests to prevent unauthorized users from being added to the federation....
- **Protect Federation Data** (V8: Data Protection)
  - Protect federation data to prevent unauthorized access or modification....

### MT-US-008: Admin Moderation Tools

**Ground Truth:** 3 requirements

| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |
|------|-----------|----|----|----|-----------|---------|----|
| Baseline | 3 | 1 | 1 | 1 | 50.00% | 50.00% | 50.00% |
| RAG | 3 | 0 | 1 | 1 | 0.00% | 0.00% | 0.00% |

**Sample RAG Requirements:**

- **Secure User Authentication for Moderation Actions** (V2: Authentication)
  - Ensure that only authenticated and authorized admins can perform moderation actions....
- **Validate and Sanitize User Input for Moderation Actions** (V5: Validation, Sanitization and Encoding)
  - Ensure that user input for moderation actions is validated and sanitized to prevent malicious data injection....
- **Implement Secure Logging and Error Handling for Moderation Actions** (V7: Error Handling and Logging)
  - Ensure that moderation actions are properly logged and error handling is implemented to prevent sensitive information disclosure....

## Partial Matches (Manual Review Required)

These matches scored between 0.70-0.85 similarity and need human review:

| Story | Generated | Ground Truth | Similarity |
|-------|-----------|--------------|------------|
| MT-US-002 | Media Processing Security. Implement secure media ... | Media Processing Sandbox. Image/video processing m... | 0.655 |
| MT-US-003 | Post Visibility Control - Direct Messages. Direct ... | Direct Message Privacy. Direct messages must be en... | 0.731 |
| MT-US-005 | Fallback to Local Authentication. Implement a fall... | LDAP Credential Protection. LDAP bind credentials ... | 0.604 |
| MT-US-008 | Secure User Authentication for Moderation Actions.... | Admin Action Authorization. Moderation actions mus... | 0.726 |
| MT-US-008 | Implement Secure Logging and Error Handling for Mo... | Moderation Audit Trail. All moderation actions mus... | 0.724 |

## Configuration

```yaml
match_threshold: 0.75
partial_threshold: 0.6
improvement_threshold: 1.2
stories_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mastodon/user_stories.json
ground_truth_path: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mastodon/ground_truth.json
```
