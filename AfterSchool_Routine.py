import tkinter as tk
from tkinter import messagebox


def create_routine_checker():
    root = tk.Tk()
    root.title("After-School Routine Checker")
    root.geometry("560x460")
    root.resizable(False, False)

    routine_tasks = []
    current_index = {"value": 0}

    # --- Event Handlers ---
    def on_key_release(event):
        typed_text = task_entry.get()
        if typed_text:
            last_char = typed_text[-1]
        elif len(event.char) == 1 and event.char.isprintable():
            last_char = event.char
        else:
            last_char = "None"
        last_char_var.set(f"Last character typed: {last_char}")

    def on_routine_click(event):
        click_status_var.set(
            f"Routine area clicked at ({event.x}, {event.y})!"
        )

    def add_task(event=None):
        task = task_entry.get().strip()
        if not task:
            messagebox.showwarning(
                "Missing Task",
                "Please enter an after-school task before adding it to your routine.",
            )
            task_entry.focus_set()
            return

        routine_tasks.append(task)
        task_entry.delete(0, tk.END)
        last_char_var.set("Last character typed: None")
        refresh_routine_list()
        if len(routine_tasks) == 1:
            current_index["value"] = 0
            update_next_task_display()

    def next_task():
        if not routine_tasks:
            messagebox.showwarning(
                "Empty Routine",
                "No tasks in your routine yet. Enter a task first!",
            )
            task_entry.focus_set()
            return

        current_index["value"] = (current_index["value"] + 1) % len(
            routine_tasks
        )
        update_next_task_display()

    def update_next_task_display():
        if not routine_tasks:
            next_task_var.set("Next Task: None (add a task to start)")
            return
        idx = current_index["value"] % len(routine_tasks)
        next_task_var.set(f"Next Task ({idx + 1}/{len(routine_tasks)}): {routine_tasks[idx]}")

    def refresh_routine_list():
        routine_listbox.delete(0, tk.END)
        for i, item in enumerate(routine_tasks, start=1):
            routine_listbox.insert(tk.END, f"{i}. {item}")

    # --- UI Layout ---
    title_label = tk.Label(
        root,
        text="After-School Routine Checker",
        font=("Segoe UI", 16, "bold"),
        pady=10,
    )
    title_label.pack()

    # Task Input Section
    input_frame = tk.Frame(root, padx=16, pady=6)
    input_frame.pack(fill=tk.X)

    tk.Label(input_frame, text="Enter Task:", font=("Segoe UI", 10, "bold")).pack(
        side=tk.LEFT
    )

    task_entry = tk.Entry(input_frame, font=("Segoe UI", 11), width=28)
    task_entry.pack(side=tk.LEFT, padx=(8, 8))
    task_entry.bind("<KeyRelease>", on_key_release)
    task_entry.bind("<Return>", add_task)
    task_entry.focus_set()

    add_btn = tk.Button(
        input_frame,
        text="Add Task",
        font=("Segoe UI", 10, "bold"),
        command=add_task,
    )
    add_btn.pack(side=tk.LEFT)

    # Live Event Feedback Labels
    feedback_frame = tk.Frame(root, padx=16, pady=4)
    feedback_frame.pack(fill=tk.X)

    last_char_var = tk.StringVar(value="Last character typed: None")
    tk.Label(
        feedback_frame,
        textvariable=last_char_var,
        font=("Segoe UI", 10),
        fg="#1f4e79",
    ).pack(anchor="w")

    click_status_var = tk.StringVar(
        value="Click inside the routine box below to test mouse click events."
    )
    tk.Label(
        feedback_frame,
        textvariable=click_status_var,
        font=("Segoe UI", 10),
        fg="#2e6b3e",
    ).pack(anchor="w", pady=(2, 0))

    # Routine Area (responds to mouse clicks)
    routine_frame = tk.LabelFrame(
        root,
        text="Your After-School Routine (Click Area)",
        font=("Segoe UI", 10, "bold"),
        padx=10,
        pady=8,
    )
    routine_frame.pack(fill=tk.BOTH, expand=True, padx=16, pady=8)
    routine_frame.bind("<Button-1>", on_routine_click)

    routine_listbox = tk.Listbox(
        routine_frame,
        font=("Segoe UI", 11),
        height=7,
        selectmode=tk.SINGLE,
    )
    routine_listbox.pack(fill=tk.BOTH, expand=True)
    routine_listbox.bind("<Button-1>", on_routine_click)

    # Next Task Controls
    bottom_frame = tk.Frame(root, padx=16, pady=10)
    bottom_frame.pack(fill=tk.X)

    next_task_var = tk.StringVar(
        value="Next Task: None (add a task to start)"
    )
    tk.Label(
        bottom_frame,
        textvariable=next_task_var,
        font=("Segoe UI", 11, "bold"),
    ).pack(anchor="w", pady=(0, 8))

    next_btn = tk.Button(
        bottom_frame,
        text="Next Task",
        font=("Segoe UI", 10, "bold"),
        width=14,
        command=next_task,
    )
    next_btn.pack(anchor="w")

    root.mainloop()


if __name__ == "__main__":
    create_routine_checker()