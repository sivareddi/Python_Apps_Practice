import FreeSimpleGUI as fsg

label1 = fsg.Text("Select files to compress: ")
input1 = fsg.Input()
choose_button1 = fsg.FilesBrowse("Choose")

label2 = fsg.Text("Select destination folder: ")
input2 = fsg.Input()
choose_button2 = fsg.FolderBrowse("Choose")

input3 = fsg.Input()
input_button3 = fsg.Button("Compress")

window = fsg.Window("Files Zipper",
                    [ [label1, input1,choose_button1],
                            [label2,input2,choose_button2],
                            [input_button3]]
                            )

window.Read()
window.Close()
