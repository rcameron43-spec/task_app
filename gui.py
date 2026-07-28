import functions
import FreeSimpleGUI as fsgui
import os

#check that data.txt exists, if not create it
if not os.path.exists('tododata.txt'):
    with open('tododata.txt', 'w') as file:
        pass


# define form elements

label=fsgui.Text("Type in a to-do")
input=fsgui.InputText(tooltip="Type in a to-do", key="todo")
add2do=fsgui.Button(size=2, image_source="add.png",mouseover_colors="White",tooltip="Add a task",key="Add")
todo_list=fsgui.Listbox(values=functions.get_todos(), key='todos', enable_events=True, size=(45, 10))
editbutton=fsgui.Button("Edit")
completebutton=fsgui.Button(size=2, image_source="complete.png",mouseover_colors="White",tooltip="Mark as complete",key="Complete")
exit_button=fsgui.Button("Exit")


# create a window instance with elements
welwin=fsgui.Window('My To-Do App',
                    layout=[[label], [input,add2do],
                            [todo_list,editbutton, completebutton],
                            [exit_button]],
                    font=('Helvetica', 16))

while True: # keeps window live until closed
    event, values=welwin.read(timeout=10) # display the form method. Returns form items as a tuple. Can assign two (multiple values)

    # print(event) # returns the button pressed
    # print(values) # returns the values from the text box
    match event:
        case "Add":
            todos= functions.get_todos()
            new_todo=values['todo'] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
            welwin['todos'].update(values=todos)
            welwin['todo'].update(value='')
        case "Edit":
            try:
                todo_2_edit=values['todos'][0]
                new_todo=values['todo'] + "\n"
                todos= functions.get_todos()
                index=todos.index(todo_2_edit)
                todos[index]=new_todo
                functions.write_todos(todos)
                welwin['todos'].update(values=todos)
            except IndexError:
                fsgui.popup("Please select and item first", font=('Helvetica', 16))
        case "Complete":
            try:
                todo_to_complete= values['todos'][0]
                todos= functions.get_todos()
                todos.remove(todo_to_complete)
                functions.write_todos(todos)
                welwin['todos'].update(values=todos)
                welwin['todo'].update(value='')
            except IndexError:
                fsgui.popup("Please select and item first", font=('Helvetica', 16))
        case "Exit":
            break
        case "todos":
            welwin['todo'].update(value=values['todos'][0])
        case fsgui.WIN_CLOSED:
            break

welwin.close()

