import tkinter as tk


class ChancePanel:

    def __init__(self, parent):

        self.frame = tk.LabelFrame(
            parent,
            text="🎲 CHANCE CARDS",
            font=("Arial", 13, "bold"),
            padx=10,
            pady=8,
            bg="#FFFDF5",
            bd=3
        )

        self.frame.pack(fill="x", padx=10, pady=10)

        tk.Label(
            self.frame,
            text="Click below to view all Chance cards.",
            bg="#FFFDF5",
            fg="gray30",
            font=("Arial", 10, "italic")
        ).pack(pady=(0, 8))

        tk.Button(
            self.frame,
            text="📜 View Chance Cards",
            font=("Arial", 10, "bold"),
            command=self.show_cards
        ).pack(pady=5)

    def show_cards(self):

        chances = [
            ("🎤 Singing Contest", "+$150"),
            ("💰 Tax Refund", "+$100"),
            ("💵 Found Money", "+$50"),
            ("🎁 Birthday Gift", "+$120"),

            ("🚓 Speeding Ticket", "-$50"),
            ("📱 Broken Phone", "-$80"),
            ("💸 Major Expense", "-40% Money"),

            ("💣 Destroy Property", "Destroy enemy property"),
            ("🛡️ Shield Property", "Protect one property"),

            ("⭐ Double Rent", "8%"),
            ("🚔 Go To Jail", "5%"),
        ]

        window = tk.Toplevel(self.frame)
        window.title("Chance Cards")
        window.geometry("430x500")
        window.resizable(False, False)

        tk.Label(
            window,
            text="🎲 ALL CHANCE CARDS",
            font=("Arial", 15, "bold")
        ).pack(pady=10)

        for title, effect in chances:

            row = tk.Frame(window)
            row.pack(fill="x", padx=10, pady=2)

            if "+" in effect:
                color = "green"
            elif "-" in effect:
                color = "red"
            elif "%" in effect:
                color = "#C27C00"
            else:
                color = "#6A0DAD"

            tk.Label(
                row,
                text=title,
                width=24,
                anchor="w",
                font=("Arial", 10)
            ).pack(side="left")

            tk.Label(
                row,
                text=effect,
                fg=color,
                font=("Arial", 10, "bold")
            ).pack(side="right")


def create_chance_panel(parent):
    return ChancePanel(parent)