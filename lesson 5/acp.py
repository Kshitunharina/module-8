import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ----------------------------
# Dataset inside code
# ----------------------------
data = {
    "humidity": [80, 65, 70, 85, 60, 75, 90, 55, 68, 78, 62, 88, 72, 66, 81],
    "temperature": [30, 28, 32, 27, 35, 29, 26, 33, 31, 30, 34, 27, 29, 32, 28],
    "air_pollution_index": [120, 90, 110, 140, 80, 100, 150, 70, 95, 130, 85, 145, 105, 98, 125],
    "weather_type": [
        "Rainy", "Cloudy", "Sunny", "Rainy", "Sunny",
        "Cloudy", "Rainy", "Sunny", "Cloudy", "Rainy",
        "Sunny", "Rainy", "Cloudy", "Sunny", "Rainy"
    ]
}

df = pd.DataFrame(data)

sns.set(style="whitegrid")

print(df.head())
print(df.info())

# ----------------------------
# 1. Pairplot (relationships)
# ----------------------------
sns.pairplot(df, hue="weather_type")
plt.show()

# ----------------------------
# 2. Heatmap (correlation)
# ----------------------------
plt.figure(figsize=(7,5))
sns.heatmap(df.select_dtypes(include=['number']).corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# ----------------------------
# 3. Boxplot (outliers)
# ----------------------------
plt.figure(figsize=(6,4))
sns.boxplot(x="weather_type", y="temperature", data=df)
plt.title("Temperature Distribution by Weather Type")
plt.show()

# ----------------------------
# 4. Violin Plot (distribution shape)
# ----------------------------
plt.figure(figsize=(6,4))
sns.violinplot(x="weather_type", y="temperature", data=df)
plt.title("Violin Plot of Temperature")
plt.show()

# ----------------------------
# 5. Swarm Plot (data points)
# ----------------------------
plt.figure(figsize=(6,4))
sns.swarmplot(x="weather_type", y="humidity", data=df)
plt.title("Humidity Distribution by Weather Type")
plt.show()

# ----------------------------
# 6. Joint Plot (relationship view)
# ----------------------------
sns.jointplot(x="humidity", y="temperature", data=df, kind="reg")
plt.show()

# ----------------------------
# 7. Regression Plot (trend line)
# ----------------------------
plt.figure(figsize=(6,4))
sns.regplot(x="humidity", y="temperature", data=df)
plt.title("Humidity vs Temperature Trend")
plt.show()