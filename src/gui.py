import PySimpleGUI as sg
from main import main

sg.theme('Black')

layout = [[sg.Text('Enter Instagram data folder')],
          [[sg.Text('Folder'), sg.In(size=(25, 1), enable_events=True ,key='-FOLDER-'), sg.FolderBrowse()]],
          [sg.Submit(), sg.Cancel()]]

window = sg.Window('Instagram Follow Tracker', layout)

event, values = window.read()
window.close()
if event == '-FOLDER-':
    nfb = main(values['-FOLDER-'])
    sg.popup_scrolled('\n'.join(nfb), title="Found Users")
