import glob
from pathlib import Path

#Searching main directory for text files.
files_folder = Path(__file__).resolve().parent.parent/"files"
myfiles = glob.glob(str(files_folder/"*.txt"))

#print(myfiles)
for filepath in myfiles:
    print("Contents of file: ", filepath)
    with open(filepath, 'r') as file_reader:
        print(file_reader.read().upper())
    