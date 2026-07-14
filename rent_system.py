from tkinter import messagebox
from board import property_blocks
from paint_utils import OWNER_COLORS
from numpy import double
from property_bonus import calculate_rent, refresh_all_rents

def handle_rent(
    current_player,
    new_pos,
    owned_properties,
    properties,
    property_levels,
    top_row,
    bottom_row,
    left_row,
    right_row,
    player_money,
    player_properties,
    property_markers,
    property_texts,
    canvas,
    player_names,
    awards,
    ai_players,
    ai_buy_property,
    ai_personality,
    show_owner,
    game_message,
    update_money_display,
    property_label,
    rent_collected,
    highest_rent,
    positions      
):
    """
    Handles:
    - Paying rent
    - Buying another player's property
    - Upgrading property
    """

    if new_pos not in owned_properties:
        return

    owner = owned_properties[new_pos]

    if owner == current_player:
        return

    name, price = properties[new_pos]

    rent = calculate_rent(
        new_pos,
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

    if new_pos == awards.double_rent_property:
        rent *= 2

    player_money[current_player] -= rent
    player_money[owner] += rent
    from money_animation import animate_money
    # loser
    x1, y1 = positions[new_pos]
    animate_money(canvas, x1, y1 - 20, -rent)

    # owner
    animate_money(canvas, x1, y1 + 20, rent)
    
    rent_collected[owner] += rent

    if rent > highest_rent[owner]:
        highest_rent[owner] = rent

    update_money_display()

    game_message(
        "Rent",
        f"{player_names[current_player]} paid ${rent} rent to\n{player_names[owner]}",
        None
    )

    multiplier = 1

    buy_price = int(price * 1.5 * multiplier)

    if new_pos == awards.double_rent_property:
        buy_price = int(price * 2.5 * multiplier)

    if ai_players[current_player]:

        buy_land = ai_buy_property(
            current_player,
            new_pos,
            price,
            player_money,
            player_properties,
            owned_properties,
            top_row,
            bottom_row,
            left_row,
            right_row,
            ai_personality[current_player]
        )

    else:

        buy_land = messagebox.askyesno(
            "Buy Property",
            f"You paid ${rent} rent.\n\n"
            f"Buy {name} from {player_names[owner]} for ${buy_price}?"
        )

    if buy_land and player_money[current_player] >= buy_price:

        player_money[current_player] -= buy_price
        player_money[owner] += buy_price
        x, y = positions[new_pos]

        animate_money(canvas, x - 15, y - 20, -buy_price)
        animate_money(canvas, x + 15, y + 20, buy_price)

        if name in player_properties[owner]:
            player_properties[owner].remove(name)

        player_properties[current_player].append(name)

        owned_properties[new_pos] = current_player
        canvas.itemconfig(
            property_blocks[new_pos],
            fill=OWNER_COLORS[current_player]
        )

        if new_pos in property_markers:
            canvas.delete(property_markers[new_pos])

        show_owner(new_pos, current_player)
        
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

        game_message(
            "Property Purchased",
            f"{player_names[current_player]} bought {name}",
            None
        )
        
        update_money_display()

    property_label.config(
        text=
        f"P1:{len(player_properties[0])}  "
        f"P2:{len(player_properties[1])}  "
        f"P3:{len(player_properties[2])}  "
        f"P4:{len(player_properties[3])}"
    )