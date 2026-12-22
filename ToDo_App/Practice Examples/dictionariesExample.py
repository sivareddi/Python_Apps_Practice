
students = {
    "John" : 85,
    "David" : 92,
    "Sara" : 78
}
high_marks = float('-inf')
marks_sum = 0
index = 0
for key, value in students.items():
    print(f"{key} : {value}")
    if value > high_marks:
        high_marks = value
        index = key
    marks_sum += value

print(f"Average marks : {marks_sum/len(students)}")
print(f"{index} : {high_marks}")
