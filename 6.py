
# Step 1: Import necessary libraries
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Step 2: Load the Wine Dataset and display basic information
wine = load_wine()

df = pd.DataFrame(wine.data, columns=wine.feature_names)

# Add target variable
df['target'] = wine.target

feature_names = wine.feature_names
class_names = wine.target_names

print("Dataset Summary:\n", df.describe(), "\n")

print("Class Distribution:\n", df['target'].value_counts(), "\n")

# Step 3: Draw Heatmap of Feature Correlations
plt.figure(figsize=(12, 8))

sns.heatmap(
    df.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Feature Correlation Heatmap")
plt.show()

# Step 4: Split Data into Training and Testing Sets
X = df.drop('target', axis=1)
y = df['target']

# Split the Data (80% Training, 20% Testing)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 5: Train the Gaussian Naive Bayes Model
gnb = GaussianNB()

gnb.fit(X_train, y_train)

# Step 6: Make Predictions on test dataset
y_pred = gnb.predict(X_test)

# Step 7: Evaluate the Model
accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy: {accuracy:.4f}\n")

print(
    "Classification Report:\n",
    classification_report(y_test, y_pred)
)

print(
    "Confusion Matrix:\n",
    confusion_matrix(y_test, y_pred)
)

# Step 8: Predict Class for the New Sample
new_sample = np.array([[
    13.5, 2.2, 2.4, 17.0, 105,
    2.8, 2.9, 0.3, 1.7, 4.5,
    1.0, 3.0, 1000
]])

predicted_class = gnb.predict(new_sample)

predicted_class_name = class_names[predicted_class[0]]

print("New Sample Features:", new_sample)

print(
    "Predicted Wine Class:",
    predicted_class[0],
    f"({predicted_class_name})"
)
