import html
import json
from datetime import datetime, timezone

import pandas as pd
import streamlit as st

from samples import SAMPLES
from verifier import HallucinationVerifier, extract_text_from_pdf

st.set_page_config(
    page_title="HallucinationGuard // AI Verification Console",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- Premium Analyst Dashboard CSS ---
st.markdown(
    """
    <style>
    /* Subtle tactical dot-grid dark background */
    .stApp {
        background-color: #060a12;
        background-image:
            radial-gradient(rgba(56, 189, 248, 0.08) 1px, transparent 1px),
            radial-gradient(circle at 85% 10%, rgba(14, 165, 233, 0.14), transparent 35%),
            radial-gradient(circle at 15% 90%, rgba(16, 185, 129, 0.09), transparent 35%);
        background-size: 26px 26px, 100% 100%, 100% 100%;
        color: #e2e8f0;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header[data-testid="stHeader"] {background: rgba(6, 10, 18, 0.65); backdrop-filter: blur(8px);}

    /* Sidebar Glass Panel */
    section[data-testid="stSidebar"] {
        background: rgba(11, 17, 30, 0.92);
        border-right: 1px solid rgba(56, 189, 248, 0.16);
    }

    /* Styled Textareas & Primary Button */
    textarea {
        background-color: rgba(15, 23, 42, 0.85) !important;
        border: 1px solid rgba(148, 163, 184, 0.22) !important;
        border-radius: 10px !important;
        color: #f1f5f9 !important;
        font-size: 0.9rem !important;
    }
    textarea:focus {
        border-color: #38bdf8 !important;
        box-shadow: 0 0 0 1px rgba(56, 189, 248, 0.35) !important;
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #0284c7 0%, #0ea5e9 50%, #10b981 100%);
        border: none;
        border-radius: 10px;
        padding: 0.65rem 1.2rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        color: #ffffff;
        box-shadow: 0 6px 20px rgba(14, 165, 233, 0.32);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    div.stButton > button[kind="primary"]:hover {
        transform: translateY(-1px);
        box-shadow: 0 8px 26px rgba(14, 165, 233, 0.48);
    }

    /* Top Hero Header */
    .hero-bar {
        background: linear-gradient(135deg, rgba(15, 23, 42, 0.92), rgba(17, 24, 39, 0.78));
        border: 1px solid rgba(56, 189, 248, 0.28);
        border-radius: 14px;
        padding: 20px 26px;
        margin-bottom: 20px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 14px;
        box-shadow: 0 12px 35px rgba(0, 0, 0, 0.45);
        backdrop-filter: blur(12px);
    }
    .hero-title {
        font-size: 1.85rem;
        font-weight: 800;
        color: #f8fafc;
        margin: 0;
        letter-spacing: 0.01em;
    }
    .hero-title span { color: #38bdf8; }
    .hero-sub {
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        font-size: 0.8rem;
        color: #94a3b8;
        margin: 5px 0 0 0;
        letter-spacing: 0.04em;
    }
    .pill-row { display: flex; gap: 8px; flex-wrap: wrap; }
    .status-pill {
        background: rgba(16, 185, 129, 0.12);
        border: 1px solid rgba(16, 185, 129, 0.45);
        color: #34d399;
        padding: 6px 12px;
        border-radius: 999px;
        font-size: 0.72rem;
        font-weight: 700;
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        letter-spacing: 0.07em;
    }
    .model-pill {
        background: rgba(56, 189, 248, 0.12);
        border: 1px solid rgba(56, 189, 248, 0.38);
        color: #7dd3fc;
        padding: 6px 12px;
        border-radius: 999px;
        font-size: 0.72rem;
        font-weight: 700;
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    }

    /* Section Header Chips */
    .panel-label {
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        color: #38bdf8;
        text-transform: uppercase;
        margin-bottom: 6px;
    }

    /* Verdict + Radial Gauge Summary Card */
    .summary-shell {
        background: rgba(15, 23, 42, 0.86);
        border: 1px solid rgba(148, 163, 184, 0.2);
        border-radius: 14px;
        padding: 18px 22px;
        margin: 14px 0 18px 0;
        display: flex;
        align-items: center;
        gap: 24px;
        flex-wrap: wrap;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
    }
    .gauge-ring {
        width: 96px;
        height: 96px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }
    .gauge-inner {
        width: 74px;
        height: 74px;
        border-radius: 50%;
        background: #0b1120;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    }
    .gauge-num { font-size: 1.25rem; font-weight: 800; color: #f8fafc; line-height: 1; }
    .gauge-lbl { font-size: 0.58rem; color: #94a3b8; margin-top: 2px; letter-spacing: 0.06em; }

    .verdict-title {
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        font-size: 1.05rem;
        font-weight: 800;
        letter-spacing: 0.04em;
        margin-bottom: 4px;
    }
    .verdict-meta {
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        font-size: 0.76rem;
        color: #94a3b8;
    }

    /* Claim Audit Cards */
    .claim-card {
        background: rgba(15, 23, 42, 0.80);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-left-width: 4px;
        border-radius: 12px;
        padding: 16px 20px;
        margin-bottom: 14px;
        backdrop-filter: blur(8px);
    }
    .border-supported { border-left-color: #10b981; }
    .border-ambiguous { border-left-color: #f59e0b; }
    .border-hallucinated { border-left-color: #ef4444; }

    .card-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 10px;
        flex-wrap: wrap;
        gap: 8px;
    }
    .tag {
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 4px 10px;
        border-radius: 6px;
        letter-spacing: 0.06em;
        text-transform: uppercase;
    }
    .tag-supported { background: rgba(16, 185, 129, 0.16); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.35); }
    .tag-ambiguous { background: rgba(245, 158, 11, 0.16); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.35); }
    .tag-hallucinated { background: rgba(239, 68, 68, 0.16); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.35); }

    .sim-chip {
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        font-size: 0.72rem;
        color: #7dd3fc;
        background: rgba(56, 189, 248, 0.1);
        border: 1px solid rgba(56, 189, 248, 0.25);
        padding: 3px 9px;
        border-radius: 6px;
    }
    .claim-text {
        color: #f8fafc;
        font-size: 0.98rem;
        line-height: 1.5;
        margin-bottom: 10px;
        font-weight: 500;
    }
    .evidence-box {
        background: rgba(2, 6, 23, 0.68);
        border: 1px solid rgba(148, 163, 184, 0.14);
        border-radius: 8px;
        padding: 10px 14px;
        font-size: 0.85rem;
        color: #cbd5e1;
        line-height: 1.45;
        margin-bottom: 12px;
    }
    .evidence-label {
        color: #38bdf8;
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        font-size: 0.68rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 4px;
    }

    /* Mini Probability Bars */
    .prob-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
    }
    .prob-item {
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        font-size: 0.7rem;
        color: #94a3b8;
    }
    .prob-header {
        display: flex;
        justify-content: space-between;
        margin-bottom: 4px;
    }
    .prob-track {
        width: 100%;
        height: 6px;
        background: rgba(148, 163, 184, 0.15);
        border-radius: 999px;
        overflow: hidden;
    }
    .fill-ent { height: 100%; background: #10b981; border-radius: 999px; }
    .fill-neu { height: 100%; background: #f59e0b; border-radius: 999px; }
    .fill-con { height: 100%; background: #ef4444; border-radius: 999px; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource(show_spinner="Initializing DeBERTa-v3 NLI Verification Engine...")
def load_verifier() -> HallucinationVerifier:
    return HallucinationVerifier()


def render_claim_cards(results):
    for i, item in enumerate(results, start=1):
        verdict = item["verdict"]
        cls_key = verdict.lower()
        safe_claim = html.escape(item["claim"])
        safe_ev = html.escape(item["evidence"])
        ent = item["entailment"]
        neu = item["neutral"]
        con = item["contradiction"]

        st.markdown(
            f"""
            <div class="claim-card border-{cls_key}">
                <div class="card-top">
                    <span class="tag tag-{cls_key}">CLAIM #{i:02d} • {verdict} ({item['confidence']}%)</span>
                    <span class="sim-chip">EVIDENCE SIM: {item['retrieval_sim']}%</span>
                </div>
                <div class="claim-text">{safe_claim}</div>
                <div class="evidence-box">
                    <div class="evidence-label">Matched Ground-Truth Source Window</div>
                    {safe_ev}
                </div>
                <div class="prob-grid">
                    <div class="prob-item">
                        <div class="prob-header"><span>ENTAILMENT</span><span>{ent}%</span></div>
                        <div class="prob-track"><div class="fill-ent" style="width:{ent}%;"></div></div>
                    </div>
                    <div class="prob-item">
                        <div class="prob-header"><span>NEUTRAL</span><span>{neu}%</span></div>
                        <div class="prob-track"><div class="fill-neu" style="width:{neu}%;"></div></div>
                    </div>
                    <div class="prob-item">
                        <div class="prob-header"><span>CONTRADICTION</span><span>{con}%</span></div>
                        <div class="prob-track"><div class="fill-con" style="width:{con}%;"></div></div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# --- Header ---
st.markdown(
    """
    <div class="hero-bar">
        <div>
            <p class="hero-title">🛡️ Hallucination<span>Guard</span></p>
            <p class="hero-sub">AUTOMATED LLM CLAIM VERIFICATION &amp; FAITHFULNESS AUDIT CONSOLE</p>
        </div>
        <div class="pill-row">
            <span class="model-pill">DEBERTA-V3 NLI</span>
            <span class="status-pill">● ENGINE READY</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- Sidebar ---
with st.sidebar:
    st.markdown("### ⚙️ Control Panel")
    selected_sample = st.selectbox(
        "Case Scenario",
        ["Custom Input"] + list(SAMPLES.keys()),
        index=1,
    )
    st.divider()
    st.markdown("### 🎛️ NLI Sensitivity")
    entail_thresh = st.slider(
        "Entailment Threshold (Supported)", 0.30, 0.90, 0.55, 0.05
    )
    contra_thresh = st.slider(
        "Contradiction Threshold (Hallucinated)", 0.30, 0.90, 0.50, 0.05
    )
    st.divider()
    st.markdown("### 🧠 Verification Pipeline")
    st.code(
        "1. Atomic Claim Splitting\n"
        "2. TF-IDF Evidence Match\n"
        "3. nli-deberta-v3-small\n"
        "4. Faithfulness Scoring",
        language="text",
    )

default_source = SAMPLES[selected_sample]["source"] if selected_sample != "Custom Input" else ""
default_answer = SAMPLES[selected_sample]["answer"] if selected_sample != "Custom Input" else ""

# --- Input Grid ---
col1, col2 = st.columns(2, gap="medium")

with col1:
    st.markdown('<div class="panel-label">01 // Ground Truth Source</div>', unsafe_allow_html=True)
    uploaded_pdf = st.file_uploader("Upload reference PDF (optional)", type=["pdf"])
    if uploaded_pdf is not None:
        source_text = extract_text_from_pdf(uploaded_pdf)
        st.success(f"Extracted {len(source_text):,} chars from `{uploaded_pdf.name}`")
    else:
        source_text = st.text_area(
            "Ground truth source",
            value=default_source,
            height=210,
            placeholder="Paste trusted source text here...",
            label_visibility="collapsed",
        )

with col2:
    st.markdown('<div class="panel-label">02 // AI-Generated Output (To Audit)</div>', unsafe_allow_html=True)
    ai_answer = st.text_area(
        "AI output to verify",
        value=default_answer,
        height=268 if uploaded_pdf is not None else 210,
        placeholder="Paste the AI-generated answer to inspect...",
        label_visibility="collapsed",
    )

run_btn = st.button("▶ RUN CLAIM VERIFICATION AUDIT", type="primary", use_container_width=True)

# --- Verification Output ---
if run_btn:
    if not source_text.strip() or not ai_answer.strip():
        st.warning("Provide both a Ground Truth Source and an AI-Generated Output to run the audit.")
    else:
        verifier = load_verifier()
        with st.spinner("Extracting claims, retrieving evidence windows, and scoring with DeBERTa-v3..."):
            report = verifier.verify(
                source_text=source_text,
                ai_answer=ai_answer,
                entail_threshold=entail_thresh,
                contra_threshold=contra_thresh,
            )

        score = report["faithfulness_score"]
        counts = report["counts"]
        total_claims = sum(counts.values())
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

        if counts["Hallucinated"] > 0:
            accent = "#ef4444"
            verdict_text = "⚠ HIGH RISK — HALLUCINATIONS DETECTED"
        elif counts["Ambiguous"] > 0:
            accent = "#f59e0b"
            verdict_text = "◐ REVIEW REQUIRED — UNVERIFIED CLAIMS PRESENT"
        else:
            accent = "#10b981"
            verdict_text = "✓ VERIFIED — ALL CLAIMS GROUNDED IN SOURCE"

        st.markdown(
            f"""
            <div class="summary-shell">
                <div class="gauge-ring" style="background: conic-gradient({accent} {score}%, rgba(148,163,184,0.16) 0);">
                    <div class="gauge-inner">
                        <div class="gauge-num">{int(round(score))}%</div>
                        <div class="gauge-lbl">TRUST</div>
                    </div>
                </div>
                <div style="flex:1; min-width:220px;">
                    <div class="verdict-title" style="color:{accent};">{verdict_text}</div>
                    <div class="verdict-meta">
                        SCENARIO: {html.escape(selected_sample)} &nbsp;|&nbsp;
                        CLAIMS AUDITED: {total_claims} &nbsp;|&nbsp;
                        SUPPORTED: <span style="color:#34d399;font-weight:700;">{counts['Supported']}</span> &nbsp;|&nbsp;
                        AMBIGUOUS: <span style="color:#fbbf24;font-weight:700;">{counts['Ambiguous']}</span> &nbsp;|&nbsp;
                        HALLUCINATED: <span style="color:#f87171;font-weight:700;">{counts['Hallucinated']}</span>
                    </div>
                    <div class="verdict-meta" style="margin-top:4px;">AUDIT TIMESTAMP: {timestamp}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        tab1, tab2, tab3 = st.tabs(
            ["🔍 Claim-by-Claim Audit", "📊 NLI Matrix & Analytics", "📤 Export Audit Logs"]
        )
        df = pd.DataFrame(report["results"])

        with tab1:
            render_claim_cards(report["results"])

        with tab2:
            c1, c2 = st.columns([1, 2])
            with c1:
                st.markdown("##### Verdict Distribution")
                chart_df = pd.DataFrame(
                    {
                        "Verdict": ["Supported", "Ambiguous", "Hallucinated"],
                        "Count": [counts["Supported"], counts["Ambiguous"], counts["Hallucinated"]],
                    }
                ).set_index("Verdict")
                st.bar_chart(chart_df, height=260)
            with c2:
                st.markdown("##### Raw NLI Probability Matrix")
                st.dataframe(
                    df[
                        [
                            "verdict",
                            "confidence",
                            "entailment",
                            "neutral",
                            "contradiction",
                            "retrieval_sim",
                            "claim",
                        ]
                    ],
                    use_container_width=True,
                    hide_index=True,
                )

        with tab3:
            st.markdown("##### Download Verification Reports")
            csv_data = df.to_csv(index=False).encode("utf-8")
            json_payload = json.dumps(
                {
                    "timestamp": timestamp,
                    "scenario": selected_sample,
                    "faithfulness_score": score,
                    "counts": counts,
                    "claims": report["results"],
                },
                indent=2,
            )
            e1, e2 = st.columns(2)
            with e1:
                st.download_button(
                    label="⬇ Download CSV Report",
                    data=csv_data,
                    file_name="hallucination_audit.csv",
                    mime="text/csv",
                    use_container_width=True,
                )
            with e2:
                st.download_button(
                    label="⬇ Download JSON Log",
                    data=json_payload,
                    file_name="hallucination_audit.json",
                    mime="application/json",
                    use_container_width=True,
                )
            st.json(json.loads(json_payload), expanded=False)