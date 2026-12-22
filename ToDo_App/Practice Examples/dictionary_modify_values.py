students = {
    "John doe" : 78,
    "Duke dummy" : 99,
    "Mike wong" : 66,
}

student_name = input("Enter the student name: ")
is_student_exists_marks = students.get(student_name)
if is_student_exists_marks is not None:
    modified_marks = int(input("Enter modified marks of student: "))
    students[student_name] = modified_marks
    print(students)
else:
    print("Student not found")
