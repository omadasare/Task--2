import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("Dataset1.csv")
df.replace("--", pd.NA, inplace=True)

# Convert to numeric
df["Distance"] = pd.to_numeric(df["Distance"], errors="coerce")
df["SL"] = pd.to_numeric(df["SL"], errors="coerce")

# Clean
df = df[df["Distance"] > 0]

# Fare per km
df["fare_per_km"] = df["SL"] / df["Distance"]

# Remove very small distances (noise)
df = df[df["Distance"] > 50]

# Bin distances
df["distance_bin"] = pd.cut(df["Distance"], bins=12)

# Median fare per km per bin
median_fpk = df.groupby("distance_bin")["fare_per_km"].median()

# Plot
plt.figure(figsize=(9,5))
median_fpk.plot(marker="o")
plt.xlabel("Distance Range (km)")
plt.ylabel("Median Fare per km (Sleeper)")
plt.title("Median Fare per km vs Distance")
plt.xticks(rotation=45)

plt.savefig("fare_per_km_vs_distance_binned.png", dpi=300, bbox_inches="tight")
plt.close()

print("Plot saved as 'fare_per_km_vs_distance_binned.png'")
