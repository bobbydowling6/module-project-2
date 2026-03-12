"""
Clean and Visualize — Solution
Lesson 8 Practice Exercise: data cleaning with pandas + charts with matplotlib
"""

import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")   # non-interactive backend — works without a display
import matplotlib.pyplot as plt

# =============================================================================
# Input data
# =============================================================================

messy = pd.DataFrame({
    "product": ["Widget A", "Widget B", "widget a", "Widget C", "Widget B",
                "Widget A", " Widget C", "Widget D", None, "Widget A"],
    "sales":   ["150", "200", "175", "300", "200",
                "180", "250", "abc", "100", "-50"],
    "date":    ["2025-01-01", "2025-01-01", "2025-01-02", "2025-01-02", "2025-01-03",
                "2025-01-03", "2025-01-04", "2025-01-04", "2025-01-05", "2025-01-05"],
    "region":  ["North", "South", "north", "East", "South",
                "West", "east", "North", "South", "West"],
})

print("=" * 60)
print("BEFORE CLEANING")
print("=" * 60)
print(f"Shape: {messy.shape}")
print(messy.to_string(index=False))

# =============================================================================
# CLEANING
# =============================================================================

df = messy.copy()   # always work on a copy to preserve the original

# Step 1: Drop rows with null product names.
# We can't assign sales to an unknown product, so these rows are not recoverable.
df = df.dropna(subset=["product"])

# Step 2: Standardize product names — strip leading/trailing whitespace, then title case.
# 'widget a' and ' Widget C' both become their canonical forms.
df["product"] = df["product"].str.strip().str.title()

# Step 3: Standardize region — title case is enough (North, South, East, West).
df["region"] = df["region"].str.strip().str.title()

# Step 4: Convert sales to numeric.
# pd.to_numeric with errors='coerce' turns non-numeric strings (like 'abc') into NaN
# instead of raising an exception — then we drop those NaN rows.
df["sales"] = pd.to_numeric(df["sales"], errors="coerce")
df = df.dropna(subset=["sales"])   # drop 'abc' row

# Step 5: Remove negative sales — negative values are data entry errors, not refunds.
df = df[df["sales"] >= 0]

# Step 6: Remove duplicate rows.
# After standardisation, 'Widget B' on 2025-01-01 appears twice — drop the copy.
df = df.drop_duplicates()

# Step 7: Parse the date column so we can do time-series operations later.
df["date"] = pd.to_datetime(df["date"])

# Confirm no unexpected NaNs remain
assert df.isnull().sum().sum() == 0, "Unexpected NaN values after cleaning"

print("\n" + "=" * 60)
print("AFTER CLEANING")
print("=" * 60)
print(f"Shape: {df.shape}  (removed {messy.shape[0] - df.shape[0]} rows)")
print(df.to_string(index=False))

# =============================================================================
# ANALYSIS
# =============================================================================

total_by_product = df.groupby("product")["sales"].sum().sort_values(ascending=False)
daily_sales      = df.groupby("date")["sales"].sum()

print("\n" + "=" * 60)
print("ANALYSIS")
print("=" * 60)
print("\nTotal sales by product:")
print(total_by_product.to_string())
print("\nDaily sales total:")
print(daily_sales.to_string())

# =============================================================================
# VISUALIZATION
# =============================================================================

fig, axes = plt.subplots(1, 3, figsize=(15, 5))
fig.suptitle("Widget Sales Analysis", fontsize=14, fontweight="bold")

# --- Chart 1: Bar chart — total sales by product ---
# A bar chart is the right choice for comparing discrete categories.
axes[0].bar(total_by_product.index, total_by_product.values, color="steelblue")
axes[0].set_title("Total Sales by Product")
axes[0].set_xlabel("Product")
axes[0].set_ylabel("Total Sales ($)")
axes[0].tick_params(axis="x", rotation=15)

# --- Chart 2: Line chart — daily sales trend ---
# A line chart shows change over time — perfect for a date axis.
axes[1].plot(
    daily_sales.index, daily_sales.values,
    marker="o", color="darkorange", linewidth=2
)
axes[1].set_title("Daily Sales Trend")
axes[1].set_xlabel("Date")
axes[1].set_ylabel("Daily Total Sales ($)")
axes[1].tick_params(axis="x", rotation=20)

# --- Chart 3 (Bonus): Histogram — sales distribution ---
# A histogram reveals the shape of the data — are most transactions small or large?
axes[2].hist(df["sales"], bins=5, color="seagreen", edgecolor="white")
axes[2].set_title("Sales Distribution")
axes[2].set_xlabel("Sale Amount ($)")
axes[2].set_ylabel("Count")

plt.tight_layout()

# Save to the output directory (relative to the solution file's location)
output_dir = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "charts.png")
plt.savefig(output_path, dpi=120, bbox_inches="tight")
plt.close()

print(f"\nCharts saved to: {output_path}")
