import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


def load_dataset(file_path):
    """
    Load dataset from CSV file.
    """
    dataset = pd.read_csv(file_path)
    return dataset


def preprocess_data(dataset):
    """
    Select features and target, handle missing values.
    """

    # Select relevant columns
    X = dataset[['square_footage', 'num_bedrooms']]
    y = dataset['price']

    # Handle missing values (simple imputation)
    X = X.fillna(X.mean())
    y = y.fillna(y.mean())

    return X, y


def train_regression_model(X_train, y_train):
    """
    Train Linear Regression model.
    """

    model = LinearRegression()
    model.fit(X_train, y_train)

    return model


def evaluate_regression_model(model, X_val, y_val):
    """
    Evaluate regression model performance.
    """

    predictions = model.predict(X_val)

    mse = mean_squared_error(y_val, predictions)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(y_val, predictions)
    r_squared = r2_score(y_val, predictions)

    return {
        'MSE': mse,
        'RMSE': rmse,
        'MAE': mae,
        'R-squared': r_squared
    }


# Load dataset
file_path = "House_prices.csv"
data = load_dataset(file_path)


# Preprocess data
X, y = preprocess_data(data)


# Split dataset
X_train, X_val, y_train, y_val = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Train model
model = train_regression_model(X_train, y_train)


# Evaluate model
evaluation_metrics = evaluate_regression_model(model, X_val, y_val)

print("\n=== MODEL PERFORMANCE ===")
for metric, value in evaluation_metrics.items():
    print(f"{metric}: {value:.4f}")