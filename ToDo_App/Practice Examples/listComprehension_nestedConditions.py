# Create a list containing each student's name and their performance category based on their marks.

# Apply these rules:
    #Marks	        Performance
    #90 or above	Excellent
    #75–89	        Good
    #Below 75	    Needs Improvement

students = {
    "John": {"age": 20, "marks": 92},
    "David": {"age": 22, "marks": 90},
    "Sara": {"age": 19, "marks": 65},
    "Mike": {"age": 21, "marks": 45},
    "Peter": {"age": 23, "marks": 82}
}

students_performance = [(key, ("Needs Improvement" if value["marks"] < 75 else ( "Good" if value["marks"] <= 89 else "Excellent"))) for key, value in students.items() if value["age"] >= 20]
print(students_performance)

