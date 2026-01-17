import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler

def encode_features(df):
    # Label encode 'Sex'
    le = LabelEncoder()
    df['Sex'] = le.fit_transform(df['Sex'])
    
    # One-hot encode 'Embarked'
    df = pd.get_dummies(df, columns=['Embarked'], drop_first=True)
    
    return df

def scale_features(df, numeric_features):
    scaler = StandardScaler()
    df[numeric_features] = scaler.fit_transform(df[numeric_features])
    return df

# Example usage
if __name__ == "__main__":
    df = pd.read_csv('data/train_cleaned.csv')
    df = encode_features(df)
    df = scale_features(df, numeric_features=['Age', 'Fare'])
    df.to_csv('data/train_final.csv', index=False)
