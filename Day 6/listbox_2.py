import tkinter as tk
from tkinter import messagebox

root= tk.Tk()
root.title("Example of list box")
root.geometry("650x650")

listbox= tk.Listbox(root, width=25, selectmode=tk.SINGLE)
listbox.pack(pady=20)

listbox.insert(tk.END,"red")
listbox.insert(tk.END,"blue")
listbox.insert(tk.END,"green") 
listbox.insert(tk.END,"yellow")
listbox.insert(tk.END,"purple")

def remove_selected():
    select = listbox.curselection()

    if selected:
        listbox.delete(selected[0])

    else:
        messagebox.showwarning("No Selection", "Please select an item to remove.")

REMOVE_BUTTON = tk.Button(root, text="REMOVE SELECTED", command=remove_selected)
REMOVE_BUTTON.pack(pady=10)

root.mainloop()