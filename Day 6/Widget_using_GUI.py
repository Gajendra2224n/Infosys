import tkinter as tk
from tkinter import messagebox

def menu_callback(action):
    print(f"{action} Menu item clickek")

root= tk.Tk()
root.title("Drop- Down Menu")

menu_bar = tk.Menu(root)
root.config(menu=menu_bar)

file_menu = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="File", menu=file_menu)

#add commands to the file menu
file_menu.add_command(label="New", command=root.quit)
file_menu.add_command(label="Open", command=root.quit)
file_menu.add_command(label="Save", command=root.quit)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

edit_menu = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Edit", menu=edit_menu)
edit_menu.add_command(label="Cut", command=root.quit)

edit_menu.add_command(label="Undo", command=lambda: menu_callback("Undo") )
edit_menu.add_command(label="Redo", command=lambda: menu_callback("Redo"))



root.mainloop()