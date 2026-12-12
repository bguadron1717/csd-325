# Name: Brian Guadron
# Date: 12/10/2026
# Assignment Number - Module 10.2 Assignment
#
# Purpose - The purpose is to develop a Python To-DO list program using Tkinter. It allows the user to add task, view their task, and delete their
# task by right-clicking on the item. The program also uses a file menu to exit the To-Do list and close the application
#
# Resource: I used the Python Tkinter Widgets, Python Tkinter By Example, Create a GUI Using Tkinter and Python,
# Python Tkinter menu example - Create menu options posts, Geeksforgeeks links to complete the assignment.
# Geeksforgeeks url : https://www.geeksforgeeks.org/python/python-tkinter-menubutton-widget/
# stackoverflow url: https://stackoverflow.com/questions/30668425/tkinter-right-click-popup-unresponsive-on-osx
#
#

import tkinter as tk
import tkinter.messagebox as msg


class Todo(tk. Tk):
    def __init__(self, tasks=None):
        super().__init__()

        if not tasks:
            self.tasks = []
        else:
            self.tasks = tasks

        self.tasks_canvas = tk.Canvas(self)
        self.tasks_frame = tk.Frame(self.tasks_canvas)
        self.text_frame = tk.Frame(self)

        self.scrollbar = tk.Scrollbar(
            self.tasks_canvas,
            orient="vertical",
            command=self.tasks_canvas.yview
        )

        self.tasks_canvas.configure(yscrollcommand=self.scrollbar.set)

        # Updated the name of the To-Do app with my lastname
        self.title("Guadron-ToDo")
        self.geometry("300x400")

        # Creating the file menu button
        todo_menu = tk.Menubutton(self, text="File")

        # Displaying the file button at the top left
        todo_menu.pack(side=tk.TOP, anchor=tk.W)

        # Creating the file menu and adding the exit option
        file_menu = tk.Menu(todo_menu, tearoff=0)
        file_menu.add_command(label="Exit", command=self.quit)

        # Connecting the menu to the file button
        todo_menu.config(menu=file_menu)

        self.task_create = tk.Text(
            self.text_frame,
            height = 3,
            bg = "white",
            fg = "black"
        )

        self.tasks_canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=1)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.canvas_frame = self.tasks_canvas.create_window(
            (0,0),
            window=self.tasks_frame,
            anchor="n"
        )

        self.task_create.pack(side=tk.BOTTOM, fill=tk.X)
        self.text_frame.pack(side=tk.BOTTOM, fill=tk.X)
        self.task_create.focus_set()

        # Adding the instructions in the label on how to delete a task.
        todo1 = tk.Label(
            self.tasks_frame,
            text="--- Add Items Here --- \n ** Right Click to Delete an Item **",
            bg = "#8f0fba",
            fg = "white",
            pady = 10
        )

        # Updating the delete a task to be right mouse click for mac which uses Button-2 instead of Button-3
        todo1.bind("<Button-2>", self.remove_task)

        self.tasks.append(todo1)

        for task in self.tasks:
            task.pack(side=tk.TOP, fill=tk.X)

        self.bind("<Return>", self.add_task)
        self.bind("<Configure>", self.on_frame_configure)
        self.bind_all("<MouseWheel>", self.mouse_scroll)
        self.bind_all("<Button-4>", self.mouse_scroll)
        self.bind_all("<Button-5>", self.mouse_scroll)
        self.tasks_canvas.bind("<Configure>", self.task_width)

        # updating the color of the menu items from light grey and grey to purple and yellow
        self.colour_schemes = [
            {"bg": "#8f0fba", "fg": "white"},
            {"bg": "#e0c124", "fg": "black"}
        ]

    def add_task(self, event=None):
        task_text = self.task_create.get(1.0,tk.END).strip()

        if len(task_text) > 0:
            new_task = tk.Label(
                self.tasks_frame,
                text=task_text,
                pady=10
            )

            self.set_task_colour(len(self.tasks), new_task)

            # Updating the delete a task to be right mouse click for mac which uses Button-2 instead of Button-3
            new_task.bind("<Button-2>", self.remove_task)
            new_task.pack(side=tk.TOP, fill=tk.X)

            self.tasks.append(new_task)

            self.task_create.delete( 1.0, tk.END)

    def remove_task(self, event):
        task = event.widget

        if msg.askyesno(
            "Really Delete?",
            "Delete " + task.cget("text") + "?"
        ):
            self.tasks.remove(event.widget)
            event.widget.destroy()
            self.recolour_tasks()

    def recolour_tasks(self):
        for index, task in enumerate(self.tasks):
            self.set_task_colour(index, task)

    def set_task_colour(self, position, task):
        _, task_style_choice = divmod(position, 2)

        my_scheme_choice = self.colour_schemes[task_style_choice]

        task.configure(bg=my_scheme_choice["bg"])
        task.configure(fg=my_scheme_choice["fg"])

    def on_frame_configure(self, event=None):
        self.tasks_canvas.configure(
            scrollregion=self.tasks_canvas.bbox("all")
        )

    def task_width(self, event):
        canvas_width = event.width

        self.tasks_canvas.itemconfig(
            self.canvas_frame,
            width=canvas_width
        )

    def mouse_scroll(self, event):
        if event.delta:
            self.tasks_canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )
        else:
            if event.num ==  5:
                move = 1
            else:
                move = 1

            self.tasks_canvas.yview_scroll(move, "units")


if __name__ == "__main__":
    todo = Todo()
    todo.mainloop()
