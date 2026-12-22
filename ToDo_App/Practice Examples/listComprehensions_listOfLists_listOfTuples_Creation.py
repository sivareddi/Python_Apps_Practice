# Create a list containing the names and marks of students who scored 80 or above, with each student's marks increased by 5.
# Output = [('John', 97), ('David', 95), ('Peter', 87)]
students = {
    "John": {"age": 20, "marks": 92},
    "David": {"age": 22, "marks": 90},
    "Sara": {"age": 19, "marks": 65},
    "Mike": {"age": 21, "marks": 45},
    "Peter": {"age": 23, "marks": 82}
}

#Creation of list of tuples with list comprehension
qualified_students_details = [(key, (value["marks"] + 5)) for key, value in students.items() if value["marks"] >= 80]
print(qualified_students_details)

#Creation of list of lists with list comprehension
qualified_students_details_list_of_lists = [[key, (value["marks"] + 5)] for key, value in students.items() if value["marks"] >= 80]
print(qualified_students_details_list_of_lists)