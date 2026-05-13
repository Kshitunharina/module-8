import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------
# Dataset inside the code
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
# Displaying the first 10 rows
# ----------------------------
print("\nFirst 10 rows:")
print(df.head(10))

# ----------------------------
# Dataset information
# ----------------------------
print("\nDataset Info:")
print(df.info())

# ----------------------------
# Statistical summary
# ----------------------------
print("\nStatistical Summary:")
print(df.describe())

# ----------------------------
# Column names
# ----------------------------
print("\nColumn Names:")
print(df.columns)

# ----------------------------
# Pairplot (numeric only)
# ----------------------------
sns.pairplot(df.select_dtypes(include=[np.number]))

# ----------------------------
# Correlation heatmap
# ----------------------------
plt.figure(figsize=(8,6))
sns.heatmap(df.select_dtypes(include=[np.number]).corr(), annot=True, cmap="coolwarm")

# ----------------------------
# Show plots
# ----------------------------
plt.show()