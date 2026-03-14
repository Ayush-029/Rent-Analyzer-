import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Data from Rent_Analyzer project (1).sql INSERT statements
data = {
    "month": ["jan", "feb", "march", "April"],
    "income": [60000, 50000, 50000, 70000],
    "rent": [10000, 10000, 7500, 10000],
    "food": [2500, 2500, 5000, 5000],
    "travel": [5000, 7000, 2000, 12234],
    "bills": [5000, 6500, 3500, 64532],
    "insurance": [6500, 1500, 10000, 13231],
    "other": [15000, 10000, 7500, 13123],
    "saving_from_sql": [7500, 4500, 4000, 6500] # Keeping the 'saving' column from SQL under a new name
}
df = pd.DataFrame(data)

# Define expense columns explicitly, excluding 'month', 'income', and 'saving_from_sql'
expenses_col = ["rent", "food", "travel", "bills", "insurance", "other"]

# calculate totals
df["total_expenses"] = df[expenses_col].sum(axis=1)
df["savings"] = df["income"] - df["total_expenses"]
df["Expense_%"] = (df["total_expenses"] / df["income"]) * 100

print("\n -----data analysis-----")
print(df)


#stastics
print("\nAverage expense:",np.mean(df["total_expenses"]))
print("highest spending Month:",df.loc[df["total_expenses"].idxmax(),"month"])



# ===== Graph 1: Expense vs Savings =====
plt.figure(figsize=(10,5))
plt.plot(df["month"], df["total_expenses"], marker='o', label="Total Expense")
plt.plot(df["month"], df["savings"], marker='o', label="Savings")
plt.title("Monthly Expense vs Savings")
plt.legend()
plt.grid(True)
plt.show()

# ===== Overspending Alert =====
latest = df.iloc[-1]

print("\n===== ALERT SYSTEM ====")
for col in expenses_col:
    if latest[col] > np.mean(df[col]):
        print(f"{col.upper()} spending is higher than average. Reduce it.")