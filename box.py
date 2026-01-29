# -------------------------------
# SAFE BACKEND (NO GUI FREEZE)
# -------------------------------
import matplotlib
matplotlib.use("Agg")   # non-interactive backend

# -------------------------------
# IMPORTS
# -------------------------------
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# LOAD DATA
# -------------------------------
df = pd.read_csv("Dataset1.csv")

# -------------------------------
# BASIC CLEANING
# -------------------------------
# Replace placeholders with NaN
df.replace("--", pd.NA, inplace=True)

# Convert required columns to numeric
fare_cols = ["SL", "3A", "2A", "1A"]
df["Distance"] = pd.to_numeric(df["Distance"], errors="coerce")
df[fare_cols] = df[fare_cols].apply(pd.to_numeric, errors="coerce")

# Remove invalid distances
df = df[df["Distance"] > 0]

# -------------------------------
# CREATE FARE PER KM COLUMNS
# -------------------------------
for col in fare_cols:
    df[col + "_per_km"] = df[col] / df["Distance"]

# -------------------------------
# CALCULATE MEDIAN FARE PER KM
# -------------------------------
median_fpk = {
    "SL": df["SL_per_km"].median(),
    "3A": df["3A_per_km"].median(),
    "2A": df["2A_per_km"].median(),
    "1A": df["1A_per_km"].median(),
}

# -------------------------------
# PLOT
# -------------------------------
plt.figure(figsize=(7,5))
plt.bar(median_fpk.keys(), median_fpk.values())
plt.xlabel("Travel Class")
plt.ylabel("Median Fare per km")
plt.title("Median Fare per km Across Travel Classes")

# -------------------------------
# SAVE OUTPUT (NO plt.show)
# -------------------------------
plt.savefig(
    "median_fare_per_km_by_class.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()

print("Plot saved as 'median_fare_per_km_by_class.png'")

