
import tkinter as tk
from password_checker import check_password_strength


# Show or hide password
def toggle_password():
    if show_password.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")


# Check password strength
def check_password():

    password = password_entry.get()

    if not password:
        result_label.config(
            text="Please enter a password!",
            fg="orange"
        )
        suggestion_label.config(text="")
        strength_bar.config(bg="#334155", width=0)
        return

    strength, suggestions, score = check_password_strength(password)

    # Calculate score from the number of suggestions
    # Update strength result
    if strength == "Strong":
        color = "#22C55E"
    elif strength == "Medium":
        color = "#EAB308"
    else:
        color = "#EF4444"

    result_label.config(
        text=f"Password Strength: {strength.upper()}",
        fg=color
    )

    # Update strength meter
    bar_width = score * 50
    strength_bar.config(
        width=bar_width,
        bg=color
    )

    # Display suggestions
    if suggestions:
        suggestion_text = "\n".join(
            "• " + item for item in suggestions
        )
        suggestion_label.config(
            text="Suggestions:\n" + suggestion_text
        )
    else:
        suggestion_label.config(
            text="Excellent! All five conditions are satisfied."
        )


# Clear password and results
def clear_fields():

    password_entry.delete(0, tk.END)

    result_label.config(
        text="Password strength will appear here.",
        fg="white"
    )

    suggestion_label.config(text="")

    strength_bar.config(
        width=0,
        bg="#334155"
    )

    show_password.set(False)
    password_entry.config(show="*")


# Create main window
root = tk.Tk()

root.title("Password Strength Checker")
root.geometry("520x520")
root.configure(bg="#172554")
root.resizable(False, False)


# Heading
heading = tk.Label(
    root,
    text="Password Strength Checker",
    font=("Arial", 20, "bold"),
    bg="#172554",
    fg="white"
)
heading.pack(pady=25)


# Password label
password_label = tk.Label(
    root,
    text="Enter your password:",
    font=("Arial", 12),
    bg="#172554",
    fg="white"
)
password_label.pack(pady=8)


# Password entry
password_entry = tk.Entry(
    root,
    width=30,
    font=("Arial", 14),
    show="*"
)
password_entry.pack(pady=8)


# Show/Hide password option
show_password = tk.BooleanVar(value=False)

show_button = tk.Checkbutton(
    root,
    text="Show Password",
    variable=show_password,
    command=toggle_password,
    bg="#172554",
    fg="white",
    selectcolor="#172554",
    activebackground="#172554",
    activeforeground="white"
)
show_button.pack(pady=5)


# Check password button
check_button = tk.Button(
    root,
    text="Check Password",
    font=("Arial", 11, "bold"),
    bg="#2563EB",
    fg="white",
    command=check_password
)
check_button.pack(pady=12)


# Strength result
result_label = tk.Label(
    root,
    text="Password strength will appear here.",
    font=("Arial", 12, "bold"),
    bg="#172554",
    fg="white"
)
result_label.pack(pady=10)


# Strength meter background
meter_background = tk.Frame(
    root,
    width=250,
    height=15,
    bg="#334155"
)
meter_background.pack(pady=8)
meter_background.pack_propagate(False)


# Strength meter bar
strength_bar = tk.Frame(
    meter_background,
    width=0,
    height=15,
    bg="#334155"
)
strength_bar.place(x=0, y=0)


# Suggestions
suggestion_label = tk.Label(
    root,
    text="",
    font=("Arial", 10),
    bg="#172554",
    fg="white",
    justify="left"
)
suggestion_label.pack(pady=12)


# Clear button
clear_button = tk.Button(
    root,
    text="Clear",
    font=("Arial", 11, "bold"),
    bg="#475569",
    fg="white",
    command=clear_fields
)
clear_button.pack(pady=10)


# Start application
root.mainloop()
