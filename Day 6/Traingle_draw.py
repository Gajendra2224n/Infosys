import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Dynamic Rectangle Drawing")
root.geometry("650x650")

def draw_rectangle():
    try:
        x1 = int(entry_x1.get())
        y1 = int(entry_y1.get())
        x2 = int(entry_x2.get())
        y2 = int(entry_y2.get())

        color = color_var.get()

        if not (0 <= x1 < x2 <= 500 and 0 <= y1 < y2 <= 400):
            messagebox.showerror("Error", "Enter Valid Coordinates!")
            return

        canvas.delete("all")
        canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black", width=2)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid integers for coordinates!")

canvas = tk.Canvas(root, width=500, height=400, bg="white")
canvas.pack()

input_frame = tk.Frame(root)
input_frame.pack()

tk.Label(input_frame, text="top-left x:").grid(row=0, column=0)
entry_x1 = tk.Entry(input_frame)
entry_x1.grid(row=0, column=1)

tk.Label(input_frame, text="top-left y:").grid(row=1, column=0)
entry_y1 = tk.Entry(input_frame)
entry_y1.grid(row=1, column=1)

tk.Label(input_frame, text="bottom-right x:").grid(row=2, column=0)
entry_x2 = tk.Entry(input_frame)
entry_x2.grid(row=2, column=1)

tk.Label(input_frame, text="bottom-right y:").grid(row=3, column=0)
entry_y2 = tk.Entry(input_frame)
entry_y2.grid(row=3, column=1)

color_var = tk.StringVar()
color_var.set("blue")
tk.Label(input_frame, text="Color:").grid(row=4, column=0)
tk.OptionMenu(input_frame, color_var, "blue", "red", "green", "yellow").grid(row=4, column=1)

tk.Button(input_frame, text="Draw Rectangle", command=draw_rectangle).grid(row=5, columnspan=2)

root.mainloop()