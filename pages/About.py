import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="About | ChurnBase",
    page_icon="ℹ️",
    layout="wide"
)

# ---------------- CSS ----------------
ROOT = Path(__file__).resolve().parent.parent
css_path = ROOT / "assets" / "style.css"

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text()}</style>",
        unsafe_allow_html=True
    )

# ---------------- HEADER ----------------
st.title("About ChurnBase")
st.caption("Understanding customers. Predicting churn. Enabling smarter decisions.")

st.divider()

# ---------------- INTRODUCTION ----------------
st.subheader("What is ChurnBase?")

st.markdown("""
ChurnBase is a **machine learning-based customer churn prediction platform**
designed to identify customers who may discontinue a service.

The platform uses customer account information, service subscriptions,
and personal attributes to estimate the probability of customer churn.

Its goal is to help businesses understand customer behaviour and
make data-driven customer retention decisions.
""")

st.divider()

# ---------------- OBJECTIVES ----------------
st.subheader("Project Objectives")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🔍</div>
        <h3>Understand</h3>
        <p>Explore customer behaviour and identify patterns associated with churn.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🤖</div>
        <h3>Predict</h3>
        <p>Use machine learning to estimate the likelihood of customer churn.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">💡</div>
        <h3>Improve</h3>
        <p>Support customer retention strategies with actionable predictions.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ---------------- WORKFLOW ----------------
st.subheader("Machine Learning Workflow")

steps = [
    ("01", "Data Collection", "IBM Telco Customer Churn dataset."),
    ("02", "Exploratory Data Analysis", "Studied customer behaviour, distributions, and churn patterns."),
    ("03", "Data Preprocessing", "Handled numerical and categorical features."),
    ("04", "Model Training", "Trained and compared classification models."),
    ("05", "Hyperparameter Tuning", "Optimized Random Forest using RandomizedSearchCV."),
    ("06", "Model Evaluation", "Evaluated performance using precision, recall, F1-score and ROC-AUC."),
    ("07", "Deployment", "Integrated the trained model into a Streamlit application.")
]

for number, title, description in steps:
    st.markdown(f"""
    <div class="feature-card" style="margin-bottom: 12px; min-height: 0;">
        <span style="color:#a78bfa;font-weight:700;">{number}</span>
        <h3 style="display:inline;margin-left:14px;">{title}</h3>
        <p style="margin-top:8px;">{description}</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ---------------- TECHNOLOGIES ----------------
st.subheader("Technologies Used")

techs = [
    "Python",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Matplotlib",
    "Seaborn",
    "Plotly",
    "Streamlit",
    "Joblib"
]

st.markdown("  ·  ".join(f"`{tech}`" for tech in techs))

st.divider()

# ---------------- MODEL ----------------
st.subheader("Machine Learning Model")

st.markdown("""
**Algorithm:** Random Forest Classifier

**Preprocessing:**
- StandardScaler for numerical features.
- OneHotEncoder for categorical features.

**Optimization:**
- RandomizedSearchCV.
- 5-fold Stratified Cross-Validation.
- F1-score used as the tuning metric.

**Decision threshold:** Approximately 0.5061.
""")

st.divider()

# ---------------- LIMITATIONS ----------------
st.subheader("Limitations")

st.markdown("""
- Predictions are estimates, not guarantees of future customer behaviour.
- The model learns patterns from the IBM Telco dataset and may not generalize to every business.
- Some customers flagged as high risk may not actually churn.
- Businesses should combine predictions with customer feedback and domain knowledge.
""")

st.divider()

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    <h3>ChurnBase</h3>
    Customer Churn Prediction Platform
    <br><br>
    Built with Python · Machine Learning · Streamlit
</div>
""", unsafe_allow_html=True)
