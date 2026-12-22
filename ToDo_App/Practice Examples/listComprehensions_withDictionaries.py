# Create a list of student names and ages for students who are 20 years old or older.
# Output = [('John', 20), ('David', 22), ('Mike', 21), ('Peter', 23)]

students = {
    "John": {"age": 20, "marks": 92},
    "David": {"age": 22, "marks": 90},
    "Sara": {"age": 19, "marks": 65},
    "Mike": {"age": 21, "marks": 45},
    "Peter": {"age": 23, "marks": 82}
}

qualified_students = [(key, value["age"]) for key, value in students.items() if value["age"] >= 20]
print(qualified_students)