# ================================
# DATA CLEANING & REPORTING AUTOMATION
# ================================

# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import os

# ================================
# CREATE OUTPUT FOLDER
# ================================

os.makedirs("output", exist_ok=True)

# ================================
# LOAD DATASET
# ================================

file_path = "dataset/sales_data.csv"

df = pd.read_csv(file_path)

print("\n ORIGINAL DATASET")
print(df)

# ================================
# DATA CLEANING
# ================================

print("\n STARTING DATA CLEANING...")

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values

# Fill missing Product with "Unknown"
df["Product"] = df["Product"].fillna("Unknown")

# Fill missing Customer with "Guest"
df["Customer"] = df["Customer"].fillna("Guest")

# Fill missing Sales with average sales
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

# Fill missing Profit with average profit
df["Profit"] = df["Profit"].fillna(df["Profit"].mean())

# Standardize Category column
df["Category"] = df["Category"].str.title()

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# ================================
# DISPLAY CLEANED DATA
# ================================

print("\n CLEANED DATASET")
print(df)

# ================================
# SAVE CLEANED DATA
# ================================

cleaned_file = "output/cleaned_data.csv"

df.to_csv(cleaned_file, index=False)

print(f"\n Cleaned data saved to: {cleaned_file}")

# ================================
# DATA ANALYSIS
# ================================

print("\n GENERATING SUMMARY REPORT...")

summary = df.describe(include="all")

print(summary)

# ================================
# SAVE REPORT TO EXCEL
# ================================

report_file = "output/summary_report.xlsx"

with pd.ExcelWriter(report_file, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Cleaned_Data", index=False)
    summary.to_excel(writer, sheet_name="Summary_Report")

print(f"\n Report saved to: {report_file}")

# ================================
# VISUALIZATION
# ================================

# Sales by Category
sales_by_category = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8,5))
sales_by_category.plot(kind="bar")

plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

# Save chart
chart_file = "output/sales_chart.png"

plt.savefig(chart_file)

print(f"\n Chart saved to: {chart_file}")

plt.show()

# ================================
# FINAL MESSAGE
# ================================

print("\n AUTOMATION COMPLETED SUCCESSFULLY!")
# Fill missing Product with "Unknown"
df["Product"] = df["Product"].fillna("Unknown")

# Fill missing Customer with "Guest"
df["Customer"] = df["Customer"].fillna("Guest")

# Fill missing Sales with average sales
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

# Fill missing Profit with average profit
df["Profit"] = df["Profit"].fillna(df["Profit"].mean())
drop_duplicates()
str.title()
ExcelWriter()
matplotlibs