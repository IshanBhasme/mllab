
import matplotlib.pyplot as plt
from numpy import array, zeros
from statistics import mean
from sklearn.metrics import r2_score

# Past data for training the regression model
# Predictor = CGPA, Target = Salary

cgpa = array([
    6.1, 6.15, 6.30, 7.24,
    7.50, 7.50, 7.90, 8.0,
    8.9, 9.1, 9.5, 9.5, 9.52
])

salary = array([
    0.0, 2.50, 2.25, 6.00,
    3.30, 3.75, 4.5, 3.30,
    4.0, 3.5, 6.5, 10.5, 14.5
])

# Finding slope and y-intercept
average_cgpa = mean(cgpa)
average_salary = mean(salary)

numerator, denominator = 0, 0

for i in range(len(cgpa)):
    numerator += (cgpa[i] - average_cgpa) * (salary[i] - average_salary)
    denominator += (cgpa[i] - average_cgpa) ** 2

slope = numerator / denominator
y_intercept = average_salary - slope * average_cgpa

print('Equation of the best fit line is: y = '
      + f'{slope:.2f} * x + {y_intercept:.2f}')

# Computing R square value
predicted_salary = zeros((len(cgpa), 1))

for i in range(len(cgpa)):
    predicted_salary[i] = slope * cgpa[i] + y_intercept

score_r2 = round(r2_score(salary, predicted_salary), 2)
print('R2 Score:', score_r2)

# Plotting training instances (points)
plt.scatter(cgpa, salary, color='blue')

# Plotting the best fit line
plt.xlabel("CGPA")
plt.ylabel("Salary")
plt.title(f"Linear Ordinary LS Fit Model - R2 Score = {score_r2}")

plt.plot(
    [5.5, 10.0],
    slope * array([5.5, 10.0]) + y_intercept,
    'red'
)

# Predicting salary for given CGPAs
predictor_cgpa = array([9.11, 5.25, 8.58, 7.26, 9.85])
response_salary = slope * predictor_cgpa + y_intercept

for i in range(len(predictor_cgpa)):
    response_salary[i] = response_salary[i] if response_salary[i] > 0 else 0

    plt.plot(predictor_cgpa[i], response_salary[i], 'gs')

    print(
        f'Predicted Salary for Student {i+1} with CGPA '
        f'{predictor_cgpa[i]} is Rs {response_salary[i]:.2f} Lac'
    )

plt.show()
