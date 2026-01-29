import pandas as pd
import matplotlib.pyplot as plt

df= pd.read_csv("Dataset1.csv")

plt.figure(figsize=(8,5))
plt.hist(df["Distance"].dropna(), bins=15)
plt.xlabel("Distance (km)")
plt.ylabel("Number of Stations")
plt.title("Distribution of Distance Between Stations")
plt.show()
plt.close()
