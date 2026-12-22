students = {
    "John drakes" : 94,
    "Duke turner" : 76,
    "Jessica jones" : 87
}

student_name = input("Enter the student name: ")

is_exists_marks = students.get(student_name,float("-inf"))
if is_exists_marks != float("-inf"):
    print(f"{student_name} : {is_exists_marks}")
else:
    print("Student not found")

