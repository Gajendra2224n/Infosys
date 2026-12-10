from cProfile import label
import tkinter as tk

root =tk.Tk()
root.title("Hello, this is a simple GUI program using tkinter")
root.geometry("300x200")
root.mainloop()

def sayhello():
    label.config(text="Buttion clicked")

    label = tk.Label(root, text="Hello, Tkinter", font=("Arial", 12))
    label.pack(pady=20 )

    button=tk.Button(root, text="Click Me", command=sayhello)
    button.pack()
    root.mainloop()