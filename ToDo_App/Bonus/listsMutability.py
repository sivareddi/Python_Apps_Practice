filenames = ["1.Raw Data.txt", "2.Reports.txt", "3.abc.txt"]
for filename in filenames:
    filename = filename.replace(".", "-", 2)
    print(filename)
print(filenames)

filenames1 = ("1.Raw Data.txt", "2.Reports.txt", "3.abc.txt")
for filenameX in filenames1:
    print(filenameX)