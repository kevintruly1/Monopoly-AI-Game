# endgame.py

import tkinter as tk
import os
import sys


def restart_game(window):
    window.destroy()

    python = sys.executable
    os.execl(python, python, *sys.argv)


def show_endgame_screen(
    root,
    winner,
    player_names,
    player_money,
    player_properties,
    player_turns,
    rent_collected,
    highest_rent,
    upgrades_bought,
    awards_won
):

    end = tk.Toplevel(root)
    end.title("Game Over")
    end.geometry("420x520")
    end.grab_set()

    tk.Label(
        end,
        text="🏆 WINNER 🏆",
        font=("Arial", 22, "bold"),
        fg="gold"
    ).pack(pady=10)

    tk.Label(
        end,
        text=player_names[winner],
        font=("Arial", 18, "bold")
    ).pack()

    stats = f"""
💰 Money
${player_money[winner]}

🏠 Properties
{len(player_properties[winner])}

🎲 Turns
{player_turns[winner]}

💵 Rent Collected
${rent_collected[winner]}

📈 Highest Rent
${highest_rent[winner]}

⭐ Upgrades
{upgrades_bought[winner]}

🎁 Awards Won
{awards_won[winner]}
"""

    tk.Label(
        end,
        text=stats,
        justify="left",
        font=("Arial", 13)
    ).pack(pady=15)

    button_frame = tk.Frame(end)
    button_frame.pack(pady=15)

    tk.Button(
        button_frame,
        text="🔄 Play Again",
        width=15,
        command=lambda: restart_game(end)
    ).pack(side="left", padx=5)

    tk.Button(
        button_frame,
        text="❌ Exit",
        width=15,
        command=root.destroy
    ).pack(side="left", padx=5)