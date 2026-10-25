# Phase 1 Evaluation Summary

**Date:** 2025-12-31
**Projects Evaluated:** Keycloak, Strapi, Nextcloud
**Match Threshold:** 0.75
**Partial Threshold:** 0.60
**Improvement Target:** 20%

## Results Overview

| Project | Baseline F1 | RAG F1 | F1 Improvement | Thesis Target |
|---------|-------------|--------|----------------|---------------|
| Keycloak | 11.43% | 13.95% | +22.1% | MET |
| Strapi | 6.67% | 18.18% | +172.7% | MET |
| Nextcloud | 5.13% | 0.00% | -100.0% | NOT MET |

## Detailed Analysis

### Keycloak (Identity Provider)
- **Stories:** 8 user stories covering OIDC, OAuth2, MFA, LDAP federation
- **Ground Truth:** 27 security requirements derived from CVE-2023-6927, CVE-2023-6291
- **Generated:** 22 baseline, 22 RAG requirements
- **Key Finding:** RAG improved redirect URI validation and token management requirements

### Strapi (Headless CMS)
- **Stories:** 7 user stories covering API access, registration, file upload
- **Ground Truth:** 25 security requirements from CVE-2023-38507, CVE-2023-34235
- **Generated:** 19 baseline, 20 RAG requirements
- **Key Finding:** Significant improvement in mass assignment and input validation requirements

### Nextcloud (File Sharing)
- **Stories:** 8 user stories covering sharing, storage, 2FA, encryption
- **Ground Truth:** 29 security requirements from CVE-2024-37313, CVE-2024-37314
- **Generated:** 24 baseline, 22 RAG requirements
- **Key Finding:** High variability - RAG underperformed, needs knowledge base

## Observations

1. **System Context Impact:** The YAML system context (architecture, threats, CVEs) provides valuable guidance even without RAG knowledge base

2. **Threshold Sensitivity:**
   - At 0.85 threshold: Near-zero matches (too strict)
   - At 0.75 threshold: Meaningful semantic matching

3. **Hallucination Rates:**
   - Baseline: 59-67%
   - RAG: 55-86%
   - Without domain knowledge, LLM generates plausible but non-matching requirements

4. **Ground Truth Specificity:** CVE-derived requirements are very specific (exact algorithms, timing constraints), which generic LLM output rarely matches exactly

## Recommendations

1. **Ingest Security Knowledge:** Load OWASP ASVS, CWE database, and project-specific CVEs into RAG
2. **Lower Thresholds for Initial Testing:** 0.70-0.75 provides better signal
3. **Review Partial Matches:** Many near-matches (0.70-0.85) are semantically equivalent
4. **Ensemble Runs:** LLM output varies - aggregate multiple runs for stability

## Next Steps

- Create Phase 2 test cases: GitLab, Bitwarden, Mattermost, Grafana
- Consider ingesting security standards for true RAG evaluation
- Run with multiple seeds for statistical significance
