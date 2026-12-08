# SMS Spam Classifier using Machine Learning

## Project Overview

This project focuses on classifying text messages as **Spam** or **Non-Spam** using Machine Learning.

The project uses Natural Language Processing (NLP) techniques and compares three classification algorithms to identify the best-performing model.

The final selected model is **Linear Support Vector Machine (SVM)** with TF-IDF feature extraction.

## Objectives

- Analyze and clean the SMS dataset.
- Perform Exploratory Data Analysis (EDA).
- Preprocess text messages.
- Convert text into numerical features using TF-IDF.
- Train and compare multiple Machine Learning models.
- Evaluate model performance using classification metrics.
- Save the trained model for future predictions.

## Dataset

- Dataset: SMS Spam Collection
- Total messages after cleaning: 5,156
- Non-Spam messages: 4,515
- Spam messages: 641
- Target column: `Category`
- Text column: `Message`

**Note:** Although this internship task is titled Email Spam Classifier, the dataset used in this project contains SMS messages.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Jupyter Notebook

## Machine Learning Workflow

1. Data Loading and Inspection
2. Data Cleaning and Duplicate Removal
3. Exploratory Data Analysis
4. Text Preprocessing
5. Train-Test Split (80:20)
6. TF-IDF Feature Extraction
7. Model Training:
   - Multinomial Naive Bayes
   - Logistic Regression
   - Linear Support Vector Machine (SVM)
8. Model Evaluation and Comparison
9. Final Model Selection
10. Model Saving and Custom Predictions

## Model Performance

The models were evaluated using Accuracy, Precision, Recall, and F1-Score.

| Metric | Linear SVM |
|---|---:|
| Accuracy | 97.87% |
| Precision | 98.18% |
| Recall | 84.38% |
| F1-Score | 90.76% |

Linear SVM achieved the highest overall F1-score among the three evaluated models and was selected as the final model.

## Project Structure

```text
Task-03-Spam-Email-Classifier/
│
├── dataset/
│   └── Email_Spam_Dataset.csv
│
├── models/
│   └── spam_classifier.pkl
│
├── notebooks/
│   └── Email_Spam_Classifier.ipynb
│
├── .gitignore
├── .gitkeep
├── README.md
└── requirements.txt
```

## Installation and Execution

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd Task-03-Spam-Email-Classifier
```

### 3. Create a Virtual Environment

```bash
py -3.11 -m venv .venv
```

### 4. Activate the Environment

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Launch Jupyter Notebook

```bash
jupyter notebook
```

Open `notebooks/Email_Spam_Classifier.ipynb` and run the cells.

## Custom Prediction

The trained model can classify new messages using the reusable prediction function.

Example:

```python
predict_spam("Congratulations! You have won a free gift. Claim now!")
```

Expected prediction:

```text
Predicted Category: spam
```

## Conclusion

This project demonstrates how Natural Language Processing and Machine Learning can be used to identify spam messages.

After comparing three classification algorithms, Linear SVM was selected based on its overall performance. The trained pipeline was saved using Joblib and verified by loading it again and comparing its predictions.

## Author

**Priyanshi Gudhka**