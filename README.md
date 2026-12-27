# 🏦 AI Smart Loan Approval System
### Multi-Agent Intelligence • Explainable AI • Fraud Detection • Fairness Monitoring

---

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Train the advanced ML model (one-time setup)
python models/train_advanced_model.py

# 3. Launch the app
streamlit run app.py
```

**Login credentials:** `admin` / `admin123`

---

## 🤖 6-Agent Pipeline

```
User Input
    │
    ▼
┌─────────────────────────┐
│  1. User Profiling Agent │  → Income tier, employment stability, profile score (0-100)
└─────────────────────────┘
    │
    ▼
┌──────────────────────────┐
│  2. Fraud Detection Agent │  → 9-rule anomaly check, fraud score (0-100)
└──────────────────────────┘
    │
    ▼
┌────────────────────────────────┐
│  3. Credit Risk Agent (ML)     │  → Ensemble model prediction, approval probability
└────────────────────────────────┘
    │
    ▼
┌─────────────────────────┐
│  4. Bias Detection Agent │  → Fairness across education, employment, family size
└─────────────────────────┘
    │
    ▼
┌──────────────────────┐
│  5. Decision Agent   │  → Final verdict + interest rate + suggested loan
└──────────────────────┘
    │
    ▼
┌───────────────────────────┐
│  6. Explainability Agent  │  → XAI reasons, counterfactuals, CIBIL simulation
└───────────────────────────┘
    │
    ▼
 Streamlit Dashboard (5 tabs)
```

---

## 📁 Project Structure

```
loan_ai_system/
│
├── app.py                          ← Main Streamlit application (5 tabs)
├── requirements.txt
├── README.md
│
├── data/
│   └── loan_approval_dataset.csv   ← 4269 training samples
│
├── models/
│   ├── train_advanced_model.py     ← Ensemble training script
│   ├── loan_model_advanced.pkl     ← Trained model (auto-generated)
│   ├── feature_columns.json        ← Feature list (auto-generated)
│   └── model_metadata.json         ← Metrics & importances (auto-generated)
│
└── agents/
    ├── __init__.py
    ├── user_profiling_agent.py     ← Demographics & financial profiling
    ├── credit_risk_agent.py        ← ML-based risk scoring
    ├── fraud_detection_agent.py    ← Anomaly detection (9 rules)
    ├── bias_detection_agent.py     ← Fairness monitoring
    ├── explainability_agent.py     ← XAI with counterfactuals
    └── decision_agent.py           ← Orchestrator (master agent)
```

---

## 🧠 ML Model Details

| Component | Details |
|---|---|
| Algorithm | Voting Ensemble: Random Forest + Gradient Boosting |
| Features | 21 total (12 raw + 9 engineered) |
| Accuracy | **99.88%** |
| AUC-ROC | **1.0000** |
| F1 Score | **0.9991** |
| CV Folds | 5-fold stratified |

### Engineered Features
- `debt_to_income` — Loan ÷ Annual Income
- `emi_to_income_ratio` — Monthly EMI ÷ Monthly Income
- `total_assets` — Sum of all asset values
- `asset_coverage_ratio` — Total Assets ÷ Loan Amount
- `credit_band` — CIBIL score encoded as 0–3 tiers
- `wealth_index` — (Assets + Income) ÷ Loan Amount
- `income_per_dependent` — Income ÷ (Dependents + 1)
- `loan_to_bank_asset` — Loan ÷ Bank Assets
- `pre_risk_score` — Composite rule-based pre-score

---

## 🖥️ App Tabs

| Tab | Contents |
|---|---|
| 📋 Apply for Loan | Input form, live quick snapshot, full results with fraud & bias sections |
| 🤖 Agent Pipeline | Step-by-step agent execution log, user profile report, risk details |
| 💡 Explainability | XAI summary, positive/negative factors, counterfactuals, CIBIL simulation |
| 📊 Analytics | Asset charts, financial ratios table, model feature importances |
| 💬 AI Assistant | Context-aware chatbot with 10+ intent handlers |

---

## 📊 Datasets Used

- **Primary:** `loan_approval_dataset.csv` (4,269 records, 13 features)
- **Suggested for enhancement:**
  - [Kaggle: Loan Prediction Dataset](https://www.kaggle.com/datasets/altruistdelhite04/loan-prediction-problem-dataset)
  - [Kaggle: Credit Risk Dataset](https://www.kaggle.com/datasets/laotse/credit-risk-dataset)
  - RBI/CIBIL synthetic data generators

---

## 🌩️ Cloud Deployment

### Streamlit Cloud (Free)
```bash
# Push to GitHub → connect at share.streamlit.io
```

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
RUN python models/train_advanced_model.py
CMD ["streamlit", "run", "app.py", "--server.port=8501"]
```

### AWS / GCP / Azure
- Package as Docker container
- Deploy on ECS / Cloud Run / AKS
- Add Redis for session state, PostgreSQL for application history

---

## 🏆 Key Innovation Points

1. **True Multi-Agent Architecture** — 6 independent, composable agents
2. **Risk-Based Interest Pricing** — Dynamic rates: 8.5% to 18% based on risk
3. **Counterfactual XAI** — "If you did X, your decision would change"
4. **Fraud Detection** — 9-rule anomaly engine (no ML dependency)
5. **Fairness Monitoring** — Checks education, employment, family-size bias
6. **CIBIL Simulation Table** — Shows outcomes across all score ranges
7. **<50ms Processing** — Full 6-agent pipeline in milliseconds
8. **Context-Aware Chatbot** — 10+ intent handlers with application context

---

*Built for Final Year Project — Advanced AI & ML System Design*
