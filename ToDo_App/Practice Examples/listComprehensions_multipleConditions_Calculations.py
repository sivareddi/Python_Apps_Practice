# Create a list of student names and their marks after a 10% bonus, but include only students who:
    #- Are younger than 23.
    #- Have marks of 75 or above.

students = {
    "John": {"age": 20, "marks": 92},
    "David": {"age": 22, "marks": 90},
    "Sara": {"age": 19, "marks": 65},
    "Mike": {"age": 21, "marks": 45},
    "Peter": {"age": 23, "marks": 82}
}

qualified_students = [(key, (value["marks"] * 110)/100) for key, value in students.items() if value["age"] < 23 and value["marks"] >= 75]
print(qualified_students)