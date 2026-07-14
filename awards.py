from tkinter import messagebox
import tkinter.simpledialog as simpledialog

double_rent_property = None

def choose_double_rent(
    current_player,
    owned_properties,
    properties,
    ai_players=None,
    refresh_all_rents=None,
    property_levels=None,
    property_texts=None,
    canvas=None,
    top_row=None,
    bottom_row=None,
    left_row=None,
    right_row=None
):
    global double_rent_property

    player_props = []

    for pos, owner in owned_properties.items():
        if owner == current_player:
            player_props.append(pos)

    if not player_props:
        return None

    # AI chooses most expensive property
    if ai_players and ai_players[current_player]:

        best_property = max(
            player_props,
            key=lambda p: properties[p][1]
        )

        # Remove old award automatically
        double_rent_property = best_property

    else:

        choices = "\n".join(
            f"{pos}: {properties[pos][0]}"
            for pos in player_props
        )

        choice = simpledialog.askinteger(
            "Award",
            f"Choose a property:\n\n{choices}"
        )

        if choice not in player_props:
            return None

        # Remove old award automatically
        double_rent_property = choice

    # Refresh every property's rent
    if refresh_all_rents:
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

    return double_rent_property