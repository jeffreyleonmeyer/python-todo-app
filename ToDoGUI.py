
import FreeSimpleGUI as sg
import functions as fn

label = sg.Text("Type in a to-do")
input_box = sg.InputText(tooltip="Enter todo", key="todotext")

add_button = sg.Button("Add")

window = sg.Window("To-Do Tracker",
                   layout=[
                       [label,input_box,add_button]
                   ],
                   font=("Helvetica", 20)
                )
while True:
    event, values = window.read()
    print(event)
    print(values)
    match event:
        case "Add":
            todos = fn.get_todos()
            new_todo = values["todotext"] + "\n"
            todos.append(new_todo)
            fn.write_todos(todos)
        case sg.WIN_CLOSED:
            break

window.close()
