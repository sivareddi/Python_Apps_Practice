'''
Create a list of tuples containing:

(STUDENT_NAME, PERFORMANCE_CATEGORY, BONUS_MARKS)

Apply these rules:

Rule 1 — Filtering

Include only students who:
- Are at least 20 years old.
- Have marks of 60 or above.
Both conditions must be satisfied.

Rule 2 — Transform student names

Convert every included student's name to uppercase.

Rule 3 — Performance classification
- Marks 90 or above → "Excellent"
- Marks 75–89 → "Good"
- Marks 60–74 → "Average"
Rule 4 — Calculate bonus marks
- Marks 90 or above → Add 10% bonus.
- Marks 75–89 → Add 5% bonus.
- Marks below 75 → Add 2% bonus.

'''

students = {
    "John": {"age": 20, "marks": 92},
    "David": {"age": 22, "marks": 90},
    "Sara": {"age": 19, "marks": 65},
    "Mike": {"age": 21, "marks": 45},
    "Peter": {"age": 23, "marks": 82}
}

qualified_students = [(key.upper(), ("Excellent" if value["marks"] >= 90 else ("Good" if 75 <= value["marks"] <= 89 else "Average")), (value["marks"]*102)/100 if value["marks"] < 75 else ( (value["marks"]*105)/100 if 75 <= value["marks"] <= 89 else (value["marks"]*110)/100))  for key, value in students.items() if value["age"] >= 20 and value["marks"] >= 60]
print(qualified_students)


#(value["marks"]*102)/100 if value["marks"] < 75 else ( (value["marks"]*105)/100) if 75 <= value["marks"] <= 89 else (value["marks"]*110)/100)