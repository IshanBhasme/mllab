
# Step 1: Import necessary libraries
from sklearn.datasets import load_wine
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

import matplotlib.pyplot as plt
import pandas as pd

# Step 2: Load the dataset
wine = load_wine()

X, y = wine.data, wine.target

# Step 3: Split into training and test sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=10, stratify=y
)

# Step 4: Train a Decision Tree classifier
clf = DecisionTreeClassifier(
    criterion="entropy",
    max_depth=4,
    min_samples_leaf=5,
    random_state=40
)

clf.fit(X_train, y_train)

# Step 5: Plot the decision tree
plt.figure(figsize=(10, 4))

plot_tree(
    clf,
    feature_names=wine.feature_names,
    class_names=wine.target_names,
    filled=True
)

plt.show()

# Step 6: Predictions
y_pred = clf.predict(X_test)

# Step 7: Evaluate model accuracy
accuracy = accuracy_score(y_test, y_pred)

print(f'% Accuracy on Test Dataset: {accuracy*100:.2f}')

# Step 8: Get feature importance scores
feature_importances = pd.Series(
    clf.feature_importances_,
    index=wine.feature_names
)

print("Feature Importances:")

print(feature_importances.sort_values(ascending=False))
