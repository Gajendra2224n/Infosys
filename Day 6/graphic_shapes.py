import tkinter as tk

root=tk.Tk()
root.title("Graphic Shapes")
root.geometry("800x600")

canvas= tk.Canvas(root, width=400, height=400)
canvas.pack()

canvas.create_line(50, 50, 200, 50, fill="blue", Width=5)
canvas.create_line(200, 50, 200, 200, fill="green", Width=5)

root.mainloop()