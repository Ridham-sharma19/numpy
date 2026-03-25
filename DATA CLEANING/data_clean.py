import numpy as np
import pandas as pd

df = pd.read_csv("DATA CLEANING/data.csv")

# Clean column names
df.columns = df.columns.str.strip()

print("MISSING VALUES IN EACH COLUMN!!")

# Fill missing values
df["Salary (INR)"] = df["Salary (INR)"].fillna(df["Salary (INR)"].mean())
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Performance Rating"] = df["Performance Rating"].fillna(df["Performance Rating"].mean())

# Handle infinite values
df.replace([np.inf, -np.inf], np.nan, inplace=True)
df.fillna(df.select_dtypes(include=np.number).mean(), inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Replace negative salary
df["Salary (INR)"] = np.where(
    df["Salary (INR)"] < 0,
    df["Salary (INR)"].mean(),
    df["Salary (INR)"]
)

# Outlier removal (3-sigma rule)
salary_mean = df["Salary (INR)"].mean()
salary_std = df["Salary (INR)"].std()

lower_bound = salary_mean - (3 * salary_std)
upper_bound = salary_mean + (3 * salary_std)

df = df[
    (df["Salary (INR)"] >= lower_bound) &
    (df["Salary (INR)"] <= upper_bound)
]

# Save file
df.to_csv("clean_data.csv", index=False)

print("completed")