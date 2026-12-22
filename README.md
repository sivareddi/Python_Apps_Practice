# Python_Apps_Practice
Practicing apps creation with Python.

## To Do App

Command-line to-do list app in [ToDo_App/main.py](ToDo_App/main.py). Todos are stored in `todos.txt`, one per line.

### Run

```
cd ToDo_App
python main.py
```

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
6. Unknown input prints "Command is not valid."; `exit` breaks the loop.

### Other folders

- `ToDo_App/Bonus` - extra Python exercises (lists, comprehensions, classes, inheritance).
- `ToDo_App/Experiments` - small experiments (file writing, while loops, match/case).
- `ToDo_App/files` - sample text files.
