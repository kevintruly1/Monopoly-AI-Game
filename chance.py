
import random
from tkinter import messagebox
from tkinter import simpledialog
import random
from tkinter import messagebox
from tkinter import simpledialog
from money_animation import animate_money

import tkinter as tk

def show_chance_message(current_player, ai_players, title, text):

    # Human player -> normal messagebox
    if not ai_players[current_player]:
        messagebox.showinfo(title, text)
        return

    # AI player -> auto popup
    popup = tk.Toplevel()
    popup.title(title)
    popup.geometry("340x170")
    popup.resizable(False, False)
    popup.attributes("-topmost", True)

    tk.Label(
        popup,
        text=text,
        font=("Arial", 11),
        wraplength=300,
        justify="center"
    ).pack(expand=True, fill="both", padx=15, pady=15)

    # Close after 2 seconds
    popup.after(2000, popup.destroy)
    
    
def chance_card(
    current_player,
    player_money,
    owned_properties,
    player_properties,
    property_markers,
    canvas,
    properties,
    ai_players,
    player_names,
    positions,
    player_positions
):

    cards = [
    ("🎤 Singing Contest Winner", "You won first place in a singing contest!", 150),
    ("💰 Tax Refund", "The government refunded your taxes.", 100),
    ("💵 Found Money", "You found cash lying on the street.", 50),
    ("🎁 Birthday Gift", "Your family gave you a birthday present.", 120),

    ("🚓 Speeding Ticket", "You were caught speeding.", -50),
    ("📱 Broken Phone", "Your phone screen cracked and needed repairs.", -80),

    ("💣 DESTROY_PROPERTY", "", 0),
    ("🛡️ Protection Shield", "Choose one of your properties to protect.", "SHIELD"),
    ("💸 Major Expense", "Unexpected expenses! Lose 40% of your money.", "PERCENT"),
    ("🚔 GO TO JAIL", "The police caught you! Go directly to Jail.", "JAIL")
    ]

    title, description, amount = random.choice(cards)
    
        # ----- Rare Double Rent card (5%) -----
    roll = random.randint(1, 100)

    if roll <= 5:

        show_chance_message(
            current_player,
            ai_players,
            "👑 Double Rent!",
            "You found the rare Double Rent Chance Card!\n\nChoose one of your properties to receive Double Rent."
        )

        return "DOUBLE_RENT"

    if title == "💣 DESTROY_PROPERTY":

        show_chance_message(
            current_player,
            ai_players,
            "🎲 Chance Card",
            "💣 Demolition Permit\n\nChoose one enemy property to destroy!"
        )

        return "DESTROY_PROPERTY"

    if amount == "SHIELD":

        show_chance_message(
    current_player,
    ai_players,
    title,
    description
)

        return "SHIELD"
    if amount == "JAIL":

        player_positions[current_player] = 10

        show_chance_message(
            current_player,
            ai_players,
            "🚔 GO TO JAIL",
            f"{player_names[current_player]}\n\n"
            "The police caught you!\n"
            "Go directly to Jail."
        )

        return "JAIL"
    if amount == "PERCENT":

        loss = int(player_money[current_player] * 0.40)

        player_money[current_player] -= loss
        x, y = positions[player_positions[current_player]]
        animate_money(canvas, x, y - 20, -loss)

        show_chance_message(
            current_player,
            ai_players,
            "🎲 Chance Card",
            f"{title}\n\n"
            f"{description}\n\n"
            f"{player_names[current_player]} lost ${loss}"
        )

        return

    player_money[current_player] += amount
    x, y = positions[player_positions[current_player]]
    animate_money(canvas, x, y - 20, amount)

    if amount > 0:
        show_chance_message(
            current_player,
            ai_players,
            "🎲 Chance Card",
            f"{title}\n\n"
            f"{description}\n\n"
            f"{player_names[current_player]} received ${amount}"
        )
    else:
        show_chance_message(
            current_player,
            ai_players,
            "🎲 Chance Card",
            f"{title}\n\n"
            f"{description}\n\n"
            f"{player_names[current_player]} paid ${abs(amount)}"
        )

    return None