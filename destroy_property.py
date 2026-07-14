import tkinter as tk
import awards
from tkinter import messagebox
from paint_utils import paint_property
from property_bonus import refresh_all_rents, calculate_rent
from property_display import restore_property_price

def destroy_property(
    position,
    owner,
    owned_properties,
    player_properties,
    properties,
    property_markers,
    property_texts,
    canvas,
    property_blocks,
    property_levels,
    property_shields,
    shield_markers,
    top_row,
    bottom_row,
    left_row,
    right_row,
    restore_normal_rent,
    award_marker=None,
    show_popup=True
):
    """
    Destroy a property.
    Returns True if destroyed.
    Returns False if shield blocked it.
    """

    # -------------------------
    # Shield check
    # -------------------------
    if position in property_shields:

        del property_shields[position]

        if position in shield_markers:
            canvas.delete(shield_markers[position])
            del shield_markers[position]

        messagebox.showinfo(
            "Shield Activated",
            "Property was protected!"
        )

        return False

    # -------------------------
    # Remove ownership
    # -------------------------
    if position in owned_properties:
        del owned_properties[position]

    if position in property_levels:
        del property_levels[position]

    name, price = properties[position]

    if name in player_properties[owner]:
        player_properties[owner].remove(name)

    # -------------------------
    # Remove owner marker
    # -------------------------
    if position in property_markers:
        canvas.delete(property_markers[position])
        del property_markers[position]

    # -------------------------
    # Remove Double Rent Award
    # -------------------------
    if position == awards.double_rent_property:

        awards.double_rent_property = None

        if award_marker:
            canvas.delete(award_marker)

    # -------------------------
    # Refresh rents
    # -------------------------
    refresh_all_rents(
        owned_properties,
        property_levels,
        properties,
        property_texts,
        canvas,
        top_row,
        bottom_row,
        left_row,
        right_row
    )

    rent = calculate_rent(
        position,
        owner,
        price,
        properties,
        owned_properties,
        property_levels,
        top_row,
        bottom_row,
        left_row,
        right_row
    )

    restore_property_price(
    canvas,
    property_texts,
    position,
    name,
    price
)
    paint_property(
    position,
    canvas,
    property_blocks,
    owned_properties
)

    if show_popup:

        messagebox.showinfo(
            "Property Destroyed",
            f"{name} belonging to Player {owner+1} was destroyed!"
        )

    return True
# choose who you want to destroy
def choose_property_to_destroy(
    current_player,
    ai_players,
    owned_properties,
    player_properties,
    properties,
    property_markers,
    property_texts,
    canvas,
    property_blocks,
    property_levels,
    property_shields,
    shield_markers,
    top_row,
    bottom_row,
    left_row,
    right_row,
    restore_normal_rent,
    award_marker=None
):

    enemy_properties = []

    for position, owner in owned_properties.items():

        if owner != current_player:

            name, price = properties[position]

            enemy_properties.append(
                (position, owner, name, price)
            )

    if not enemy_properties:
        messagebox.showinfo(
            "Destroy Property",
            "No enemy properties available."
        )
        return
    
    # -------------------------
    # AI chooses automatically
    # -------------------------
    if ai_players[current_player]:

        # Simple AI:
        # destroy the most expensive enemy property
        target = max(enemy_properties, key=lambda x: x[3])

        position, owner, name, price = target

        destroy_property(
            position,
            owner,
            owned_properties,
            player_properties,
            properties,
            property_markers,
            property_texts,
            canvas,
            property_blocks,
            property_levels,
            property_shields,
            shield_markers,
            top_row,
            bottom_row,
            left_row,
            right_row,
            restore_normal_rent,
            award_marker,
            show_popup=False
        )

        return

    window = tk.Toplevel()
    window.title("Choose Property To Destroy")
    window.geometry("350x400")

    tk.Label(
        window,
        text="Select a property to destroy",
        font=("Arial", 12, "bold")
    ).pack(pady=10)

    for position, owner, name, price in enemy_properties:

        tk.Button(
            window,
            text=f"{name} (Player {owner+1})",
            width=30,
            command=lambda p=position,
                           o=owner,
                           n=name,
                           pr=price:
                destroy_selected(
                    p,
                    o,
                    owned_properties,
                    player_properties,
                    properties,
                    property_markers,
                    property_texts,
                    canvas,
                    property_blocks,
                    property_levels,
                    property_shields,
                    shield_markers,
                    top_row,
                    bottom_row,
                    left_row,
                    right_row,
                    restore_normal_rent,
                    award_marker,
                    window
                )
        ).pack(pady=3)
def destroy_selected(
    position,
    owner,
    owned_properties,
    player_properties,
    properties,
    property_markers,
    property_texts,
    canvas,
    property_blocks,
    property_levels,
    property_shields,
    shield_markers,
    top_row,
    bottom_row,
    left_row,
    right_row,
    restore_normal_rent,
    award_marker,
    window
):

    destroy_property(
    position,
    owner,
    owned_properties,
    player_properties,
    properties,
    property_markers,
    property_texts,
    canvas,
    property_blocks, 
    property_levels,
    property_shields,
    shield_markers,
    top_row,
    bottom_row,
    left_row,
    right_row,
    restore_normal_rent,
    award_marker
)

    window.destroy()