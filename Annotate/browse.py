import tkinter as tk
from tkinter import filedialog

def select_folder():
    # Initialize tkinter and hide the root window
    root = tk.Tk()
    root.withdraw()
    
    # Open a dialog to select the folder
    folder_selected = filedialog.askdirectory()
    
    # Return the selected folder path
    return folder_selected

# Example usage
if __name__ == "__main__":
    folder_path = select_folder()
    if folder_path:
        print(f"Folder selected: {folder_path}")
    else:
        print("No folder selected.")
