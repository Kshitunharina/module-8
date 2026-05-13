import pandas as pd

# 1. Create dataset manually
data = {
    "StudentID": [101, 102, 103, 104, 105],
    "Name": ["Amit", "Riya", "John", "Sara", "Karan"],
    "Class": ["10A", "10A", "10B", "10B", "10A"],
    "Math": [85, 78, 92, 60, 88],
    "Science": [80, 75, 95, 65, 90],
    "Marks": [165, 153, 187, 125, 178],
    "Age": [15, 16, 15, 16, 15]
}

df = pd.DataFrame(data)

# 2. Display dataset
print("Original Data:")
print(df)

# 3. Handle missing values (example - none here, but shown for practice)
df = df.fillna(0)

# 4. Filter students scoring above 160
high_scorers = df[df["Marks"] > 160]
print("\nStudents with Marks > 160:")
print(high_scorers)

# 5. Add Grade column
df["Grade"] = df["Marks"].apply(
    lambda x: "A" if x >= 180 else ("B" if x >= 150 else "C")
)

# 6. Sort by Marks (descending)
df = df.sort_values(by="Marks", ascending=False)

print("\nSorted Data with Grades:")
print(df)

# 7. Group by Class and find average marks
avg_marks = df.groupby("Class")["Marks"].mean()
print("\nAverage Marks by Class:")
print(avg_marks)

# 8. Final output
print("\nFinal Dataset:")
print(df)