import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------
# Dataset (inside code)
# ----------------------------
data = {
    "Income": [79545, 79248, 61287, 63345, 59982, 60658, 70190, 64979, 73650, 67095],
    "House_Age": [5.68, 6.00, 5.86, 7.18, 5.04, 4.56, 6.98, 6.09, 5.45, 6.80],
    "Rooms": [7.00, 6.73, 8.51, 5.58, 7.83, 6.10, 8.14, 7.18, 6.06, 7.25],
    "Bedrooms": [4.09, 3.09, 5.13, 3.26, 4.23, 3.12, 4.42, 4.31, 2.97, 4.10],
    "Population": [23086, 40173, 36882, 34310, 26354, 26748, 60828, 36516, 29385, 40112],
    "Price": [1059033, 1505890, 1058987, 1260616, 630943, 1068138, 1502055, 1209335, 1156259, 1324850]
}

df = pd.DataFrame(data)

# ----------------------------
# Basic dataset info
# ----------------------------
print("\nDataset:")
print(df)

print("\nInfo:")
print(df.info())

print("\nSummary:")
print(df.describe())

# ----------------------------
# Seaborn Visualizations
# ----------------------------

# 1. Pairplot (relationships between variables)
sns.pairplot(df)
plt.show()

# 2. Correlation Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# 3. Boxplot (Price distribution)
plt.figure(figsize=(6,4))
sns.boxplot(y=df["Price"])
plt.title("Boxplot of House Price")
plt.show()

# 4. Histogram (Price distribution)
plt.figure(figsize=(6,4))
sns.histplot(df["Price"], kde=True, color="green")
plt.title("Price Distribution")
plt.show()