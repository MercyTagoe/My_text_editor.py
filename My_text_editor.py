# Import necessary packages
from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

# Setup Root Wimdow
window = Tk()
window.title("Codingal's Text Editor")
window.geometry("600x500")
window.rowconfigure(0, minsize=800, weight=1)
window.columnconfigure(1, minsize=800, weight=1)

# Function to Open a file
def open_file():
    """Open a file for editing."""
    filepath = askopenfilename(
        filetypes={("Text Files", "*.txt"), ("All Files", "*.*")}
    )
    if not filepath:
        return
    txt_edit.delete(1.0, END)
    # if a file is opened then display the contents of the file
    with open(filepath, "r") as input_file:
        # Read contents of the input file
        text = input_file.read()
        # Insert contents of the file in the editor box
        txt_edit.insert(END, text)
        input_file.close()
    window.title(f"Codingal's Text Editor - {filepath}")

# Function to Save a file
def save_file():
    # Save the current file as a new file
    filepath = asksaveasfilename(
        defaultextension="txt",
        filet
    )