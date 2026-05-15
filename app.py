import streamlit as st
from utils.analyzer import process_contract
from utils.llm import chat_with_contract
import matplotlib.pyplot as plt

st.set_page_config(page_title="LegalDost AI", layout="wide")


def apply_global_styles():
    st.markdown(
        """
        <style>
            :root {
                --bg-soft: radial-gradient(circle at top right, rgba(41, 121, 255, 0.22), transparent 44%),
                           radial-gradient(circle at bottom left, rgba(16, 185, 129, 0.18), transparent 38%),
                           linear-gradient(160deg, #090f1d 0%, #0f1b2f 55%, #081018 100%);
                --card-bg: rgba(18, 24, 38, 0.82);
                --card-border: rgba(255, 255, 255, 0.12);
                --text-main: #f2f4f7;
                --text-muted: #c4c9d4;
                --chip-bg: rgba(64, 145, 255, 0.18);
                --risk-bg: rgba(185, 28, 28, 0.14);
                --risk-border: #ef4444;
                --clause-bg: rgba(29, 78, 216, 0.16);
                --clause-border: #60a5fa;
            }

            .stApp {
                background-image: var(--bg-soft);
                background-attachment: fixed;
                color: var(--text-main);
            }

            [data-testid="stSidebar"] {
                background: rgba(11, 18, 32, 0.86);
                border-right: 1px solid rgba(255, 255, 255, 0.1);
            }

            .stMarkdown,
            .stText,
            .stSubheader,
            .stTitle,
            .stHeader,
            label,
            p,
            h1,
            h2,
            h3,
            h4 {
                color: var(--text-main) !important;
            }

            .hero-wrap {
                padding: 2rem;
                border-radius: 20px;
                border: 1px solid var(--card-border);
                background: linear-gradient(130deg, rgba(22, 101, 216, 0.9), rgba(10, 88, 64, 0.86));
                color: #ffffff;
                box-shadow: 0 18px 48px rgba(15, 23, 42, 0.24);
                margin-bottom: 1.2rem;
            }

            .hero-title {
                font-size: clamp(1.7rem, 3vw, 2.8rem);
                line-height: 1.2;
                margin-bottom: 0.6rem;
                font-weight: 700;
            }

            .hero-sub {
                font-size: 1.05rem;
                line-height: 1.65;
                opacity: 0.95;
            }

            .chip-row {
                display: flex;
                flex-wrap: wrap;
                gap: 0.5rem;
                margin-top: 1rem;
            }

            .chip {
                padding: 0.35rem 0.8rem;
                border-radius: 999px;
                font-size: 0.82rem;
                background: rgba(255, 255, 255, 0.18);
                border: 1px solid rgba(255, 255, 255, 0.32);
            }

            .glass-card {
                background: var(--card-bg);
                border: 1px solid var(--card-border);
                border-radius: 16px;
                padding: 1.1rem 1rem;
                color: var(--text-main);
                min-height: 156px;
                backdrop-filter: blur(6px);
                margin-bottom: 0.8rem;
            }

            .section-title {
                margin-top: 0.8rem;
                margin-bottom: 0.7rem;
                color: var(--text-main);
                font-weight: 650;
                letter-spacing: 0.2px;
            }

            .about-text {
                color: var(--text-muted);
                line-height: 1.7;
                font-size: 1rem;
            }

            .metric-card {
                border: 1px solid var(--card-border);
                border-radius: 16px;
                padding: 1rem;
                background: var(--card-bg);
                text-align: center;
            }

            .metric-value {
                font-size: 1.8rem;
                font-weight: 700;
                color: var(--text-main);
            }

            .metric-label {
                font-size: 0.9rem;
                color: var(--text-muted);
            }

            .result-card {
                border-radius: 12px;
                padding: 0.9rem 1rem;
                margin-bottom: 0.65rem;
                border-left: 5px solid;
                color: var(--text-main);
            }

            .result-card-risk {
                background: var(--risk-bg);
                border-left-color: var(--risk-border);
                border: 1px solid rgba(239, 68, 68, 0.28);
            }

            .result-card-clause {
                background: var(--clause-bg);
                border-left-color: var(--clause-border);
                border: 1px solid rgba(96, 165, 250, 0.28);
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_home():
    st.markdown(
        """
        <div class="hero-wrap">
            <div class="hero-title">AI-Powered Contract Intelligence for Fast Legal Decisions</div>
            <div class="hero-sub">
                LegalDost helps legal teams, founders, and procurement leaders review contracts quickly,
                identify risk hotspots, and understand important clauses in plain language.
            </div>
            <div class="chip-row">
                <span class="chip">Clause Extraction</span>
                <span class="chip">Risk Scoring</span>
                <span class="chip">Playbook Comparison</span>
                <span class="chip">Contextual Q&A</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<h3 class="section-title">Why LegalDost</h3>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="glass-card">
                <h4>Faster Reviews</h4>
                <p>Cut first-pass review time by auto-generating contract summaries and highlighting key risk points.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="glass-card">
                <h4>Better Risk Visibility</h4>
                <p>Surface problematic clauses early so teams can negotiate from a stronger legal position.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
            <div class="glass-card">
                <h4>Actionable Answers</h4>
                <p>Ask questions in natural language and get context-aware responses grounded in your analysis.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<h3 class="section-title">About LegalDost</h3>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="glass-card about-text">
            LegalDost is an intelligent legal review assistant built to make contract analysis accessible and practical.
            Upload agreements, inspect clause-level insights, compare against your internal playbook, and collaborate with AI chat.
            The experience is designed to be clean in both light and dark mode so you can review documents comfortably at any time.
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_dashboard(result):
    st.title("📊 Contract Dashboard")

    risks = result.get("risks", [])
    clauses = result.get("clauses", [])
    risk_score = result.get("risk_score", 0)
    safe_score = max(0, 100 - int(risk_score))

    k1, k2, k3 = st.columns(3)
    with k1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-value">{risk_score}</div>
                <div class="metric-label">Risk Score</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-value">{len(risks)}</div>
                <div class="metric-label">Risks Identified</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k3:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-value">{len(clauses)}</div>
                <div class="metric-label">Important Clauses</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<h3 class="section-title">Risk Distribution</h3>', unsafe_allow_html=True)
    fig, ax = plt.subplots()
    ax.pie([risk_score, safe_score], labels=["Risk", "Safe"], autopct="%1.1f%%")
    st.pyplot(fig)

# ------------------ SIDEBAR ------------------
st.sidebar.title("⚖️ LegalDost AI")
page = st.sidebar.radio("Navigate", [
    "🏠 Home",
    "📄 Analyze",
    "🤖 Chat",
    "📊 Dashboard"
])

apply_global_styles()

if page == "🏠 Home":
    render_home()

# ------------------ ANALYZE PAGE ------------------
elif page == "📄 Analyze":
    st.title("📄 Contract Analyzer")

    col1, col2 = st.columns(2)

    with col1:
        contract_file = st.file_uploader("Upload Contract", type=["pdf"])

    with col2:
        playbook_file = st.file_uploader("Upload Playbook (optional)", type=["pdf"])

    if st.button("🚀 Analyze"):
        if contract_file:
            with st.spinner("Analyzing..."):
                result = process_contract(contract_file, playbook_file)

            st.session_state["result"] = result

    # ---------------- RESULTS ----------------
    if "result" in st.session_state:
        result = st.session_state["result"]

        # -------- SUMMARY --------
        st.subheader("📄 Summary")
        st.success(result.get("summary"))

        # -------- RISK UI (FIXED) --------
        st.subheader("⚠️ Risk Analysis")

        for risk in result.get("risks", []):
            st.markdown(f"""
            <div class="result-card result-card-risk">
                ⚠️ {risk}
            </div>
            """, unsafe_allow_html=True)

        # -------- CLAUSE HIGHLIGHT --------
        st.subheader("📑 Important Clauses")

        for clause in result.get("clauses", []):
            st.markdown(f"""
            <div class="result-card result-card-clause">
                📌 {clause}
            </div>
            """, unsafe_allow_html=True)

        # -------- PLAYBOOK COMPARISON --------
        if result.get("playbook_diff"):
            st.subheader("📘 Playbook Comparison")

            for item in result["playbook_diff"]:
                st.warning(f"⚖️ {item}")

        # -------- CHART --------
        st.subheader("📊 Risk Visualization")

        risk_score = result.get("risk_score", 0)
        safe_score = 100 - risk_score

        fig, ax = plt.subplots()
        ax.pie([risk_score, safe_score], labels=["Risk", "Safe"], autopct="%1.1f%%")
        st.pyplot(fig)

        # -------- DOWNLOAD REPORT --------
        st.download_button(
            "📥 Download Report",
            data=str(result),
            file_name="legal_report.txt"
        )

elif page == "🤖 Chat":
    st.title("🤖 Chat with Contract")

    if "result" not in st.session_state:
        st.warning("Analyze a contract first!")
    else:
        question = st.text_input("Ask something about the contract")

        if st.button("Ask"):
            answer = chat_with_contract(
                str(st.session_state["result"]),
                question
            )
            st.write(answer)

elif page == "📊 Dashboard":
    if "result" not in st.session_state:
        st.info("Analyze a contract first to unlock dashboard insights.")
    else:
        render_dashboard(st.session_state["result"])