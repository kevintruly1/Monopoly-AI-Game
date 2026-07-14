def update_property_display(
    canvas,
    property_texts,
    position,
    name,
    rent,
    property_levels,
    double=False
):

    stars = "★" * property_levels.get(position, 0)

    if double:
        rent_text = f"💰 ${rent}"
    else:
        rent_text = f"${rent}"

    if stars:
        text = f"{name}\n{stars}\n{rent_text}"
    else:
        text = f"{name}\n{rent_text}"

    canvas.itemconfig(
        property_texts[position],
        text=text
    )


def update_property_to_rent(
    canvas,
    property_texts,
    position,
    name,
    rent,
    property_levels
):
    update_property_display(
        canvas,
        property_texts,
        position,
        name,
        rent,
        property_levels,
        False
    )


def update_property_to_double_rent(
    canvas,
    property_texts,
    position,
    name,
    rent,
    property_levels
):
    update_property_display(
        canvas,
        property_texts,
        position,
        name,
        rent,
        property_levels,
        True
    )


def restore_normal_rent(
    canvas,
    property_texts,
    position,
    name,
    price,
    property_levels=None
):
    canvas.itemconfig(
        property_texts[position],
        text=f"{name}\nPrice: ${price}"
    )
def restore_property_price(
    canvas,
    property_texts,
    position,
    name,
    price
):
    canvas.itemconfig(
        property_texts[position],
        text=f"{name}\nPrice: {price}$"
    )