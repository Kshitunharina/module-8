import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ----------------------------
# Dataset inside the file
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

weather = pd.DataFrame(data)

# ----------------------------
# Set style
# ----------------------------
sns.set(style="ticks")

# ----------------------------
# Display dataset
# ----------------------------
print(weather.head())
print(weather.info())

# ----------------------------
# 1. Barplot
# ----------------------------
sns.barplot(x=weather['humidity'], y=weather['temperature'])
plt.show()

# ----------------------------
# 2. Distribution plot (replace distplot with histplot)
# ----------------------------
sns.histplot(weather['humidity'], kde=True)
plt.show()

sns.histplot(weather['humidity'], kde=False)
plt.show()

# ----------------------------
# 3. Joint plots
# ----------------------------
sns.jointplot(x=weather['humidity'], y=weather['temperature'])
plt.show()

sns.jointplot(x=weather['humidity'], y=weather['temperature'], kind="hex")
plt.show()

sns.jointplot(x=weather['humidity'], y=weather['temperature'], kind="kde")
plt.show()

# ----------------------------
# 4. Pairplot
# ----------------------------
sns.pairplot(weather[['humidity', 'temperature', 'air_pollution_index']])
plt.show()

# ----------------------------
# 5. Stripplot
# ----------------------------
sns.stripplot(x=weather['weather_type'], y=weather['temperature'])
plt.show()

sns.stripplot(x=weather['weather_type'], y=weather['temperature'], jitter=True)
plt.show()

# ----------------------------
# 6. Swarmplot
# ----------------------------
sns.swarmplot(x=weather['humidity'], y=weather['temperature'])
plt.show()

# ----------------------------
# 7. Barplot with hue
# ----------------------------
sns.barplot(x=weather['humidity'], y=weather['temperature'], hue=weather['weather_type'])
plt.show()

# ----------------------------
# 8. Countplot
# ----------------------------
sns.countplot(x=weather['weather_type'])
plt.show()

# ----------------------------
# 9. Pointplot
# ----------------------------
sns.pointplot(x=weather['humidity'], y=weather['temperature'], hue=weather['weather_type'])
plt.show()