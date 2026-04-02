import functions
import FreeSimpleGUI as fsgui

# define form elements
label=fsgui.Text("Type in a to-do")
input=fsgui.InputText(tooltip="Type in a to-do", key="todo")
add2do=fsgui.Button("Add")

# create a window instance with elements
welwin=fsgui.Window('My To-Do App',
                    layout=[[label], [input],[add2do]],
                    font=('Helvetica', 16))

while True: # keeps window live until closed
    event, values=welwin.read() # display the form method. Returns form items as a tuple. Can assign two (multiple values)
    print(event) # returns the button pressed
    print(values) # returns the values from the text box
    match event:
        case "Add":
            todos=functions.get_todos()
            new_todo=values['todo'] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
        case fsgui.WIN_CLOSED:
            break


welwin.close()

