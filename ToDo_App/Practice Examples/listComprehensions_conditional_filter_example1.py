
# Your tasks:
    # 1. Create a list containing the names of students who scored 75 or above.
    # 2. Create another list containing the names of students who scored below 60.
    # 3. Print both lists.

students = {
    "John": {"age": 20, "marks": 92},
    "David": {"age": 22, "marks": 90},
    "Sara": {"age": 19, "marks": 65},
    "Mike": {"age": 21, "marks": 45},
    "Peter": {"age": 23, "marks": 82}
}

student_names_above_75 = [key for key, value in students.items() if value["marks"] >= 75 ]
print(student_names_above_75)
student_names_below_60 = [key for key, value in students.items() if value["marks"] < 60 ]
print(student_names_below_60)