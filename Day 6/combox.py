import tkinter as tk
from tkinter import ttk

root= tk.Tk()
root.title("Example of Combobox")
root.geometry("650x650")

combobox= ttk.Combobox(root, values=["option1", "option2", "option3"])
combobox.pack()

root.mainloop()