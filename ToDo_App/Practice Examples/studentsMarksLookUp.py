students = {
    "John drakes" : 94,
    "Duke turner" : 76,
    "Jessica jones" : 87
}

student_name = input("Enter the student name: ")
exists = 0
for key, value in students.items():
    if student_name == key:
        print(f"{key} : {value}")
        exists = 1

if exists == 0:
    print("Student not found")

isExists = student_name in students # Checking a key exists in dictionary

if isExists:
    print(f"{student_name} : {students[student_name]}")
else:
    print("Student not found")
