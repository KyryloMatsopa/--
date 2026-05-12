import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_dataset(file_path):
    """
    Load the dataset from the specified file path.
    """
    dataset = pd.read_csv(file_path)
    return dataset


def inspect_data(dataset, num_rows=5):
    """
    Display the first few rows of the dataset.
    """
    print("\n=== DATA HEAD ===")
    print(dataset.head(num_rows))

    print("\n=== DATA INFO ===")
    print(dataset.info())


def calculate_summary_statistics(dataset):
    """
    Calculate summary statistics for numerical columns.
    """
    summary_stats = dataset.describe()
    print("\n=== SUMMARY STATISTICS ===")
    print(summary_stats)
    return summary_stats


def visualize_data(dataset):
    """
    Create visualizations to explore the dataset.
    """

    # Select only numeric columns
    numeric_data = dataset.select_dtypes(include=['number'])

    # Histograms
    numeric_data.hist(figsize=(10, 6))
    plt.suptitle("Histograms of Numerical Features")
    plt.show()

    # Correlation heatmap
    plt.figure(figsize=(8, 6))
    sns.heatmap(numeric_data.corr(), annot=True, cmap="coolwarm")
    plt.title("Correlation Heatmap")
    plt.show()

    return None


def handle_missing_values(dataset):
    """
    Handle missing values in the dataset.
    """
    print("\n=== MISSING VALUES BEFORE ===")
    print(dataset.isnull().sum())

    # Fill numeric columns with mean
    dataset_filled = dataset.copy()
    numeric_cols = dataset_filled.select_dtypes(include=['number']).columns

    for col in numeric_cols:
        dataset_filled[col] = dataset_filled[col].fillna(dataset_filled[col].mean())

    # Fill categorical columns with mode
    categorical_cols = dataset_filled.select_dtypes(include=['object']).columns

    for col in categorical_cols:
        dataset_filled[col] = dataset_filled[col].fillna(dataset_filled[col].mode()[0])

    print("\n=== MISSING VALUES AFTER ===")
    print(dataset_filled.isnull().sum())

    return dataset_filled


# Load the dataset
file_path = 'organizations100.csv'  # your file
data = load_dataset(file_path)

# Perform data exploration
inspect_data(data)
summary_stats = calculate_summary_statistics(data)
visualize_data(data)
data_filled = handle_missing_values(data)