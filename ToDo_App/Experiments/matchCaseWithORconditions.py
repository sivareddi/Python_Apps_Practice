todos = []

while True:
    user_action = input("Type add or show or exit: ")
    user_action = user_action.strip().lower()
    match user_action:
        case 'add' | 'insert':
            todo = input("Enter a to do :")
            todos.append(todo)
        case 'show' | 'display' | 'view':
            for item in todos:
                print(item)
        case 'exit' | 'quit' | 'stop':
            break
        case _whatever:
            print("Hey, you entered an unknown command. Enter add, show or exit")

print("Bye, see you next time!")