import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
from pathlib import Path

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Predict Churn | ChurnBase",
    page_icon="🎯",
    layout="wide"
)

ROOT = Path(__file__).resolve().parent.parent

# ---------------- LOAD CSS ----------------
css_path = ROOT / "assets" / "style.css"

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text()}</style>",
        unsafe_allow_html=True
    )

# ---------------- LOAD DATA AND MODEL ----------------
@st.cache_data
def load_data():
    return pd.read_csv(ROOT / "EDA_File.csv")

@st.cache_resource
def load_model():
    model = joblib.load(ROOT / "churn_rf_model.pkl")
    threshold = float(joblib.load(ROOT / "churn_threshold.pkl"))
    return model, threshold

try:
    df = load_data()
    model, threshold = load_model()
except FileNotFoundError as e:
    st.error(f"Required file not found: {e.filename}")
    st.info("Check that EDA_File.csv and both model files are in the main project folder.")
    st.stop()

# ---------------- HEADER ----------------
st.title("🎯 Customer Churn Prediction")
st.caption("Enter customer details to estimate their churn probability.")

st.divider()

# ---------------- FEATURE COLUMNS ----------------
numerical_cols = [
    "Latitude",
    "Longitude",
    "Tenure Months",
    "Monthly Charges",
    "Total Charges"
]

categorical_cols = [
    "Gender",
    "Senior Citizen",
    "Partner",
    "Dependents",
    "Phone Service",
    "Multiple Lines",
    "Internet Service",
    "Online Security",
    "Online Backup",
    "Device Protection",
    "Tech Support",
    "Streaming TV",
    "Streaming Movies",
    "Contract",
    "Paperless Billing",
    "Payment Method"
]

# ---------------- INPUT FORM ----------------
st.subheader("Customer Information")
st.write("Enter the customer's details below.")

with st.form("customer_prediction_form"):

    st.markdown("### 📍 Customer Location")

    col1, col2 = st.columns(2)

    with col1:
        latitude = st.number_input(
            "Latitude",
            value=float(df["Latitude"].median()),
            format="%.6f"
        )

    with col2:
        longitude = st.number_input(
            "Longitude",
            value=float(df["Longitude"].median()),
            format="%.6f"
        )

    st.divider()
    st.markdown("### 💳 Account Information")

    col1, col2 = st.columns(2)

    with col1:
        tenure = st.number_input(
            "Tenure Months",
            min_value=0,
            max_value=200,
            value=int(df["Tenure Months"].median())
        )

        monthly_charges = st.number_input(
            "Monthly Charges",
            min_value=0.0,
            value=float(df["Monthly Charges"].median()),
            step=1.0
        )

        total_charges = st.number_input(
            "Total Charges",
            min_value=0.0,
            value=float(df["Total Charges"].median()),
            step=10.0
        )

    with col2:
        contract = st.selectbox(
            "Contract",
            sorted(df["Contract"].dropna().unique().tolist())
        )

        payment_method = st.selectbox(
            "Payment Method",
            sorted(df["Payment Method"].dropna().unique().tolist())
        )

        paperless_billing = st.selectbox(
            "Paperless Billing",
            sorted(df["Paperless Billing"].dropna().unique().tolist())
        )

    st.divider()
    st.markdown("### 👤 Personal Information")

    col1, col2 = st.columns(2)

    with col1:
        gender = st.selectbox(
            "Gender",
            sorted(df["Gender"].dropna().unique().tolist())
        )

        senior_citizen = st.selectbox(
            "Senior Citizen",
            sorted(df["Senior Citizen"].dropna().unique().tolist())
        )

        partner = st.selectbox(
            "Partner",
            sorted(df["Partner"].dropna().unique().tolist())
        )

    with col2:
        dependents = st.selectbox(
            "Dependents",
            sorted(df["Dependents"].dropna().unique().tolist())
        )

        phone_service = st.selectbox(
            "Phone Service",
            sorted(df["Phone Service"].dropna().unique().tolist())
        )

        multiple_lines = st.selectbox(
            "Multiple Lines",
            sorted(df["Multiple Lines"].dropna().unique().tolist())
        )

    st.divider()
    st.markdown("### 🌐 Internet Services")

    col1, col2 = st.columns(2)

    with col1:
        internet_service = st.selectbox(
            "Internet Service",
            sorted(df["Internet Service"].dropna().unique().tolist())
        )

        online_security = st.selectbox(
            "Online Security",
            sorted(df["Online Security"].dropna().unique().tolist())
        )

        online_backup = st.selectbox(
            "Online Backup",
            sorted(df["Online Backup"].dropna().unique().tolist())
        )

        device_protection = st.selectbox(
            "Device Protection",
            sorted(df["Device Protection"].dropna().unique().tolist())
        )

    with col2:
        tech_support = st.selectbox(
            "Tech Support",
            sorted(df["Tech Support"].dropna().unique().tolist())
        )

        streaming_tv = st.selectbox(
            "Streaming TV",
            sorted(df["Streaming TV"].dropna().unique().tolist())
        )

        streaming_movies = st.selectbox(
            "Streaming Movies",
            sorted(df["Streaming Movies"].dropna().unique().tolist())
        )

    st.divider()

    submitted = st.form_submit_button(
        "🔍 Predict Customer Churn",
        use_container_width=True
    )

# ---------------- PREDICTION ----------------
if submitted:

    customer_data = {
        "Latitude": latitude,
        "Longitude": longitude,
        "Tenure Months": tenure,
        "Monthly Charges": monthly_charges,
        "Total Charges": total_charges,
        "Gender": gender,
        "Senior Citizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "Phone Service": phone_service,
        "Multiple Lines": multiple_lines,
        "Internet Service": internet_service,
        "Online Security": online_security,
        "Online Backup": online_backup,
        "Device Protection": device_protection,
        "Tech Support": tech_support,
        "Streaming TV": streaming_tv,
        "Streaming Movies": streaming_movies,
        "Contract": contract,
        "Paperless Billing": paperless_billing,
        "Payment Method": payment_method
    }

    customer_df = pd.DataFrame([customer_data])

    probability = float(model.predict_proba(customer_df)[0][1])
    prediction = int(probability >= threshold)

    st.divider()
    st.subheader("Prediction Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Churn Probability",
            f"{probability * 100:.2f}%"
        )

        st.caption(f"Model decision threshold: {threshold * 100:.2f}%")

    with col2:
        if prediction == 1:
            st.error("⚠️ Likely to Churn")
            st.write("This customer may be at risk of leaving.")
        else:
            st.success("✅ Not Likely to Churn")
            st.write("The model does not currently classify this customer as likely to churn.")

    # Probability gauge
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=probability * 100,
        number={"suffix": "%"},
        title={"text": "Customer Churn Probability"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "#8b5cf6"},
            "steps": [
                {"range": [0, threshold * 100], "color": "#163b35"},
                {"range": [threshold * 100, 100], "color": "#48252e"}
            ],
            "threshold": {
                "line": {"color": "white", "width": 3},
                "thickness": 0.8,
                "value": threshold * 100
            }
        }
    ))

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        height=320
    )

    st.plotly_chart(fig, use_container_width=True)

    # Suggested action
    st.markdown("### 💡 Suggested Action")

    if prediction == 1:
        st.warning(
            "Consider contacting this customer, understanding their concerns, "
            "and exploring suitable retention offers."
        )
    else:
        st.info(
            "Continue providing good service and monitor customer satisfaction."
        )

    st.caption(
        "Note: This is a machine learning estimate, not a guarantee of future customer behaviour."
    )

st.divider()
st.caption("ChurnBase | Customer Intelligence Platform")
