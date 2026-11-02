import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

print("--- ApexPlanet Data Analytics: Task 4 (Advanced Analytics & Predictive Model) Started ---")

# Dataset
data = {
    'Age': [25, 32, 29, 22, 35, 29],
    'AnnualIncome_kUSD': [15, 45, 78, 20, 48.8, 55],
    'SpendingScore': [39, 81, 6, 77, 40, 50]
}
df = pd.DataFrame(data)

# Features (X) aur Target (y)
X = df[['AnnualIncome_kUSD']]
y = df['SpendingScore']

# Linear Regression Model train karna
model = LinearRegression()
model.fit(X, y)

# Predictions nikalna
df['Predicted_SpendingScore'] = model.predict(X)

print("\n--- Model Predictions ---")
print(df[['AnnualIncome_kUSD', 'SpendingScore', 'Predicted_SpendingScore']])

print(f"\nModel Coefficient: {model.coef_[0]:.2f}")
print(f"Model Intercept: {model.intercept_:.2f}")

# Plotting
plt.figure(figsize=(6, 4))
plt.scatter(df['AnnualIncome_kUSD'], df['SpendingScore'], color='blue', label='Actual Data')
plt.plot(df['AnnualIncome_kUSD'], df['Predicted_SpendingScore'], color='red', linewidth=2, label='Regression Line')
plt.xlabel('Annual Income ($k)')
plt.ylabel('Spending Score')
plt.title('Task 4: Predictive Model (Linear Regression)')
plt.legend()
plt.grid(True)

# Save plot
plt.savefig('task4_model_plot.png', dpi=300, bbox_inches='tight')
print("\nModel plot saved successfully as 'task4_model_plot.png'!")

plt.show()
print("\n--- Task 4 Completed Successfully! ---")