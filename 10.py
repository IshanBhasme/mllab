
# Step 1: Import and load the dataset
from sklearn.datasets import load_wine

wine = load_wine()

# Step 2: Print class distribution of wine dataset
import numpy as np

print(f'Classes: {np.unique(wine.target)}')
print(f'Class distribution of the dataset: {np.bincount(wine.target)}')

# Step 3: Split dataset using Hold-out method
from sklearn.model_selection import train_test_split as SPLIT

X_train, X_test, y_train, y_test = SPLIT(
    wine.data,
    wine.target,
    test_size=0.25,
    stratify=wine.target,
    random_state=123
)

# Step 4: Print class distribution of test dataset
print(f'Classes: {np.unique(y_test)}')
print(f'Class distribution for test data: {np.bincount(y_test)}')

# Step 5: Perform Feature Scaling
# MLP is sensitive to feature scaling
from sklearn.preprocessing import StandardScaler as SS

scaler = SS()

X_train_stdsc = scaler.fit_transform(X_train)
X_test_stdsc = scaler.transform(X_test)

# Step 6: Set hyperparameters of the network
from sklearn.neural_network import MLPClassifier as MLP

mlp = MLP(
    hidden_layer_sizes=(10,),
    learning_rate_init=0.001,
    max_iter=5000
)

# Step 7: Calculate Training Time
from time import time

start = time()

# Train the model using scaled training data
mlp.fit(X_train_stdsc, y_train)

end = time()

print(f'Training Time: {(end-start)*1000:.3f}ms')

# Step 8: Predict the response for test dataset
y_pred = mlp.predict(X_test_stdsc)

# Step 9: Import metrics for evaluating model performance
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score
)

# Model Accuracy
print(f'Accuracy: {accuracy_score(y_test, y_pred)}')

# Display Confusion Matrix
print('Confusion Matrix is:\n', confusion_matrix(y_test, y_pred))

# Display Classification Report
print('Classification Report:\n', classification_report(y_test, y_pred))
