import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


def load_dataset(file_path):
    """
    Load dataset from CSV file.
    """
    dataset = pd.read_csv(file_path)
    return dataset


def preprocess_data(dataset, selected_features):
    """
    Scale selected features using StandardScaler.
    """

    X = dataset[selected_features]

    # Handle missing values
    X = X.fillna(X.mean())

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled


def apply_kmeans_clustering(X_scaled, num_clusters):
    """
    Apply KMeans clustering.
    """

    kmeans = KMeans(
        n_clusters=num_clusters,
        random_state=42,
        n_init=10
    )

    kmeans.fit(X_scaled)

    clusters = kmeans.labels_

    return clusters, kmeans.cluster_centers_


def visualize_clusters(X_scaled, clusters, cluster_centers):
    """
    Visualize clusters in 2D space.
    """

    plt.figure(figsize=(8, 6))

    # Scatter plot of data points
    plt.scatter(
        X_scaled[:, 0],
        X_scaled[:, 1],
        c=clusters,
        cmap='viridis',
        alpha=0.7
    )

    # Plot cluster centers
    plt.scatter(
        cluster_centers[:, 0],
        cluster_centers[:, 1],
        c='red',
        marker='X',
        s=200,
        label='Centroids'
    )

    plt.title("K-Means Clustering Visualization")
    plt.xlabel("Feature 1 (scaled)")
    plt.ylabel("Feature 2 (scaled)")
    plt.legend()
    plt.grid(True)
    plt.show()


# Load dataset
file_path = "features.csv"
data = load_dataset(file_path)


# Select features
selected_features = ["feature1", "feature2"]


# Preprocess data
X_scaled = preprocess_data(data, selected_features)


# Choose number of clusters
num_clusters = 3


# Apply K-Means
clusters, cluster_centers = apply_kmeans_clustering(
    X_scaled,
    num_clusters
)


# Visualize results
visualize_clusters(
    X_scaled,
    clusters,
    cluster_centers
)