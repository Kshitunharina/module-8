import matplotlib.pyplot as plt
import pandas as pd

# -------------------------
# 1. Create dataset
# -------------------------
data = {
    "Student": ["Amit", "Riya", "John", "Sara", "Karan"],
    "Math": [85, 78, 92, 60, 88],
    "Science": [80, 75, 95, 65, 90],
    "Marks": [165, 153, 187, 125, 178]
}

df = pd.DataFrame(data)

print("Dataset:")
print(df)

# -------------------------
# 2. Bar Chart
# -------------------------
plt.figure(figsize=(6,4))
plt.bar(df["Student"], df["Marks"], color="skyblue")
plt.title("Student Marks (Bar Chart)")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# -------------------------
# 3. Line Chart
# -------------------------
plt.figure(figsize=(6,4))
plt.plot(df["Student"], df["Math"], marker='o', label="Math")
plt.plot(df["Student"], df["Science"], marker='o', label="Science")
plt.title("Math vs Science (Line Chart)")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend()
plt.show()

# -------------------------
# 4. Histogram
# -------------------------
plt.figure(figsize=(6,4))
plt.hist(df["Marks"], bins=5, color="green", edgecolor="black")
plt.title("Marks Distribution (Histogram)")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# -------------------------
# 5. Scatter Plot
# -------------------------
plt.figure(figsize=(6,4))
plt.scatter(df["Math"], df["Science"], color="red")
plt.title("Math vs Science (Scatter Plot)")
plt.xlabel("Math Marks")
plt.ylabel("Science Marks")
plt.show()