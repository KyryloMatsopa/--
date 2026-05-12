import keras
import pip

import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import SGD

def create_neural_network(input_dim, hidden_units, learning_rate):
    """
    Create a neural network model with a specified number of hidden units.

    Args:
        input_dim (int): Number of input features.
        hidden_units (int): Number of units in the hidden layer.
        learning_rate (float): Learning rate for optimizer.

    Returns:
        model (Sequential): Compiled neural network model.
    """

    model = Sequential()

    # Hidden layer
    model.add(Dense(hidden_units,
                    input_dim=input_dim,
                    activation='relu'))

    # Output layer
    model.add(Dense(1, activation='sigmoid'))

    # Optimizer
    optimizer = SGD(learning_rate=learning_rate)

    # Compile model
    model.compile(optimizer=optimizer,
                  loss='binary_crossentropy',
                  metrics=['accuracy'])

    return model


def train_neural_network(model, X_train, y_train, num_epochs, batch_size):
    """
    Train the neural network model on the training data.

    Args:
        model (Sequential): Compiled neural network model.
        X_train (ndarray): Training input features.
        y_train (ndarray): Training labels.
        num_epochs (int): Number of training epochs.
        batch_size (int): Batch size for training.
    """

    history = model.fit(X_train,
                        y_train,
                        epochs=num_epochs,
                        batch_size=batch_size,
                        verbose=0)

    return history


# Example data and labels
X_train = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])

y_train = np.array([0, 1, 1, 0])


# Hyperparameters to experiment with
learning_rates = [0.001, 0.01, 0.1]
hidden_units_list = [4, 8, 16]

# Perform hyperparameter tuning
for learning_rate in learning_rates:

    for hidden_units in hidden_units_list:

        print(f"\nTraining model with:")
        print(f"Learning Rate = {learning_rate}")
        print(f"Hidden Units = {hidden_units}")

        # Create model
        model = create_neural_network(
            input_dim=2,
            hidden_units=hidden_units,
            learning_rate=learning_rate
        )

        # Train model
        history = train_neural_network(
            model,
            X_train,
            y_train,
            num_epochs=100,
            batch_size=1
        )

        # Evaluate model
        loss, accuracy = model.evaluate(
            X_train,
            y_train,
            verbose=0
        )

        # Print results
        print(f"Final Loss: {loss:.4f}")
        print(f"Final Accuracy: {accuracy:.4f}")