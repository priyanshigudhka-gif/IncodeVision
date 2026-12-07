# House Price Prediction using Linear Regression

## Project Overview

This project focuses on predicting residential property prices in Bengaluru using Machine Learning. It was completed as part of Task 02 of the IncodeVision Machine Learning Internship.

The project uses the Bengaluru House Data dataset and applies Linear Regression to estimate property prices based on selected features.

## Objectives

- Understand and preprocess real-world housing data.
- Perform Exploratory Data Analysis (EDA).
- Handle missing values, duplicate records and inconsistent data.
- Convert area measurements into a common unit (square feet).
- Apply categorical encoding and numerical feature scaling.
- Train and evaluate a Linear Regression model.
- Compare baseline and log-transformed target approaches.

## Dataset

**Dataset:** Bengaluru House Data

The dataset contains information about residential properties, including:

- Area type
- Location
- Total area (square feet)
- Number of bathrooms
- Number of balconies
- Property type
- Price (in lakhs)

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook

## Project Structure

```text
Task-02-Linear-Regression/
│
├── dataset/
│   └── Bengaluru_House_Data.csv
│
├── notebooks/
│   └── house_price_prediction.ipynb
│
├── .gitkeep
├── README.md
└── requirements.txt
```

## Methodology

1. **Data Loading:** Imported the dataset using Pandas.
2. **Data Cleaning:** Removed duplicate records, handled missing values and standardized inconsistent data.
3. **Feature Engineering:** Converted area measurements into square feet and standardized property types.
4. **Exploratory Data Analysis:** Studied distributions, relationships and potential outliers using visualizations.
5. **Feature Selection:** Selected relevant numerical and categorical features.
6. **Preprocessing:** Applied One-Hot Encoding to categorical variables and Standard Scaling to numerical variables.
7. **Model Training:** Trained a Linear Regression model using an 80:20 train-test split.
8. **Evaluation:** Evaluated predictions using MAE, MSE, RMSE and R² score.
9. **Experimentation:** Compared the baseline model with a log-transformed target approach.

## Model Performance

The baseline Linear Regression model was selected as the final model.

| Evaluation Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 48.39 |
| Mean Squared Error (MSE) | 13,268.61 |
| Root Mean Squared Error (RMSE) | 115.19 |
| R² Score | 0.4377 |

The model explains approximately 43.77% of the variation in test-set property prices.

## Model Comparison

A second experiment was conducted using a log-transformed target variable.

Although the log-transformed model achieved a lower MAE, its RMSE and MSE were higher, and its R² score was lower. Therefore, the baseline model was retained.

## Visualizations

The notebook includes:

- Price distribution histogram
- Box plots
- Correlation heatmap
- Actual vs Predicted price plot
- Residual plot

## Limitations

The model has moderate predictive performance. Property prices can also depend on factors not fully represented in the dataset, such as property age, construction quality, amenities and market conditions.

The model should be considered a baseline estimation model rather than an exact property valuation system.

## How to Run

1. Clone or download this repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Open the notebook:

```bash
jupyter notebook
```

4. Navigate to `notebooks/house_price_prediction.ipynb` and run the cells.

## Conclusion

This project demonstrates the complete workflow of a basic Machine Learning regression task, from data preprocessing and exploratory analysis to model training, evaluation and experimentation with target transformation.