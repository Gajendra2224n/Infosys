import tkinter as tk
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Example - add image to GUI")

photo = tk.PhotoImage(file="Day 6/krishna.png")
label = tk.Label(root, image=photo)
label.pack()

root.mainloop()