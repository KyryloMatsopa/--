import numpy as np
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Embedding, Flatten, Dense
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.utils import pad_sequences

def train_sentiment_analysis_model(
        texts,
        labels,
        max_words,
        embedding_dim,
        num_epochs,
        batch_size):
    """
    Train a neural network model for sentiment analysis using word embeddings.

    Args:
        texts (list): List of text reviews.
        labels (list): List of corresponding sentiment labels (0 or 1).
        max_words (int): Maximum number of words to tokenize.
        embedding_dim (int): Dimension of word embeddings.
        num_epochs (int): Number of training epochs.
        batch_size (int): Batch size for training.
    """

    # Tokenize the text data
    tokenizer = Tokenizer(num_words=max_words)
    tokenizer.fit_on_texts(texts)

    sequences = tokenizer.texts_to_sequences(texts)

    # Pad sequences
    max_sequence_length = 10

    X = pad_sequences(
        sequences,
        maxlen=max_sequence_length
    )

    y = np.array(labels)

    # Build the neural network model
    model = Sequential()

    # Embedding layer
    model.add(Embedding(
        input_dim=max_words,
        output_dim=embedding_dim,
        input_length=max_sequence_length
    ))

    # Flatten layer
    model.add(Flatten())

    # Dense hidden layer
    model.add(Dense(16, activation='relu'))

    # Output layer
    model.add(Dense(1, activation='sigmoid'))

    # Compile the model
    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy']
    )

    # Train the model
    model.fit(
        X,
        y,
        epochs=num_epochs,
        batch_size=batch_size,
        verbose=1
    )

    # Save the trained model
    model.save("sentiment_model.keras")

    return model, tokenizer, max_sequence_length


# Example data: text reviews and sentiment labels
texts = [
    "This movie was amazing",
    "I loved this film",
    "Fantastic acting and story",
    "This was a great experience",
    "I really enjoyed the movie",
    "Terrible movie",
    "I hated this film",
    "Worst acting ever",
    "The movie was boring",
    "Very bad experience"
]

labels = [1, 1, 1, 1, 1, 0, 0, 0, 0, 0]


# Hyperparameters
max_words = 1000
embedding_dim = 8
num_epochs = 20
batch_size = 2


# Train the sentiment analysis model
model, tokenizer, max_sequence_length = train_sentiment_analysis_model(
    texts,
    labels,
    max_words,
    embedding_dim,
    num_epochs,
    batch_size
)


# Load the trained model
loaded_model = load_model("sentiment_model.keras")


# Example new text reviews
new_reviews = [
    "I loved this amazing movie",
    "This film was terrible",
    "Fantastic experience",
    "Worst movie ever"
]


# Tokenize and pad the new text reviews
new_sequences = tokenizer.texts_to_sequences(new_reviews)

new_X = pad_sequences(
    new_sequences,
    maxlen=max_sequence_length
)


# Use the trained model to predict sentiments
predictions = loaded_model.predict(new_X)


# Convert the predictions to binary labels (0 or 1)
predicted_labels = (predictions > 0.5).astype(int)


# Print the predicted sentiments for new text reviews
for review, prediction in zip(new_reviews, predicted_labels):

    sentiment = "Positive" if prediction[0] == 1 else "Negative"

    print(f"Review: {review}")
    print(f"Predicted Sentiment: {sentiment}")
    print()