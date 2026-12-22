
# Create a list containing each student's name and a performance category:
    #- Marks 75 or above → "Pass"
    #- Marks below 75 → "Fail"

students = {
    "John": {"age": 20, "marks": 92},
    "David": {"age": 22, "marks": 90},
    "Sara": {"age": 19, "marks": 65},
    "Mike": {"age": 21, "marks": 45},
    "Peter": {"age": 23, "marks": 82}
}

students_performance = [(key, ("Pass" if value["marks"] >= 75 else "Fail")) for key, value in students.items()]
print(students_performance)