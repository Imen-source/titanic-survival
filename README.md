Titanic Survival Prediction 🛳️
Overview

Predict passenger survival on the Titanic using data science and machine learning.
This project demonstrates the full workflow: data cleaning, EDA, feature engineering, modeling, and reporting.

Key Skills Showcased

Python & Libraries: Pandas, NumPy, Matplotlib, Seaborn, scikit-learn

Data Handling: Missing values, duplicates, type conversions

EDA & Visualization: Countplots, histograms, correlation heatmaps, pairplots

Feature Engineering: Categorical encoding, scaling

Modeling: Random Forest, feature importance, evaluation metrics

Reporting: Saved plots for portfolio showcase

Project Structure
titanic-survival/
├── data/          # Raw data files (train.csv, test.csv)
├── notebooks/     # Jupyter notebooks (EDA & modeling)
├── scripts/       # Python scripts (pipeline)
├── reports/       # Saved visualizations
├── README.md      # Project overview
└── requirements.txt

Dataset

Source: Kaggle Titanic dataset

Features: Age, Sex, Pclass, Fare, SibSp, Parch, Embarked, etc.

Target: Survived (0 = No, 1 = Yes)

Workflow

EDA & Cleaning – Understand data, handle missing values, explore distributions.

Visualizations – Countplots, histograms, correlation heatmaps, pairplots.

Feature Engineering – Encode categorical variables, scale numeric features.

Modeling – Random Forest classifier, evaluate with accuracy & confusion matrix.

Reporting – Save plots to reports/ for portfolio use.

Key Insights

Female passengers had higher survival rates.

First-class passengers survived more often.

Important features: Sex, Fare, Pclass.

How to Run

Clone repo:

git clone https://github.com/yourusername/titanic-survival.git
cd titanic-survival


Install dependencies:

pip install -r requirements.txt


Run notebooks in order:

01_data_exploration.ipynb → EDA & visualizations

02_model_training.ipynb → Preprocessing, training, evaluation

Reports / Visuals

All plots are saved to reports/ for quick showcase:

Survival count

Age distribution by survival

Pclass vs Survival

Sex vs Survival

Correlation heatmap

Pairplot of numeric features

Next Steps

Try additional models (Logistic Regression, XGBoost)

Hyperparameter tuning & cross-validation

Advanced feature engineering (e.g., extract titles from Name)

Deploy a simple web app for survival predictions