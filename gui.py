import functions
import FreeSimpleGUI as fsgui

# define form elements
label=fsgui.Text("Type in a to-do")
input=fsgui.InputText(tooltip="Type in a to-do")
add2do=fsgui.Button("Add")

# create a window instance with elements
welwin=fsgui.Window('My To-Do App', layout=[[label], [input],[add2do]])

welwin.read() # display the form
welwin.close()

