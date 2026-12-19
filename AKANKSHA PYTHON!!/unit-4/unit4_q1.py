# AKANKSHA PRASAD
# RU-25-10124
# UNIT-4


import csv
import json
import xml.etree.ElementTree as ET

# Step 1: Create CSV file
records = [
    ["ID", "Name", "Category", "Score", "Status"],
    [101, "Aman", "CSE", 85, "Pass"],
    [102, "Riya", "IT", 90, "Pass"],
    [103, "Rahul", "CSE", 45, "Fail"],
    [104, "Neha", "IT", 78, "Pass"],
    [105, "Karan", "ECE", 65, "Pass"],
    [106, "Priya", "CSE", 95, "Pass"],
    [107, "Rohit", "ECE", 35, "Fail"],
    [108, "Anjali", "IT", 88, "Pass"],
    [109, "Amit", "CSE", 72, "Pass"],
    [110, "Sneha", "ECE", 80, "Pass"]
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(records)

# Step 2: Read CSV
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    data = list(reader)

# Step 3: Calculate statistics
scores = [int(row["Score"]) for row in data]

print("Total Records:", len(data))
print("Average Score:", sum(scores) / len(scores))
print("Maximum Score:", max(scores))
print("Minimum Score:", min(scores))

# Step 4: Count records category-wise
category_count = {}

for row in data:
    category = row["Category"]
    category_count[category] = (
        category_count.get(category, 0) + 1
    )

print("Category Count:", category_count)

# Step 5: Filter records
filtered = [
    row for row in data
    if int(row["Score"]) >= 70
]

print("\nFiltered Records:")
for row in filtered:
    print(row["Name"], row["Score"])

# Step 6: Export JSON
with open("students.json", "w") as f:
    json.dump(filtered, f, indent=4)

# Step 7: Export XML
root = ET.Element("Students")

for row in filtered:
    student = ET.SubElement(root, "Student")

    for key, value in row.items():
        element = ET.SubElement(student, key)
        element.text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8",
           xml_declaration=True)

# Step 8: Generate HTML report
with open("report.html", "w") as f:
    f.write("<html><body><h2>Student Report</h2>")
    f.write("<table border='1'>")
    f.write("<tr><th>ID</th><th>Name</th>")
    f.write("<th>Category</th><th>Score</th></tr>")

    for row in filtered:
        f.write("<tr>")
        f.write("<td>" + row["ID"] + "</td>")
        f.write("<td>" + row["Name"] + "</td>")
        f.write("<td>" + row["Category"] + "</td>")
        f.write("<td>" + row["Score"] + "</td>")
        f.write("</tr>")

    f.write("</table></body></html>")

print("\nJSON file created")
print("XML file created")
print("HTML report created")

# output
#PS C:\Users\VICTUS\Desktop\AKANKSHA PYTHON!!
# Total Records: 10
# Average Score: 73.3
# Maximum Score: 95
# Minimum Score: 35
# Category Count: {'CSE': 4, 'IT': 3, 'ECE': 3}

# Filtered Records:
# Aman 85
# Riya 90
# Neha 78
# Priya 95
# Anjali 88
# Amit 72
# Sneha 80

# JSON file created
# XML file created
# HTML report created