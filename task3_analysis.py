import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("--- ApexPlanet Data Analytics: Task 3 (Advanced Analytics & Correlation) Started ---")

# Dataset (Jo humne clean kiya tha)
data = {
    'CustomerID': [101, 102, 103, 104, 105, 106],
    'Age': [25, 32, 29, 22, 35, 29],
    'AnnualIncome_kUSD': [15, 45, 78, 20, 48.8, 55],
    'SpendingScore': [39, 81, 6, 77, 40, 50]
}
df = pd.DataFrame(data)

# 1. Correlation Matrix nikalna
# Yeh batata hai ki numbers aapas mein kitne jude hain (-1 se +1 ke beech value hoti hai)
print("\n--- Correlation Matrix ---")
correlation_matrix = df[['Age', 'AnnualIncome_kUSD', 'SpendingScore']].corr()
print(correlation_matrix)

# 2. Heatmap Visualization banana
print("\n--- Generating Correlation Heatmap ---")
plt.figure(figsize=(6, 4))

# Seaborn se heatmap banana
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', linewidths=0.5)

plt.title('Feature Correlation Heatmap', fontsize=14)

# Heatmap ko image ke taur par save karna
plt.savefig('task3_heatmap.png', dpi=300, bbox_inches='tight')
print("Heatmap saved successfully as 'task3_heatmap.png'!")

plt.show()
print("\n--- Task 3 Completed Successfully! ---")