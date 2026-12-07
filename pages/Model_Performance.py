import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(
    page_title="Model Performance | ChurnBase",
    page_icon="📈",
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
st.title("Model Performance")
st.caption("Evaluation of the tuned Random Forest classification model.")

st.divider()

# ---------------- MODEL METRICS ----------------
st.subheader("Evaluation Metrics")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Accuracy", "77%")
c2.metric("ROC-AUC", "85.31%")
c3.metric("Churn Precision", "55%")
c4.metric("Churn Recall", "77%")

st.caption(
    "Values are rounded from your existing held-out test evaluation."
)

st.divider()

# ---------------- CLASSIFICATION REPORT ----------------
st.subheader("Classification Report")

st.write(
    "Performance at the selected probability threshold of approximately 0.5061."
)

report_data = {
    "Metric": ["Precision", "Recall", "F1-score"],
    "No Churn (0)": [0.90, 0.77, 0.83],
    "Churn (1)": [0.55, 0.77, 0.64]
}

fig = go.Figure()

for column in ["No Churn (0)", "Churn (1)"]:
    fig.add_trace(go.Bar(
        name=column,
        x=report_data["Metric"],
        y=report_data[column],
        text=[f"{v:.2f}" for v in report_data[column]],
        textposition="outside"
    ))

fig.update_layout(
    barmode="group",
    title="Classification Metrics by Class",
    yaxis_title="Score",
    yaxis=dict(range=[0, 1.15]),
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- CONFUSION MATRIX ----------------
st.subheader("Confusion Matrix")

st.caption(
    "Based on your tuned Random Forest test predictions at the selected threshold."
)

confusion_matrix = [
    [795, 240],
    [85, 289]
]

fig2 = px.imshow(
    confusion_matrix,
    text_auto=True,
    color_continuous_scale="Purples",
    labels={
        "x": "Predicted Label",
        "y": "Actual Label",
        "color": "Customers"
    },
    x=["No Churn", "Churn"],
    y=["No Churn", "Churn"],
    title="Confusion Matrix"
)

fig2.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)"
)

st.plotly_chart(fig2, use_container_width=True)

st.markdown(
    """
    **Interpretation:**

    - True Negative (795): Correctly identified customers who stayed.
    - False Positive (240): Predicted churn, but the customer stayed.
    - False Negative (85): Missed customers who actually churned.
    - True Positive (289): Correctly identified customers who churned.
    """
)

st.divider()

# ---------------- MODEL INFORMATION ----------------
st.subheader("Model Information")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Algorithm")
    st.write("Random Forest Classifier")
    st.markdown("### Hyperparameter Tuning")
    st.write("RandomizedSearchCV with 5-fold Stratified Cross-Validation")

with col2:
    st.markdown("### Decision Threshold")
    st.write("0.5061")
    st.markdown("### Feature Processing")
    st.write("StandardScaler + OneHotEncoder")

st.divider()

st.subheader("Key Observations")

st.info(
    "The model identifies approximately 77% of actual churn customers "
    "(recall). This makes it useful for finding customers who may need "
    "retention attention."
)

st.warning(
    "The churn precision is approximately 55%, so some customers flagged "
    "as likely to churn will actually stay. Predictions should support "
    "business decisions, not replace them."
)

st.caption("ChurnBase | Customer Intelligence Platform")
