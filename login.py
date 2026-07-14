import tkinter as tk
from tkinter import messagebox
import subprocess

import os

print("Current directory:", os.getcwd())
import os

USER_FILE = os.path.join(
    os.path.dirname(__file__),
    "users.txt"
)


def register():
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if username == "" or password == "":
        messagebox.showerror("Error", "Enter username and password")
        return
    # Check if user exists
    try:
        with open(USER_FILE, "r") as f:
            for line in f:
                user, pwd = line.strip().split(",")

                if user == username:
                    messagebox.showerror(
                        "Error",
                        "Username already exists"
                    )
                    return
    except FileNotFoundError:
        pass

    with open(USER_FILE, "a") as f:
        f.write(f"{username},{password}\n")

    messagebox.showinfo(
        "Success",
        "Account created successfully!"
    )
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)


def login():
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    try:
        with open(USER_FILE, "r") as f:

            for line in f:
                user, pwd = line.strip().split(",")

                if user == username and pwd == password:

                    messagebox.showinfo(
                        "Success",
                        f"Welcome {username}"
                    )

                    root.destroy()

                    with open("current_user.txt", "w") as f:
                        f.write(username)

                    subprocess.Popen(
                ["python", os.path.join(
                    os.path.dirname(__file__),
                    "menu.py"
                ), username]
            )

                    return

    except FileNotFoundError:
        pass

    messagebox.showerror(
        "Login Failed",
        "Wrong username or password"
    )


root = tk.Tk()
root.title("Monopoly Login")
root.geometry("350x250")

tk.Label(
    root,
    text="Monopoly Login",
    font=("Arial", 16, "bold")
).pack(pady=10)

tk.Label(root, text="Username").pack()

username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Password").pack()

password_entry = tk.Entry(root, show="*")
password_entry.pack()
root.bind(
    "<Return>",
    lambda event: login()
)
tk.Button(
    root,
    text="Login",
    command=login
).pack(pady=5)

tk.Button(
    root,
    text="Register",
    command=register
).pack()
root.configure(bg="#f5f5dc")

root.mainloop()