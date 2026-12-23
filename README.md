<div align="center">

<!-- Animated Hero Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0284c7,50:0ea5e9,100:10b981&height=180&section=header&text=HallucinationGuard&fontSize=52&fontColor=ffffff&fontAlignY=38&desc=LLM%20Claim%20Verification%20%26%20Faithfulness%20Audit%20Console&descAlignY=62&descSize=18" width="100%" />

<!-- Typing Tagline -->
<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=18&pause=1200&color=38BDF8&center=true&vCenter=true&width=680&lines=Catch+Fabricated+LLM+Outputs+Before+They+Ship;TF-IDF+Evidence+Retrieval+%2B+DeBERTa-v3+NLI;Real-Time+Faithfulness+Scoring+%26+PDF+Auditing" alt="Typing SVG" />
</a>

<br/><br/>

<!-- Quick Action Buttons -->
<p>
  <a href="YOUR_STREAMLIT_URL_HERE">
    <img src="https://img.shields.io/badge/▶_LIVE_DEMO-Streamlit_Cloud-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  </a>
  <a href="https://github.com/sayantandey21/hallucination-guard">
    <img src="https://img.shields.io/github/stars/sayantandey21/hallucination-guard?style=for-the-badge&color=FACC15&logo=github" />
  </a>
  <a href="https://github.com/sayantandey21/hallucination-guard/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge" />
  </a>
</p>

<!-- Tech Badges -->
<p>
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/PyTorch-DeBERTa--v3-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" />
  <img src="https://img.shields.io/badge/HuggingFace-NLI_Cross--Encoder-FFD21E?style=flat-square&logo=huggingface&logoColor=black" />
  <img src="https://img.shields.io/badge/scikit--learn-TF--IDF-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-Audit_Exports-150458?style=flat-square&logo=pandas&logoColor=white" />
</p>

<!-- Anchor Navigation -->
<p>
  <a href="#-the-problem"><b>Problem</b></a> •
  <a href="#-live-architecture"><b>Architecture</b></a> •
  <a href="#-features"><b>Features</b></a> •
  <a href="#-sample-audit-output"><b>Demo Output</b></a> •
  <a href="#-run-locally"><b>Quick Start</b></a>
</p>

</div>

---

## 🎯 The Problem

> [!IMPORTANT]
> **AI models don't say "I don't know."** They sound 100% confident even when inventing fake numbers, contradicting source reports, or adding unverified facts.

In **cybersecurity incident reporting, healthcare, finance, and RAG pipelines**, a single hallucinated sentence—like claiming *"no customer tokens were leaked"* when they actually were—can be disastrous.

**HallucinationGuard** acts as an **evidence-based evaluation and safety layer** that mathematically audits every claim in an AI-generated answer against a trusted ground-truth source or PDF before a human trusts it.

---

## 🧠 Live Architecture

```mermaid
flowchart LR
    A[📄 Ground Truth Source<br/>Text or Uploaded PDF] --> B[Overlapping Window<br/>Chunking]
    C[🤖 AI-Generated Output<br/>LLM Answer] --> D[Atomic Sentence<br/>Claim Extraction]
    B --> E[TF-IDF + Cosine Similarity<br/>Evidence Retrieval]
    D --> E
    E --> F[DeBERTa-v3 NLI<br/>Cross-Encoder]
    F --> G[🟢 Supported<br/>Entailment]
    F --> H[🟡 Ambiguous<br/>Neutral]
    F --> I[🔴 Hallucinated<br/>Contradiction]
    G & H & I --> J[📊 Faithfulness Score<br/>0–100% & CSV/JSON Logs]
