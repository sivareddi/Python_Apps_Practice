import csv
#import sys
from pathlib import Path

#sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# Add the ToDo_App folder to the import path, so this works from any location
#sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

file_path = Path(__file__).resolve().parent.parent/"Experiments"

with open(file_path/"weather.csv", 'r') as file_reader:
    data = list(csv.reader(file_reader))

print(data)

city_input = input("Enter city name (New York or Kaula Lumpur) : ").lower()

data_length = len(data) 
count = 0
for row in data[1:]:
    count += 1
    if row[0].lower() == city_input:
        print(f"{city_input.title()} temperature is {row[1]}")
        break        
    else:
        if count == (data_length - 1):
            print("City is not present in the list")
    
        