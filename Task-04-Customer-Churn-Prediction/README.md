# Customer Churn Prediction | IncodeVision Task 04

A machine learning project that analyses customer information and predicts the likelihood of customer churn using Logistic Regression. The project also includes **ChurnIQ**, an interactive Flask-based web application for customer churn prediction and analytics.

## Project Overview

Customer churn occurs when customers discontinue a company's services. Identifying customers who are more likely to leave can help businesses understand customer behaviour and make informed retention decisions.

This project uses the IBM Telco Customer Churn dataset to explore customer patterns, train classification models, evaluate their performance, and build an interactive prediction application.

## Objectives

- Clean and preprocess customer data.
- Perform exploratory data analysis (EDA).
- Identify patterns associated with customer churn.
- Train and compare machine learning classification models.
- Evaluate model performance using classification metrics.
- Build an interactive web application for individual customer predictions.

## Technologies Used

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn, Plotly
- **Machine Learning:** Scikit-learn
- **Model Persistence:** Joblib
- **Web Framework:** Flask
- **Frontend:** HTML, CSS, JavaScript, Chart.js

## Dataset

**Dataset:** IBM Telco Customer Churn

- Total records: 7,043
- Original features: 21
- Target variable: `Churn`
- Retained customers: 5,174 (73.46%)
- Churned customers: 1,869 (26.54%)

The dataset contains customer demographics, subscribed services, contract details, payment methods, tenure, and billing information.

### Data Preprocessing

- Handled 11 blank values in `TotalCharges`.
- Checked for duplicate records.
- Removed the customer identifier from model training.
- Selected 19 input features.
- Separated numerical and categorical features.
- Applied numerical scaling and categorical one-hot encoding.
- Split the data into training and testing sets using stratification.

The final preprocessing pipeline generated 45 transformed features.

## Machine Learning Models

The following classification algorithms were evaluated:

1. Logistic Regression
2. Random Forest Classifier
3. Decision Tree Classifier

**Selected Model:** Logistic Regression

Logistic Regression was selected based on its overall evaluation performance.

A decision threshold of **0.40** was selected through validation-based threshold tuning to improve churn identification.

## Final Model Performance

The following results were obtained on the held-out test dataset:

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 78.21% |
| Precision | 57.70% |
| Recall | 67.11% |
| F1-Score | 62.05% |
| ROC-AUC | 84.27% |
| Average Precision | 63.25% |

### Confusion Matrix

| Actual / Predicted | Not Churn | Churn |
|---|---:|---:|
| Not Churn | 851 | 184 |
| Churn | 123 | 251 |

The model correctly identified 251 customers who churned in the test dataset.

## ChurnIQ — Interactive Web Application

ChurnIQ provides a user-friendly interface for exploring customer churn and generating individual predictions.

### Application Features

- **Dashboard:** Customer overview, churn distribution, key performance indicators, and visual insights.
- **Predict Churn:** Enter customer information through an interactive form.
- **Prediction Result:** View the predicted customer status and estimated churn probability.
- **Churn Analytics:** Explore churn patterns across customer and subscription categories.
- **Model Performance:** Review evaluation metrics and the confusion matrix.

The application uses the saved preprocessing pipeline and trained Logistic Regression model to generate predictions.

## Project Structure

```text
Task-04-Customer-Churn-Prediction/
│
├── dataset/
│   └── Telco-Customer-Churn.csv
│
├── notebooks/
│   └── Customer_Churn_Prediction.ipynb
│
├── visualizations/
│
├── saved_models/
│   └── customer_churn_model.pkl
│
├── WebApp/
│   ├── app.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── predict.html
│   │   ├── result.html
│   │   ├── analytics.html
│   │   └── model.html
│   │
│   └── static/
│       ├── css/
│       │   └── style.css
│       ├── js/
│       │   └── main.js
│       └── images/
│
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/priyanshigudhka-gif/IncodeVision.git
```

### 2. Navigate to Task 04

```bash
cd IncodeVision/Task-04-Customer-Churn-Prediction
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Flask Application

```bash
python WebApp/app.py
```

### 6. Open the Application

Open the following address in your browser:

```text
http://127.0.0.1:5000/
```

## Important Notes

- The application requires the saved model file at `saved_models/customer_churn_model.pkl`.
- The dataset and trained model are included in the project structure.
- The application runs locally using Flask's development server.
- Predictions are estimates generated by a machine learning model and should be treated as decision-support information.

## Internship

**Internship Organization:** IncodeVision Technologies  
**Internship Domain:** Machine Learning  
**Task:** Task 04 – Customer Churn Prediction  
**Project Application:** ChurnIQ

---

*Developed as part of the IncodeVision Machine Learning Internship.*