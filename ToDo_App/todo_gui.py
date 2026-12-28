from utilities import functions
import FreeSimpleGUI as fsg

label = fsg.Text("Type in a to-do")
input_box = fsg.InputText(tooltip="Enter a todo", key="add_inputbox_todo")
add_button = fsg.Button("Add")
list_box = fsg.Listbox(values=functions.get_todos(), key="list_todo",
                       enable_events=True, size=[45,10])
edit_button = fsg.Button("Edit")
close_button = fsg.Button("Close")

layout = [[label], [input_box,add_button], [list_box, edit_button, close_button]]
window = fsg.Window('My To-Do App',
                    layout=layout,
                    font=('Helvetica', 20))
while True:
    event, values = window.read()
    print(1, event)
    print(2, values)
#    print(3, values["list_todo"])
    match event:
        case "Add":
            todos = functions.get_todos()
            new_todo = values["add_inputbox_todo"].strip() + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
            window["list_todo"].update(values=todos)
        case "Edit":
            todo_to_edit = values['list_todo'][0]
            new_todo = values['add_inputbox_todo']
            todos = functions.get_todos()
            index = todos.index(todo_to_edit)
            todos[index] = new_todo
            functions.write_todos(todos)
            window["list_todo"].update(values=todos)

        case "list_todo":
            window['add_inputbox_todo'].update(value = values['list_todo'][0])

        case fsg.WIN_CLOSED:
            break
        case "Close":
            exit()

#print(todos)
window.close()