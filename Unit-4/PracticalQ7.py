# Name: Chunendra Chouhan | Roll No: RU-25-10434 | Unit: 4 | Question: 4.1
from datetime import datetime
from collections import Counter
import re

sample_logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:01:00 INFO User login successful",
    "2026-12-01 09:02:00 WARNING High memory usage detected",
    "2026-12-01 09:03:00 ERROR Database connection failed",
    "2026-12-01 09:04:00 INFO Request processed",
    "2026-12-01 09:05:00 INFO Cache refreshed",
    "2026-12-01 09:06:00 WARNING Disk space running low",
    "2026-12-01 09:07:00 ERROR File not found",
    "2026-12-01 09:08:00 INFO User logout successful",
    "2026-12-01 09:09:00 INFO Backup completed",
    "2026-12-01 09:10:00 WARNING Slow response detected",
    "2026-12-01 09:11:00 INFO Request processed",
    "2026-12-01 09:12:00 ERROR Network timeout",
    "2026-12-01 09:13:00 INFO Server health normal",
    "2026-12-01 09:14:00 INFO User login successful",
    "2026-12-01 09:15:00 WARNING CPU usage high",
    "2026-12-01 09:16:00 INFO Cache refreshed",
    "2026-12-01 09:17:00 ERROR Authentication failed",
    "2026-12-01 09:18:00 INFO Backup completed",
    "2026-12-01 09:19:00 INFO Server stopped"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\\n")

with open("server.log", "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()
severity = Counter()
words = Counter()
for line in lines:
    match = re.search(r"\\b(INFO|WARNING|ERROR)\\b", line)
    if match:
        severity[match.group(1)] += 1
    words.update(re.findall(r"[A-Za-z]+", line.lower()))

report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {sum(len(line.split()) for line in lines)}",
    f"Total characters: {len(content)}",
    f"INFO: {severity['INFO']}",
    f"WARNING: {severity['WARNING']}",
    f"ERROR: {severity['ERROR']}",
    "Top 5 frequent words:"
]
report.extend(f"{word}: {count}" for word, count in words.most_common(5))

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\\n")

print("\n".join(report))
print("\nCreated server.log, report.txt and updated audit.txt.")
