import tkinter as tk
from tkinter import messagebox

def choose_property_to_shield(
    current_player,
    owned_properties,
    properties,
    property_shields
):

    player_props = []

    for pos, owner in owned_properties.items():
        if owner == current_player:
            name, price = properties[pos]
            player_props.append((pos, name))

    if not player_props:
        messagebox.showinfo(
            "Shield",
            "You do not own any properties."
        )
        return None

    window = tk.Toplevel()
    window.title("Choose Property To Shield")

    window.selected_property = None

    for pos, name in player_props:

        tk.Button(
            window,
            text=name,
            command=lambda p=pos:
                shield_property(
                    p,
                    property_shields,
                    window
                )
        ).pack(pady=3)

    window.grab_set()
    window.wait_window()

    return window.selected_property


def shield_property(
    position,
    property_shields,
    window
):

    property_shields[position] = True

    window.selected_property = position

    messagebox.showinfo(
        "Shield",
        "Property protected from one destroy attack!"
    )

    window.destroy()