from os import name

import awards
import world_events

from property_display import (
    update_property_to_rent,
    update_property_to_double_rent
)

# it multiplies rent by 10% for every property owned on the same row
def get_row_multiplier(
    position,
    owner,
    owned_properties,
    top_row,
    bottom_row,
    left_row,
    right_row
):

    if position in top_row:
        row = top_row

    elif position in bottom_row:
        row = bottom_row

    elif position in left_row:
        row = left_row

    elif position in right_row:
        row = right_row

    else:
        return 1.0

    owned_count = 0

    for pos in row:
        if owned_properties.get(pos) == owner:
            owned_count += 1

    return 1 + ((owned_count - 1) * 0.1)


def calculate_rent(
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
):

    multiplier = get_row_multiplier(
        position,
        owner,
        owned_properties,
        top_row,
        bottom_row,
        left_row,
        right_row
    )

    base_rent = price * 0.25

    level = property_levels.get(position, 0)

    LEVEL_RENT = {
        0: 1.0,
        1: 1.75,
        2: 2.5,
        3: 3.0
    }

    rent = base_rent * multiplier * LEVEL_RENT[level]

    name, price = properties[position]
    property_name = name

    rent *= world_events.get_event_multiplier(property_name)

    return int(rent)


def refresh_row_rents(
    owner,
    owned_properties,
    property_levels,
    properties,
    property_texts,
    canvas,
    top_row,
    bottom_row,
    left_row,
    right_row
):

    from property_display import (
        update_property_to_rent,
        update_property_to_double_rent,
        restore_property_price
    )

    for pos, prop_owner in owned_properties.items():

        if prop_owner != owner:
            continue

        name, price = properties[pos]

        rent = calculate_rent(
            pos,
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

        if pos == awards.double_rent_property:

            update_property_to_double_rent(
                canvas,
                property_texts,
                pos,
                name,
                rent * 2,
                property_levels
            )

        else:

            update_property_to_rent(
                canvas,
                property_texts,
                pos,
                name,
                rent,
                property_levels
            )

    # Restore prices for unowned properties
    for pos, (name, price) in properties.items():

        if pos not in owned_properties:

            restore_property_price(
                canvas,
                property_texts,
                pos,
                name,
                price
            )
            
def refresh_all_rents(
    owned_properties,
    property_levels,
    properties,
    property_texts,
    canvas,
    top_row,
    bottom_row,
    left_row,
    right_row
):

    # Update owned properties
    for pos, owner in owned_properties.items():

        name, price = properties[pos]

        rent = calculate_rent(
            pos,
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

        if pos == awards.double_rent_property:

            update_property_to_double_rent(
                canvas,
                property_texts,
                pos,
                name,
                rent * 2,
                property_levels
            )

        else:

            update_property_to_rent(
                canvas,
                property_texts,
                pos,
                name,
                rent,
                property_levels
            )

    # Restore prices for properties that are not owned
    from property_display import restore_property_price

    for pos, (name, price) in properties.items():

        if pos not in owned_properties:

            restore_property_price(
                canvas,
                property_texts,
                pos,
                name,
                price
            )