# ChurnBase – Customer Churn Prediction System

<p align="center">
  <strong>An End-to-End Machine Learning Application for Customer Churn Prediction</strong>
</p>

<p align="center">
  <a href="https://churnbase-jaimin.streamlit.app/">Live Demo</a> •
  <a href="https://github.com/jaiminp1616-svg/ChurnBase">GitHub Repository</a>
</p>

---

## Overview

**ChurnBase** is an interactive machine learning application designed to predict customer churn using the IBM Telco Customer Churn dataset.

The application helps analyze customer behavior, identify customers who are likely to leave a service, and explore important churn patterns through an interactive dashboard.

It uses a tuned Random Forest classification pipeline and provides customer-level churn predictions through a Streamlit web application.

## Live Demo

**Try ChurnBase here:**

https://churnbase-jaimin.streamlit.app/

## Features

- **Customer Churn Prediction:** Predict whether a customer is likely to churn.
- **Churn Probability:** View the estimated probability of customer churn.
- **Interactive Dashboard:** Explore customer statistics and churn patterns.
- **Data Visualization:** Analyze churn by contract type, dependents, and other customer attributes.
- **Model Performance:** Explore classification metrics and the confusion matrix.
- **Customer Insights:** Understand factors associated with customer churn.

## Machine Learning Model

ChurnBase uses a **Tuned Random Forest Classifier** inside a Scikit-learn Pipeline.

### Data Preprocessing

- StandardScaler for numerical features.
- OneHotEncoder for categorical features.
- ColumnTransformer for combined preprocessing.
- Stratified train-test split.

### Model Optimization

Hyperparameter tuning was performed using RandomizedSearchCV.

The selected classification threshold is approximately **0.5061**.

### Model Performance

| Metric | Score |
|---|---:|
| Accuracy | 77% |
| ROC-AUC | 85.31% |
| Churn Precision | 55% |
| Churn Recall | 77% |
| Churn F1-Score | 64% |

The model achieves an ROC-AUC of approximately 0.85, indicating good ability to distinguish between churn and non-churn customers.

**Note:** These are the results from the project's existing test evaluation. Predictions are estimates and should not be treated as guaranteed customer behavior.

## Dataset

**IBM Telco Customer Churn Dataset**

- Total records: 7,043 customers
- Target variable: `Churn Value`
- Input features: 21

The dataset includes customer demographics, account information, subscription details, internet services, and billing information.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Plotly |
| Machine Learning | Scikit-learn |
| Model | Random Forest Classifier |
| Web Application | Streamlit |
| Model Serialization | Joblib |
| Version Control | Git, GitHub |

## Project Structure

```text
ChurnBase/
│
├── app.py
├── EDA_File.csv
├── churn_rf_model.pkl
├── churn_threshold.pkl
├── requirements.txt
├── README.md
├── .gitignore
│
├── pages/
│   ├── Dashboard.py
│   ├── Predict_Churn.py
│   ├── Model_Performance.py
│   └── About.py
│
└── assets/
    └── style.css
```

## Run Locally

Follow these steps to run ChurnBase on your computer.

**1. Clone the repository**

```bash
git clone https://github.com/jaiminp1616-svg/ChurnBase.git
```

**2. Navigate to the project directory**

```bash
cd ChurnBase
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the Streamlit application**

```bash
streamlit run app.py
```

The application will open in your browser.

## Future Improvements

- Add more advanced machine learning models.
- Improve model performance and generalization.
- Add explainable AI using SHAP.
- Provide more detailed customer retention recommendations.
- Improve prediction insights and visualizations.

## Author

**Jaimin Patel**

Computer Science and Engineering Student | Aspiring Data Analyst & ML Engineer

- GitHub: [jaiminp1616-svg](https://github.com/jaiminp1616-svg)
- LinkedIn: [pateljaimin1616](https://www.linkedin.com/in/pateljaimin1616/)

---

<p align="center">
  If you find this project interesting, consider giving it a ⭐ on GitHub!
</p>
