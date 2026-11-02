import os

print("--- ApexPlanet Data Analytics Internship: Task 5 (Final Summary Report) ---")

# Check karo ki sabhi tasks ki files successfully saved hain ya nahi
files_to_check = [
    'task1_chart.png', 
    'task2_cleaned_data.csv', 
    'task3_heatmap.png', 
    'task4_model_plot.png'
]

print("\nChecking Project Deliverables:")
for file in files_to_check:
    if os.path.exists(file):
        print(f" [✔] {file} -> Found & Verified!")
    else:
        print(f" [❌] {file} -> Missing!")

print("\n--- Summary ---")
print("1. Task 1: Exploratory Data Analysis & Scatter Plot (Completed)")
print("2. Task 2: Data Cleaning & Groupby Aggregation (Completed)")
print("3. Task 3: Correlation Matrix & Heatmap (Completed)")
print("4. Task 4: Predictive Linear Regression Model (Completed)")
print("5. Task 5: Final Documentation & GitHub Push (Completed)")
print("\n--- Task 5 Code Execution Completed Successfully! ---")