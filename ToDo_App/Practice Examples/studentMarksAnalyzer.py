##########Problem: Student Marks Analyzer##########

#   Write a Python program that:
#   1. Asks the user to enter marks for 5 students.
#   2. Stores all five marks in a list.
#   3. Prints all the marks.
#   4. Calculates and prints the average marks.
#   5. Identifies and prints the highest mark.

Scores = []
for studentCount in range(1,6):
    student_Score = float(input(f"Enter marks for student {studentCount}: "))
    Scores.append(student_Score)
print(f"All marks: {Scores}")
Scores_sum = 0
for student_Score in Scores:
    Scores_sum += student_Score
average_marks = Scores_sum / len(Scores)
print(f"Average marks: {average_marks}")
high_score = 0
for student_score in Scores:
    if student_score > high_score:
        high_score = student_score
print(f"Highest mark: {high_score}")