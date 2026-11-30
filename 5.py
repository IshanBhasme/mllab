
# Step 1: Import necessary libraries
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsRegressor
from sklearn.metrics import mean_squared_error, r2_score

# Step 2: Create a sample dataset for house prices
data = {
    'Size_in_SqFt': [1500, 1700, 1200, 2000, 1600, 1750, 2200, 1900, 1100, 1450, 1600, 1800, 2100, 1550, 1300],

    'Bedrooms': [3, 4, 2, 5, 3, 4, 6, 5, 2, 3, 4, 5, 6, 4, 3],

    'Distance_to_City': [10, 15, 8, 12, 10, 18, 25, 15, 5, 12, 10, 20, 25, 15, 7],

    'Age_of_House': [10, 5, 20, 15, 8, 12, 4, 7, 30, 12, 6, 10, 5, 15, 20],

    'Bathrooms': [2, 3, 1, 3, 2, 2, 4, 3, 1, 2, 3, 3, 4, 2, 1],

    'Price_in_Thousands': [300, 450, 200, 500, 350, 470, 600, 520, 190, 310, 400, 480, 590, 360, 220]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Step 3: Split dataset into features (X) and target (y)
X = df.drop('Price_in_Thousands', axis=1)
y = df['Price_in_Thousands']

# Step 4: Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=30
)

# Step 5: Standardize the feature data
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Step 6: Use KNN regression from sklearn library
knn_regressor = KNeighborsRegressor(n_neighbors=5)

knn_regressor.fit(X_train_scaled, y_train)

# Predict on test data
y_pred = knn_regressor.predict(X_test_scaled)

# Step 7: Evaluate model performance using R squared and MSE
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Mean Squared Error:", mse)
print("R-squared value:", r2)

# Step 8: Compare predicted values to actual values
comparison_df = pd.DataFrame({
    'Actual': y_test,
    'Predicted': y_pred
})

print(comparison_df)

# Step 9: Visualize actual vs predicted prices
import matplotlib.pyplot as plt

plt.scatter(y_test, y_pred, color='blue')

plt.plot(
    [min(y_test), max(y_test)],
    [min(y_test), max(y_test)],
    color='red',
    linestyle='--'
)

plt.xlabel('Actual House Prices (in Thousands)')
plt.ylabel('Predicted House Prices (in Thousands)')
plt.title('Actual vs Predicted House Prices')

plt.show()

# Step 10: Predict the price for the given house

# Features order: Size, Bedrooms, Distance, Age, Bathrooms
house = np.array([[1440, 3, 6, 5, 3]])

house_scaled = scaler.transform(house)

price_pred = knn_regressor.predict(house_scaled)

p = float(price_pred[0])

print(f"Predicted Price of the given house is {p:.2f} thousand")
