import FreeSimpleGUI as sg

## Create the input form elements
label1=sg.Text("Select files to compress:")
input1=sg.Input()
choice_button1=sg.FilesBrowse(("Choose"))

label2=sg.Text("Select destination folder:")
input2=sg.Input()
choice_button2=sg.FolderBrowse(("Choose"))

compress_button=sg.Button("Compress")


## create the form
window=sg.Window("File Compressor Utility",layout=[[label1, input1, choice_button1],
                                                   [label2, input2, choice_button2],
                                                   [compress_button]])

window.read()
window.close()
