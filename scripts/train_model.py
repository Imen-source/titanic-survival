import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix, classification_report

# Load processed data
df = pd.read_csv('../data/train_final.csv')

# Features and target
features = ['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare',
            'Embarked_Q', 'Embarked_S']
X = df[features]
y = df['Survived']

# Train/test split
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_val)
print("Accuracy:", accuracy_score(y_val, y_pred))
print("F1 Score:", f1_score(y_val, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_val, y_pred))
print("Classification Report:\n", classification_report(y_val, y_pred))

# Optional: Predict on test set for Kaggle submission
test_df = pd.read_csv('../data/test.csv')
# Apply cleaning & feature engineering to test set
from data_cleaning import clean_data
from feature_engineering import encode_features, scale_features

test_df = clean_data(test_df)
test_df = encode_features(test_df)
test_df = scale_features(test_df, numeric_features=['Age', 'Fare'])

test_X = test_df[features]
test_pred = model.predict(test_X)

submission = pd.DataFrame({
    'PassengerId': test_df['PassengerId'],
    'Survived': test_pred
})
submission.to_csv('../data/submission.csv', index=False)
