import os # to interact with the operating system
import shutil # to copy and move files and directories
from pathlib import Path # to work with file paths
import tkinter as tk # to create a GUI
from tkinter import messagebox # to display messages to the user with a pop up

folder = Path.home() / "Downloads" # sets folder variable to the downloads folder


count = 0
for item in folder.iterdir(): # gets everything in the folder
    if item.is_file(): # checks if it is a file
        count+=1 # adds 1 to the count of files

for item in folder.iterdir(): #for every item in the folder ( ends when there are no more items in the folder)
    if item.is_file():
        suffix = item.suffix
        if suffix =='.pdf':
            target_folder = Path.home() / "Downloads" / "pdf"
        elif suffix == '.jpg':
            target_folder = Path.home() / "Downloads" / "images"
        elif suffix == '.exe':
            target_folder = Path.home() / "Downloads" / "set_up"
        elif suffix == '.txt':
            target_folder = Path.home() / "Downloads" / "text"
        else:
            target_folder = Path.home() / "Downloads"
        target_folder.mkdir(exist_ok=True) 
        shutil.move(item, target_folder / item.name)