import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score


def load_dataset(file_path):
    """
    Load a dataset from a CSV file.
    """
    dataset = pd.read_csv(file_path)
    return dataset


def preprocess_text_data(dataset, target_column, vectorizer=None):
    """
    Preprocess text data using TF-IDF.
    """

    # Ensure text column exists
    text_data = dataset["Text"]

    target = dataset[target_column]

    # Create vectorizer if not provided
    if vectorizer is None:
        vectorizer = TfidfVectorizer(
            stop_words="english",
            max_features=5000
        )

        text_features_transformed = vectorizer.fit_transform(text_data)
    else:
        text_features_transformed = vectorizer.transform(text_data)

    return text_features_transformed, target, vectorizer


def train_classifier(X_train, y_train):
    """
    Train Logistic Regression classifier.
    """

    classifier = LogisticRegression(max_iter=1000)
    classifier.fit(X_train, y_train)

    return classifier


def evaluate_classifier(classifier, X_val, y_val):
    """
    Evaluate classifier performance.
    """

    y_pred = classifier.predict(X_val)
    y_prob = classifier.predict_proba(X_val)[:, 1]

    metrics = {
        "accuracy": accuracy_score(y_val, y_pred),
        "precision": precision_score(y_val, y_pred),
        "recall": recall_score(y_val, y_pred),
        "f1_score": f1_score(y_val, y_pred),
        "roc_auc": roc_auc_score(y_val, y_prob)
    }

    return metrics


# Load dataset
file_path = "CyberBullying_Comments_Dataset.csv"
target_column = "CB_Label"

data = load_dataset(file_path)


# Preprocess text data
X_text, y, text_vectorizer = preprocess_text_data(data, target_column)


# Split dataset
X_train, X_val, y_train, y_val = train_test_split(
    X_text,
    y,
    test_size=0.2,
    random_state=42
)


# Train model
classifier = train_classifier(X_train, y_train)


# Evaluate model
evaluation_metrics = evaluate_classifier(classifier, X_val, y_val)

print("\n=== MODEL EVALUATION ===")
for k, v in evaluation_metrics.items():
    print(f"{k}: {v:.4f}")