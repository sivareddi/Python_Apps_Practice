filenames = ["1.doc", "1.report", "1.presentation"]

filenames = [filename.replace('.', '-') + ".txt" for filename in filenames]

#filenames = [filename = filename + ".txt" for filename in filenames]
print(filenames)