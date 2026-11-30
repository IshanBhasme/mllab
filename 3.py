
# Step 1: Import necessary libraries
import numpy as np
from sklearn.linear_model import LogisticRegression

# Step 2: Prepare data
age = np.array([22, 25, 47, 52, 46, 56, 55, 60, 45, 34])

gender = np.array([1, 0, 0, 1, 0, 1, 1, 0, 1, 0])
# 1 for MALE and 0 for FEMALE

# Target variable (Clicked: 1 = Yes, 0 = No)
y = np.array([0, 0, 1, 0, 1, 0, 1, 1, 0, 1])

# Combine features into a 2D NumPy array
X = np.column_stack((age, gender))

# Step 3: Create and train Logistic Regression model
model = LogisticRegression()
model.fit(X, y)

# Step 4: Predictions and probabilities
predictions = model.predict(X)

predicted_probs = model.predict_proba(X)[:, 1]
# Index 1 represents probability of clicking

print(predictions)
print(predicted_probs)

# Step 5: Print results
for i in range(len(y)):
    print(
        f"Person {i+1}: Age={age[i]}, Gender={gender[i]}, "
        f"Actual={y[i]}, Predicted={predictions[i]}, "
        f"Probability_Click={predicted_probs[i]:.2f}"
    )

# Step 6: Find Accuracy and F1 Score on training data
from sklearn.metrics import accuracy_score, f1_score

accuracy = accuracy_score(y, predictions)
f1 = f1_score(y, predictions)

print("\nAccuracy:", accuracy)
print("F1 Score:", f1)

# Step 7: Predict for a female aged 34
new_person = np.array([34, 0]).reshape(1, -1)

print(
    "Probabilities: [Not Click, Click] =",
    model.predict_proba(new_person)
)

prc = model.predict_proba(new_person)[:, 1]
# Probability of Clicking

prediction = (
    "Person Will Click the Ad"
    if prc[0] >= 0.5
    else "Person Will not Click the Ad"
)

print("\nHence Prediction for new Person:", prediction)
