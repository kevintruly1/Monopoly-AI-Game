import tkinter as tk
import subprocess
import sys
import os

BASE_DIR = os.path.dirname(__file__)
print("BASE_DIR =", BASE_DIR)
if len(sys.argv) > 1:
    username = sys.argv[1]
else:
    username = "Guest"

root = tk.Tk()
root.title("Monopoly")
root.geometry("700x500")
root.configure(bg="#f5f5dc")

# Monopoly Logo
canvas = tk.Canvas(
    root,
    width=700,
    height=110,
    bg="#f5f5dc",
    highlightthickness=0
)
canvas.pack()

canvas.create_rectangle(
    150, 40,
    550, 110,
    fill="red",
    outline="black",
    width=3
)

canvas.create_text(
    350,
    75,
    text="MONOPOLY",
    font=("Arial", 32, "bold"),
    fill="white"
)
welcome = tk.Label(
    root,
    text="Welcome Back!",
    font=("Arial", 16, "bold"),
    bg="#f5f5dc"
)
welcome.pack(pady=10)
#profile
tk.Label(
    root,
    text=f"👤 {username}",
    font=("Arial", 14, "bold"),
    bg="#f5f5dc"
).pack()
# Menu Frame
menu_frame = tk.Frame(
    root,
    bg="white",
    bd=5,
    relief="groove"
)
menu_frame.pack(pady=20)

# Functions
def multiplayer():
    path = os.path.join(BASE_DIR, "main.py")

    print("Trying to open:", path)

    root.destroy()

    subprocess.Popen([
        sys.executable,
        path,
        username
    ])

def ai_mode():
    root.destroy()

    subprocess.Popen([
        "python",
        os.path.join(BASE_DIR, "ai_mode.py"),
        username
    ])

def leaderboard():
    subprocess.Popen([
        "python",
        os.path.join(BASE_DIR, "leaderboard.py")
    ])

# Buttons
tk.Button(
    menu_frame,
    text="🎮 Multiplayer",
    font=("Arial", 16, "bold"),
    width=20,
    command=multiplayer
).pack(pady=10)

tk.Button(
    menu_frame,
    text="🤖 Play vs AI",
    font=("Arial", 16, "bold"),
    width=20,
    command=ai_mode
).pack(pady=10)

tk.Button(
    menu_frame,
    text="🏆 Leaderboard",
    font=("Arial", 16, "bold"),
    width=20,
    command=leaderboard
).pack(pady=10)

tk.Button(
    menu_frame,
    text="Exit",
    bg="#cc4444",
    fg="white",
    font=("Arial", 16, "bold"),
    width=20,
    padx=10,
    pady=8,
    command=root.destroy
).pack(pady=10)
tk.Label(
    root,
    text="Monopoly v1.0",
    bg="#f5f5dc",
    fg="gray"
).pack(side="bottom", pady=5)
root.update_idletasks()

width = 700
height = 500

x = (root.winfo_screenwidth() // 2) - (width // 2)
y = (root.winfo_screenheight() // 2) - (height // 2)

root.geometry(f"{width}x{height}+{x}+{y}")
root.mainloop()