import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
dice_images = {}

def load_dice_images():
    global dice_images

    for i in range(1, 7):
        img = Image.open(f"image/dieWhite{i}.png")
        img = img.resize((64, 64))   # nicer size
        dice_images[i] = ImageTk.PhotoImage(img) 

from chance import chance_card
from bankruptcy import force_sell_property
from property_display import (
    update_property_to_double_rent,
    update_property_to_rent,
    restore_normal_rent
)
from destroy_property import (
    choose_property_to_destroy,
    destroy_property
)
from shield_property import choose_property_to_shield
import random
from ai_logic import ai_choose_free_parking_destination
from ai_logic import ai_buy_property
from ai_logic import ai_choose_property_to_destroy
from ai_logic import ai_choose_property_to_shield
from ai_logic import ai_is_leading

from property_bonus import get_row_multiplier
from property_bonus import refresh_row_rents
from property_bonus import calculate_rent
from property_bonus import refresh_all_rents

from rent_system import handle_rent
from board import (
    root,
    canvas,
    side_frame,
    property_panel,
    positions,
    players,
    offsets,
    player_colors,
    property_texts,
    property_blocks,
    margin,
    board,
    top_frame
)

load_dice_images()
 

from property_panel import PropertyPanel
from chance_panel import create_chance_panel

import awards

import world_events
turn_counter = 0

from property_upgrade import handle_property_upgrade

from event_display import (
    show_event,
    hide_event,
    update_progress
)

from endgame import show_endgame_screen

from money_animation import animate_money

from paint_utils import (
    paint_property,
    DEFAULT_PROPERTY,
    OWNER_COLORS,
    AWARD_COLOR
)

import sys
if len(sys.argv) > 1:
    logged_in_user = sys.argv[1]
else:
    logged_in_user = "Player 1"
player_names = [
    logged_in_user,
    "AI 1",
    "AI 2",
    "AI 3"
]

ai_players = [False, True, True, True]
# Personality of each player
# Human = None
ai_personality = [
    None,
    "greedy",
    "investor",
    "defensive"
]

types = ["greedy", "investor", "aggressive", "defensive"]

ai_personality = [
    None,
    random.choice(types),
    random.choice(types),
    random.choice(types)
]

def safe_label(label, **kwargs):
    try:
        if label.winfo_exists():
            label.config(**kwargs)
    except tk.TclError:
        pass
    
def safe_canvas(func, *args, **kwargs):
    if game_closed():
        return False

    try:
        func(*args, **kwargs)
        return True
    except tk.TclError:
        return False
def game_closed():
    try:
        return not canvas.winfo_exists()
    except tk.TclError:
        return True
def end_turn_after_free_parking():
    global current_player

    current_index = turn_order.index(current_player)

    while True:
        current_index = (current_index + 1) % 4
        next_player = turn_order[current_index]

        if not eliminated[next_player]:
            current_player = next_player
            break

    turn_label.config(
        text=f"Current Turn: {player_names[current_player]}"
    )

    if ai_players[current_player]:
        if not game_closed():
            root.after(2500, move_player)
    else:
        roll_button.config(state="normal")
def show_event_popup(title, text, duration=5000):
    popup = tk.Toplevel(root)
    popup.title(title)
    popup.geometry("350x180")
    popup.transient(root)
    popup.attributes("-topmost", True)

    tk.Label(
        popup,
        text=text,
        wraplength=300,
        justify="center",
        font=("Arial", 11)
    ).pack(expand=True, fill="both", padx=10, pady=10)

    popup.after(duration, popup.destroy)
def game_message(title, text, player=None):
    if (
        player is not None
        and ai_players[player]
        and title not in [
            "Money Received",
            "Money Lost",
            "Rent",
            "Property Bought",
            "Property Purchased",
            "Property Destroyed",
            "Shield Activated",
             "Jail"
        ]
    ):
        return

    popup = tk.Toplevel(root)
    popup.title(title)
    popup.geometry("300x150")
    popup.transient(root)

    tk.Label(
        popup,
        text=text,
        wraplength=250,
        justify="center"
    ).pack(expand=True)

    popup.after(2000, popup.destroy)

    popup.update()
free_parking_choice = None

#move player to new position
current_player = 0
turn_order = [0, 1, 2, 3]

player_positions = [0, 0, 0, 0]

player_money = [1000, 1000, 1000, 1000]
player_turns = [0, 0, 0, 0]
rent_collected = [0, 0, 0, 0]
highest_rent = [0, 0, 0, 0]
upgrades_bought = [0, 0, 0, 0]
awards_won = [0, 0, 0, 0]
double_count = [0, 0, 0, 0]
in_jail = [False, False, False, False]
eliminated = [False, False, False, False]
owned_properties = {}
property_shields = {}
player_properties = [
    [],
    [],
    [],
    []
]
property_levels = {}
property_markers = {}
shield_markers = {}
award_marker = None
def show_award_property(position):
    pass
    #show shield display
def show_shield(position):

    x, y = positions[position]

    marker = canvas.create_text(
            x,
            y - 30,
            text="🛡️",
            font=("Arial", 14)
        )

    shield_markers[position] = marker

def show_owner(position, owner):
    x, y = positions[position]

    marker = canvas.create_rectangle(
        x - 6,
        y + 10,
        x + 6,
        y + 22,
        fill=player_colors[owner],
        outline="black"
    )

    property_markers[position] = marker
dice_faces = {
    1:"⚀",
    2:"⚁",
    3:"⚂",
    4:"⚃",
    5:"⚄",
    6:"⚅"
}
#for buying lane
properties = {
    1: ("University", 350),
    3: ("Pet Store", 180),
    4: ("Villa House", 300),
    6: ("Pharmacy", 220),
    7: ("Cinema", 250),
    8: ("Zoo", 270),

    11: ("River Town", 140),
    13: ("Restaurant", 150),
    14: ("Hotel", 270),
    15: ("Insurance\nCompany", 240),
    17: ("Beach", 320),
    18: ("Casino", 290),
    19: ("Airport", 400),

    21: ("Museum", 200),
    22: ("Library", 150),
    24: ("Mall", 300),
    26: ("Bank", 300),
    28: ("Hospital", 350),
    29: ("Car\nCompany", 330),

    32: ("Coffee Shop", 120),
    33: ("Aquarium", 230),
    34: ("Island Resort", 290),
    35: ("Stadium", 330),
    38: ("Flower Store", 130),
    39: ("Festival", 100)
}
top_row = [21, 22, 24, 26, 28,29]

bottom_row = [1, 3, 4, 6, 7, 8]

left_row = [11, 13, 14, 15, 17, 18, 19]

right_row = [32, 33, 34, 35, 38, 39]

space_money = {
    5: (80, "Received a Gift"),
    9: (-140, "Got Robbed"),
    12: (180, "Salary Day"),
    16: (-100, "Lost Necklace"),
    23: (-50, "Income Tax"),
    25: (100, "Won Lottery"),
    31: (120, "Scholarship Award"),
    36: (-110, "Ariana Concert Ticket"),
    37: (75, "Found Wallet")
}
def check_row_winner():

    rows = [
        top_row,
        bottom_row,
        left_row,
        right_row
    ]

    for row in rows:

        owner = owned_properties.get(row[0])

        if owner is None:
            continue

        won = True

        for pos in row:

            if owned_properties.get(pos) != owner:
                won = False
                break

        if won:
            return owner

    return None

def determine_turn_order():
    global turn_order, current_player

    while True:

        rolls = []

        for player in range(4):
            roll = random.randint(1, 6) + random.randint(1, 6)
            rolls.append((roll, player))

        scores = [roll for roll, player in rolls]

        if len(scores) == len(set(scores)):
            break

    rolls.sort(reverse=True)

    turn_order = [player for roll, player in rolls]

    text = "Turn Order:\n\n"

    for place, (roll, player) in enumerate(rolls, start=1):
        text += f"{place}. {player_names[player]} rolled {roll}\n"

    messagebox.showinfo("Starting Order", text)
    current_player = turn_order[0]
# update money
def update_money_display():

    if game_closed():
        return

    try:
        player1_label.config(
            text=f"🔴 {player_names[0]}: ${player_money[0]}"
        )

        player2_label.config(
            text=f"🔵 {player_names[1]}: ${player_money[1]}"
        )

        player3_label.config(
            text=f"🟢 {player_names[2]}: ${player_money[2]}"
        )

        player4_label.config(
            text=f"🟡 {player_names[3]}: ${player_money[3]}"
        )

    except tk.TclError:
        return
def animate_dice():
    for i in range(15):

        if game_closed():
            return

        temp1 = random.randint(1, 6)
        temp2 = random.randint(1, 6)

        safe_canvas(
            canvas.itemconfig,
            dice_image1,
            image=dice_images[temp1]
        )

        safe_canvas(
            canvas.itemconfig,
            dice_image2,
            image=dice_images[temp2]
        )

        try:
            canvas.update()
        except tk.TclError:
            return

        root.after(80)
        
def choose_destination(event):
    global free_parking_choice

    if free_parking_choice is not None:
        return

    click_x = event.x
    click_y = event.y

    for i, (x, y) in enumerate(positions):

        if abs(click_x - x) < 30 and abs(click_y - y) < 30:
            if i not in [0, 10, 20, 30]:
                free_parking_choice = i

                if i in properties:
                    name, price = properties[i]

                    messagebox.showinfo(
                        "Destination Selected",
                        f"You selected {name}"
                    )
                else:
                    messagebox.showinfo(
                        "Destination Selected",
                        f"Space {i}"
                    )

def free_parking_teleport(player):

    global free_parking_choice

    free_parking_choice = None

    messagebox.showinfo(
        "FREE PARKING",
        "Click any space to teleport there."
    )

    canvas.bind("<Button-1>", choose_destination)

    while free_parking_choice is None:
        root.update()
        root.after(50)

    canvas.unbind("<Button-1>")
    canvas.bind("<Button-1>", board_click)

    destination = free_parking_choice

    player_positions[player] = destination

    x, y = positions[destination]
    dx, dy = offsets[player]

    safe_canvas(
        canvas.coords,
        players[current_player],
        x + dx - 8,
        y + dy - 8,
        x + dx + 8,
        y + dy + 8
    )

    return destination

def move_player():
    if game_closed():
        return
    global current_player, award_marker, turn_counter
    player_turns[current_player] += 1
    
    roll_button.config(state="disabled")
    while eliminated[current_player]:
        current_index = turn_order.index(current_player)

        while True:
            current_index = (current_index + 1) % 4
            next_player = turn_order[current_index]

            if not eliminated[next_player]:
                current_player = next_player
                break
    # Skip eliminated players
    if eliminated[current_player]:
        next_player()
        return
    if in_jail[current_player]:

        if not ai_players[current_player]:
            messagebox.showinfo(
                "Jail",
                f"{player_names[current_player]} misses this turn."
            )

        in_jail[current_player] = False

        current_index = turn_order.index(current_player)

        while True:
            current_index = (current_index + 1) % 4
            next_player = turn_order[current_index]

            if not eliminated[next_player]:
                current_player = next_player
                break

        turn_label.config(
            text=f"Current Turn: {player_names[current_player]}"
        )
        update_money_display()

        # Handle next player's turn correctly
        if ai_players[current_player]:
            roll_button.config(state="disabled")
            if not game_closed():
                root.after(2500, move_player)
        else:
            roll_button.config(state="normal")

        return
        
    # Animate first
    animate_dice()

    # Final roll
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    roll = dice1 + dice2
    
    turn_counter += 1
    world_events.decrease_event_turn()
    if world_events.current_event:

        update_progress(world_events.event_turns_left)

    else:

        hide_event()

    if turn_counter % 10 == 0:

        event = world_events.trigger_world_event(
            canvas,
            property_texts,
            properties,
            owned_properties,
            property_levels,
            top_row,
            bottom_row,
            left_row,
            right_row
        )

        show_event(event, world_events.event_turns_left)

        game_message(
            "🌍 WORLD EVENT",
            f"{event['message']}\n\nDuration: {world_events.event_turns_left} turns"
        )
    
    if dice1 == dice2:
        double_count[current_player] += 1
    else:
        double_count[current_player] = 0

    if double_count[current_player] >= 3:

        game_message(
        "Jail",
        f"{player_names[current_player]} you're cheating, rolled doubles 3 times in a row and goes to Jail!",
        current_player
    )

        player_positions[current_player] = 10
        in_jail[current_player] = True
        double_count[current_player] = 0

        x, y = positions[10]
        dx, dy = offsets[current_player]

        safe_canvas(
            canvas.coords,
            players[current_player],
            x + dx - 8,
            y + dy - 8,
            x + dx + 8,
            y + dy + 8
        )

        current_index = turn_order.index(current_player)

        while True:
            current_index = (current_index + 1) % 4
            next_player = turn_order[current_index]

            if not eliminated[next_player]:
                current_player = next_player
                break

        turn_label.config(
            text=f"Current Turn: {player_names[current_player]}"
        )

        update_money_display()

        # IMPORTANT
        if ai_players[current_player]:
            roll_button.config(state="disabled")
            if not game_closed():
                root.after(2500, move_player)
        else:
            roll_button.config(state="normal")

        return

    safe_canvas(
        canvas.itemconfig,
        dice_image1,
        image=dice_images[dice1]
    )

    safe_canvas(
        canvas.itemconfig,
        dice_image2,
        image=dice_images[dice2]
    )

    safe_canvas(
        canvas.itemconfig,
        dice_total,
        text=f"Roll: {roll}"
    )
# move token
    old_pos = player_positions[current_player] 

    for step in range(roll):
        pos = (old_pos + step + 1) % len(positions)

        x, y = positions[pos]
        dx, dy = offsets[current_player]

        safe_canvas(
            canvas.coords,
            players[current_player],
            x + dx - 8,
            y + dy - 8,
            x + dx + 8,
            y + dy + 8
        )

        root.update_idletasks()
        try:
            root.update()
        except tk.TclError:
            return
        root.after(300) 
           
    new_pos = (old_pos + roll) % len(positions)
    player_positions[current_player] = new_pos
    # Did the player already own this property BEFORE landing?
    owned_before_turn = False

    if new_pos in properties:
        owned_before_turn = (
            owned_properties.get(new_pos) == current_player
        )
    # win award
    if new_pos == 30:

        old_award = awards.double_rent_property

        if ai_players[current_player]:

            ai_props = []

            for pos, owner in owned_properties.items():
                if owner == current_player:
                    ai_props.append(pos)

            if ai_props:
                chosen = max(
                    ai_props,
                    key=lambda p: properties[p][1]
                )
            else:
                chosen = None

        else:

            chosen = awards.choose_double_rent(
                current_player,
                owned_properties,
                properties,
                ai_players,
                refresh_all_rents,
                property_levels,
                property_texts,
                canvas,
                top_row,
                bottom_row,
                left_row,
                right_row
            )

        # Remove old award from previous property
            if old_award is not None and old_award in properties:

                old_name, old_price = properties[old_award]

                restore_normal_rent(
                canvas,
                property_texts,
                old_award,
                old_name,
                old_price
            )
        if chosen is not None:
        # Place award on new property
            awards.double_rent_property = chosen
            if old_award is not None:
                paint_property(
                    old_award,
                    canvas,
                    property_blocks,
                    owned_properties
                )
            paint_property(
                chosen,
                canvas,
                property_blocks,
                owned_properties
            )
            show_award_property(chosen)

            name, price = properties[chosen]

            rent = calculate_rent(
            chosen,
            current_player,
            price,
            properties,
            owned_properties,
            property_levels,
            top_row,
            bottom_row,
            left_row,
            right_row
        )

            update_property_to_double_rent(
                canvas,
                property_texts,
                chosen,
                name,
                rent * 2,
                property_levels
            )
        
       # Pass GO
    if new_pos < old_pos:
        player_money[current_player] += 200
        x, y = positions[player_positions[current_player]]
        animate_money(canvas, x, y - 20, 200)

        game_message(
        "GO",
        f"{player_names[current_player]} received $200",
        None
    )
            
    # go to jail
    if new_pos == 10:
        game_message(
        "Jail",
        f"🚔 {player_names[current_player]} goes to Jail!",
        current_player
    )
        player_positions[current_player] = 10
        in_jail[current_player] = True
        new_pos = 10
    # FREE PARKING
    if new_pos == 20:

        # AI player
        if ai_players[current_player]:

            destination = ai_choose_free_parking_destination(
                current_player,
                owned_properties,
                properties,
                top_row,
                bottom_row,
                left_row,
                right_row
            )

            # move player
            player_positions[current_player] = destination

            x, y = positions[destination]
            dx, dy = offsets[current_player]
  
            safe_canvas(
                canvas.coords,
                players[current_player],
                x + dx - 8,
                y + dy - 8,
                x + dx + 8,
                y + dy + 8
            )
        else:

            destination = free_parking_teleport(current_player)

        # update position
        new_pos = destination

        # show name
        if destination in properties:
            location_name = properties[destination][0]
        else:
            special_names = {
                0: "GO",
                2: "Chance",
                5: "Gift",
                9: "Robbed",
                10: "Jail",
                12: "Salary Day",
                16: "Lost Necklace",
                20: "Free Parking",
                23: "Income Tax",
                25: "Lottery",
                27: "Chance",
                30: "Award",
                31: "Scholarship",
                36: "Ariana Concert",
                37: "Found Wallet"
            }

            location_name = special_names.get(destination, f"Space {destination}")

        game_message(
            "FREE PARKING",
            f"{player_names[current_player]} teleported to\n{location_name}",
            None
        )
    # chance spaces
    result = None
    if new_pos == 2 or new_pos == 27:

        result = chance_card(
            current_player,
            player_money,
            owned_properties,
            player_properties,
            property_markers,
            canvas,
            properties,
            ai_players,
            player_names,
            positions,
            player_positions
        )
                

    if result == "DESTROY_PROPERTY":
        

        if ai_players[current_player]:

            destroy_pos = ai_choose_property_to_destroy(
                current_player,
                owned_properties,
                properties,
                top_row,
                bottom_row,
                left_row,
                right_row,
                ai_personality[current_player]
            )
            if destroy_pos is None:

                game_message(
                    "Destroy Property",
                    "No valid property to destroy.",
                    current_player
                )

                return

            
            else:

                owner = owned_properties.get(destroy_pos)

                if owner is None:
                    return

                destroy_property(
                    position=destroy_pos,
                    owner=owner,
                    owned_properties=owned_properties,
                    player_properties=player_properties,
                    properties=properties,
                    property_markers=property_markers,
                    property_texts=property_texts,
                    canvas=canvas,
                    property_blocks=property_blocks,
                    property_levels=property_levels,
                    property_shields=property_shields,
                    shield_markers=shield_markers,
                    top_row=top_row,
                    bottom_row=bottom_row,
                    left_row=left_row,
                    right_row=right_row,
                    restore_normal_rent=restore_normal_rent,
                    award_marker=award_marker
                )

                safe_label(
                    property_label,
                    text=
                    f"P1:{len(player_properties[0])}  "
                    f"P2:{len(player_properties[1])}  "
                    f"P3:{len(player_properties[2])}  "
                    f"P4:{len(player_properties[3])}"
                )

        else:
            choose_property_to_destroy(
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
                award_marker
            )
    if result == "JAIL":

        in_jail[current_player] = True

        x, y = positions[10]
        dx, dy = offsets[current_player]

        canvas.coords(
            players[current_player],
            x + dx - 8,
            y + dy - 8,
            x + dx + 8,
            y + dy + 8
        )

        current_index = turn_order.index(current_player)

        while True:
            current_index = (current_index + 1) % 4
            next_player = turn_order[current_index]

            if not eliminated[next_player]:
                current_player = next_player
                break

        turn_label.config(
            text=f"Current Turn: {player_names[current_player]}"
        )

        update_money_display()

        if ai_players[current_player]:
            roll_button.config(state="disabled")
            root.after(2500, move_player)
        else:
            roll_button.config(state="normal")

        return
    
    if result == "DOUBLE_RENT":

        old_award = awards.double_rent_property

        # AI chooses automatically
        if ai_players[current_player]:

            ai_props = []

            for pos, owner in owned_properties.items():
                if owner == current_player:
                    ai_props.append(pos)

            if ai_props:
                # choose the most expensive property
                chosen = max(
                    ai_props,
                    key=lambda p: properties[p][1]
                )
            else:
                chosen = None

        else:
            # Human chooses property
            chosen = awards.choose_double_rent(
                current_player,
                owned_properties,
                properties,
                ai_players,
                refresh_all_rents,
                property_levels,
                property_texts,
                canvas,
                top_row,
                bottom_row,
                left_row,
                right_row
            )

        # Remove previous award
        if old_award is not None:

            paint_property(
                old_award,
                canvas,
                property_blocks,
                owned_properties
            )

        # Give new award
        if chosen is not None:

            awards.double_rent_property = chosen

            paint_property(
                chosen,
                canvas,
                property_blocks,
                owned_properties
            )

            show_award_property(chosen)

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
    if result == "SHIELD":

        if ai_players[current_player]:

            protected_property = ai_choose_property_to_shield(
                current_player,
                owned_properties,
                properties,
                property_shields,
                top_row,
                bottom_row,
                left_row,
                right_row,
                ai_personality[current_player]
            )

        else:

            protected_property = choose_property_to_shield(
            current_player,
            owned_properties,
            properties,
            property_shields
        )

        if protected_property is not None:
            show_shield(protected_property)
    change = 0
    reason = ""

    if new_pos in space_money:
        change, reason = space_money[new_pos]

        player_money[current_player] += change
        x, y = positions[new_pos]
        animate_money(canvas, x, y - 20, change)

        if change > 0:
            game_message(
            "Money Received",
            f"{reason}\n\n{player_names[current_player]} received ${change}",
            current_player
        )

        elif change < 0:
            game_message(
            "Money Lost",
            f"{reason}\n\n{player_names[current_player]} lost ${abs(change)}",
            current_player
        )
    update_money_display()
    # Buy property
    if new_pos in properties:
        owned_before_turn = (
            owned_properties.get(new_pos) == current_player
        )

        name, price = properties[new_pos]

        if new_pos not in owned_properties:

            if ai_players[current_player]:
                buy = ai_buy_property(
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
                buy = messagebox.askyesno(
                    "Buy Property",
                    f"{player_names[current_player]}\nBuy {name} for ${price}?"
                )

            # AI or Player chose NOT to buy
            if not buy:
                pass

            # Wants to buy but can't afford it
            elif player_money[current_player] < price:

                game_message(
                    "Not Enough Money",
                    f"{player_names[current_player]} doesn't have enough money to buy {name}.",
                    current_player
                )

            # Successful purchase
            else:

                player_money[current_player] -= price
                x, y = positions[new_pos]
                animate_money(canvas, x, y - 20, -price)
                owned_properties[new_pos] = current_player
                property_levels[new_pos] = 0
                player_properties[current_player].append(name)
                canvas.itemconfig(
                property_blocks[new_pos],
                fill=OWNER_COLORS[current_player]
            )

                paint_property(
                    new_pos,
                    canvas,
                    property_blocks,
                    owned_properties
                )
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

                update_money_display()

                game_message(
                    "Property Bought",
                    f"{player_names[current_player]} bought {name} for ${price}",
                    None
                )

                safe_label(
                    property_label,
                    text=
                    f"P1:{len(player_properties[0])}  "
                    f"P2:{len(player_properties[1])}  "
                    f"P3:{len(player_properties[2])}  "
                    f"P4:{len(player_properties[3])}"
                )

    winner = check_row_winner()

    if winner is not None:
                    messagebox.showinfo(
                        "ROW MONOPOLY!",
                        f"{player_names[winner]} owns an entire side and wins!"
                    )
                    roll_button.config(state="disabled")
                    return

    safe_label(
        property_label,
        text=
        f"P1:{len(player_properties[0])}  "
        f"P2:{len(player_properties[1])}  "
        f"P3:{len(player_properties[2])}  "
        f"P4:{len(player_properties[3])}"
    )
    # Handle rent
    handle_rent(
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
    )
    if owned_before_turn:

        if ai_players[current_player]:

            from ai_logic import ai_should_upgrade_property

            should_upgrade = ai_should_upgrade_property(
                current_player,
                new_pos,
                properties,
                owned_properties,
                property_levels,
                player_money,
                ai_personality[current_player],
                world_events.current_event
            )

            if should_upgrade:
                handle_property_upgrade(
                    current_player,
                    new_pos,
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
                )

        else:
            handle_property_upgrade(
                current_player,
                new_pos,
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
            )

        
#bankrupt
    while player_money[current_player] < 0:

        sold = force_sell_property(
            current_player,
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
)
        
        if not sold:
            break

    if player_money[current_player] < 0:

        player_money[current_player] = 0
        eliminated[current_player] = True
        # Remove player's token from the board
        canvas.itemconfigure(players[current_player], state="hidden")
        player_positions[current_player] = -1
        
        messagebox.showinfo(
        "Bankrupt",
        f" {player_names[current_player]} is out of the game!"
    )
        
        candidates = []
        
        award_pos = awards.double_rent_property
    # remove all owned properties
        for pos, owner in list(owned_properties.items()):
            if owner != current_player:
                candidates.append(pos)
                
            if owner == current_player:

                del owned_properties[pos]
                if pos in property_levels:
                    del property_levels[pos]
                    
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
                name, price = properties[pos]

                restore_normal_rent(
                    canvas,
                    property_texts,
                    pos,
                    name,
                    price
                )
                paint_property(
                    pos,
                    canvas,
                    property_blocks,
                    owned_properties
                )
                                
                if pos in property_markers:
                    canvas.delete(property_markers[pos])
                    del property_markers[pos]
                if pos in property_shields:
                    del property_shields[pos]

                if pos in shield_markers:
                    canvas.delete(shield_markers[pos])
                    del shield_markers[pos]
                    
                if pos == awards.double_rent_property:
                    awards.double_rent_property = None
                    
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
        if award_pos is not None:

            if award_pos not in owned_properties:

                if award_marker:
                    canvas.delete(award_marker)

                award_marker = None
                awards.double_rent_property = None

        # Clear every property from this player's list
        player_properties[current_player].clear()

        safe_label(
            property_label,
            text=
            f"P1:{len(player_properties[0])}  "
            f"P2:{len(player_properties[1])}  "
            f"P3:{len(player_properties[2])}  "
            f"P4:{len(player_properties[3])}"
        )
                
    # Check winner
    alive = 0
    winner = -1

    for i in range(4):
        if not eliminated[i]:
            alive += 1
            winner = i

    if alive == 1:
        show_endgame_screen(
            root,
            winner,
            player_names,
            player_money,
            player_properties,
            player_turns,
            rent_collected,
            highest_rent,
            upgrades_bought,
            awards_won
        )
        roll_button.config(state="disabled")
        return
    # Next player

    if dice1 == dice2:

        game_message(
        "🎲 DOUBLE TURN!",
        f"{player_names[current_player]}\n"
        f"got the same dice and gets another turn!",
        None
    )

        if ai_players[current_player]:
            roll_button.config(state="disabled")
            if not game_closed():
                root.after(2500, move_player)
        else:
            roll_button.config(state="normal")

        return

    else:

        current_index = turn_order.index(current_player)

        while True:
            current_index = (current_index + 1) % 4
            next_player = turn_order[current_index]

            if not eliminated[next_player]:
                current_player = next_player
                break
        
    update_money_display()

    turn_label.config(
    text=f"Current Turn: {player_names[current_player]}"
)

    # Auto-play AI
    if ai_players[current_player]:
        roll_button.config(state="disabled")
        if not game_closed():
                root.after(2500, move_player)
    else:
        roll_button.config(state="normal")

        
#dice display
dice_box = canvas.create_rectangle(
    margin + board/2 - 130,
    120,
    margin + board/2 + 130,
    270,
    fill="#FFF9CC",
    outline="gold",
    width=5
)

dice_image1 = canvas.create_image(
    345,
    165,
    image=dice_images[1]
)

dice_image2 = canvas.create_image(
    415,
    165,
    image=dice_images[1]
)

dice_total = canvas.create_text(
    380,
    240,
    text="Roll: 0",
    font=("Arial", 22, "bold"),
    fill="darkgreen"
)
#roll dices
roll_button = tk.Button(
    root,
    text="🎲 Roll Dice",
    font=("Arial", 12, "bold"),
    command=move_player
)

canvas.create_window(
    margin + board/2,  # center of board
    300,               # below dice box
    window=roll_button
)
property_label = tk.Label(
    root,
    text="P1:0  P2:0  P3:0  P4:0",
    font=("Arial", 10)
)

property_label.pack()
turn_label = tk.Label(
    top_frame,
    text="Current Turn: Player 1",
    font=("Arial", 14, "bold")
)
turn_label.pack(side="left", padx=10)
# -----------------------------
# Players Money (Top)
# -----------------------------
player_frame = tk.Frame(side_frame)
player_frame.pack(fill="x", pady=8)

tk.Label(
    player_frame,
    text="PLAYERS MONEY",
    font=("Arial", 18, "bold")
).pack(pady=10)

player1_label = tk.Label(
    player_frame,
    text=f"🔴 {player_names[0]}: $1000",
    fg="red",
    font=("Arial", 16, "bold")
)
player1_label.pack(anchor="w")

player2_label = tk.Label(
    player_frame,
    text="🔵 Player 2: $1000",
    fg="blue",
    font=("Arial", 16, "bold")
)
player2_label.pack(anchor="w")

player3_label = tk.Label(
    player_frame,
    text="🟢 Player 3: $1000",
    fg="green",
    font=("Arial", 16, "bold")
)
player3_label.pack(anchor="w")

player4_label = tk.Label(
    player_frame,
    text="🟠 Player 4: $1000",
    fg="orange",
    font=("Arial", 16, "bold")
)
player4_label.pack(anchor="w")

# -----------------------------
# Event + Chance Guide (Below)
# -----------------------------


create_chance_panel(side_frame)

update_money_display()

determine_turn_order()
turn_label.config(
    text=f"Current Turn: {player_names[current_player]}"
)

# Enable/disable button correctly
if ai_players[current_player]:
    roll_button.config(state="disabled")
else:
    roll_button.config(state="normal")
# AUTO PLAY AI
if ai_players[current_player] and not game_closed():
    root.after(2500, move_player)
    
def board_click(event):

    for pos, (x, y) in enumerate(positions):

        if abs(event.x - x) < 35 and abs(event.y - y) < 35:

            if pos in properties:

                property_panel.show_property(
                    pos,
                    properties,
                    owned_properties,
                    player_names,
                    property_levels,
                    property_shields,
                    awards.double_rent_property,
                    top_row,
                    bottom_row,
                    left_row,
                    right_row
                )

            return

canvas.bind("<Button-1>", board_click)
root.mainloop()
