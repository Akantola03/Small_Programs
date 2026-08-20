import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Your ToDo List")
        self.tasks = []
        self.create_widgets()
        self.load_tasks()


    def create_widgets(self):
        # Add task
        #self.task_entry = tk.Entry(self.root, width=50)
        self.task_entry = tk.Entry(font=("arial", 20), fg="black", bg="white")
        self.task_entry.pack(pady=10)

        # Add task button
        self.add_tasks_button = tk.Button(self.root, text="Save task", command=self.add_task)
        self.add_tasks_button.pack(pady=10)
        self.add_tasks_button.config(font=("arial", 12), fg="black", bg='green2') # Add 'fg' (color) to text
        self.add_tasks_button.place(x=200, y=60)

        # Delete taks button
        self.delete_task_button = tk.Button(self.root, text="Remove task", command=self.delete_task)
        self.delete_task_button.pack(pady=10)
        self.delete_task_button.config(font=("arial", 12), bg='red1')
        self.delete_task_button.place(x=320, y=60)

        # List of tasks
        self.task_listbox = tk.Listbox(self.root, width=50, height=20)
        self.task_listbox.pack(pady=10)
        self.task_listbox.place(x=150, y=120)
        

    # Adds a new task to the list
    def add_task(self):
        task = self.task_entry.get()
        if task:
            self.tasks.append(task)
            self.update_tasks_listbox()
            self.task_entry.delete(0, tk.END)
            self.save_tasks()
        else:
            messagebox.showwarning("You must enter a task.")


    # Delete a selected task
    def delete_task(self):
        selected_task_index = self.task_listbox.curselection()
        if selected_task_index:
            del self.tasks[selected_task_index[0]]
            self.update_tasks_listbox()
            self.save_tasks()
        else:
            messagebox.showwarning("You must select a task.")


    # Updates the tasks shown in the GUI
    def update_tasks_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            self.task_listbox.insert(tk.END, task)


    # Saves the current tasks into a file
    def save_tasks(self):
        with open("TasksList.txt", "w") as file:
            for task in self.tasks:
                file.write(task + "\n")

        
    # Loads the saved tasks from previous run(s)
    def load_tasks(self):
        try:
            with open("TasksList.txt", "r") as file:
                self.tasks = [line.strip() for line in file]
            self.update_tasks_listbox()
        except FileNotFoundError:
            self.save_tasks = []

        self.update_tasks_listbox()


if __name__=="__main__":
    root= tk.Tk()
    root.geometry("600x600")
    root.resizable(False, False)
    app = TodoApp(root)
    root.mainloop()
