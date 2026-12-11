import tkinter as tk
root=tk.Tk()
root.title("RGB Colour scale")
root.geometry("900x600")

def change_colour(value=None):
    r= red_scale.get()
    g= green_scale.get()
    b= blue_scale.get()

    colour = f"#{r:02x}{g:02x}{b:02x}"

    colour_box.config(bg=colour)
    colour_label.config(text=colour)

tk.Label(root, text="RGB colour picker", font=("Arial", 16)).pack(pady=10)

# Created scales for RGB values
red_scale = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, label="Red", command=change_colour)
red_scale.pack(fill=tk.X, padx=10, pady=5)

green_scale = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, label="Green", command=change_colour)
green_scale.pack(fill=tk.X, padx=10, pady=5)

blue_scale = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, label="Blue", command=change_colour)
blue_scale.pack(fill=tk.X, padx=10, pady=5)

# Create a label to display the current colour
colour_label = tk.Label(root, text="Colour", font=("Arial", 12))
colour_label.pack(pady=10)

# Create a box to display the current colour
colour_box = tk.Frame(root, bg="white", width=200, height=100)
colour_box.pack(pady=10)

root.mainloop()
