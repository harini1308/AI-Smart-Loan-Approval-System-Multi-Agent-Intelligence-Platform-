"""
AI Smart Loan Approval System — Main App
Multi-Agent Architecture | Explainable AI | Fraud Detection | Bias Monitoring
"""

import streamlit as st
import pandas as pd
import sys, os, json

sys.path.insert(0, os.path.dirname(__file__))
from agents.decision_agent import decide

st.set_page_config(
    page_title="AI Smart Loan Approval",
    page_icon="🏦",
    layout="wide"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
.main { background-color: #0e1117; }
.stMetric { background-color: #1e2130; border-radius: 10px; padding: 10px; }
.decision-approved  { color: #00c853; font-size: 2rem; font-weight: bold; }
.decision-rejected  { color: #ff1744; font-size: 2rem; font-weight: bold; }
.decision-condition { color: #ffd600; font-size: 2rem; font-weight: bold; }
div[data-testid="stSidebar"] { background-color: #161b27; }
</style>
""", unsafe_allow_html=True)

# ── Auth ──────────────────────────────────────────────────────────────────────
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.markdown("# 🏦 AI Smart Loan Approval System")
    st.markdown("### Multi-Agent Intelligence Platform")
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("#### 🔐 Login")
        username = st.text_input("Username", placeholder="admin")
        password = st.text_input("Password", type="password", placeholder="admin123")
        if st.button("Login", use_container_width=True, type="primary"):
            if username == "admin" and password == "admin123":
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("❌ Invalid credentials. Use admin / admin123")
        st.caption("Demo credentials: admin / admin123")
    st.stop()

# ── Sidebar ───────────────────────────────────────────────────────────────────
st.sidebar.markdown("## 🏦 AI Loan Approval")
st.sidebar.markdown("**6-Agent Pipeline**")
agents_list = [
    ("👤", "User Profiling Agent"),
    ("🔍", "Fraud Detection Agent"),
    ("📊", "Credit Risk Agent (ML)"),
    ("⚖️", "Bias Detection Agent"),
    ("🧠", "Decision Agent"),
    ("💡", "Explainability Agent"),
]
for icon, name in agents_list:
    st.sidebar.markdown(f"{icon} {name}")

st.sidebar.markdown("---")

# Load model metadata for sidebar
try:
    meta_path = os.path.join(os.path.dirname(__file__), 'models', 'model_metadata.json')
    with open(meta_path) as f:
        meta = json.load(f)
    st.sidebar.markdown("**📈 Model Performance**")
    st.sidebar.metric("Accuracy",  f"{meta['metrics']['accuracy']*100:.2f}%")
    st.sidebar.metric("AUC-ROC",   f"{meta['metrics']['roc_auc']}")
    st.sidebar.metric("F1 Score",  f"{meta['metrics']['f1_score']}")
    st.sidebar.metric("Precision", f"{meta['metrics']['precision']}")
    st.sidebar.markdown("---")
except Exception:
    pass

if st.sidebar.button("🚪 Logout"):
    st.session_state.logged_in = False
    st.rerun()

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("# 🏦 AI Smart Loan Approval System")
st.markdown("##### Multi-Agent Intelligence • Explainable AI • Fraud Detection • Fairness Monitoring")
st.markdown("---")

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📋 Apply for Loan",
    "🤖 Agent Pipeline",
    "💡 Explainability",
    "📊 Analytics",
    "💬 AI Assistant",
])

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 1 — LOAN APPLICATION
# ═══════════════════════════════════════════════════════════════════════════════
with tab1:
    st.subheader("📋 Loan Application Form")

    with st.expander("ℹ️ How to fill this form", expanded=False):
        st.write("""
        - **CIBIL Score**: Your credit score (300–900). Higher is better.
        - **Annual Income**: Your total yearly income in ₹.
        - **Loan Amount**: The total loan amount you are requesting.
        - **Loan Term**: How many years you need to repay the loan.
        - **Assets**: Current market value of your assets.
        """)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("**📌 Personal Details**")
        income     = st.number_input("Annual Income (₹)", value=2_000_000, step=100_000, min_value=0)
        cibil      = st.slider("CIBIL Score", min_value=300, max_value=900, value=700, step=10)
        dependents = st.number_input("No. of Dependents", value=2, min_value=0, max_value=10)
        education  = st.selectbox("Education", ["Graduate", "Not Graduate"])
        self_emp   = st.selectbox("Employment Type", ["No (Salaried)", "Yes (Self-Employed)"])
        self_emp   = "Yes" if "Yes" in self_emp else "No"

    with c2:
        st.markdown("**💰 Loan Details**")
        loan_amt  = st.number_input("Loan Amount (₹)", value=1_000_000, step=50_000, min_value=0)
        loan_term = st.number_input("Loan Term (years)", value=10, min_value=1, max_value=30)
        st.markdown("**🏠 Asset Details**")
        res_assets = st.number_input("Residential Assets (₹)", value=5_000_000, step=100_000)
        com_assets = st.number_input("Commercial Assets (₹)", value=2_000_000, step=100_000)

    with c3:
        st.markdown("**📊 More Assets**")
        lux_assets  = st.number_input("Luxury Assets (₹)", value=1_000_000, step=100_000)
        bank_assets = st.number_input("Bank / Liquid Assets (₹)", value=500_000, step=50_000)

        # Live quick metrics
        st.markdown("**⚡ Quick Snapshot**")
        dti = loan_amt / (income + 1)
        total_assets = res_assets + com_assets + lux_assets + bank_assets
        acr = total_assets / (loan_amt + 1)
        emi = loan_amt / ((loan_term + 1) * 12)
        emi_ratio = emi / (income / 12 + 1)

        dti_color  = "🟢" if dti < 2 else ("🟡" if dti < 5 else "🔴")
        acr_color  = "🟢" if acr > 1.5 else ("🟡" if acr > 0.7 else "🔴")
        emi_color  = "🟢" if emi_ratio < 0.3 else ("🟡" if emi_ratio < 0.5 else "🔴")
        cibil_color= "🟢" if cibil >= 750 else ("🟡" if cibil >= 600 else "🔴")

        st.write(f"{cibil_color} CIBIL: **{cibil}**")
        st.write(f"{dti_color} Debt-to-Income: **{dti:.2f}x**")
        st.write(f"{acr_color} Asset Coverage: **{acr:.2f}x**")
        st.write(f"{emi_color} EMI Burden: **{emi_ratio:.0%}** of income")

    st.markdown("---")
    run_btn = st.button("🚀 Run Multi-Agent Analysis", use_container_width=True, type="primary")

    if run_btn:
        applicant = {
            "applicant_id":             "APP-001",
            "income_annum":             income,
            "cibil_score":              cibil,
            "loan_amount":              loan_amt,
            "loan_term":                loan_term,
            "no_of_dependents":         dependents,
            "education":                education,
            "self_employed":            self_emp,
            "residential_assets_value": res_assets,
            "commercial_assets_value":  com_assets,
            "luxury_assets_value":      lux_assets,
            "bank_asset_value":         bank_assets,
        }

        with st.spinner("🤖 Running 6-agent intelligence pipeline..."):
            result = decide(applicant)

        st.session_state['result']    = result
        st.session_state['applicant'] = applicant
        st.success(f"✅ Analysis complete in {result.processing_time_ms:.1f} ms!")

    # ── Results ───────────────────────────────────────────────────────────
    if 'result' in st.session_state:
        r = st.session_state['result']
        st.markdown("---")

        # Decision banner
        color_map = {
            "Approved":               "decision-approved",
            "Conditionally Approved": "decision-condition",
            "Rejected":               "decision-rejected",
        }
        icon_map = {"Approved": "✅", "Conditionally Approved": "⚠️", "Rejected": "❌"}
        css_cls  = color_map.get(r.final_decision, "")
        icon     = icon_map.get(r.final_decision, "")

        st.markdown(
            f'<div class="{css_cls}">{icon} {r.final_decision}</div>',
            unsafe_allow_html=True
        )
        st.caption(f"Processed in {r.processing_time_ms:.1f} ms by 6 AI agents")

        st.markdown("---")
        m1, m2, m3, m4, m5, m6 = st.columns(6)
        m1.metric("Approval Probability", f"{r.approval_probability * 100:.1f}%")
        m2.metric("Risk Tier",            r.risk_tier)
        m3.metric("Fraud Score",          f"{r.fraud_report.fraud_score}/100")
        m4.metric("Fairness Score",       f"{r.bias_report.fairness_score}/100")
        m5.metric("Suggested Loan",       f"₹{r.suggested_loan_amount:,.0f}")
        m6.metric("Interest Rate",        f"{r.suggested_interest_rate}% p.a.")

        st.markdown("---")

        # Positive / Negative factors
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("#### ✅ Positive Factors")
            for factor in r.explanation.key_positive_factors:
                st.success(f"• {factor}")

        with col_b:
            st.markdown("#### ❌ Risk Factors")
            for factor in r.explanation.key_negative_factors:
                st.error(f"• {factor}")

        # Counterfactuals
        if r.explanation.counterfactuals and r.explanation.counterfactuals[0] != "Current profile meets approval criteria":
            st.markdown("#### 💡 How to Improve Your Chances")
            for cf in r.explanation.counterfactuals:
                st.warning(f"→ {cf}")

        # Fraud section
        with st.expander(f"🔍 Fraud Detection — {r.fraud_report.fraud_label} ({r.fraud_report.fraud_score}/100)"):
            st.write(f"**Status:** {r.fraud_report.fraud_label}")
            st.write(f"**Recommendation:** {r.fraud_report.recommendation}")
            if r.fraud_report.anomaly_flags:
                st.markdown("**Flags Raised:**")
                for flag in r.fraud_report.anomaly_flags:
                    st.warning(f"⚠️ {flag}")
            else:
                st.info("No anomaly flags detected.")

        # Bias section
        with st.expander(f"⚖️ Fairness Analysis — {r.bias_report.fairness_label} ({r.bias_report.fairness_score}/100)"):
            st.write(f"**Fairness Score:** {r.bias_report.fairness_score}/100")
            st.write(f"**Assessment:** {r.bias_report.recommendation}")
            if r.bias_report.bias_flags:
                for flag in r.bias_report.bias_flags:
                    st.warning(f"⚠️ {flag}")
            st.markdown("**Protected Attribute Analysis:**")
            for attr, detail in r.bias_report.protected_attribute_analysis.items():
                st.info(f"**{attr.replace('_', ' ').title()}:** {detail}")

        # Download report
        report_data = {
            "Decision":             r.final_decision,
            "Approval Probability": f"{r.approval_probability*100:.1f}%",
            "Risk Tier":            r.risk_tier,
            "Fraud Score":          r.fraud_report.fraud_score,
            "Fraud Label":          r.fraud_report.fraud_label,
            "Fairness Score":       r.bias_report.fairness_score,
            "Suggested Loan (₹)":   r.suggested_loan_amount,
            "Interest Rate (%)":    r.suggested_interest_rate,
            "Income (₹)":           st.session_state['applicant']['income_annum'],
            "CIBIL Score":          st.session_state['applicant']['cibil_score'],
            "Loan Amount (₹)":      st.session_state['applicant']['loan_amount'],
        }
        report_df = pd.DataFrame([report_data])
        csv = report_df.to_csv(index=False).encode('utf-8')
        st.download_button("📥 Download Full Report (CSV)", csv, "loan_report.csv", "text/csv")


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 2 — AGENT PIPELINE
# ═══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.subheader("🤖 Multi-Agent Execution Pipeline")

    if 'result' not in st.session_state:
        st.info("Submit an application in the 'Apply for Loan' tab to see the live agent pipeline.")
    else:
        r = st.session_state['result']
        st.write(f"⚡ **Total Processing Time:** {r.processing_time_ms:.1f} ms")
        st.markdown("---")

        for i, (agent_name, status, detail) in enumerate(r.agent_pipeline, 1):
            with st.container():
                c1, c2, c3 = st.columns([3, 2, 5])
                c1.markdown(f"**{i}. {agent_name}**")
                c2.markdown(status)
                c3.markdown(f"_{detail}_")
            st.markdown("---")

        # User profile details
        st.subheader("👤 User Profile Report")
        p = r.profile_report
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Income Tier",        p.income_tier)
        col2.metric("Employment",         p.employment_stability.split()[0])
        col3.metric("Dependents Burden",  p.dependents_burden)
        col4.metric("Profile Score",      f"{p.overall_profile_score}/100")
        st.info(p.profile_summary)
        if p.flags:
            for flag in p.flags:
                st.warning(f"⚠️ {flag}")

        # Risk details
        st.subheader("📊 Credit Risk Report")
        rr = r.risk_report
        c1, c2, c3 = st.columns(3)
        c1.metric("Approval Probability", f"{rr.approval_probability*100:.1f}%")
        c2.metric("Risk Score",           f"{rr.risk_score}/100")
        c3.metric("Confidence",           rr.confidence)

        if rr.top_positive_factors:
            st.success("**ML Model Positive Signals:** " +
                       " | ".join([f"{k}: {v}" for k, v in rr.top_positive_factors]))
        if rr.top_risk_factors:
            st.error("**ML Model Risk Signals:** " +
                     " | ".join([f"{k}: {v}" for k, v in rr.top_risk_factors]))


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 3 — EXPLAINABILITY
# ═══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.subheader("💡 Explainable AI (XAI) Dashboard")

    if 'result' not in st.session_state:
        st.info("Submit an application to see the explainability report.")
    else:
        r   = st.session_state['result']
        exp = r.explanation

        st.markdown("#### 📝 Plain Language Summary")
        st.info(exp.plain_language_summary)

        st.markdown("#### 🔄 Decision Rationale")
        st.write(exp.decision_rationale)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### ✅ What Worked in Your Favor")
            for f in exp.key_positive_factors:
                st.success(f)
        with col2:
            st.markdown("#### ❌ What Worked Against You")
            for f in exp.key_negative_factors:
                st.error(f)

        st.markdown("#### 💡 Counterfactual Analysis")
        st.caption("'What would need to change for the decision to flip?'")
        for cf in exp.counterfactuals:
            st.warning(f"→ {cf}")

        st.markdown("#### 📊 CIBIL Score Impact Simulation")
        st.caption("See how different CIBIL scores would affect your outcome")
        sim_df = pd.DataFrame(
            [(band, outcome) for band, outcome in exp.credit_score_simulation.items()],
            columns=["CIBIL Score Range", "Expected Outcome"]
        )
        st.table(sim_df)


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 4 — ANALYTICS
# ═══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.subheader("📊 Financial Analytics Dashboard")

    if 'applicant' not in st.session_state:
        st.info("Submit an application to see analytics.")
    else:
        app = st.session_state['applicant']
        r   = st.session_state['result']

        # Asset breakdown
        asset_df = pd.DataFrame({
            "Asset Type": ["Residential", "Commercial", "Luxury", "Bank / Liquid"],
            "Value (₹)": [
                app["residential_assets_value"],
                app["commercial_assets_value"],
                app["luxury_assets_value"],
                app["bank_asset_value"],
            ]
        })

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Asset Distribution**")
            st.bar_chart(asset_df.set_index("Asset Type"))

        with col2:
            total = asset_df["Value (₹)"].sum()
            st.markdown("**Asset Proportions**")
            for _, row in asset_df.iterrows():
                pct = row["Value (₹)"] / (total + 1) * 100
                st.write(f"{row['Asset Type']}: ₹{row['Value (₹)']:,.0f} ({pct:.1f}%)")

        # Risk gauge (text-based since plotly not installed)
        st.markdown("---")
        st.markdown("**Risk Score Breakdown**")
        rr = r.risk_report
        risk_color = {"Low": "🟢", "Medium": "🟡", "High": "🟠", "Very High": "🔴"}
        emoji = risk_color.get(rr.risk_tier, "⚪")
        st.write(f"{emoji} Risk Tier: **{rr.risk_tier}** | Risk Score: **{rr.risk_score}/100** | Approval Probability: **{rr.approval_probability*100:.1f}%**")

        # Key ratios
        income     = app['income_annum']
        loan       = app['loan_amount']
        loan_term  = app['loan_term']
        total_assets = sum([app[k] for k in
                            ('residential_assets_value', 'commercial_assets_value',
                             'luxury_assets_value', 'bank_asset_value')])
        emi = loan / ((loan_term + 1) * 12)

        st.markdown("**Key Financial Ratios**")
        ratio_df = pd.DataFrame({
            "Metric": [
                "Debt-to-Income Ratio",
                "Asset Coverage Ratio",
                "EMI-to-Income Ratio",
                "Loan-to-Total-Asset Ratio",
            ],
            "Value": [
                f"{loan/(income+1):.2f}x",
                f"{total_assets/(loan+1):.2f}x",
                f"{emi/(income/12+1):.1%}",
                f"{loan/(total_assets+1):.2f}x",
            ],
            "Safe Range": ["< 2x", "> 1x", "< 30%", "< 0.8x"],
        })
        st.table(ratio_df)

        # Top features from model
        try:
            meta_path = os.path.join(os.path.dirname(__file__), 'models', 'model_metadata.json')
            with open(meta_path) as f:
                meta = json.load(f)
            st.markdown("**Top 10 Model Feature Importances**")
            fi_df = pd.DataFrame(
                [(k, v) for k, v in meta['top_features'].items()],
                columns=["Feature", "Importance"]
            ).sort_values("Importance", ascending=False)
            st.dataframe(fi_df, use_container_width=True)
        except Exception:
            pass


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 5 — AI CHATBOT ASSISTANT
# ═══════════════════════════════════════════════════════════════════════════════
with tab5:
    st.subheader("💬 AI Loan Assistant")
    st.caption("Ask me anything about your loan, CIBIL score, eligibility, or financial planning.")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {"role": "assistant", "content":
             "Hello! 👋 I'm your AI Loan Assistant. I can help you understand your loan decision, "
             "explain risk factors, CIBIL tips, and more. What would you like to know?"}
        ]

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    user_input = st.chat_input("Ask about your loan application...")

    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})

        q = user_input.lower()
        result_ctx = st.session_state.get('result', None)

        if any(w in q for w in ["why", "reason", "reject", "denied"]):
            if result_ctx:
                neg = result_ctx.explanation.key_negative_factors
                bot = (f"Your application resulted in **{result_ctx.final_decision}**. "
                       f"The main concerns were:\n\n" +
                       "\n".join(f"• {f}" for f in neg))
            else:
                bot = "Please submit an application first, then I can explain the specific reasons."

        elif any(w in q for w in ["improve", "better", "increase", "chance"]):
            if result_ctx:
                cfs = result_ctx.explanation.counterfactuals
                bot = "Here's what you can do to improve your chances:\n\n" + "\n".join(f"→ {c}" for c in cfs)
            else:
                bot = ("General tips to improve loan approval:\n\n"
                       "1. Maintain CIBIL score ≥ 750 (pay all EMIs on time)\n"
                       "2. Keep credit utilization below 30%\n"
                       "3. Reduce existing debts before applying\n"
                       "4. Apply for a lower loan amount relative to your income\n"
                       "5. Avoid multiple loan applications in short time\n"
                       "6. Add a co-applicant with stable income if needed")

        elif "cibil" in q or "credit score" in q:
            bot = ("**CIBIL Score Guide:**\n\n"
                   "• 300–499 (Poor): Very likely rejected\n"
                   "• 500–649 (Fair): Possible with strong assets\n"
                   "• 650–749 (Good): Usually approved\n"
                   "• 750–799 (Very Good): Approved with better rates\n"
                   "• 800–900 (Excellent): Priority approval, best rates\n\n"
                   "**To improve CIBIL:** Pay all EMIs on time, reduce credit card balance, "
                   "don't close old accounts, avoid too many hard inquiries.")

        elif any(w in q for w in ["interest", "rate", "emi"]):
            if result_ctx:
                bot = (f"Your suggested interest rate is **{result_ctx.suggested_interest_rate}% p.a.** "
                       f"based on your **{result_ctx.risk_tier} risk** tier.\n\n"
                       f"**Rate Schedule:**\n"
                       f"• Low Risk: 8.5% p.a.\n• Medium Risk: 11.0% p.a.\n"
                       f"• High Risk: 14.5% p.a.\n• Very High Risk: 18.0% p.a.")
            else:
                bot = ("Interest rates are assigned based on your risk tier:\n"
                       "• Low Risk: 8.5%\n• Medium Risk: 11.0%\n"
                       "• High Risk: 14.5%\n• Very High Risk: 18.0%")

        elif "fraud" in q:
            if result_ctx:
                fr = result_ctx.fraud_report
                bot = (f"**Fraud Detection Result:** {fr.fraud_label} (score: {fr.fraud_score}/100)\n\n"
                       f"{fr.recommendation}\n\n"
                       + (("Flags: " + ", ".join(fr.anomaly_flags)) if fr.anomaly_flags else "No anomaly flags found."))
            else:
                bot = ("Our fraud detection agent checks 9 risk patterns:\n"
                       "CIBIL validity, income credibility, loan-to-income ratio, "
                       "asset vs income mismatch, luxury assets vs income, "
                       "bank assets anomalies, dependents count, loan term, and fabricated assets.")

        elif any(w in q for w in ["bias", "fair", "discrimination"]):
            if result_ctx:
                br = result_ctx.bias_report
                bot = (f"**Fairness Analysis:** {br.fairness_label} (score: {br.fairness_score}/100)\n\n"
                       f"{br.recommendation}")
            else:
                bot = ("Our bias detection agent checks fairness across education level, "
                       "employment type, and family size to ensure the decision is not "
                       "discriminatory and follows equal opportunity principles.")

        elif any(w in q for w in ["agent", "how", "work", "pipeline"]):
            bot = ("**6-Agent Pipeline:**\n\n"
                   "1. 👤 **User Profiling Agent** — Analyzes income, employment, dependents\n"
                   "2. 🔍 **Fraud Detection Agent** — Checks 9 anomaly rules\n"
                   "3. 📊 **Credit Risk Agent** — ML ensemble (RF + GradientBoosting)\n"
                   "4. ⚖️ **Bias Detection Agent** — Fairness across protected attributes\n"
                   "5. 🧠 **Decision Agent** — Orchestrates all agents → final verdict\n"
                   "6. 💡 **Explainability Agent** — XAI reasons + counterfactuals")

        elif any(w in q for w in ["hello", "hi", "hey"]):
            bot = "Hello! 👋 I'm your AI Loan Assistant. Ask me about your loan decision, CIBIL tips, interest rates, or how the AI works!"

        else:
            bot = ("I can help with:\n"
                   "• **Why was my loan rejected?** — explain reasons\n"
                   "• **How to improve chances** — counterfactual advice\n"
                   "• **CIBIL score tips** — credit improvement guide\n"
                   "• **Interest rates** — risk-based pricing\n"
                   "• **Fraud detection** — what was checked\n"
                   "• **Bias / fairness** — equal opportunity analysis\n"
                   "• **How the AI works** — agent pipeline explanation")

        st.session_state.chat_history.append({"role": "assistant", "content": bot})
        st.rerun()
