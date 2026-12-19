# Name: Chunendra Chouhan | Roll No: RU-25-10434 | Unit: 5 | Question: 5.2
import pandas as pd
import matplotlib.pyplot as plt

students = []
for i in range(1, 26):
    students.append({
        "Student": f"Student_{i:02d}",
        "Python": (i * 7 + 55) % 101,
        "Maths": (i * 9 + 48) % 101,
        "Statistics": (i * 5 + 60) % 101,
        "AI": (i * 11 + 42) % 101,
        "DBMS": (i * 6 + 50) % 101
    })

df = pd.DataFrame(students)
subjects = ["Python", "Maths", "Statistics", "AI", "DBMS"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def get_grade(value):
    if value >= 90:
        return "A"
    if value >= 80:
        return "B"
    if value >= 70:
        return "C"
    if value >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)
averages = df[subjects].mean()
print("Subject averages:\\n", averages)
print("\\nStudent results:\\n", df[["Student", "Total", "Percentage", "Grade"]])
print("\\nGrade distribution:\\n", df["Grade"].value_counts())

# 1. Grouped-style bar chart of average subject marks.
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages.values, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks by Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 110)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("subject_averages.png", dpi=300)
plt.close(fig)

# 2. Pie chart of grade distribution with the largest slice exploded.
counts = df["Grade"].value_counts().sort_index()
explode = [0.1 if value == counts.max() else 0 for value in counts.values]
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Student Grade Distribution")
ax.legend(counts.index, title="Grades")
fig.tight_layout()
fig.savefig("grade_distribution.png", dpi=300)
plt.close(fig)

# 3. Histogram of overall percentages.
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\\nSaved subject_averages.png, grade_distribution.png, percentage_histogram.png")
