from pathlib import Path
FILENAME = "todos.txt"

TODOS_FILE = Path(__file__).resolve().parent.parent/FILENAME

def get_todos(filepath=TODOS_FILE):
    """ Read a text file and return the list of
    to-do items.
    """
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local


def write_todos(todos_arg, filepath=TODOS_FILE):
    """ Write the to-do items list in the text file."""
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)

