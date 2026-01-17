# Titanic Survival Prediction 🛳️

## Overview
Predict passenger survival on the Titanic using **data science and machine learning**.  
This project demonstrates a **full workflow**: data cleaning, EDA, feature engineering, modeling, and reporting.

---

## Key Skills Showcased
- **Python & Libraries**: Pandas, NumPy, Matplotlib, Seaborn, scikit-learn  
- **Data Handling**: Missing values, duplicates, type conversions  
- **EDA & Visualization**: Countplots, histograms, correlation heatmaps, pairplots  
- **Feature Engineering**: Categorical encoding, scaling  
- **Modeling**: Random Forest, feature importance, evaluation metrics  
- **Reporting**: Saved plots for portfolio showcase  

---

## Project Structure
titanic-survival/
├── data/ # Raw data files (train.csv, test.csv)
├── notebooks/ # Jupyter notebooks (EDA & modeling)
├── scripts/ # Python scripts (pipeline)
├── reports/ # Saved visualizations
├── README.md # Project overview
└── requirements.txt


---

## Dataset
- **Source**: Kaggle Titanic dataset  
- **Features**: Age, Sex, Pclass, Fare, SibSp, Parch, Embarked, etc.  
- **Target**: `Survived` (0 = No, 1 = Yes)  

**Key Features**:

| Feature       | Type        | Description |
|---------------|------------|-------------|
| PassengerId   | Numeric     | Unique ID |
| Pclass        | Categorical | Passenger class (1,2,3) |
| Name          | Text        | Passenger name |
| Sex           | Categorical | Male/Female |
| Age           | Numeric     | Passenger age |
| SibSp         | Numeric     | # of siblings/spouses aboard |
| Parch         | Numeric     | # of parents/children aboard |
| Ticket        | Text        | Ticket number |
| Fare          | Numeric     | Ticket price |
| Cabin         | Text        | Cabin number |
| Embarked      | Categorical | Port of embarkation (C, Q, S) |
| Survived      | Label       | 0 = No, 1 = Yes (Target) |

---

## Workflow
1. **EDA & Cleaning** – Explore data, handle missing values, remove duplicates  
2. **Visualizations** – Countplots, histograms, correlation heatmaps, pairplots  
3. **Feature Engineering** – Encode categorical variables, scale numeric features  
4. **Modeling** – Random Forest classifier, evaluate with accuracy & confusion matrix  
5. **Reporting** – Save plots to `reports/` for portfolio showcase

---

## Key Insights
- **Female passengers** had higher survival rates  
- **First-class passengers** survived more often  
- **Most important features**: Sex, Fare, Pclass  

---

## How to Run
1. Clone repo:
```bash
git clone https://github.com/yourusername/titanic-survival.git
cd titanic-survival
Install dependencies:

pip install -r requirements.txt
Run notebooks in order:

01_data_exploration.ipynb → EDA & visualizations

02_modeling.ipynb → Preprocessing, training, evaluation

Optional: Run the pipeline script:

python scripts/run_pipeline.py
Reports / Visuals
All figures are saved in reports/:

survival_count.png

age_distribution_survival.png

pclass_vs_survival.png

sex_vs_survival.png

correlation_matrix.png

pairplot_numeric.png

Next Steps
Try additional models (Logistic Regression, XGBoost)

Hyperparameter tuning & cross-validation

Advanced feature engineering (extract titles from Name)

Deploy a small web app for survival predictions

Conclusion
This project demonstrates a complete data science workflow:
Data → EDA → Feature Engineering → Modeling → Reporting.
It’s portfolio-ready and highlights both technical and analytical skills in a reproducible format.


---
