students = {
    "John drakes" : 94,
    "Duke turner" : 76,
    "Jessica jones" : 87
}

student_name = input("Enter the student name: ")

isExists = student_name in students # Checking a key exists in dictionary

if isExists:
    print(f"{student_name} : {students[student_name]}")
else:
    print("Student not found")
