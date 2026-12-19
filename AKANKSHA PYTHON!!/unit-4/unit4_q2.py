# AKANKSHA PRASAD
# RU-25-10124
# UNIT-4

import os
from collections import Counter
from datetime import datetime

def create_log_file(filename):
    logs = [
        "INFO Server started successfully",
        "WARNING High memory usage",
        "ERROR Database connection failed",
        "INFO User logged in",
        "INFO Request received",
        "ERROR File not found",
        "WARNING CPU usage high",
        "INFO Data processed",
        "ERROR Network failure",
        "INFO Server running",
        "WARNING Low disk space",
        "INFO User logged out",
        "ERROR Access denied",
        "INFO Backup completed",
        "WARNING Slow response",
        "ERROR Timeout occurred",
        "INFO Connection established",
        "INFO Report generated",
        "WARNING Memory almost full",
        "ERROR Invalid request"
    ]

    with open(filename, "w") as f:
        for i, log in enumerate(logs):
            f.write(
                f"2026-12-19 10:{i:02d}:00 {log}\n"
            )


def analyze_log(filename):
    with open(filename, "r") as f:
        lines = f.readlines()

    severity = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    words = []

    for line in lines:
        parts = line.split()

        for level in severity:
            if level in parts:
                severity[level] += 1

        words.extend(parts[2:])

    print("\n===== LOG ANALYSIS =====")
    print("Total Lines:", len(lines))
    print("Total Words:", len(words))
    print("Total Characters:",
          sum(len(line) for line in lines))

    print("\nSeverity Count:")

    for level, count in severity.items():
        print(level, ":", count)

    frequency = Counter(words)

    print("\nTop 5 Frequent Words:")

    for word, count in frequency.most_common(5):
        print(word, ":", count)

    return lines, severity, frequency


def generate_report(lines, severity, frequency):
    with open("report.txt", "w") as f:
        f.write("SERVER LOG ANALYSIS REPORT\n")
        f.write("==========================\n")

        f.write("Total Lines: " + str(len(lines)) + "\n")

        for level, count in severity.items():
            f.write(level + ": " + str(count) + "\n")

        f.write("\nTop 5 Frequent Words:\n")

        for word, count in frequency.most_common(5):
            f.write(word + ": " + str(count) + "\n")

    print("\nReport generated successfully")


def audit_log():
    with open("audit.txt", "a") as f:
        f.write(
            "Executed at: " +
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            + "\n"
        )

    print("Audit log updated")


try:
    filename = "server.log"

    create_log_file(filename)

    lines, severity, frequency = analyze_log(filename)

    generate_report(lines, severity, frequency)

    audit_log()

except FileNotFoundError:
    print("Error: File not found")

except PermissionError:
    print("Error: Permission denied")

except Exception as e:
    print("Error:", e)



    # OUTPUT---
   # PS C:\Users\VICTUS\Desktop\AKANKSHA PYTHON!!> python -u "c:\Users\VICTUS\Desktop\AKANKSHA PYTHON!!\unit-4\unit4_q2.py"

#===== LOG ANALYSIS =====
# Total Lines: 20
# Total Words: 69
# Total Characters: 870

# Severity Count:
# INFO : 9
# WARNING : 5
# ERROR : 6

# Top 5 Frequent Words:
#INFO : 9
# ERROR : 6
# WARNING : 5
# Server : 2
# usage : 2

# Report generated successfully
# Audit log updated