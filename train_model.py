import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import os

def train_student_model():
    """Train a linear regression model to predict student marks based on study hours"""
    
    # Load the dataset
    data_path = 'data/student_data.csv'
    if not os.path.exists(data_path):
        print(f"Error: Dataset not found at {data_path}")
        return None
    
    df = pd.read_csv(data_path)
    print("Dataset loaded successfully!")
    print(f"Dataset shape: {df.shape}")
    print(f"First 5 rows:\n{df.head()}")
    
    # Prepare features and target
    X = df[['study_hours']]  # Features (independent variable)
    y = df['marks']          # Target (dependent variable)
    
    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Create and train the model
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Make predictions on test set
    y_pred = model.predict(X_test)
    
    # Calculate accuracy metrics
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)
    
    print(f"\n=== Model Training Results ===")
    print(f"Mean Squared Error (MSE): {mse:.2f}")
    print(f"Root Mean Squared Error (RMSE): {rmse:.2f}")
    print(f"R² Score (Accuracy): {r2:.4f}")
    print(f"Coefficient (slope): {model.coef_[0]:.2f}")
    print(f"Intercept: {model.intercept_:.2f}")
    
    # Save the trained model
    model_dir = 'models'
    if not os.path.exists(model_dir):
        os.makedirs(model_dir)
    
    model_path = os.path.join(model_dir, 'student_marks_model.pkl')
    joblib.dump(model, model_path)
    print(f"\nModel saved to: {model_path}")
    
    return model

if __name__ == "__main__":
    train_student_model()