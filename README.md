<div align="center">

# 🛡️ HallucinationGuard

### Automated LLM Claim Verification & Faithfulness Audit Console

*Catch fabricated, exaggerated, and unsupported AI outputs before they reach production.*

<p>
  <a href=https://hallucination-guard-s-dey21.streamlit.app>
    <img src="https://img.shields.io/badge/▶_LIVE_DEMO-Streamlit_Cloud-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Demo" />
  </a>
  <a href="https://github.com/sayantandey21/hallucination-guard">
    <img src="https://img.shields.io/github/stars/sayantandey21/hallucination-guard?style=for-the-badge&color=FACC15&logo=github" alt="GitHub Stars" />
  </a>
  <a href="https://github.com/sayantandey21/hallucination-guard/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge" alt="MIT License" />
  </a>
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-1.35+-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/PyTorch-DeBERTa--v3-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" />
  <img src="https://img.shields.io/badge/HuggingFace-NLI_Cross--Encoder-FFD21E?style=flat-square&logo=huggingface&logoColor=black" />
  <img src="https://img.shields.io/badge/scikit--learn-TF--IDF-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/PDF_Parsing-pypdf-0EA5E9?style=flat-square" />
</p>

<p>
  <a href="#-overview">Overview</a> •
  <a href="#-why-this-matters">Why This Matters</a> •
  <a href="#-system-architecture">Architecture</a> •
  <a href="#-verification-pipeline">Pipeline Details</a> •
  <a href="#-features">Features</a> •
  <a href="#-scoring-methodology">Scoring</a> •
  <a href="#-sample-walkthrough">Demo Output</a> •
  <a href="#-conclusion--key-takeaways">Conclusion</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-roadmap">Roadmap</a>
</p>

</div>

---

## 📌 Overview

**HallucinationGuard** is an evidence-based AI reliability and fact-checking console built with **Python**, **Streamlit**, **scikit-learn**, and **PyTorch/Hugging Face Transformers**. Instead of guessing whether text "sounds true" based on writing style, it verifies every single sentence in an **AI-generated response** against a trusted **ground-truth source document** (plain text or uploaded PDF).

By combining lightweight **TF-IDF cosine-similarity evidence retrieval** with a **DeBERTa-v3 Natural Language Inference (NLI) cross-encoder**, the console classifies every atomic claim as:

- 🟢 **Supported (Entailment):** Directly confirmed by the provided source.
- 🟡 **Ambiguous (Neutral):** Neither confirmed nor contradicted by the source (unverified extra information).
- 🔴 **Hallucinated (Contradiction):** Directly contradicts facts stated in the ground-truth text.

---

## 🎯 Why This Matters

> [!IMPORTANT]
> **Large Language Models do not reliably say "I don't know."** They routinely generate fluent, authoritative sentences that invent numbers, alter timelines, or invert security conclusions.

In high-trust domains, a single hallucinated claim can cause serious real-world harm:

| Domain | Real-World Hallucination Risk |
| :--- | :--- |
| **Cybersecurity & SOC** | An AI summary falsely claims *"no customer authentication tokens were exposed"* during an incident report. |
| **Healthcare & Clinical Notes** | An LLM modifies a dosage or invents a symptom not present in the doctor's transcript. |
| **Finance & Compliance** | Automated reporting fabricates a revenue figure or misquotes a policy clause. |
| **RAG Chatbots** | A retrieval-augmented assistant answers beyond the retrieved PDF context without flagging uncertainty. |

HallucinationGuard acts as a transparent **evaluation and safety layer** that quantifies **how grounded** an AI answer is before a human or downstream system trusts it.

---

## 🧠 System Architecture

```mermaid
flowchart TD
    subgraph Inputs
        A[📄 Ground Truth Source<br/>Raw Text or Uploaded PDF]
        B[🤖 AI-Generated Answer<br/>LLM Output to Audit]
    end

    subgraph Preprocessing
        A --> C[PDF Extraction via pypdf<br/>& Overlapping Sentence Chunking]
        B --> D[Atomic Sentence Splitting<br/>Claim Extraction]
    end

    subgraph Verification Engine
        C --> E[TF-IDF Vectorizer &<br/>Cosine Similarity Retrieval]
        D --> E
        E --> F[Best Source Window<br/>per Claim]
        F --> G[DeBERTa-v3 NLI Cross-Encoder<br/>cross-encoder/nli-deberta-v3-small]
    end

    subgraph Output & Reporting
        G --> H[🟢 Entailment<br/>Supported]
        G --> I[🟡 Neutral<br/>Ambiguous]
        G --> J[🔴 Contradiction<br/>Hallucinated]
        H & I & J --> K[Weighted Faithfulness Score<br/>0–100% + Radial Gauge]
        K --> L[Claim Cards • Analytics Matrix<br/>CSV & JSON Audit Logs]
    end
