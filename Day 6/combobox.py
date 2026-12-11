import tkinter as tk
from tkinter import ttk, messagebox

root= tk.Tk()
root.title("Student Information System")
root.geometry("900x950")

tk.Label(root, text="Student Information Form", font=("Arial", 20, "bold"), bg="lightgray", fg="#1e3af8").pack(pady=10)

frame = tk.Frame(root, bg="lightgray")
frame.pack(pady=10)

tk.Label(frame, text="Name:", bg="lightgray").grid(row=0, column=0, sticky="w", padx=10, pady=5)
name_entry = tk.Entry(frame)
name_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame, text="Age:", bg="lightgray").grid(row=1, column=0, sticky="w", padx=10, pady=5)
age_entry = tk.Entry(frame)
age_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(frame, text="Favorite Fruit", bg="lightgray").grid(row=2, column=0, sticky="w", padx=10, pady=5)
fruit_combo = ttk.Combobox(frame, value=["Apple","Banana","Orange","Grape","Mango"], width=20)
fruit_combo.grid(row=2, column=1, padx=10, pady=5)
fruit_combo.set("Select a fruit")

tk.Label(frame, text="Add hobby:", bg="lightgray").grid(row=3, column=0, sticky="w", padx=10, pady=5)
hobby_entry = tk.Entry(frame)
hobby_entry.grid(row=3, column=1, padx=10, pady=5)

hobby_list = tk.Listbox(frame, width=25, height=5, selectmode=tk.SINGLE)
hobby_list.grid(row=4, column=1, padx=10, pady=5)

def hobby():
    hobby = hobby_entry.get().strip()

    if hobby:
        hobby_list.insert(tk.END, hobby)
        hobby_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("warning","Enter a hobby")

tk.Button(
    frame, text="Add hobby", command=hobby, bg="lightblue", fg="Black").grid(row=5, column=1, pady=10)

tk.Label(root, text="Student Information", font=("Arial", 16, "bold"), bg="lightgray", fg="#1e3af8").pack(pady=10)

tree= ttk.Treeview(root, column=["Name", "Age", "Favorite Fruit", "Hobbies"], show="headings")

tree.heading("#0", text="Information")
tree.heading("Name", text="Name")
tree.heading("Age", text="Age")
tree.heading("Favorite Fruit", text="Favorite Fruit")
tree.heading("Hobbies", text="Hobbies")
tree.column("#0", width=0, stretch=tk.NO)
tree.column("Name", width=100)
tree.column("Age", width=50)
tree.column("Favorite Fruit", width=100)
tree.column("Hobbies", width=200)
tree.pack(padx=20, pady=20, fill="x")

def display_function():
    name= name_entry.get().strip()
    age= age_entry.get().strip()
    fruit= fruit_combo.get()
    hobbies= hobby_list.get(0, tk.END) 

    if not name:
        messagebox.showwarning("Warning","please Enter your name")
        return
    if not age:
        messagebox.showwarning("Warning","please Enter your age")
        return
    if not fruit:
        messagebox.showwarning("Warning","please Select a favorite fruit")
        return
    if not hobbies:
        messagebox.showwarning("Warning","please Add at least one hobby")
        return

    student=tree.insert("", tk.END, values=(name, age, fruit), open=True)

    for hobby in hobbies:
        tree.insert(student, tk.EMD, text="hobby", value=(hobby,","))

    messagebox.showinfo("success", "student information added successfully")

tk.Button(root, text="Display Information", command="display_information", bg="#16a34a", fg="White", font=("Arial",11, "bold"), padx=15,pady=20)  

root.mainloop()