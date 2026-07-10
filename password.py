import re
import tkinter as tk


# Function to Check Password Strength
def check_password_strength():

    password = password_entry.get()

    # Password Rules Check
    length_ok = len(password) >= 8
    digit_ok = re.search(r"\d", password) is not None
    uppercase_ok = re.search(r"[A-Z]", password) is not None
    lowercase_ok = re.search(r"[a-z]", password) is not None
    special_ok = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is not None

    # Store Results
    checks = {
        "Length (minimum 8 characters)": length_ok,
        "Contains a digit": digit_ok,
        "Contains uppercase letter": uppercase_ok,
        "Contains lowercase letter": lowercase_ok,
        "Contains special character": special_ok
    }

    # Score Calculation
    score = sum(checks.values())

    # Result Text
    result_text = "===== PASSWORD ANALYSIS =====\n\n"

    for rule, status in checks.items():
        result_text += f"{rule}: {'Passed' if status else 'Failed'}\n"

    result_text += "\n===== PASSWORD STRENGTH =====\n\n"

    if score == 5:
        result_text += "Strong Password"
    elif score >= 3:
        result_text += "Medium Password"
    else:
        result_text += "Weak Password"

    # Show Result
    result_label.config(text=result_text)


# Main Window
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("520x470")
root.config(bg="black")


# Heading
heading = tk.Label(
    root,
    text="Password Strength Checker",
    font=("Arial", 20, "bold"),
    bg="black",
    fg="cyan"
)
heading.pack(pady=20)


# Password Label
password_label = tk.Label(
    root,
    text="Enter Password",
    font=("Arial", 13),
    bg="black",
    fg="white"
)
password_label.pack()


# Password Entry
password_entry = tk.Entry(
    root,
    show="*",
    width=35,
    font=("Arial", 13),
    bg="gray20",
    fg="white",
    insertbackground="white"
)
password_entry.pack(pady=12, ipady=5)


# Check Button
check_button = tk.Button(
    root,
    text="Check Strength",
    font=("Arial", 12, "bold"),
    bg="cyan",
    fg="black",
    padx=10,
    pady=5,
    command=check_password_strength
)
check_button.pack(pady=10)


# Result Label
result_label = tk.Label(
    root,
    text="",
    font=("Consolas", 11),
    bg="black",
    fg="lightgreen",
    justify="left"
)
result_label.pack(pady=20)


# Run App
root.mainloop()