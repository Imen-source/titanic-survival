import pandas as pd
import numpy as np

def clean_data(df):
    # Fill missing Age with median
    df['Age'] = df['Age'].fillna(df['Age'].median())
    
    # Fill missing Embarked with mode
    df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
    
    # Fill missing Fare in test set
    if 'Fare' in df.columns:
        df['Fare'] = df['Fare'].fillna(df['Fare'].median())
    
    # Drop duplicates if any
    df.drop_duplicates(inplace=True)
    
    return df

# Example usage
if __name__ == "__main__":
    train_df = pd.read_csv('data/train.csv')
    train_df = clean_data(train_df)
    train_df.to_csv('data/train_cleaned.csv', index=False)
