# Python_Apps_Practice
Practicing apps creation with Python.

## To Do App

Command-line to-do list app in [ToDo_App/main.py](ToDo_App/main.py). Todos are stored in `ToDo_App/todos.txt`, one per line.

### Project structure

```
ToDo_App/
  main.py              # command loop (add, show, edit, complete, exit)
  utilities/
    functions.py       # get_todos() and write_todos() helpers
  todos.txt            # saved todos
```

### Run

```
python ToDo_App/main.py
```

Works from any folder: `functions.py` builds the `todos.txt` path from its own location, not from the current folder.

### Commands

| Command | Example | What it does |
|---------|---------|--------------|
| `add <todo>` | `add Buy milk` | Append a todo to the list |
| `show` | `show` | Print all todos, numbered |
| `edit <number>` | `edit 2` | Replace todo at that number (prompts for new text) |
| `complete <number>` | `complete 1` | Remove todo at that number |
| `exit` | `exit` | Quit the app |

### How it was built

1. Infinite `while True` loop prompts for an action.
2. `add` reads `todos.txt`, appends the new item, writes the file back.
3. `show` reads the file and prints items with `enumerate`.
4. `edit` and `complete` parse the number, then modify the list and rewrite the file.
5. `try/except` handles bad numbers (`ValueError`) and out-of-range indexes (`IndexError`).
6. Modularization: file reading and writing moved out of `main.py` into `utilities/functions.py`. `get_todos(filepath)` and `write_todos(todos, filepath)` take a file path argument that defaults to `TODOS_FILE`, so `main.py` just calls `functions.get_todos()` and `functions.write_todos(todos)`.
7. Unknown input prints "Command is not valid."; `exit` breaks the loop.

### Other folders

- `ToDo_App/Bonus` - extra Python exercises (lists, comprehensions, classes, inheritance).
- `ToDo_App/Experiments` - small experiments (file writing, while loops, match/case, standard library modules).
- `ToDo_App/utilities` - reusable helper modules (`functions.py`, `parser.py`, `converter.py`).
- `ToDo_App/files` - sample text files.

### Standard library modules used

Small programs in `ToDo_App/Experiments`:

| Module | Program | What it does |
|--------|---------|--------------|
| `csv` | `exp_csvmodule.py` | Reads `weather.csv` and prints the temperature for a city you type |
| `glob` | `exp_globmodule.py` | Finds all `.txt` files in the `files` folder and prints their contents in upper case |
| `webbrowser` | `exp_webbrowsermodule.py` | Opens a Google search for the term you type |


### JSON quiz

`ToDo_App/Bonus/quiz_based_on_jsonfile.py` is a quiz that loads its questions from `ToDo_App/files/questions.json`.

- `json.loads()` turns the file text into a list of Python dictionaries.
- Each question has `question_text`, `alternatives` and `correct_answer` (1-based number).
- The program asks each question, stores your choice as `user_answer`, then compares it with `correct_answer` and prints your score.
- It only reads the JSON file for now. Writing JSON (`json.dump`) is not used yet.

Run: `python ToDo_App/Bonus/quiz_based_on_jsonfile.py`
