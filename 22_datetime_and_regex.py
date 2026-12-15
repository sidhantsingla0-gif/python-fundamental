import re
from datetime import datetime, timedelta

# 1. Datetime basics
now = datetime.now()
print("Current date & time:", now.strftime("%d-%b-%Y %I:%M %p"))

# Adding/subtracting days with timedelta
next_week = now + timedelta(days=7)
print("7 days from now:", next_week.strftime("%Y-%m-%d"))

# Parsing a date string and finding difference in days
exam_date = datetime.strptime("2026-12-20", "%Y-%m-%d")
days_left = (exam_date.date() - now.date()).days
print(f"Days until {exam_date.date()}: {days_left}")


# 2. Regular Expressions (re)
text = "Contact sidhant01@example.com or support@college.edu. Marks: 88, 92, 79."

# Find all numbers
numbers = re.findall(r"\d+", text)
print("\nNumbers found:", numbers)

# Find all email addresses
emails = re.findall(r"[\w.-]+@[\w.-]+\.\w+", text)
print("Emails found:", emails)

# Replace spaces/commas or mask emails
masked = re.sub(r"[\w.-]+@[\w.-]+\.\w+", "[HIDDEN]", text)
print("Masked text:", masked)
