import csv
from datetime import datetime
import os

# Student details
name = "Harshitha"
roll_no = "25SP01060"
status = "Present"

# File where attendance will be saved
file_name = "attendance.csv"

# Current date and time
now = datetime.now()
date = now.strftime("%Y-%m-%d")
time = now.strftime("%H:%M:%S")

# Check whether the file already exists
file_exists = os.path.isfile(file_name)

# Open CSV file and save attendance
with open(file_name, mode="a", newline="") as file:
    writer = csv.writer(file)

    # Add headings when creating the file for the first time
    if not file_exists:
        writer.writerow(["Name", "Roll Number", "Date", "Time", "Status"])

    writer.writerow([name, roll_no, date, time, status])

print("Attendance marked successfully!")