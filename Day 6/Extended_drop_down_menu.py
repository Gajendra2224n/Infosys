import tkinter as tk
from tkinter import messagebox

def menu_callback(action):
    print(f"{action} menu item clicked")

def show_about():
    messagebox.showinfo("About", "This is a simple GUI application.")

root= tk.Tk()
root.title("Extended drop-down menu")
root.geometry("400x300")

menu_bar = tk.Menu(root)
root.config(menu=menu_bar)  

file_menu= tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", command=lambda: menu_callback("New"))
file_menu.add_command(label="Open", command=lambda: menu_callback("Open"))
file_menu.add_command(label="Save", command=lambda: menu_callback("Save"))
file_menu.add_separator()
file_menu.add_command(label="Exit", command=lambda: menu_callback("Exit"))\

file_menu= tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Edit", menu=file_menu)
file_menu.add_command(label="Cut", command=lambda: menu_callback("Cut"))
file_menu.add_command(label="Copy", command=lambda: menu_callback("Copy"))
file_menu.add_command(label="Paste", command=lambda: menu_callback("Paste"))

help_menu= tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Help", menu=help_menu)
help_menu.add_command(label="About", command=show_about)

root.mainloop()