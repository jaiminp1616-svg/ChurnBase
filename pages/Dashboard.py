import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Dashboard | ChurnBase",
    page_icon="📊",
    layout="wide"
)

# ---------------- CSS ----------------
css_path = Path(__file__).parent.parent / "assets" / "style.css"

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text()}</style>",
        unsafe_allow_html=True
    )

# ---------------- DATA ----------------
st.title("Customer Analytics")
st.caption("Explore customer behaviour and churn patterns.")

# Load the original dataset
data_path = Path(__file__).parent.parent / "EDA_File.csv"

if not data_path.exists():
    st.error("EDA_File.csv not found in the main ChurnBase folder.")
    st.info("Copy your original EDA_File.csv into the ChurnBase folder.")
    st.stop()

df = pd.read_csv(data_path)

# ---------------- METRICS ----------------
total_customers = len(df)
churned = int(df["Churn Value"].sum())
retained = total_customers - churned
churn_rate = (churned / total_customers) * 100

st.markdown("### Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Churned Customers", f"{churned:,}")
col3.metric("Retained Customers", f"{retained:,}")
col4.metric("Churn Rate", f"{churn_rate:.2f}%")

st.divider()

# ---------------- CHURN DISTRIBUTION ----------------
st.subheader("Customer Churn Distribution")

col1, col2 = st.columns(2)

with col1:
    churn_data = pd.DataFrame({
        "Status": ["Retained", "Churned"],
        "Customers": [retained, churned]
    })

    fig = px.pie(
        churn_data,
        names="Status",
        values="Customers",
        hole=0.65,
        title="Churn vs Retention"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend_title_text=""
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    contract_data = (
    df.groupby("Contract")["Churn Value"]
    .mean()
    .reset_index()
    )

    contract_data["Churn Rate"] = contract_data["Churn Value"] * 100

    fig2 = px.bar(
        contract_data,
        x="Contract",
        y="Churn Rate",
        color="Churn Rate",
        title="Churn Rate by Contract",
        labels={"Churn Rate": "Churn Rate (%)"},
        text_auto=".1f"
    )

    fig2.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False
    )

    st.plotly_chart(fig2, use_container_width=True)

    fig2 = px.bar(
            contract_data,
            x="Contract",
            y="Churn Value",
            color="Churn Value",
            title="Churn Rate by Contract",
            labels={"Churn Value": "Churn Rate (%)"},
            text_auto=".1f"
        )

    fig2.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False
        )
    
    st.plotly_chart(fig2, use_container_width=True)

    st.divider()

# ---------------- CUSTOMER INSIGHTS ----------------
st.subheader("Customer Insights")

col1, col2 = st.columns(2)

with col1:
    tenure_data = (
        df.groupby("Churn Value")["Tenure Months"]
        .mean()
        .reset_index()
    )

    tenure_data["Customer Status"] = tenure_data["Churn Value"].map({
        0: "Retained",
        1: "Churned"
    })

    fig3 = px.bar(
        tenure_data,
        x="Customer Status",
        y="Tenure Months",
        color="Customer Status",
        title="Average Tenure by Customer Status",
        text_auto=".1f"
    )

    fig3.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig3, use_container_width=True)

with col2:
    dependent_data = (
        df.groupby("Dependents")["Churn Value"]
        .mean()
        .reset_index()
    )

    dependent_data["Churn Rate"] = dependent_data["Churn Value"] * 100

    fig4 = px.bar(
        dependent_data,
        x="Dependents",
        y="Churn Rate",
        color="Dependents",
        title="Churn Rate by Dependents",
        text_auto=".1f"
    )

    fig4.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig4, use_container_width=True)

st.divider()

st.subheader("Dataset Preview")

st.dataframe(df.head(10), use_container_width=True)

st.caption("ChurnBase | Customer Intelligence Platform")
