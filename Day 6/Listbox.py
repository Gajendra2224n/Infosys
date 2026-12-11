import tkinter as tk

root=tk.Tk()
root.title("Example of listbox")

listbox= tk.Listbox(root)
listbox.pack()

listbox.insert(1,"red")
listbox.insert(2,"blue")
listbox.insert(3,"green")

root.mainloop()