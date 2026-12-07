import streamlit as st
from pathlib import Path

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="ChurnBase | Customer Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOAD CSS ----------------
css_path = Path(__file__).parent / "assets" / "style.css"

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text()}</style>",
        unsafe_allow_html=True
    )

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## 🟣 ChurnBase")
    st.caption("CUSTOMER INTELLIGENCE PLATFORM")

    st.divider()

    st.markdown("### Navigation")
    st.page_link("app.py", label="Home", icon="🏠")
    st.page_link("pages/Dashboard.py", label="Dashboard", icon="📊")
    st.page_link("pages/Predict_Churn.py", label="Predict Churn", icon="🎯")
    st.page_link("pages/Model_Performance.py", label="Model Performance", icon="📈")
    st.page_link("pages/About.py", label="About", icon="ℹ️")

    st.divider()
    st.caption("Built with Python & Machine Learning")

# ---------------- HOME PAGE ----------------
st.markdown(
    '<div class="hero-label">CUSTOMER INTELLIGENCE • POWERED BY AI</div>',
    unsafe_allow_html=True
)

st.title("Understand Customers.")
st.title("Predict Churn. Take Action.")

st.markdown(
    """
    <p class="hero-description">
    Turn customer data into meaningful insights. Identify customers
    at risk of leaving and make smarter retention decisions using
    machine learning.
    </p>
    """,
    unsafe_allow_html=True
)

st.write("")

col1, col2 = st.columns([1, 1])

with col1:
    if st.button("🎯  Predict Customer Churn", use_container_width=True):
        st.switch_page("pages/Predict_Churn.py")

with col2:
    if st.button("📊  Explore Dashboard", use_container_width=True):
        st.switch_page("pages/Dashboard.py")

st.write("")
st.divider()

# ---------------- PROJECT OVERVIEW ----------------
st.subheader("Platform Overview")
st.caption("A machine learning solution for customer retention intelligence.")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <h3>Customer Analytics</h3>
            <p>Explore customer patterns and understand churn behaviour.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with c2:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">🎯</div>
            <h3>Churn Prediction</h3>
            <p>Estimate the probability of a customer leaving the service.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with c3:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">🤖</div>
            <h3>Machine Learning</h3>
            <p>Powered by a tuned Random Forest classification model.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.write("")
st.divider()

st.markdown(
    """
    <div class="footer">
        ChurnBase · Customer Churn Intelligence Platform
        <br>
        Built with Python, Scikit-learn and Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
