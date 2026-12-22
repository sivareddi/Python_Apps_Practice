date = input("Enter today's date in YYYY-MM-DD format: ")
mood = input("How do you rate your mood today from 1 to 10? ")
today_thoughts = input("Let your thoughts flow: \n")
with open(f"../files/{date}.txt", "w") as fileWriter:
    fileWriter.write("Mood index: " + mood + 2 * "\n")
    fileWriter.write(today_thoughts)
