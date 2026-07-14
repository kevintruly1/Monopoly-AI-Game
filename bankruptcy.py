from tkinter import messagebox
import tkinter.simpledialog as simpledialog
from board import property_blocks, DEFAULT_PROPERTY
from money_animation import animate_money

def force_sell_property(
    player,
    ai_players,
    player_money,
    owned_properties,
    player_properties,
    properties,
    property_markers,
    canvas,
    property_texts,
    property_levels,
    top_row,
    bottom_row,
    left_row,
    right_row,
    restore_normal_rent,
    refresh_all_rents,
    positions,
    player_positions
):

    player_props = []

    for pos, owner in owned_properties.items():
        if owner == player:
            player_props.append(pos)

    if not player_props:
        return False
    
    # -------------------------
    # AI auto sells
    # -------------------------
    if ai_players[player]:

        # sell the cheapest property
        choice = min(
            player_props,
            key=lambda p: properties[p][1]
        )

    else:

        choices = "\n".join(
            f"{pos}: {properties[pos][0]}"
            for pos in player_props
        )

        choice = simpledialog.askinteger(
            "Sell Property",
            f"Player {player+1} is bankrupt!\n\nChoose a property to sell:\n\n{choices}"
        )

    if choice in player_props:

        name, price = properties[choice]

        sell_price = price // 2

        player_money[player] += sell_price
        x, y = positions[player_positions[player]]
        animate_money(canvas, x, y - 20, sell_price)

        del owned_properties[choice]
        canvas.itemconfig(
    property_blocks[choice],
    fill=DEFAULT_PROPERTY
)
        
        property_levels.pop(choice, None)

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

        restore_normal_rent(
                canvas,
                property_texts,
                choice,
                name,
                price
            )

        if name in player_properties[player]:
            player_properties[player].remove(name)

        if choice in property_markers:
            canvas.delete(property_markers[choice])
            del property_markers[choice]

        if not ai_players[player]:
            messagebox.showinfo(
                "Property Sold",
                f"{name} sold for ${sell_price}"
            )

        return True

    return False