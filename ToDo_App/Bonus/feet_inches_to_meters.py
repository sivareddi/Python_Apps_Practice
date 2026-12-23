import sys
from pathlib import Path

# Add the ToDo_App folder to the import path, so this works from any location
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utilities.parser import parse
from utilities.converter import convert

feet_inches = input("Enter feet and inches separated by a space (ex: 5 10) : ")

parsed_values = parse(feet_inches)
result = convert(parsed_values['feet'], parsed_values['inches'])

print(f"{parsed_values['feet']} feet and {parsed_values['inches']} inches is equal to {result} meters")

if result < 1:
    print("Kid is too small to play on slide")
else:
    print("Kid can use the slide")

