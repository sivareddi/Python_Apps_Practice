students = {
    "John": {"age": 20, "marks": 92},
    "David": {"age": 22, "marks": 90},
    "Sara": {"age": 19, "marks": 65},
    "Mike": {"age": 21, "marks": 45}
}

for key, value in students.items():
    if value["marks"] < 60:
        value["grade"] = "D"
    elif 60 <= value["marks"] < 75:
        value["grade"] = "C"
    elif 75 <= value["marks"] < 90:
        value["grade"] = "B"
    else:
        value["grade"] = "A"

print(students)
