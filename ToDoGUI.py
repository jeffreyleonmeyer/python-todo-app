
import FreeSimpleGUI as sg
import functions as fn

label = sg.Text("Type in a to-do")
input_box = sg.InputText(tooltip="Enter todo", key="todoTB")
add_button = sg.Button("Add")
list_box = sg.Listbox(values=fn.get_todos(),
                      key="todoList",
                      enable_events=True,
                      size=(45,10),
                      font=("Helvetica", 14))
edit_button = sg.Button("Update")
close_button = sg.Button("Close")
del_button = sg.Button("Delete")


# Layout the window
window = sg.Window("To-Do Tracker",
                   layout=[[label,input_box,add_button], [list_box,edit_button],[del_button,close_button]],
                   font=("Helvetica", 20),
                   resizable=True,
                   background_color="Tan"
                )

# Function to update the listbox after adding, deleting or updating
def updateList():
    window["todoList"].update(values=todos)
    window["todoTB"].update(value="")

while True:
    event, values = window.read()
    print(event)
    print(values)
    match event:
        case "Add":
            todos = fn.get_todos()
            new_todo = values["todoTB"] + "\n"
            todos.append(new_todo)
            fn.write_todos(todos)
            updateList()
        case "Update":
            todo_to_edit = values["todoList"][0]
            new_todo = values["todoTB"] + "\n"
            todos = fn.get_todos()
            idx = todos.index(todo_to_edit)
            todos[idx] = new_todo
            fn.write_todos(todos)
            updateList()
        case "todoList":
            window["todoTB"].update(values['todoList'][0].replace("\n", ""))
        case "Delete":
            todo_to_delete = values["todoList"][0]
            todos = fn.get_todos()
            idx = todos.index(todo_to_delete)
            del todos[idx]
            fn.write_todos(todos)
            updateList()
        case "Close":
            break
        case sg.WIN_CLOSED:
            break

window.close()
