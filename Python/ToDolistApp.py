import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Your ToDo List")
        self.tasks = []
        self.create_widgets()
    

    def create_widgets(self):
        # Lisää tehtävä
        #self.task_entry = tk.Entry(self.root, width=50)
        self.task_entry = tk.Entry(font=("arial", 24), fg="black", bg="white")
        self.task_entry.pack(pady=10)

        # Lisää tehtävä nappi
        self.add_tasks_button = tk.Button(self.root, text="Save Task", command=self.add_task)
        self.add_tasks_button.pack(pady=10)
        self.add_tasks_button.config(bg='green2') # lisää fg='väri' tekstille
        self.add_tasks_button.place(x=200, y=70)

        # Lista tehtävistä
        self.task_listbox = tk.Listbox(self.root, width=50, height=20)
        self.task_listbox.pack(pady=10)
        self.task_listbox.place(x=150, y=100)

        # Poista tehtävä nappi
        self.delete_task_button = tk.Button(self.root, text="Remove Task", command=self.delete_task)
        self.delete_task_button.pack(pady=10)
        self.delete_task_button.config(bg='red3')
        self.delete_task_button.place(x=350, y=70)

        # Tallenna tehtävät nappi
        self.save_tasks_button = tk.Button(self.root, text="Save these tasks", command=self.save_tasks)
        self.save_tasks_button.pack(pady=10)
        self.save_tasks_button.config(bg='dark orange')
        self.save_tasks_button.place(x=30, y=150)

        # Lataa tehtävät nappi
        self.load_tasks_button = tk.Button(self.root, text="Load previous tasks", command=self.load_tasks)
        self.load_tasks_button.pack(pady=10)
        self.load_tasks_button.config(bg='dodger blue')
        self.load_tasks_button.place(x=20, y=200)


    def add_task(self):
        task = self.task_entry.get()
        if task:
            self.tasks.append(task)
            self.update_tasks_listbox()
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("You must enter a task.")


    def delete_task(self):
        selected_task_index = self.task_listbox.curselection()
        if selected_task_index:
            del self.tasks[selected_task_index[0]]
            self.update_tasks_listbox()
        else:
            messagebox.showwarning("You must select a task.")


    def update_tasks_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            self.task_listbox.insert(tk.END, task)



    def save_tasks(self):
        with open("TasksList.txt", "w") as file:
            for task in self.tasks:
                file.write(task + "\n")
        messagebox.showinfo("info", "Tasks saved successfully.")
    
    def load_tasks(self):
        try:
            with open("TasksList.txt", "r") as file:
                self.tasks = [line.strip() for line in file]
            self.update_tasks_listbox()
            messagebox.showinfo("info", "Tasks loaded successfully.")
        except FileNotFoundError:
            messagebox.showwarning("Warning", "No saved tasks found")


if __name__=="__main__":
    root= tk.Tk()
    root.geometry("600x600")
    root.resizable(False, False)
    app = TodoApp(root)
    root.mainloop()