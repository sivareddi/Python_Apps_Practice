# Create a list containing the names of students who scored 75 or above, but convert each name to uppercase.
# Output = ['JOHN', 'DAVID', 'PETER']

students = {
    "John": {"age": 20, "marks": 92},
    "David": {"age": 22, "marks": 90},
    "Sara": {"age": 19, "marks": 65},
    "Mike": {"age": 21, "marks": 45},
    "Peter": {"age": 23, "marks": 82}
}

uppercase_student_names_marks_75_or_above = [key.upper() for key, value in students.items() if value["marks"] >= 75]

print(uppercase_student_names_marks_75_or_above)


