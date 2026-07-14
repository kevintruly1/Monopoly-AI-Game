import awards

DEFAULT_PROPERTY = "#D9D9D9"

OWNER_COLORS = {
    0: "#FFB3B3",
    1: "#BBD7FF",
    2: "#BFFFC7",
    3: "#FFD8A8"
}

AWARD_COLOR = "#FFD700"

CHANCE_COLOR = "#FFD966"
MONEY_GAIN = "#93C47D"
MONEY_LOSS = "#E06666"
SPECIAL = "#F4CCCC"

def paint_property(
    position,
    canvas,
    property_blocks,
    owned_properties,
):
    """
    Repaint one property block according to its current state.
    """

    if awards.double_rent_property == position:
        canvas.itemconfig(
            property_blocks[position],
            fill=AWARD_COLOR
        )
        return

    if position in owned_properties:
        owner = owned_properties[position]

        canvas.itemconfig(
            property_blocks[position],
            fill=OWNER_COLORS[owner]
        )
    else:
        canvas.itemconfig(
            property_blocks[position],
            fill=DEFAULT_PROPERTY
        )