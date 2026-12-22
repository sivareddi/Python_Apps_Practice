# Create a list of uppercase names of students who are younger than 21 and scored 75 or above.
# Output = ["JOHN"]
students = {
    "John": {"age": 20, "marks": 92},
    "David": {"age": 22, "marks": 90},
    "Sara": {"age": 19, "marks": 65},
    "Mike": {"age": 21, "marks": 45},
    "Peter": {"age": 23, "marks": 82}
}

top_younger_student_names = [key.upper() for key, value in students.items() if value["age"] < 21 and value["marks"] >= 75]
print(top_younger_student_names)