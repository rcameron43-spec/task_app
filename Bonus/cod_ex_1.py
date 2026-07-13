import FreeSimpleGUI as sg

label_ft=sg.Text("Enter Feet")
input_ft=sg.Input()

label_inch=sg.Text("Enter Inches")
input_inch=sg.Input()

convert_button=sg.Button("Convert")

window=sg.Window("Converter",layout=[[label_ft, input_ft],
                                [label_inch, input_inch],
                                [convert_button]])
window.read()
window.close()
