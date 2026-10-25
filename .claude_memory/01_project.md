# Project: SecReqGen

**MSc thesis** — University of Piraeus, MSc in Cybersecurity & Data Science.
Student: Georgios Georgopoulos (MPKED24005). Supervisor: Prof.
Kotzanikolaou. Working dir: `/Users/georgeg/Documents/Uni Docs/Thesis`.

## What it is

A Python CLI tool that generates **security requirements** for a software
project from **user stories**, using a Retrieval-Augmented Generation
(RAG = LLM + document retrieval) pipeline. It compares two modes:

- **Baseline:** zero-shot LLM generation (LLM = Large Language Model).
- **RAG:** same LLM, plus retrieved chunks from a project-specific
  documentation corpus injected into the prompt.

Each generated requirement is matched against a hand-curated **ground truth**
list via cosine similarity on sentence-transformer embeddings, producing
per-story precision/recall/F1 (F1 = harmonic mean of precision and recall).

## Original hypothesis (proposal, Greek + English in `1 - Plan/`)

"RAG-augmented LLM generation produces **better** security requirements than
zero-shot LLM generation, measured by F1 against CVE-derived ground truth."
(CVE = Common Vulnerabilities and Exposures, the NIST-curated vulnerability
catalog; NVD = National Vulnerability Database, the U.S. govt CVE
repository.) Implicit framing: a single uniform effect across projects.

## Current defended claim (post Path A N=20, 2026-05-05)

"On 10 hand-curated security-requirements datasets at N=20 paired runs,
RAG produces a **project-dependent** effect on F1. The multi-run paired-
statistics methodology cleanly identifies 4 projects where RAG
significantly helps (per-run d_z = +0.90 to +1.69, p<0.005), 2 where it
significantly hurts (d_z = -0.71 to -0.99, p<0.05), and 4 where it is
null. The pooled per-story test is null (p=0.528) because the
heterogeneity averages out — that null is a feature, not a bug, of the
honest framing."

Where d_z is paired Cohen's d (Lakens 2013) — the standardized mean
difference of paired observations.

## How the two differ

| Original | Current |
|---|---|
| Uniform "RAG helps" hypothesis | Conditional "RAG-helps-vs-hurts split" empirical finding |
| Empirical contribution primary | **Methodology contribution primary**, empirical heterogeneity finding secondary |
| Single-run, point estimate | Multi-run paired statistics with Wilcoxon primary + paired t-test sensitivity + Shapiro-Wilk normality |
| KB-size hypothesis ("more chunks → more benefit") | KB-size hypothesis **rejected**; mastodon (10 chunks) and gitlab (20 chunks) show large effects |
| Implicit model-invariance | qwen3.6 sub-test (2026-05-16) shows the per-project verdicts may be **model-specific**; scope qualifier added |

The thesis has been re-framed from "we proved RAG works" to
"we built the methodology that exposes when RAG helps and when it
hurts, and applied it to find that the effect is project-conditional."
This is a stronger and more honest claim than the original.
