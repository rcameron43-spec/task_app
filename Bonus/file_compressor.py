import FreeSimpleGUI as sg
from zip_creator import make_archive


## Create the input form elements
label1=sg.Text("Select files to compress:")
input1=sg.Input()
choice_button1=sg.FilesBrowse("Choose", key="files")

label2=sg.Text("Select destination folder:")
input2=sg.Input()
choice_button2=sg.FolderBrowse("Choose", key="folder")

compress_button=sg.Button("Compress")
output_lbl=sg.Text("", key="output")


## create the form
window=sg.Window("File Compressor Utility",layout=[[label1, input1, choice_button1],
                                                   [label2, input2, choice_button2],
                                                   [compress_button, output_lbl]])

while True:
    event, values = window.read()
    print(event, values)
    filepaths=values["files"].split(";")
    folder=values["folder"]
    make_archive(filepaths, folder)
    window["output"].update(value="Compression completed")
window.close()
