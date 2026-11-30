
# Step 1: Import necessary libraries
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score

# Step 2: Load the dataset
data = load_wine()

X, y = data.data, data.target

# Step 3: Split into Train (80%) and Test (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=40, stratify=y
)

# Step 4: Build a pipeline: StandardScaler -> SVM
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('svm', SVC())
])

# Step 5: Define hyperparameter grid for GridSearchCV
param_grid = {
    'svm__kernel': ['linear', 'rbf', 'poly'],
    'svm__C': [0.1, 1, 10],
    'svm__gamma': ['scale', 'auto']
}

# Step 6: Perform Stratified 5-fold cross-validation
# Define stratified k-fold
skf = StratifiedKFold(
    n_splits=5, shuffle=True, random_state=42
)

# Step 7: GridSearchCV with StratifiedKFold
grid_search = GridSearchCV(
    estimator=pipeline,
    param_grid=param_grid,
    cv=skf,
    scoring='accuracy',
    verbose=1
)

grid_search.fit(X_train, y_train)

# Train all the 18 models

# Step 8: Evaluate the best model on TEST set
best_model = grid_search.best_estimator_

y_pred = best_model.predict(X_test)

test_acc = accuracy_score(y_test, y_pred)

# Step 9: Print results
import pandas as pd

# Create a DataFrame from GridSearchCV results
results = pd.DataFrame(grid_search.cv_results_)

# Select only the useful columns
results_summary = results[
    ['params', 'mean_test_score', 'std_test_score']
]

# Sort models by mean accuracy (descending)
results_summary = results_summary.sort_values(
    by='mean_test_score', ascending=False
)

# Print mean 5-Fold CV accuracies for all 18 models
for i, row in results_summary.iterrows():
    print(f"Params: {row['params']}")
    print(
        f"Mean 5-Fold CV Accuracy: "
        f"{row['mean_test_score']:.4f} "
        f"± {row['std_test_score']:.4f}\n"
    )

# Print best model summary
print("Best Parameters:", grid_search.best_params_)

print(
    "Mean 5-Fold CV Accuracy (using the Best Model):",
    grid_search.best_score_
)

print("Test Set Accuracy:", test_acc)
