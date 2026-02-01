# المسار: src/model_engine.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

def train_and_evaluate(df):
    """
    Trains a Linear Regression model to predict student grades.
    Returns the R2 score and the trained model.
    """
    # Removed robot emoji
    print("[INFO] Initializing Model Training...")

    # 1. Prepare Data
    df['Device_Type'] = df['Device_Type'].fillna('No Device')
    
    X = df[['Location', 'Device_Type', 'Internet_Type', 'Electricity_Hours']]
    y = df['Final_Grade']

    # 2. Preprocessing Pipeline
    categorical_features = ['Location', 'Device_Type', 'Internet_Type']
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OneHotEncoder(), categorical_features),
        ], remainder='passthrough')

    # 3. Create Model Pipeline
    model = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', LinearRegression())
    ])

    # 4. Split & Train
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model.fit(X_train, y_train)

    # 5. Evaluate
    y_pred = model.predict(X_test)
    score = r2_score(y_test, y_pred)
    
    # Removed checkmark emoji
    print(f"[SUCCESS] Model Trained Successfully! R2 Score: {score:.4f}")
    return score, model