import tkinter as tk


def animate_money(canvas, x, y, amount):
    """
    Floating money animation.

    Positive = green
    Negative = red
    """

    try:
        if not canvas.winfo_exists():
            return
    except tk.TclError:
        return

    if amount >= 0:
        text = f"+${amount}"
        color = "green"
    else:
        text = f"-${abs(amount)}"
        color = "red"

    try:
        money = canvas.create_text(
            x,
            y,
            text=text,
            fill=color,
            font=("Arial", 16, "bold")
        )
    except tk.TclError:
        return

    def move(step=0):

        try:
            if not canvas.winfo_exists():
                return
        except tk.TclError:
            return

        if step > 25:
            try:
                canvas.delete(money)
            except tk.TclError:
                pass
            return

        try:
            canvas.move(money, 0, -2)

            if step > 15:
                canvas.itemconfig(money, fill="gray")

            canvas.after(35, lambda: move(step + 1))

        except tk.TclError:
            return

    move()