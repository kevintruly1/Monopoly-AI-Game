from tkinter import messagebox
from property_bonus import refresh_all_rents
from money_animation import animate_money

MAX_LEVEL = 3

# Upgrade costs
UPGRADE_COST = {
    0: 1.5,
    1: 2.0,
    2: 2.5
}

LEVEL_NAMES = {
    0: "Level 0",
    1: "Level 1",
    2: "Level 2",
    3: "Level 3"
}

def handle_property_upgrade(
    current_player,
    position,
    properties,
    owned_properties,
    property_levels,
    player_money,
    property_texts,
    canvas,
    top_row,
    bottom_row,
    left_row,
    right_row,
    player_names,
    update_money_display,
    ai_players,
    positions    
):

    # Must own the property
    if owned_properties.get(position) != current_player:
        return

    current_level = property_levels.get(position, 0)

    if current_level >= MAX_LEVEL:
        return

    name, base_price = properties[position]

    next_level = current_level + 1

    upgrade_cost = int(
        base_price * UPGRADE_COST[current_level]
    )

    # AI
    if ai_players[current_player]:

        if player_money[current_player] < upgrade_cost:
            return

        buy = True

    else:

        buy = messagebox.askyesno(
            "Upgrade Property",
            f"{name}\n\n"
            f"Current Level : {current_level}\n"
            f"Upgrade To    : {next_level}\n\n"
            f"Upgrade Cost : ${upgrade_cost}\n\n"
            "Upgrade this property?"
        )

    if not buy:
        return

    if player_money[current_player] < upgrade_cost:

        if not ai_players[current_player]:
            messagebox.showinfo(
                "Not Enough Money",
                "You don't have enough money."
            )
        return

    player_money[current_player] -= upgrade_cost
    x, y = positions[position]
    animate_money(canvas, x, y - 20, -upgrade_cost)

    property_levels[position] = next_level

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

    update_money_display()

    if not ai_players[current_player]:
        messagebox.showinfo(
            "Property Upgraded",
            f"{name}\n\n"
            f"is now Level {next_level}!"
        )