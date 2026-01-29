import pandas as pd
import matplotlib.pyplot as plt

df= pd.read_csv("Dataset1.csv")
df["fare_per_km"] = df["SL"] / df["Distance"]

filtered = df[df["Distance"] > 50]

plt.figure(figsize=(8,5))
plt.scatter(filtered["Distance"], filtered["fare_per_km"], alpha=0.5)
plt.xlabel("Distance (km)")
plt.ylabel("Fare per km (SL)")
plt.title("Fare per km vs Distance (Distance > 50 km)")
plt.show()
plt.close()
