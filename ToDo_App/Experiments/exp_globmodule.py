import glob

#Searching main directory for text files.

myfiles = glob.glob(r"Files\*.txt")
print(myfiles)
for filepath in myfiles:
    print("Contents of file: ", filepath)
    with open(filepath, 'r') as file_reader:
        print(file_reader.read().upper())
    