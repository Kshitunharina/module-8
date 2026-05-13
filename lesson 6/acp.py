import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------
# 1. Create Dataset
# ----------------------------
data = {
    "Student": ["Amit", "Riya", "John", "Sara", "Karan", "Neha", "Vikram", "Isha"],
    "Math": [85, 78, 92, 60, 88, 95, 70, 82],
    "Science": [80, 75, 95, 65, 90, 97, 72, 85],
    "English": [78, 82, 88, 70, 86, 91, 74, 80]
}

df = pd.DataFrame(data)

# ----------------------------
# 2. NumPy Operations
# ----------------------------
print("\nMean Math Marks (NumPy):", np.mean(df["Math"]))
print("Max Science Marks (NumPy):", np.max(df["Science"]))
print("Min English Marks (NumPy):", np.min(df["English"]))

# ----------------------------
# 3. Pandas Operations
# ----------------------------
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# Add Total and Percentage columns
df["Total"] = df["Math"] + df["Science"] + df["English"]
df["Percentage"] = df["Total"] / 3

# Sort by Total marks
df = df.sort_values(by="Total", ascending=False)

print("\nUpdated Dataset:")
print(df)

# ----------------------------
# 4. Matplotlib Visualizations
# ----------------------------
plt.figure(figsize=(6,4))
plt.bar(df["Student"], df["Total"], color="skyblue")
plt.title("Total Marks of Students")
plt.xlabel("Students")
plt.ylabel("Total Marks")
plt.show()

plt.figure(figsize=(6,4))
plt.plot(df["Student"], df["Math"], marker="o", label="Math")
plt.plot(df["Student"], df["Science"], marker="o", label="Science")
plt.title("Subject Comparison")
plt.legend()
plt.show()

# ----------------------------
# 5. Seaborn Visualizations
# ----------------------------
sns.set(style="whitegrid")

# Pairplot
sns.pairplot(df[["Math", "Science", "English", "Total"]])
plt.show()

# Heatmap
plt.figure(figsize=(7,5))
sns.heatmap(df[["Math", "Science", "English", "Total"]].corr(),
            annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# Boxplot
plt.figure(figsize=(6,4))
sns.boxplot(data=df[["Math", "Science", "English"]])
plt.title("Subject-wise Distribution")
plt.show()

# Barplot
plt.figure(figsize=(6,4))
sns.barplot(x="Student", y="Total", data=df)
plt.title("Student Performance")
plt.xticks(rotation=45)
plt.show()