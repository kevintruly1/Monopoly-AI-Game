import tkinter as tk
from turtle import position
from property_bonus import get_row_multiplier, calculate_rent

class PropertyPanel:

    def __init__(self, parent):

        frame = tk.LabelFrame(
            parent,
            text="🏠 PROPERTY INFORMATION",
            padx=12,
            pady=12,
            font=("Arial",11,"bold")
        )

        frame.pack(fill="x", pady=15)

        self.name = tk.Label(
            frame,
            font=("Arial",18,"bold")
        )
        self.name.pack(pady=8)

        self.owner = tk.Label(frame,font=("Arial",11))
        self.owner.pack(anchor="w")

        self.price = tk.Label(frame,font=("Arial",11))
        self.price.pack(anchor="w")

        self.rent = tk.Label(frame,font=("Arial",11))
        self.rent.pack(anchor="w")

        self.level = tk.Label(frame,font=("Arial",11))
        self.level.pack(anchor="w")

        self.award = tk.Label(frame,font=("Arial",11))
        self.award.pack(anchor="w")

        self.shield = tk.Label(frame,font=("Arial",11))
        self.shield.pack(anchor="w")

        self.row = tk.Label(frame,font=("Arial",11))
        self.row.pack(anchor="w")
        
    def show_property(
        self,
        position,
        properties,
        owned_properties,
        player_names,
        property_levels,
        property_shields,
        double_rent_property,
        top_row,
        bottom_row,
        left_row,
        right_row
    ):

        if position not in properties:
            return

        name, price = properties[position]

        owner = owned_properties.get(position)

        if owner is None:
            owner_name = "No Owner"
            rent = 0
        else:
            owner_name = player_names[owner]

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

        stars = "★" * property_levels.get(position, 0)

        if stars == "":
            stars = "None"

        award = "👑 Double Rent"

        if double_rent_property != position:
            award = "None"

        shield = "Protected"

        if position not in property_shields:
            shield = "No"

        self.name.config(text=name)

        self.owner.config(text=f"👤 Owner : {owner_name}")

        self.price.config(text=f"💰 Price : ${price}")

        self.rent.config(text=f"🏦 Rent : ${rent}")

        self.level.config(text=f"⭐ Upgrade : {stars}")

        self.award.config(text=f"🎁 Award : {award}")

        self.shield.config(text=f"🛡 Shield : {shield}")

        if owner is not None:

            bonus = get_row_multiplier(
                position,
                owner,
                owned_properties,
                top_row,
                bottom_row,
                left_row,
                right_row
            )

        else:
            bonus = 1

        self.row.config(
            text=f"📈 Row Bonus : {bonus:.1f}x"
        )
                
    def update(

        self,
        position,
        properties,
        owned_properties,
        player_names,
        property_levels,
        property_shields,
        awards,
        calculate_rent,
        top_row,
        bottom_row,
        left_row,
        right_row

    ):

        if position not in properties:
            return

        name, price = properties[position]

        owner = owned_properties.get(position)

        if owner is None:
            owner_name = "No Owner"
            rent = 0
        else:
            owner_name = player_names[owner]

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

        stars = "★" * property_levels.get(position,0)

        if stars == "":
            stars = "None"

        award = "👑 Double Rent"

        if awards.double_rent_property != position:
            award = "None"

        shield = "Protected"

        if position not in property_shields:
            shield = "No"

        self.name.config(text=name)

        self.owner.config(
            text=f"👤 Owner : {owner_name}"
        )

        self.price.config(
            text=f"💰 Price : ${price}"
        )

        self.rent.config(
            text=f"🏦 Rent : ${rent}"
        )

        self.level.config(
            text=f"⭐ Upgrade : {stars}"
        )

        self.award.config(
            text=f"🎁 Award : {award}"
        )

        self.shield.config(
            text=f"🛡 Shield : {shield}"
        )

        if owner is not None:

            bonus = get_row_multiplier(
                position,
                owner,
                owned_properties,
                top_row,
                bottom_row,
                left_row,
                right_row
            )

        else:
            bonus = 1

        self.row.config(
            text=f"📈 Row Bonus : {bonus:.1f}x"
        )
    