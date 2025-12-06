import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task():
    task = simpledialog.askstring("Add Task", "Enter new task:")
    if task:
        tasks.append({"task": task, "done": False})
        save_tasks(tasks)
        refresh_display()

def update_task():
    try:
        index = task_list.curselection()[0]
        new_task = simpledialog.askstring("Update Task", "Edit your task:", initialvalue=tasks[index]["task"])
        if new_task:
            tasks[index]["task"] = new_task
            save_tasks(tasks)
            refresh_display()
    except IndexError:
        messagebox.showwarning("Warning", "Select a task to update.")

def mark_done():
    try:
        index = task_list.curselection()[0]
        tasks[index]["done"] = True
        save_tasks(tasks)
        refresh_display()
    except IndexError:
        messagebox.showwarning("Warning", "Select a task to mark done.")

def delete_task():
    try:
        index = task_list.curselection()[0]
        del tasks[index]
        save_tasks(tasks)
        refresh_display()
    except IndexError:
        messagebox.showwarning("Warning", "Select a task to delete.")

def refresh_display():
    task_list.delete(0, tk.END)
    for i, task in enumerate(tasks):
        status = "✅" if task["done"] else "🕓"
        task_list.insert(tk.END, f"{i+1}. {task['task']}  {status}")

root = tk.Tk()
root.title("🧠 Intelligent To-Do Manager")
root.geometry("400x400")
root.config(bg="#f5f5f5")

title = tk.Label(root, text="🧠 Intelligent To-Do Manager", font=("Helvetica", 16, "bold"), bg="#f5f5f5", fg="#2b2b2b")
title.pack(pady=10)

task_list = tk.Listbox(root, width=50, height=15, selectmode=tk.SINGLE, font=("Arial", 10))
task_list.pack(pady=10)

button_frame = tk.Frame(root, bg="#f5f5f5")
button_frame.pack(pady=10)

add_btn = tk.Button(button_frame, text="➕ Add", command=add_task, width=10, bg="#4CAF50", fg="white")
add_btn.grid(row=0, column=0, padx=5)

update_btn = tk.Button(button_frame, text="✏️ Update", command=update_task, width=10, bg="#FFC107", fg="black")
update_btn.grid(row=0, column=1, padx=5)

done_btn = tk.Button(button_frame, text="✅ Mark Done", command=mark_done, width=10, bg="#2196F3", fg="white")
done_btn.grid(row=0, column=2, padx=5)

delete_btn = tk.Button(button_frame, text="🗑️ Delete", command=delete_task, width=10, bg="#F44336", fg="white")
delete_btn.grid(row=0, column=3, padx=5)

# Load and display tasks
tasks = load_tasks()
refresh_display()

root.mainloop()
