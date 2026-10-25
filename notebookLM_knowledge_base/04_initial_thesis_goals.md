**Title:** AI-Augmented Security Requirements Engineering: Evaluating RAG-Enhanced LLMs for Context-Aware Security Analysis in Agile Development

**Student:** [Your Name]  
**Supervisor:** Prof. Panagiotis Kotzanikolaou  
**Department:** [Your Department]  
**Duration:** 6 months  
**Date:** [Current Date]

---

## 1. Introduction and Motivation

Modern agile software development produces features at a velocity that security teams cannot match. A security engineer reviewing 50-100 user stories per sprint—each requiring 30-60 minutes of manual analysis—creates a significant bottleneck in the Secure Software Development Lifecycle (SSDLC). This manual process is time-consuming, error-prone, and fails to systematically leverage organizational knowledge.

This thesis investigates whether **Retrieval-Augmented Generation (RAG)** can significantly improve LLM-generated security requirements compared to zero-shot LLM generation. By injecting organizational context—including security policies, system architecture constraints, and historical documentation—the system aims to produce requirements that are both **more accurate** and **more specific** to the target environment.

---

## 2. Problem Statement

Current challenges in security requirements engineering include:

**Manual Analysis Bottleneck:** Security teams cannot keep pace with feature development velocity, creating delays in release cycles.

**Generic AI Outputs:** Zero-shot LLM queries produce generic security advice (e.g., "validate input") that lacks organizational and architectural specificity.

**Knowledge Fragmentation:** Security expertise, policies, architectural decisions, and incident history exist in organizational silos and are underutilized during requirement generation.

**Lack of Traceability:** Requirements often lack clear links to source documentation, making validation and auditing difficult.

---

## 3. Research Questions

**RQ1 (Efficacy - Recall):**  
> To what extent can a RAG-LLM framework achieve **Recall** comparable to documented security requirements when evaluated against the OWASP ASVS standard?

**RQ2 (Value of RAG - Precision):**  
> Does the injection of organizational and architectural knowledge via RAG significantly reduce **False Positive** and **Hallucination** rates compared to zero-shot LLM generation?

**RQ3 (Specificity):**  
> Does RAG-augmented generation produce more **implementation-specific** requirements (referencing actual technologies, constraints, and configurations) than zero-shot generation?

---

## 4. Proposed Solution

### 4.1 System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                       INPUT LAYER                           │
│  User Stories │ Security Policies │ SYSTEM ARCHITECTURE     │
│               │ Standards (OWASP) │ (Tech Stack, IAM, Cloud)│
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│               DOCUMENT PROCESSING PIPELINE                  │
│   • Multi-format ingestion (MD, PDF, DOCX, YAML)           │
│   • Architecture-aware chunking                             │
│   • Metadata tagging (doc_type, system_component)          │
│   • Embedding generation                                    │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                VECTOR DATABASE (ChromaDB)                   │
│   • Semantic search with metadata filtering                 │
│   • Multi-index: Policies | Architecture | Standards        │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                  LLM PROCESSING LAYER                       │
│   • Security-focused prompt engineering                     │
│   • Structured output enforcement (JSON schema)             │
│   • Local model deployment (Llama 3 8B / Mistral 7B)       │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                      OUTPUT LAYER                           │
│   Primary: Security Requirements (ASVS-mapped)              │
│   Secondary: Threat Agent Category Mapping                  │
│   Format: Structured JSON for downstream integration        │
└─────────────────────────────────────────────────────────────┘
```

### 4.2 Critical Addition: System Architecture Context

**The Context Gap Problem:**  
A user story like *"As a user, I want to upload a profile picture"* combined only with generic policies yields generic output (*"Ensure the file is safe"*).

**Solution - System Context Module:**  
The RAG pipeline must ingest **architectural context** including:

| Context Type | Examples | Why It Matters |
|--------------|----------|----------------|
| Cloud Provider | AWS, Azure, GCP | Storage recommendations (S3 ACLs, Azure Blob policies) |
| Tech Stack | Java/Spring, Node.js, Python/Django | Framework-specific security patterns |
| IAM Solution | Keycloak, Auth0, Cognito, Custom | Authentication requirement specificity |
| Data Classification | PII, Financial, Public | Compliance-driven requirements |
| Existing Security Controls | WAF, API Gateway, SIEM | Avoid redundant requirements |

**Implementation:**  
Create a **System Context Document** (YAML/JSON) that is always retrieved and injected into the prompt, ensuring every generation is grounded in the target system's reality.

### 4.3 Core Components

**RAG Pipeline:**
- Ingest organizational documentation with metadata tagging
- Separate indices for: Policies, Architecture, Standards (OWASP ASVS)
- Hybrid retrieval: semantic search + metadata filtering
- Always include System Context in retrieval results

**LLM Processing:**
- Local models (Llama 3 8B or Mistral 7B) for data privacy
- Prompt engineering with structured output enforcement
- JSON schema validation for consistent output format

**Output Generation:**
- Security requirements mapped to OWASP ASVS categories
- Each requirement includes: description, acceptance criteria, source references, ASVS ID
- Secondary: Threat agent category mapping (format compatible with Prof. Kotzanikolaou's capability vector methodology)

### 4.4 Threat Agent Category Mapping

**Scope Clarification:** The system maps requirements to **Threat Agent Categories**, not individual actors.

**Output Format (aligned with Capability Vector methodology):**
```json
{
  "requirement_id": "REQ-001",
  "relevant_threat_categories": [
    {
      "category": "External Cybercriminal",
      "attack_vector": "Network",
      "complexity_capability": "Low-Medium",
      "relevance_ranking": 1
    },
    {
      "category": "Malicious Insider", 
      "attack_vector": "Local",
      "complexity_capability": "Low",
      "relevance_ranking": 2
    }
  ]
}
```

**Important Limitation:** The `relevance_ranking` is a qualitative ordering derived from the LLM's reasoning process, NOT a calibrated statistical probability. LLMs cannot reliably output meaningful probability scores. This ranking serves as a **prioritization signal for human analysts**, not a quantitative risk metric.

**Note:** Full threat modeling and attack path generation remain **out of scope**.

---

## 5. Methodology

### 5.1 Experimental Design

**Comparative Baseline Approach:**  
To scientifically prove that RAG adds value, the system will be evaluated against a **Zero-Shot Baseline**:

| Condition | Description |
|-----------|-------------|
| **Baseline (Zero-Shot)** | Same LLM, same prompt structure, but NO RAG retrieval—only the user story |
| **Treatment (RAG-Enhanced)** | Full system with organizational context, architecture, and policy retrieval |

This design allows direct measurement of RAG's contribution.

### 5.2 Dataset Construction

**Primary Dataset: OWASP Juice Shop (Ground Truth)**

OWASP Juice Shop is an intentionally vulnerable application with:
- Documented vulnerabilities and required fixes
- Known security requirements for each feature
- Established ground truth for evaluation

**Approach:**
1. Reverse-engineer ~25 user stories from Juice Shop features
2. Map existing vulnerability documentation to expected security requirements
3. Use documented fixes as ground truth for Recall calculation

**Secondary Dataset: Synthetic High-Risk Stories (15+)**

To ensure evaluation rigor, create synthetic stories covering:

| Risk Category | Example Story | Expected Requirements |
|---------------|---------------|----------------------|
| PII Handling | "As a user, I want to update my home address" | Encryption at rest, audit logging, access controls |
| Financial Transactions | "As a user, I want to transfer money to another account" | MFA, transaction limits, fraud detection hooks |
| File Uploads | "As a user, I want to upload documents for verification" | Magic byte validation, size limits, malware scanning |
| Privilege Escalation | "As an admin, I want to grant moderator rights to users" | RBAC validation, audit trail, separation of duties |
| API Integration | "As a developer, I want to integrate with payment provider X" | API key rotation, TLS enforcement, webhook validation |

**Total Dataset: 40+ user stories** (25 Juice Shop + 15 synthetic)

### 5.3 Evaluation Metrics

**Primary Metrics (Information Retrieval):**

| Metric | Formula | Target |
|--------|---------|--------|
| **Recall** | (True Positives) / (True Positives + False Negatives) | ≥ 0.75 |
| **Precision** | (True Positives) / (True Positives + False Positives) | ≥ 0.70 |
| **F1 Score** | 2 × (Precision × Recall) / (Precision + Recall) | ≥ 0.72 |
| **Hallucination Rate** | (Fabricated/Irrelevant Requirements) / (Total Generated) | ≤ 0.15 |

**Evaluation Logic (Automated Semantic Matching):**

Calculation of True Positives will NOT rely on exact string matching. A ground truth requirement like *"Implement input validation to prevent XSS"* and a generated requirement *"Sanitize user input to block cross-site scripting attacks"* are semantically equivalent but would fail string comparison.

**Solution — Semantic Similarity Evaluation:**
1. Both Generated Requirement and Ground Truth Requirement are embedded into vectors (using SBERT)
2. Cosine Similarity is calculated between vectors
3. Matches with **similarity > 0.85** are counted as True Positives
4. Matches between 0.70-0.85 are flagged for manual review

**Calibration:** A random sample of 50 automated matches will be manually reviewed to validate and calibrate the similarity threshold before final metric calculation.

**Definitions:**
- **True Positive:** Generated requirement is semantically equivalent to ground truth (cosine similarity > 0.85)
- **False Positive:** Generated requirement has no semantic match in ground truth (irrelevant or fabricated)
- **False Negative:** Ground truth requirement has no semantic match in generated output

**Secondary Metrics:**

| Metric | Description | Measurement |
|--------|-------------|-------------|
| **Specificity Score** | % of requirements referencing specific technologies/configurations | Manual review of sample |
| **Traceability** | % of requirements with valid source document references | Automated check |
| **RAG Improvement Delta** | (RAG F1 - Baseline F1) / Baseline F1 | Target: ≥ 20% improvement |

**Qualitative Validation:**
- Expert review of 10 randomly selected outputs (2-3 security professionals)
- Focus on: actionability, clarity, implementation feasibility
- Used for sanity check, not primary evaluation

### 5.4 Development Phases

**Phase 1: Foundation (Weeks 1-4)**
- Literature review: RAG architectures, LLMs for security, requirements engineering
- Dataset construction: Juice Shop analysis + synthetic story creation
- Ground truth documentation
- Environment setup, technology selection finalization

**Phase 2: Core Implementation (Weeks 5-12)**
- Document ingestion pipeline with metadata tagging
- System Context module implementation
- ChromaDB configuration with multi-index setup
- LLM integration with structured output enforcement
- Baseline (zero-shot) implementation for comparison
- Requirements generation module
- Threat agent category mapping

**Phase 3: Evaluation (Weeks 13-18)**
- Run baseline (zero-shot) on full dataset
- Run RAG-enhanced system on full dataset
- Calculate Precision, Recall, F1, Hallucination Rate
- Expert validation of sample outputs
- Statistical comparison of conditions
- Iteration based on findings

**Phase 4: Documentation (Weeks 19-24)**
- Thesis writing with full results analysis
- Comparative analysis presentation
- Defense preparation

---

## 6. Technical Decisions

| Decision | Choice | Rationale | Risk Mitigation |
|----------|--------|-----------|-----------------|
| Vector Database | ChromaDB | Lightweight, Python-native, metadata filtering | Monitor retrieval quality; fallback to Qdrant if needed |
| Embedding Model | **all-mpnet-base-v2** | Better semantic nuance than MiniLM; critical for distinguishing "authorization" vs "authentication" | Alternative: BAAI/bge-small-en-v1.5 if multilingual needed |
| LLM | Llama 3 8B / Mistral 7B | Local deployment, privacy, 8k context window | Fallback to API for validation experiments |
| Output Format | JSON with schema validation | Ensures consistent, parseable output for metrics | |
| Framework | LangChain | Mature RAG orchestration | |
| **Reranking** | BGE-Reranker (optional) | Mitigates "Lost in the Middle" phenomenon when context is large | Implement if retrieval quality degrades |

**Explicit Non-Goals:**
- No custom embedding model fine-tuning
- No LLM fine-tuning (prompt engineering only)
- No web UI (CLI tool is the target; web UI is future work)
- No live integrations with external systems (Jira API, GitHub Actions webhooks, etc.)
- No full threat modeling or attack path generation

---

## 7. Expected Contributions

This thesis delivers **two complementary outputs**: scientific evidence validating the approach, and a functional software tool ready for real-world pilot deployment.

### 7.1 Scientific Contributions

1. **Empirical Evidence:** Quantified comparison of RAG-enhanced vs. zero-shot LLM security requirement generation
2. **Methodology:** Reproducible evaluation framework using Precision/Recall against OWASP ASVS
3. **Architecture Pattern:** Documented approach for injecting System Context into security-focused RAG

### 7.2 Software Tool Contributions

1. **Production-Ready CLI Tool:** A functional, documented command-line application that security engineers can use immediately
2. **Modular Architecture:** Extensible design allowing organizations to plug in their own documentation, policies, and system context
3. **Prompt Templates:** Security-domain optimized prompts with structured JSON output
4. **Configuration Framework:** YAML-based configuration for different organizational contexts and tech stacks

**Tool Features:**
- Ingest organizational documentation (policies, architecture docs, standards)
- Process user stories from file or interactive input
- Generate structured security requirements with ASVS mapping
- Output threat agent category mappings
- Export results in JSON/Markdown formats
- Human review workflow support (approve/reject/modify generated requirements)

### 7.3 Secondary Contributions

1. **Threat Agent Mapping Method:** Structured output format compatible with capability vector methodologies
2. **Annotated Dataset:** 40+ user stories with ground truth requirements (potential open-source release)
3. **Integration Guidelines:** Documentation for SSDLC adoption and CI/CD pipeline integration

### 7.4 Deliverables

| Deliverable | Type | Description |
|-------------|------|-------------|
| Thesis Document | Academic | Complete thesis with experimental results and analysis |
| **SecReqGen Tool** | Software | Packaged CLI application with documentation |
| Source Code | Software | Clean, documented, reproducible implementation (GitHub) |
| User Guide | Documentation | Installation, configuration, and usage instructions |
| Evaluation Dataset | Research | User stories + ground truth requirements |
| Results Data | Research | Raw experimental data for reproducibility |

---

## 8. Risk Mitigation

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| LLM hallucination | High | High | RAG grounding + hallucination metric + structured output validation |
| Poor retrieval quality | Medium | High | Test multiple embedding models; hybrid search; chunking optimization |
| **Context window overflow** | Medium | High | "Lost in the Middle" effect when injecting too much context. Mitigate with document summarization, chunk limiting (top-k=5), or BGE-Reranker to prioritize critical chunks |
| Expert availability | Medium | Medium | Plan early; limit to 10 outputs for review; leverage professional network |
| Scope creep | Medium | High | Explicit non-goals defined; weekly checkpoint reviews |
| Ground truth ambiguity | Medium | Medium | Two reviewers for ground truth validation; clear coding guidelines |
| Semantic similarity threshold | Medium | Medium | Calibrate threshold on 50-sample manual review before final evaluation |

---

## 9. Limitations (Acknowledged)

1. **Dataset Size:** 40 stories is sufficient for initial validation but not for broad statistical generalization
2. **Single LLM Family:** Results validated on Llama 3/Mistral; may vary with other model families
3. **Ground Truth Subjectivity:** Security requirements have inherent subjectivity; mitigated by ASVS mapping and dual-reviewer validation
4. **Semantic Similarity Threshold:** The 0.85 cosine similarity threshold is heuristic; calibrated but not universally optimal
5. **Threat Agent Rankings:** Qualitative prioritization only, not calibrated probabilities
6. **No Production Validation:** System tested in controlled environment; real-world SSDLC integration is future work

---

## 10. Resources Required

- **Hardware:** GPU-enabled workstation or cloud GPU (8GB+ VRAM for Llama 3 8B)
- **Software:** Python, LangChain, ChromaDB, Ollama
- **Data:** OWASP Juice Shop documentation, OWASP ASVS, sample security policies
- **Human Resources:** 2-3 security professionals for qualitative validation (~4 hours total)

---

## 11. Timeline Summary

| Phase | Weeks | Key Milestones |
|-------|-------|----------------|
| Foundation | 1-4 | Literature review, dataset constructed, ground truth documented, environment ready |
| Implementation | 5-12 | RAG pipeline complete, baseline implemented, system generating outputs |
| Evaluation | 13-18 | Full experimental runs, metrics calculated, expert validation, results analyzed |
| Documentation | 19-24 | Thesis written, statistical analysis complete, defense prepared |

---

## 12. Conclusion

This thesis delivers both **scientific evidence** and a **functional software tool** for AI-augmented security requirements engineering.

**Scientific Contribution:** By comparing RAG-enhanced generation against a zero-shot baseline using rigorous Information Retrieval metrics (Precision, Recall, F1), this work provides empirical evidence for whether organizational context injection genuinely improves AI-assisted security analysis. The semantic similarity evaluation methodology ensures results are meaningful despite the inherent variability in natural language.

**Practical Contribution:** The SecReqGen tool provides security engineers with an immediately usable application that addresses real bottlenecks in the SSDLC. Its modular architecture allows organizations to customize the system with their own policies, architecture documentation, and standards.

**Future Extensions:** The architecture explicitly supports future integration with Prof. Kotzanikolaou's threat assessment methodology, automated threat modeling, and CI/CD pipeline integration—providing a foundation for continued research and development beyond this thesis.

---

**Supervisor Approval:** ___________________  
**Date:** ___________________