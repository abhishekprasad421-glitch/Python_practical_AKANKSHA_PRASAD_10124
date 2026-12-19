# AKANKSHA PRASAD
# RU-25-10124
# UNIT -5

import pandas as pd
import matplotlib.pyplot as plt

# Student dataset: 20 students and 5 subjects
data = {
    "Student": [
        "Aman", "Riya", "Rahul", "Priya", "Neha",
        "Karan", "Anjali", "Rohit", "Sneha", "Amit",
        "Pooja", "Vikas", "Simran", "Arjun", "Meena",
        "Raj", "Kavya", "Deepak", "Nisha", "Varun"
    ],

    "Python": [
        85, 90, 65, 95, 78, 55, 88, 72, 80, 60,
        92, 45, 75, 68, 82, 50, 96, 58, 87, 70
    ],

    "Java": [
        80, 92, 60, 90, 75, 58, 85, 70, 82, 62,
        88, 48, 78, 65, 80, 52, 94, 55, 85, 72
    ],

    "DBMS": [
        78, 88, 68, 92, 80, 60, 90, 75, 85, 65,
        90, 50, 72, 70, 84, 55, 95, 60, 88, 74
    ],

    "DSA": [
        82, 95, 55, 88, 72, 50, 86, 68, 78, 58,
        94, 42, 70, 62, 80, 48, 92, 52, 84, 65
    ],

    "Maths": [
        88, 85, 70, 94, 82, 65, 92, 78, 86, 68,
        90, 55, 80, 72, 85, 60, 98, 62, 90, 75
    ]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "DBMS", "DSA", "Maths"]

# Calculate total and percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Grade calculation
def calculate_grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

# Display student result
print("STUDENT PERFORMANCE REPORT")
print(df.to_string(index=False))

# Subject averages
averages = df[subjects].mean()

print("\nSUBJECT AVERAGES")
print(averages)

# Grade distribution
grade_counts = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"], fill_value=0
)

print("\nGRADE DISTRIBUTION")
print(grade_counts)

# Create 3 charts
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# 1. Bar Chart
bars = axes[0].bar(
    subjects,
    averages,
    color=["skyblue", "orange", "green", "pink", "purple"]
)

axes[0].set_title("Average Marks by Subject")
axes[0].set_xlabel("Subjects")
axes[0].set_ylabel("Average Marks")
axes[0].set_ylim(0, 110)
axes[0].grid(axis="y", linestyle="--", alpha=0.5)

axes[0].bar_label(bars, fmt="%.1f")

# 2. Pie Chart
explode = [0.1, 0, 0, 0, 0]

axes[1].pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90,
    shadow=True
)

axes[1].set_title("Grade Distribution")

# 3. Histogram
axes[2].hist(
    df["Percentage"],
    bins=6,
    color="orange",
    edgecolor="black"
)

axes[2].set_title("Overall Percentage Distribution")
axes[2].set_xlabel("Percentage")
axes[2].set_ylabel("Number of Students")
axes[2].grid(axis="y", linestyle="--", alpha=0.5)

# Main title and layout
fig.suptitle("Student Performance Analysis", fontsize=16)
plt.tight_layout()

# Save charts
plt.savefig("student_performance.png", dpi=300)

print("\nChart saved as student_performance.png")

plt.show()


# STUDENT PERFORMANCE REPORT
# Student  Python  Java  DBMS  DSA  Maths  Total  Percentage Grade
 #  Aman      85    80    78   82     88    413        82.6     B
 #  Riya      90    92    88   95     85    450        90.0     A
 #  Rahul      65    60    68   55     70    318        63.6     D
 #  Priya      95    90    92   88     94    459        91.8     A
 #   Neha      78    75    80   72     82    387        77.4     C
 #  Karan      55    58    60   50     65    288        57.6     F
 # Anjali      88    85    90   86     92    441        88.2     B
 #  Rohit      72    70    75   68     78    363        72.6     C
 #  Sneha      80    82    85   78     86    411        82.2     B
 #   Amit      60    62    65   58     68    313        62.6     D
 #  Pooja      92    88    90   94     90    454        90.8     A
 #  Vikas      45    48    50   42     55    240        48.0     F
 # Simran      75    78    80   72     82    387        77.4     C
 #  Arjun      55    58    60   50     65    288        57.6     D
 #  Meena      88    85    90   86     92    441        88.2     B
 #    Raj      55    58    60   50     65    288        57.6     F
 #  Kavya      92    88    90   94     90    454        90.8     A
 # Deepak     58    55    60   52     62    287        57.4      F
 #  Nisha      87    85    88   84     90    434        86.8     B
 #  Varun      70    72    74   65     75    356        71.2     C

# SUBJECT AVERAGES
# Python    74.55
# Java      73.55
# DBMS      75.95
# DSA       71.05
# Maths     78.75
# dtype: float64

# GRADE DISTRIBUTION
# Grade
# A    4
# B    5
# C    4
# D    3
# F    4
# Name: count, dtype: int64

#Chart saved as student_performance.png