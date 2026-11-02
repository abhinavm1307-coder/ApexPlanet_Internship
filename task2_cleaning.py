import pandas as pd
import numpy as np

print("--- ApexPlanet Data Analytics: Task 2 (Data Cleaning & Aggregation) Started ---")

# 1. Dataset create karna (Messy / Missing values ke saath)
data = {
    'CustomerID': [101, 102, 103, 104, 105, 106],
    'Age': [25, 32, np.nan, 22, 35, 29],  # np.nan -> Missing value
    'AnnualIncome_kUSD': [15, 45, 78, 20, np.nan, 55],
    'SpendingScore': [39, 81, 6, 77, 40, 50],
    'Category': ['Electronics', 'Clothing', 'Groceries', 'Electronics', 'Clothing', 'Electronics']
}
df = pd.DataFrame(data)

print("\n--- Original Raw Data (Missing values 'NaN') ---")
print(df)

# 2. Data Cleaning: Missing values replace karna
median_age = df['Age'].median()
df['Age'] = df['Age'].fillna(median_age)

mean_income = df['AnnualIncome_kUSD'].mean()
df['AnnualIncome_kUSD'] = df['AnnualIncome_kUSD'].fillna(mean_income)

print("\n--- Cleaned Data ---")
print(df)

# 3. Data Aggregation: Category wise summary
print("\n--- Category Wise Summary (Mean) ---")
category_summary = df.groupby('Category')[['AnnualIncome_kUSD', 'SpendingScore']].mean()
print(category_summary)

# 4. Cleaned dataset save karna
df.to_csv('task2_cleaned_data.csv', index=False)
print("\nCleaned data saved as 'task2_cleaned_data.csv'")
print("--- Task 2 Completed Successfully! ---")