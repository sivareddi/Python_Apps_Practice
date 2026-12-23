import json
from pathlib import Path 

file_path = Path(__file__).resolve().parent.parent/"files"

with open(file_path/"questions.json", "r") as file_reader:
    content = file_reader.read()

#print(content)
#print("----------------------------")
data = json.loads(content)

for index, question in enumerate(data):
    print(question["question_text"])
    for index, alternative in enumerate(question["alternatives"]):
        print(index + 1, "-" , alternative)
    user_choice = int(input(f"Enter your answer 1 to {index + 1} : "))
    question["user_answer"] = user_choice
    print() # To display a blank new line (\n)
score = 0

for index, question in enumerate(data):
    if question["user_answer"] == question["correct_answer"]:
        score = score + 1
        result = "Correct Answer"
    else:
        result = "Incorrect Answer"

    message = f"for Question {index + 1}, your answer is {question["user_answer"]} and correct answer is {question["correct_answer"]}"
    print(message)

print(f"\nYour score : {score}/{len(data)} \n")