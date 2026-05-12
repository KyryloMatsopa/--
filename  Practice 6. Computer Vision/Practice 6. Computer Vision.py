import cv2
import numpy as np
from sklearn.cluster import KMeans


def detect_dominant_color(image_path):
    """
    Detects dominant color using K-Means clustering.
    """

    # 1. Read image
    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Image not found. Check the path!")

    # 2. Convert BGR → HSV
    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # 3. Reshape image into 2D array (pixels)
    pixels = hsv_image.reshape((-1, 3))

    # 4. Apply KMeans
    k = 3  # number of clusters
    kmeans = KMeans(n_clusters=k, n_init=10, random_state=42)
    kmeans.fit(pixels)

    # 5. Get cluster centers + labels
    colors = kmeans.cluster_centers_
    labels = kmeans.labels_

    # 6. Find dominant cluster
    counts = np.bincount(labels)
    dominant_index = np.argmax(counts)
    dominant_hsv = colors[dominant_index]

    # 7. Convert HSV → RGB
    dominant_hsv = np.uint8([[dominant_hsv]])
    dominant_rgb = cv2.cvtColor(dominant_hsv, cv2.COLOR_HSV2RGB)[0][0]

    # 8. Calculate percentage
    percentage = (counts[dominant_index] / len(labels)) * 100

    return tuple(int(c) for c in dominant_rgb), percentage


# -----------------------------
# RUN PART
# -----------------------------

image_path = "image.jpg"  # <-- put your image name here

dominant_color, percentage = detect_dominant_color(image_path)

print(f"Dominant Color (RGB): {dominant_color}")
print(f"Percentage: {percentage:.2f}%")