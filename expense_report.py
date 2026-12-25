
import pandas as pd
import matplotlib.pyplot as plt
import argparse
import os

# Get CSV filename from command line
parser = argparse.ArgumentParser()
parser.add_argument("filename", help="Input CSV file")
args = parser.parse_args()

# Read CSV file
df = pd.read_csv(args.filename)

# Convert amount into numeric values
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

# Skip missing and negative amounts
invalid = df["amount"].isna() | (df["amount"] < 0)
skipped = invalid.sum()

df = df[~invalid].copy()

# Convert date into date format
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df = df.dropna(subset=["date"])

# Create month column
df["month"] = df["date"].dt.strftime("%Y-%m")

# Create output folder
os.makedirs("output", exist_ok=True)

# Calculate monthly spending
monthly = df.groupby("month")["amount"].sum()

# Calculate category spending
category = df.groupby("category")["amount"].sum()

# Find three largest expenses each month
top_expenses = (
    df.sort_values("amount", ascending=False)
    .groupby("month")
    .head(3)
)

# Display results
print("\nMonthly Spending:")
print(monthly)

print("\nCategory Spending:")
print(category)

print("\nThree Largest Expenses Each Month:")
print(top_expenses[["month", "category", "amount", "note"]])

print("\nSkipped rows:", skipped)

# Create category bar chart
category.plot(kind="bar", title="Spending by Category")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig("output/category_chart.png")
plt.close()

# Create monthly line chart
monthly.plot(
    kind="line",
    marker="o",
    title="Monthly Spending"
)
plt.xlabel("Month")
plt.ylabel("Amount")
plt.grid(True)
plt.tight_layout()
plt.savefig("output/monthly_chart.png")
plt.close()

# Save summary to text file
with open("output/summary.txt", "w") as file:

    file.write("EXPENSE REPORT\n\n")

    file.write("Monthly Spending:\n")
    file.write(monthly.to_string())

    file.write("\n\nCategory Spending:\n")
    file.write(category.to_string())

    file.write("\n\nTop 3 Expenses Each Month:\n")
    file.write(top_expenses.to_string(index=False))

    file.write(f"\n\nSkipped Rows: {skipped}")

print("\nReport generated successfully!")
print("Check the output folder.")
