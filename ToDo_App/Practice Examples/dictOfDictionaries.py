students = {
    "John": {"age": 20, "marks": 92},
    "David": {"age": 22, "marks": 90},
    "Sara": {"age": 19, "marks": 95}
}

sum_of_marks = 0
highest_marks = float("-inf")

for key, value in students.items():
    print(f"name: {key}, age: {value['age']}, marks: {value['marks']} ")
    #print(f"name: {key}, age: {value["age"]}, marks: {value["marks"]} ")
    sum_of_marks = sum_of_marks + value["marks"]
    if value["marks"] > highest_marks:
        highest_marks = value["marks"]
        key_name = key
average_marks = sum_of_marks / len(students)
print(f"Average marks : {average_marks}")
print(f"Student with highest marks {highest_marks} : {key_name}")

