# Phase 1 Final Evaluation Summary

**Date:** 2025-12-31
**Projects Evaluated:** Keycloak, Strapi
**RAG Knowledge Base:** 573 chunks (70 Keycloak docs, 3 Strapi docs, 2 system contexts)

## Comparison: Without RAG vs With RAG Knowledge Base

### Keycloak

| Metric | Without RAG | With RAG | Change |
|--------|-------------|----------|--------|
| Baseline F1 | 11.43% | 10.81% | -0.62% |
| RAG F1 | 13.95% | 10.53% | -3.42% |
| F1 Improvement | +22.1% | -2.6% | **Worse** |
| Thesis Target | MET | NOT MET | - |

### Strapi

| Metric | Without RAG | With RAG | Change |
|--------|-------------|----------|--------|
| Baseline F1 | 6.67% | 6.06% | -0.61% |
| RAG F1 | 18.18% | 12.12% | -6.06% |
| F1 Improvement | +172.7% | +100.0% | Lower but still MET |
| Thesis Target | MET | MET | - |
| Hallucination | 55% | 60% | +5% |

## Key Findings

### 1. RAG Knowledge Base Impact is Mixed

- **Strapi**: RAG still helps (+100% F1 improvement) but less than without explicit RAG context
- **Keycloak**: RAG with knowledge base actually hurts performance (-2.6%)

### 2. Possible Explanations

1. **Context Noise**: The 548 Keycloak doc chunks may be introducing noise that distracts from the user story
2. **Generic vs Specific**: Project documentation is generic (how to use), not security-specific (what vulnerabilities to prevent)
3. **Ground Truth Specificity**: CVE-derived requirements are very specific (e.g., "redirect URI must use exact string match") while docs discuss general patterns

### 3. What the Docs Contain vs What Ground Truth Needs

| Project | Docs Content | Ground Truth Focus |
|---------|--------------|-------------------|
| Keycloak | How to configure OIDC, grant types, endpoints | CVE-2023-6927: Redirect URI bypass patterns |
| Strapi | Permission engine architecture, CASL integration | CVE-2023-38507: Mass assignment prevention |

### 4. LLM Variability

- Results vary between runs even with same inputs
- Multiple runs needed for statistical significance
- Temperature setting (0.1) may not be low enough

## Recommendations for Thesis

1. **Ingest Security Standards, Not Just Project Docs**
   - OWASP ASVS requirements
   - CWE database entries
   - Security best practices guides

2. **Create Domain-Specific RAG Content**
   - CVE descriptions and mitigations
   - Security audit reports
   - Vulnerability patterns (not just API docs)

3. **Run Multiple Trials**
   - 5-10 runs per configuration
   - Report mean and standard deviation
   - Use statistical significance tests

4. **Tune Retrieval Parameters**
   - Adjust top_k (number of chunks retrieved)
   - Filter by document type
   - Experiment with similarity thresholds

## Files Generated

```
keycloak/
├── results/                    # Initial evaluation (without RAG KB)
│   ├── keycloak_evaluation_v2_*.md
│   └── keycloak_evaluation_v2_*.json
└── results_with_rag/           # With RAG knowledge base
    ├── keycloak_with_rag_*.md
    └── keycloak_with_rag_*.json

strapi/
├── results/                    # Initial evaluation
│   ├── strapi_evaluation_*.md
│   └── strapi_evaluation_*.json
└── results_with_rag/           # With RAG knowledge base
    ├── strapi_with_rag_*.md
    └── strapi_with_rag_*.json
```

## Conclusion

The initial hypothesis that "adding project documentation to RAG improves security requirement generation" is **not fully supported** by this experiment. While Strapi shows improvement, Keycloak shows degradation.

**Next steps should focus on:**
1. Ingesting security-specific content (not general API docs)
2. Statistical validation with multiple runs
3. Retrieval parameter tuning
