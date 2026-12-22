hobbies = ["I am Siva Reddy" + "\n", "I like reading novels" + "\n", "I like playing games" + "\n"]
fileReader = open("abc.txt", 'r')
hobbies1 = fileReader.readlines()

for index, item in enumerate(hobbies):
    row = f"{index + 1}.{item}"
    hobbies1.append(row)
fileReader.close()
fileWriter = open("abc.txt", 'w')
fileWriter.writelines(hobbies1)
fileWriter.close()