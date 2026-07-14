import tkinter as tk

import world_events

event_frame = None
event_title = None
event_description = None
progress = None

MAX_TURNS = 10


def create_event_display(root):
    global event_frame
    global event_title
    global event_description
    global progress

    event_frame = tk.LabelFrame(
    root,
    text="🌍 WORLD EVENT",
    font=("Arial", 13, "bold"),
    bg="#FFF9D9",
    padx=12,
    pady=10,
    bd=3
)


    event_title = tk.Label(
    event_frame,
    text="",
    font=("Arial", 14, "bold"),
    bg="#FFF9D9",
    fg="#C0392B"
)

    event_title.pack(pady=(0,6))

    event_description = tk.Label(
    event_frame,
    text="",
    font=("Arial", 11),
    bg="#FFF9D9",
    justify="left",
    anchor="w",
    wraplength=260
)

    event_description.pack(pady=(0,8))

    progress = tk.Canvas(
    event_frame,
    width=220,
    height=18,
    bg="white",
    highlightthickness=1,
    highlightbackground="gray"
)

    progress.pack(pady=5)

    event_frame.pack_forget()
def show_event(event, turns_left):

    global event_frame

    if event_frame is None:
        return

    try:
        if not event_frame.winfo_exists():
            return

        event_frame.pack()

        event_title.config(
            text=f"🌍 {event['name']}"
        )

        event_description.config(
            text=world_events.get_event_description()
        )

        update_progress(turns_left)

    except tk.TclError:
        pass


def update_progress(turns_left):

    global progress

    if progress is None:
        return

    try:
        if not progress.winfo_exists():
            return

        progress.delete("all")

        percent = turns_left / MAX_TURNS

        width = 220 * percent

        if percent > 0.6:
            color = "#2ECC71"      # green
        elif percent > 0.3:
            color = "#F1C40F"      # yellow
        else:
            color = "#E74C3C"      # red

        progress.create_rectangle(
            0,
            0,
            width,
            18,
            fill=color,
            outline=""
        )

        progress.create_text(
            110,
            9,
            text=f"⏳ {turns_left} Turns Remaining",
            font=("Arial", 9, "bold")
        )

    except tk.TclError:
        pass

def hide_event():
    global event_frame

    if event_frame is None:
        return

    try:
        if event_frame.winfo_exists():
            event_frame.pack_forget()
    except tk.TclError:
        pass