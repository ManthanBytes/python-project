class Window:
    def __init__(self, master):
        self.master = master
        self.master.title("To-Do List Application")
        self.tasks = []
        self.setup_layout()

    def setup_layout(self):
        self.task_input = Entry(self.master, width=40)
        self.task_input.pack(pady=10)

        self.add_task_button = Button(self.master, text="Add Task", command=self.add_task)
        self.add_task_button.pack(pady=5)

        self.task_listbox = Listbox(self.master, width=50, height=10)
        self.task_listbox.pack(pady=10)

    def add_task(self):
        task_title = self.task_input.get()
        if task_title:
            self.tasks.append(task_title)
            self.update_task_list()
            self.task_input.delete(0, END)

    def update_task_list(self):
        self.task_listbox.delete(0, END)
        for task in self.tasks:
            self.task_listbox.insert(END, task)