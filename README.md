# 🛡️ HallucinationGuard

**Automated LLM Claim Verification & Faithfulness Audit Console**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Community_Cloud-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-DeBERTa--v3-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![HuggingFace](https://img.shields.io/badge/Transformers-NLI_Cross--Encoder-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)
![License: MIT](https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge)

HallucinationGuard is an evidence-based AI verification engine designed to detect fabricated, exaggerated, or unsupported claims in Large Language Model (LLM) outputs. Given a trusted **ground-truth source** (raw text or uploaded PDF) and an **AI-generated answer**, it breaks the response into atomic claims, retrieves the closest supporting evidence, and scores each claim using **Natural Language Inference (NLI)**.

> **Live Demo:** [Launch HallucinationGuard](https://hallucination-guard-s-dey21.streamlit.app)

---

## 🎯 Why This Project Matters

Generative AI models often sound confident even when inventing numbers, contradicting source reports, or adding unverified facts. In high-stakes environments—such as **cybersecurity incident reporting, healthcare, finance, and RAG pipelines**—a single hallucinated detail can cause critical errors.

HallucinationGuard serves as a transparent **evaluation and safety layer** that quantifies how faithful an AI answer is to its source document before a human or downstream system trusts it.

---

## ✨ Key Features

- **Two-Stage Verification Pipeline:** Combines lightweight **TF-IDF cosine-similarity retrieval** with a **DeBERTa-v3 NLI cross-encoder** (`cross-encoder/nli-deberta-v3-small`).
- **Atomic Claim Classification:** Categorizes every sentence into:
  - 🟢 **Supported (Entailment):** Confirmed by the source document.
  - 🟡 **Ambiguous (Neutral):** Neither confirmed nor denied by the provided source.
  - 🔴 **Hallucinated (Contradiction):** Directly contradicts the ground-truth text.
- **PDF Ground-Truth Support:** Upload reference PDFs directly; text is extracted automatically via `pypdf`.
- **Analyst Console UI:** Dark-mode dashboard featuring a radial **Trust / Faithfulness Score** gauge, matched source evidence windows, and inline probability bars (`ENTAILMENT`, `NEUTRAL`, `CONTRADICTION`).
- **Configurable NLI Sensitivity:** Tune entailment and contradiction thresholds in real time from the sidebar.
- **Built-in Demo Scenarios:** One-click test cases covering Cloud Security Incident Reports, ML Model Summaries, and Space Exploration Briefs.
- **Exportable Audit Logs:** Download full verification reports in **CSV** or **JSON** format.

---

## 🧠 Architecture & Pipeline

```text
┌─────────────────────────┐     ┌─────────────────────────┐
│  Ground Truth Source    │     │   AI-Generated Output   │
│  (Text / Uploaded PDF)  │     │    (Claimed Summary)    │
└───────────┬─────────────┘     └───────────┬─────────────┘
            │                               │
            ▼                               ▼
  Overlapping Evidence            Atomic Sentence Splitting
    Window Chunking                   (Claim Extraction)
            │                               │
            └───────────────┬───────────────┘
                            ▼
             TF-IDF + Cosine Similarity
           (Best Evidence Window Retrieval)
                            │
                            ▼
          cross-encoder/nli-deberta-v3-small
          (Entailment / Neutral / Contradiction)
                            │
                            ▼
        Faithfulness Score (0–100%) + Audit UI
         (Radial Gauge • Cards • CSV/JSON Logs)
