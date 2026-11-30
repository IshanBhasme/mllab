
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Dataset
data = {
    "CGPA": [6.1, 6.15, 6.3, 7.24, 7.5, 7.5, 7.9, 3.0,
             8.9, 9.2, 9.5, 9.5, 9.52, 9.6],

    "Communication_Skill": [4.1, 6, 6.5, 8, 6.5, 6.1, 6.8,
                             4.5, 4.3, 7, 7, 8.5, 9, 7],

    "Salary": [0.0, 2.5, 2.25, 6.0, 3.3, 3.75, 4.5,
               3.3, 4.0, 7.5, 7.2, 10.5, 14, 8.5]
}

# Convert data into DataFrame
df = pd.DataFrame(data)

# Define Features and Target
X = df[["CGPA", "Communication_Skill"]]
y = df["Salary"]

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Perform Data Visualization
import matplotlib.pyplot as plt
import seaborn as sns

# Set a seaborn theme for better visuals
sns.set_theme(style="whitegrid")

# Plot 1: Salary vs. CGPA
plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
sns.scatterplot(
    x=df["CGPA"], y=df["Salary"],
    color="blue", s=100, edgecolor="black"
)
plt.title("Salary vs. CGPA", fontsize=14)
plt.xlabel("CGPA", fontsize=12)
plt.ylabel("Salary (in Lakhs)", fontsize=12)

# Plot 2: Salary vs. Communication Skills
plt.subplot(1, 2, 2)
sns.scatterplot(
    x=df["Communication_Skill"], y=df["Salary"],
    color="green", s=100, edgecolor="black"
)
plt.title("Salary vs. Communication Skills", fontsize=14)
plt.xlabel("Communication Skill", fontsize=12)
plt.ylabel("Salary (in Lakhs)", fontsize=12)

# Adjust layout and display the plots
plt.tight_layout()
plt.show()

# Create and train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict on the test set
y_pred = model.predict(X_test)

# Calculate and print MSE and R-squared
mse = mean_squared_error(y_test, y_pred)

print(f"Mean Squared Error (MSE): {mse:.2f}")
print(f"R-squared (R2): {r2_score(y_test, y_pred):.2f}")

# Extract coefficients and intercept
# Coefficients represent the effect of each feature on salary
coef_cgpa, coef_comm_skill = model.coef_

# Extract the intercept
intercept = model.intercept_

# Print the equation of the hyperplane
print(
    f"Salary = {intercept:.2f} + "
    f"{coef_cgpa:.2f}*CGPA + "
    f"{coef_comm_skill:.2f}*Communication_Skill"
)

# Predict the output for the new student

# Example input values
example_cgpa = 8.5
example_comm_skill = 7

# Create a DataFrame for the new student's input
example_input = pd.DataFrame(
    [[example_cgpa, example_comm_skill]],
    columns=["CGPA", "Communication_Skill"]
)

# Predict the salary for the new student
predicted_salary = model.predict(example_input)[0]

# Display the predicted salary
print(
    f"Predicted Salary for CGPA={example_cgpa} and "
    f"Communication Skill={example_comm_skill}: "
    f"{predicted_salary:.2f} Lakhs"
)
