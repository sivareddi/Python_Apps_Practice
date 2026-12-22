contents = ["7All carrots are to be "
            "sliced longitudinally.",
            "7The carrots were reportedly sliced.",
            "7The slicing process was well presented."]

filenames = ["doc1.txt", "report1.txt", "presentation1.txt"]
for filename, content in zip(filenames, contents):
    file = open(f"../files/{filename}", "w")
    file.write(content)
    file.close()

for filename in filenames:
    file = open(f"../files/{filename}", "r")
    print(file.readlines())
    file.close()

#fileReader = open("../files/doc1.txt", 'r')
#print(fileReader.readlines())
#fileReader.close()

#fileReader = open("../files/report1.txt", 'r')
#print(fileReader.readlines())
#fileReader.close()

#fileReader = open("../files/presentation1.txt", 'r')
#print(fileReader.readlines())
#fileReader.close() ##