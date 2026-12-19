# Name: Chunendra Chouhan | Roll No: RU-25-10434 | Unit: 4 | Question: 4.2
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from statistics import mean
from html import escape

records = [
    {"ID": 1, "Name": "Asha", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Ravi", "Branch": "AIML", "Score": 76, "Status": "Pass"},
    {"ID": 3, "Name": "Neha", "Branch": "CSE", "Score": 92, "Status": "Pass"},
    {"ID": 4, "Name": "Dev", "Branch": "ECE", "Score": 55, "Status": "Fail"},
    {"ID": 5, "Name": "Isha", "Branch": "AIML", "Score": 81, "Status": "Pass"},
    {"ID": 6, "Name": "Arun", "Branch": "CSE", "Score": 67, "Status": "Pass"},
    {"ID": 7, "Name": "Maya", "Branch": "ECE", "Score": 73, "Status": "Pass"},
    {"ID": 8, "Name": "Kabir", "Branch": "AIML", "Score": 95, "Status": "Pass"},
    {"ID": 9, "Name": "Tara", "Branch": "CSE", "Score": 48, "Status": "Fail"},
    {"ID": 10, "Name": "Om", "Branch": "ECE", "Score": 84, "Status": "Pass"}
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

scores = [row["Score"] for row in data]
groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])

print("Overall count:", len(data))
print("Mean score:", round(mean(scores), 2))
print("Minimum score:", min(scores))
print("Maximum score:", max(scores))
print("Count per branch:", {branch: len(values) for branch, values in groups.items()})
for branch, values in groups.items():
    print(branch, "mean:", round(mean(values), 2))

cleaned = [row for row in data if row["Score"] >= 60]
with open("students.json", "w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "".join(
    "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row.values()) + "</tr>"
    for row in cleaned
)
html = """<!DOCTYPE html><html><head><meta charset="UTF-8">
<style>body{font-family:Arial}table{border-collapse:collapse;width:80%}
th,td{border:1px solid #777;padding:8px;text-align:left}
th{background:#dce8f5}</style></head><body>
<h2>Student Score Report (Score >= 60)</h2><table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>""" + html_rows + "</table></body></html>"

with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print("Exported students.json, students.xml and students.html.")
