# BigMart Sales Data Cleaning and Exploratory Data Analysis

## Project Overview
This project focuses on cleaning and exploring the BigMart Sales dataset using Python. The objective is to identify data-quality issues, handle missing values and inconsistent data, analyze numerical and categorical features, and discover patterns that may influence item outlet sales.

## Dataset
- **Dataset:** BigMart Sales
- **Source:** [Kaggle – BigMart Sales Data](https://www.kaggle.com/datasets/brijbhushannanda1979/bigmart-sales-data)
- **Original records:** 8,523
- **Original features:** 12
- **Target/business metric:** Item_Outlet_Sales

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

## Project Workflow

### 1. Data Inspection
- Loaded and examined the dataset.
- Checked dataset dimensions, column names and data types.
- Generated descriptive statistics.
- Identified missing values and duplicate records.

### 2. Data Cleaning
- Investigated missing values in `Item_Weight` and `Outlet_Size`.
- Used product-level information to investigate and handle missing item weights.
- Standardized inconsistent `Item_Fat_Content` labels into `Low Fat` and `Regular`.
- Investigated zero values in `Item_Visibility` and handled them during cleaning.
- Investigated outlet-size patterns using outlet type and location information.
- Retained 555 unknown `Outlet_Size` values where a reliable size could not be inferred.
- Checked for duplicate records.

### 3. Outlier Analysis
- Applied the Interquartile Range (IQR) method to identify potential outliers.
- Generated box plots for numerical features.
- Examined distributions using histograms.
- Evaluated potential outliers without automatically removing valid observations.

### 4. Exploratory Data Analysis
Created visualizations to examine:
- Item type distribution.
- Outlet type distribution.
- Outlet location distribution.
- Average sales by item type.
- Average sales by outlet type.
- Average sales by outlet location.
- Average sales by item fat content.
- Correlation between numerical features.
- Relationships between MRP, visibility and outlet sales.

## Key Findings
- The dataset contains 8,523 records and 12 columns.
- `Item_Weight` and `Outlet_Size` were the two columns with missing values in the original dataset.
- Inconsistent fat-content labels were standardized into two categories.
- Supermarket Type3 recorded the highest average sales per record among outlet types.
- Tier 2 recorded the highest average sales per record among location tiers.
- Starchy Foods recorded the highest average sales per record among item categories.
- Item MRP showed a moderate positive correlation with Item Outlet Sales (approximately 0.57).
- Item Visibility showed a weak negative correlation with Item Outlet Sales (approximately -0.13).
- Regular products had slightly higher average sales than Low Fat products.

## Final Output
- Cleaned dataset: `output/cleaned_data/BigMart_Cleaned.csv`
- Visualizations: `output/visualizations/`
- Analysis notebook: `notebooks/bigmart_sales_analysis.ipynb`

## Repository Structure

```text
Task-01-Data-Cleaning-Visualization/
│
├── dataset/
├── notebooks/
│   └── bigmart_sales_analysis.ipynb
│
├── src/
│
├── output/
│   ├── cleaned_data/
│   │   └── BigMart_Cleaned.csv
│   │
│   └── visualizations/
│       └── 12 visualization images
│
├── README.md
└── requirements.txt
```

## Conclusion
This project demonstrates a complete data-cleaning and exploratory data-analysis workflow. It helped identify data-quality issues, prepare a cleaned dataset, understand feature distributions and examine relationships between product, outlet and sales characteristics.