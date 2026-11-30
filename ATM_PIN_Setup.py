import tkinter as tk


def create_atm_pin_interface():
    root = tk.Tk()
    root.title("ATM PIN Setup Interface")
    root.geometry("760x440")
    root.resizable(False, False)

    # Track which Entry currently has focus so keypad buttons can type into it
    active_entry = {"widget": None}

    def set_active_entry(entry_widget):
        active_entry["widget"] = entry_widget

    def append_digit(digit):
        target = active_entry["widget"]
        if target is not None:
            current = target.get()
            # Limit PIN fields to 4 digits; account number to 12 digits
            max_len = 12 if target == account_entry else 4
            if len(current) < max_len:
                target.insert(tk.END, digit)

    def clear_active_entry():
        target = active_entry["widget"]
        if target is not None:
            target.delete(0, tk.END)

    def backspace_active_entry():
        target = active_entry["widget"]
        if target is not None:
            current = target.get()
            if current:
                target.delete(len(current) - 1, tk.END)

    def update_status(message):
        status_text.config(state=tk.NORMAL)
        status_text.delete("1.0", tk.END)
        status_text.insert(tk.END, message)
        status_text.config(state=tk.DISABLED)

    def submit_pin_setup():
        account_num = account_entry.get().strip()
        pin = pin_entry.get().strip()
        confirm_pin = confirm_pin_entry.get().strip()

        if not account_num:
            update_status("Error: Please enter an account number.")
            return

        if not (pin.isdigit() and len(pin) == 4):
            update_status("Error: PIN must be a 4-digit number.")
            return

        if pin != confirm_pin:
            update_status("Error: PIN and Confirm PIN do not match.")
            return

        masked_account = (
            "*" * max(0, len(account_num) - 4) + account_num[-4:]
            if len(account_num) > 4
            else account_num
        )
        update_status(
            f"PIN Setup Successful!\n"
            f"Account: {masked_account}\n"
            f"PIN Length: {len(pin)} digits (hidden)\n"
            f"Status: Ready for ATM use."
        )

    # Top title banner using pack()
    title_label = tk.Label(
        root,
        text="ATM PIN Setup",
        font=("Segoe UI", 18, "bold"),
        pady=10,
    )
    title_label.pack(side=tk.TOP, fill=tk.X)

    # Main container holding the left form/status area and right keypad
    main_container = tk.Frame(root, padx=12, pady=6)
    main_container.pack(fill=tk.BOTH, expand=True)

    # --- Left Side: Account Details Frame (sunken border, place() inside) ---
    account_frame = tk.Frame(
        main_container,
        width=420,
        height=230,
        relief="sunken",
        bd=3,
    )
    account_frame.place(x=10, y=10)

    tk.Label(
        account_frame,
        text="Account & PIN Details",
        font=("Segoe UI", 11, "bold"),
    ).place(x=15, y=12)

    # Account Number
    tk.Label(account_frame, text="Account Number:", font=("Segoe UI", 10)).place(
        x=15, y=50
    )
    account_entry = tk.Entry(account_frame, font=("Segoe UI", 10), width=22)
    account_entry.place(x=155, y=50)
    account_entry.bind("<FocusIn>", lambda e: set_active_entry(account_entry))

    # New PIN (hidden with show="*")
    tk.Label(account_frame, text="New PIN (4 digits):", font=("Segoe UI", 10)).place(
        x=15, y=90
    )
    pin_entry = tk.Entry(
        account_frame, font=("Segoe UI", 10), width=22, show="*"
    )
    pin_entry.place(x=155, y=90)
    pin_entry.bind("<FocusIn>", lambda e: set_active_entry(pin_entry))

    # Confirm PIN (hidden with show="*")
    tk.Label(account_frame, text="Confirm PIN:", font=("Segoe UI", 10)).place(
        x=15, y=130
    )
    confirm_pin_entry = tk.Entry(
        account_frame, font=("Segoe UI", 10), width=22, show="*"
    )
    confirm_pin_entry.place(x=155, y=130)
    confirm_pin_entry.bind(
        "<FocusIn>", lambda e: set_active_entry(confirm_pin_entry)
    )

    # Submit Button positioned with place()
    submit_btn = tk.Button(
        account_frame,
        text="Save PIN",
        font=("Segoe UI", 10, "bold"),
        width=14,
        command=submit_pin_setup,
    )
    submit_btn.place(x=155, y=172)

    # --- Bottom-Left: Output / Status Text Frame ---
    output_frame = tk.Frame(
        main_container,
        width=420,
        height=115,
        relief="sunken",
        bd=2,
    )
    output_frame.place(x=10, y=250)

    tk.Label(
        output_frame, text="Activity Log / Status:", font=("Segoe UI", 9, "bold")
    ).place(x=10, y=6)

    status_text = tk.Text(
        output_frame,
        width=47,
        height=4,
        font=("Consolas", 9),
        state=tk.DISABLED,
        relief="flat",
    )
    status_text.place(x=10, y=28)

    # --- Right Side: Keypad Frame (raised border, grid() inside) ---
    keypad_outer_frame = tk.Frame(
        main_container,
        relief="raised",
        bd=4,
        padx=10,
        pady=10,
    )
    keypad_outer_frame.place(x=455, y=10)

    tk.Label(
        keypad_outer_frame,
        text="Numeric Keypad",
        font=("Segoe UI", 11, "bold"),
    ).grid(row=0, column=0, columnspan=3, pady=(0, 8))

    digits = [
        ("1", 1, 0), ("2", 1, 1), ("3", 1, 2),
        ("4", 2, 0), ("5", 2, 1), ("6", 2, 2),
        ("7", 3, 0), ("8", 3, 1), ("9", 3, 2),
    ]

    for label, r, c in digits:
        cell = tk.Frame(keypad_outer_frame, relief="raised", bd=2, padx=2, pady=2)
        cell.grid(row=r, column=c, padx=4, pady=4)
        btn = tk.Button(
            cell,
            text=label,
            font=("Segoe UI", 12, "bold"),
            width=5,
            height=2,
            command=lambda d=label: append_digit(d),
        )
        btn.pack()

    # Bottom row of keypad: Clear, 0, Backspace
    clear_cell = tk.Frame(keypad_outer_frame, relief="raised", bd=2, padx=2, pady=2)
    clear_cell.grid(row=4, column=0, padx=4, pady=4)
    tk.Button(
        clear_cell,
        text="CLR",
        font=("Segoe UI", 10, "bold"),
        width=6,
        height=2,
        command=clear_active_entry,
    ).pack()

    zero_cell = tk.Frame(keypad_outer_frame, relief="raised", bd=2, padx=2, pady=2)
    zero_cell.grid(row=4, column=1, padx=4, pady=4)
    tk.Button(
        zero_cell,
        text="0",
        font=("Segoe UI", 12, "bold"),
        width=5,
        height=2,
        command=lambda: append_digit("0"),
    ).pack()

    back_cell = tk.Frame(keypad_outer_frame, relief="raised", bd=2, padx=2, pady=2)
    back_cell.grid(row=4, column=2, padx=4, pady=4)
    tk.Button(
        back_cell,
        text="DEL",
        font=("Segoe UI", 10, "bold"),
        width=6,
        height=2,
        command=backspace_active_entry,
    ).pack()

    # Default focus to the PIN field
    pin_entry.focus_set()
    set_active_entry(pin_entry)

    root.mainloop()


if __name__ == "__main__":
    create_atm_pin_interface()