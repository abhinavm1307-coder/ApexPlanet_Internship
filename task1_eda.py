import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("--- ApexPlanet Data Analytics: Task 1 (EDA) Started ---")

data = {
    'CustomerID': [101, 102, 103, 104, 105],
    'Age': [25, 32, 47, 22, 35],
    'AnnualIncome_kUSD': [15, 45, 78, 20, 60],
    'SpendingScore': [39, 81, 6, 77, 40],
    'Category': ['Electronics', 'Clothing', 'Groceries', 'Electronics', 'Clothing']
}
df = pd.DataFrame(data)

print("\n--- Basic EDA & Summary ---")
print(df.head())
print(df.describe())
print(df.isnull().sum())

# --- AUTOMATIC VISUALIZATION & SAVING ---
print("\n--- Generating and Saving Chart ---")
plt.figure(figsize=(8, 5))
sns.scatterplot(x='Age', y='AnnualIncome_kUSD', hue='Category', data=df, s=100)
plt.title('Age vs Annual Income Analysis', fontsize=14)
plt.xlabel('Age (Years)', fontsize=12)
plt.ylabel('Annual Income ($k)', fontsize=12)
plt.grid(True)

# Graph ko automatically file ke taur par save karna (Internship report ke liye)
plt.savefig('task1_chart.png', dpi=300, bbox_inches='tight')
print("Graph saved successfully as 'task1_chart.png' in your folder!")

plt.show()
print("\n--- Task 1 Completed Successfully! ---")