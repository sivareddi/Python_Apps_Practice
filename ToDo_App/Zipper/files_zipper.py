import FreeSimpleGUI as fsg
from utilities import zip_creator

label1 = fsg.Text("Select files to compress: ")
input1 = fsg.Input()
choose_button1 = fsg.FilesBrowse("Choose", key="files")

label2 = fsg.Text("Select destination folder: ")
input2 = fsg.Input()
choose_button2 = fsg.FolderBrowse("Choose", key="folder")

compress_button = fsg.Button("Compress")
output_label = fsg.Text(key="output", text_color="green")

close_button = fsg.Button("Close", key = "Close")

window = fsg.Window("Files Zipper",
                    [ [label1, input1,choose_button1],
                            [label2,input2,choose_button2],
                            [compress_button, close_button, output_label]]
                            )
while True:
    event, values = window.Read()
    print(event, values)
    filepaths = values["files"].split(";")
    folder = values["folder"]
    #print(filepaths)
    #print(folder)
    zip_creator.make_archive(filepaths, folder)
    window["output"].update(value="Compression completed !!!")
    if event == "Close":
        exit()

window.Close()
