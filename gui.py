import functions
import FreeSimpleGUI as fsgui

# define form elements
label=fsgui.Text("Type in a to-do")
input=fsgui.InputText(tooltip="Type in a to-do", key="todo")
add2do=fsgui.Button("Add")
todo_list=fsgui.Listbox(values=functions.get_todos(),key='todos',enable_events=True,size=(45,10))
editbutton=fsgui.Button("Edit")
completebutton=fsgui.Button("Complete")
exit_button=fsgui.Button("Exit")


# create a window instance with elements
welwin=fsgui.Window('My To-Do App',
                    layout=[[label], [input,add2do],
                            [todo_list,editbutton, completebutton],
                            [exit_button]],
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
            welwin['todos'].update(values=todos)
        case "Edit":
            todo_2_edit=values['todos'][0]
            new_todo=values['todo'] + "\n"
            todos=functions.get_todos()
            index=todos.index(todo_2_edit)
            todos[index]=new_todo
            functions.write_todos(todos)
            welwin['todos'].update(values=todos)
        case "Complete":
            todo_to_complete= values['todos'][0]
            todos=functions.get_todos()
            todos.remove(todo_to_complete)
            functions.write_todos(todos)
            welwin['todos'].update(values=todos)
            welwin['todo'].update(value='')
        case "Exit":
            break
        case "todos":
            welwin['todo'].update(value=values['todos'][0])
        case fsgui.WIN_CLOSED:
            break

welwin.close()

