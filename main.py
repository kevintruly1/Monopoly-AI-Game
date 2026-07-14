import tkinter as tk
from tkinter import messagebox
from chance import chance_card
from bankruptcy import force_sell_property
from awards import choose_double_rent
from property_display import update_property_to_double_rent
from property_display import update_property_to_rent
from property_display import restore_normal_rent
from destroy_property import choose_property_to_destroy
from shield_property import choose_property_to_shield
import awards
import sys
if len(sys.argv) > 1:
    logged_in_user = sys.argv[1]
else:
    logged_in_user = "Player 1"
player_names = [
    logged_in_user,
    "Player 2",
    "Player 3",
    "Player 4"
]
free_parking_choice = None
root = tk.Tk()
root.title("Monopoly Board")
root.geometry("1100x800")
WIDTH = 800
HEIGHT = 800
board = 700      # board size
corner = 70      # corner square size
space = 62      # normal square size
margin = 30      # distance from canvas edge
top_frame = tk.Frame(root)
top_frame.pack(fill="x")

main_frame = tk.Frame(root)
main_frame.pack()

canvas = tk.Canvas(
    main_frame,
    width=WIDTH,
    height=HEIGHT,
    bg="white"
)
canvas.pack(side="left")

side_frame = tk.Frame(
    main_frame,
    width=220,
    padx=10,
    pady=10
)
side_frame.pack(side="right", fill="y")

# Outer border
canvas.create_rectangle(
    margin,
    margin,
    margin + board,
    margin + board,
    width=3
)
# ----- CORNERS -----

# Top Left
canvas.create_rectangle(
    margin,
    margin,
    margin + corner,
    margin + corner,
    width=2
)

# Top Right
canvas.create_rectangle(
    margin + board - corner,
    margin,
    margin + board,
    margin + corner,
    width=2
)

# Bottom Left
canvas.create_rectangle(
    margin,
    margin + board - corner,
    margin + corner,
    margin + board,
    width=2
)

# Bottom Right
canvas.create_rectangle(
    margin + board - corner,
    margin + board - corner,
    margin + board,
    margin + board,
    width=2
)
positions = []


# GO corner
positions.append((
    margin + board - corner/2,
    margin + board - corner/2
))

# Bottom row (right -> left)
for i in range(8, -1, -1):
    x = margin + corner + i * space + space/2
    y = margin + board - corner/2
    positions.append((x, y))

# JAIL corner
positions.append((
    margin + corner/2,
    margin + board - corner/2
))

# Left side (bottom -> top)
for i in range(8, -1, -1):
    x = margin + corner/2
    y = margin + corner + i * space + space/2
    positions.append((x, y))

# FREE PARKING
positions.append((
    margin + corner/2,
    margin + corner/2
))

# Top row (left -> right)
for i in range(9):
    x = margin + corner + i * space + space/2
    y = margin + corner/2
    positions.append((x, y))

# GO TO JAIL
positions.append((
    margin + board - corner/2,
    margin + corner/2
))
# TOP
for i in range(9):
    x1 = margin + corner + i * space
    x2 = x1 + space
    canvas.create_rectangle(x1, margin, x2, margin + corner)

# BOTTOM
for i in range(9):
    x1 = margin + corner + i * space
    x2 = x1 + space
    canvas.create_rectangle(x1, margin + board - corner, x2, margin + board)

# LEFT
for i in range(9):
    y1 = margin + corner + i * space
    y2 = y1 + space
    canvas.create_rectangle(margin, y1, margin + corner, y2)

# RIGHT
for i in range(9):
    y1 = margin + corner + i * space
    y2 = y1 + space
    canvas.create_rectangle(margin + board - corner, y1, margin + board, y2)
# Right side (top -> bottom)
for i in range(9):
    x = margin + board - corner/2
    y = margin + corner + i * space + space/2
    positions.append((x, y))
    
#create player
start_x, start_y = positions[0]
player_colors = ["red", "blue", "green", "yellow"]
player_labels = []
players = []

offsets = [
    (-10, -10),
    (10, -10),
    (-10, 10),
    (10, 10)
]

for i in range(4):
    dx, dy = offsets[i]

    token = canvas.create_oval(
        start_x + dx - 8,
        start_y + dy - 8,
        start_x + dx + 8,
        start_y + dy + 8,
        fill=player_colors[i]
    )

    players.append(token)
# Corner Labels
canvas.create_text(
    margin + corner/2,
    margin + corner/2,
    text="FREE\nPARKING",
    font=("Arial", 10, "bold"),
    justify="center"
)

property_texts = {}
#rental top corners
placetop = [
    "Museum\nPrice: 200$",
    "Library\nPrice: 150$",
    "Income\nTax\nPay: 50$",
    "Mall\nPrice: 300$",
    "Win\nLottery\nGot: 100$",
    "Bank\nPrice: 300$",
    "Chance",
    "Hospital\nPrice: 350$",
    "Car\nCrash\nPay: 100$"
]
top_positions = [21,22,23,24,25,26,27,28,29]

for i, place in enumerate(placetop):
    x = margin + corner + i * space

    text_id = canvas.create_text(
        x + space/2,
        margin + corner/2,
        text=place,
        justify="center"
    )

    property_texts[top_positions[i]] = text_id
#rental bottom corners
placebottom = [
    "Robbed\nLost: 140$",
    "Zoo\nPrice: 230$",
    "Cinema\nPrice: 200$",
    "Hospital\nBill\nPay: 100$",
    "Gift\nGot: 100$",
    "Villa\nHouse\nPrice: 200$",
    "Buy a\nCat\nPay: 60$",
    "Chance",
    "University\nPrice: 350$"
]

bottom_positions = [9,8,7,6,5,4,3,2,1]

for i, place in enumerate(placebottom):
    x = margin + corner + i * space + space/2

    text_id = canvas.create_text(
        x,
        margin + board - corner/2,
        text=place,
        justify="center"
    )

    property_texts[bottom_positions[i]] = text_id
#rental left corners
placeleft = [
    "Airport\nPrice: 400$",
    "Casino Game\nLost: 120$",
    "Beach\nPrice: 200$",
    "Lost\nNecklace\nLost: 100$",
    "Restaurant\nPay: 80$",
    "Hotel\nPrice: 270$",
    "Pay\nInsurance\nPay: 75$",
    "Salary Day\nGot: 230$",
    "River Town\nPrice: 140$"
]

left_positions = [19,18,17,16,15,14,13,12,11]
for i, place in enumerate(placeleft):
    y = margin + corner + i * space +space/2

    text_id = canvas.create_text(
        margin + corner/2,
        y,
        text=place,
        justify="center"
    )
    property_texts[left_positions[i]] = text_id
#rental right corners
placeright = [
    "Scholarship\nGot: 140$",
    "Coffee Shop\nPrice: 120$",
    "Aquarium\nPrice: 200$",
    "Island\nResort\nPrice: 290$",
    "Stadium\nPrice: 330$",
    "Go To Ariana\nConcert\nPay: 110$",
    "Found Wallet\nGot: 75$",
    "Phone Repair\nPay: 60$",
    "Festival\nPrice: 100$"
]
right_positions = [31,32,33,34,35,36,37,38,39]
for i, place in enumerate(placeright):
    y = margin + corner + i * space +space/2

    text_id = canvas.create_text(
        margin +board - corner/2,
        y,
        text=place,
        justify="center"
    )
    property_texts[right_positions[i]] = text_id
print(property_texts)
# Special Corners
canvas.create_text(
    margin + board - corner/2,
    margin + corner/2,
    text="WIN AN\nAWARD",
    font=("Arial", 10, "bold"),
    justify="center"
)

canvas.create_text(
    margin + corner/2,
    margin + board - corner/2,
    text="JAIL",
    font=("Arial", 10, "bold"),
    justify="center"
)  
canvas.create_text(
    margin + board - corner/2,
    margin + board - corner/2,
    text="GO",
    font=("Arial", 10, "bold")
)


# Center logo
canvas.create_text(
    margin + board/2,
    margin + board/2,
    text="MONOPOLY",
    font=("Arial", 48, "bold"),
    fill="red",
    justify="center"
)
import random

#move player to new position
current_player = 0
turn_order = [0, 1, 2, 3]

player_positions = [0, 0, 0, 0]

player_money = [1000, 1000, 1000, 1000]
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
property_markers = {}
shield_markers = {}
award_marker = None
def show_award_property(position):
    global award_marker

    if award_marker:
        canvas.delete(award_marker)

    x, y = positions[position]

    award_marker = canvas.create_text(
    x,
    y - 15,
    text="👑",
    font=("Arial", 16)
)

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
    4: ("Villa House", 200),
    7: ("Cinema", 200),
    8: ("Zoo", 230),

    11: ("River Town", 140),
    14: ("Hotel", 270),
    17: ("Beach", 200),
    19: ("Airport", 400),

    21: ("Museum", 200),
    22: ("Library", 150),
    24: ("Mall", 300),
    26: ("Bank", 300),
    28: ("Hospital", 350),

    32: ("Coffee Shop", 120),
    33: ("Aquarium", 200),
    34: ("Island Resort", 290),
    35: ("Stadium", 330),
    39: ("Festival", 100)
}
top_row = [21, 22, 24, 26, 28]

bottom_row = [1, 4, 7, 8]

left_row = [11, 14, 17, 19]

right_row = [32, 33, 34, 35, 39]

space_money = {
    3: (-60, "Bought a Cat"),
    5: (100, "Received a Gift"),
    6: (-100, "Hospital Bill"),
    9: (-140, "Got Robbed"),
    12: (230, "Salary Day"),
    13: (-75, "Paid Insurance"),
    15: (-80, "Restaurant Bill"),
    16: (-100, "Lost Necklace"),
    18: (-120, "Lost at Casino"),
    23: (-50, "Income Tax"),
    25: (100, "Won Lottery"),
    29: (-100, "Car Crash"),
    31: (140, "Scholarship Award"),
    36: (-110, "Ariana Concert Ticket"),
    37: (75, "Found Wallet"),
    38: (-60, "Phone Repair")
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
        text += f"{place}. Player {player+1} rolled {roll}\n"

    messagebox.showinfo("Starting Order", text)

    current_player = turn_order[0]
# update money
def update_money_display():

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
def animate_dice():
    for i in range(15):  # animation frames

        temp1 = random.randint(1, 6)
        temp2 = random.randint(1, 6)

        canvas.itemconfig(
            dice_label,
            text=f"{dice_faces[temp1]} {dice_faces[temp2]}"
        )

        canvas.update()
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

    canvas.unbind("<Button-1>")

    destination = free_parking_choice

    player_positions[player] = destination

    x, y = positions[destination]
    dx, dy = offsets[player]

    canvas.coords(
        players[player],
        x + dx - 8,
        y + dy - 8,
        x + dx + 8,
        y + dy + 8
    )

    return destination
def move_player():
    global current_player
    
    while eliminated[current_player]:
        current_index = turn_order.index(current_player)

        while True:
            current_index = (current_index + 1) % 4
            next_player = turn_order[current_index]

            if not eliminated[next_player]:
                current_player = next_player
                break
    if in_jail[current_player]:

        messagebox.showinfo(
            "Jail",
            f" {player_names[current_player]} misses this turn."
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

        return
        
    # Animate first
    animate_dice()

    # Final roll
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    roll = dice1 + dice2
    
    if dice1 == dice2:
        double_count[current_player] += 1
    else:
        double_count[current_player] = 0

    if double_count[current_player] >= 3:

        messagebox.showinfo(
        "Cheating!",
        f" {current_player+1} rolled doubles 3 times in a row and goes to Jail!"
    )
        player_positions[current_player] = 10
        in_jail[current_player] = True
        double_count[current_player] = 0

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

        return

    canvas.itemconfig(
    dice_label,
    text=f"{dice_faces[dice1]} {dice_faces[dice2]}"
)

    canvas.itemconfig(
    dice_total,
    text=f"Roll: {roll}"
)
# move token
    old_pos = player_positions[current_player] 

    for step in range(roll):
        pos = (old_pos + step + 1) % len(positions)
        
        if pos == 0:   # passed GO
            player_money[current_player] += 200

            messagebox.showinfo(
            "GO",
            f" {player_names[current_player]} received $200"
        )

        x, y = positions[pos]
        dx, dy = offsets[current_player]

        canvas.coords(
            players[current_player],
            x + dx - 8,
            y + dy - 8,
            x + dx + 8,
            y + dy + 8
        )

        canvas.update()
        root.after(400)   # speed of movement (milliseconds)

    new_pos = pos
    player_positions[current_player] = new_pos
    # win award
    if new_pos == 30:

    # Remember previous award property
        old_award = awards.double_rent_property

        chosen = choose_double_rent(
        current_player,
        owned_properties,
        properties
    )

        if chosen is not None:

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

        # Place award on new property
        show_award_property(chosen)

        name, price = properties[chosen]

        update_property_to_double_rent(
            canvas,
            property_texts,
            chosen,
            name,
            price
        )
    
       # Pass GO
    if new_pos < old_pos:
        player_money[current_player] += 200

        messagebox.showinfo(
            "GO",
            f" {player_names[current_player]} received $200"
        )
        
    # go to jail
    if new_pos == 10:
        messagebox.showinfo(
        "Jail",
        f" {player_names[current_player]} goes to Jail!"
    )
        player_positions[current_player] = 10
        in_jail[current_player] = True
        new_pos = 10
    if new_pos == 20:
        new_pos = free_parking_teleport(current_player)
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
        properties
    )


    if result == "DESTROY_PROPERTY":
        choose_property_to_destroy(
        current_player,
        owned_properties,
        player_properties,
        properties,
        property_markers,
        property_texts,
        canvas,
        restore_normal_rent,
        property_shields,
        shield_markers
    )
    if result == "SHIELD":
        protected_property = choose_property_to_shield(
            current_player,
            owned_properties,
            properties,
            property_shields
        )

        if protected_property is not None:
            show_shield(protected_property)
    #money space
    change = 0
    reason = ""

    if new_pos in space_money:
        change, reason = space_money[new_pos]

        player_money[current_player] += change

        if change > 0:
            messagebox.showinfo(
            "Money Received",
            f"{reason}\n\n {player_names[current_player]} received ${change}"
        )

        elif change < 0:
            messagebox.showinfo(
            "Money Lost",
            f"{reason}\n\n {player_names[current_player]} lost ${abs(change)}"
        )
    update_money_display()
    # Buy property
    if new_pos in properties:

        name, price = properties[new_pos]

        if new_pos not in owned_properties:

            buy = messagebox.askyesno(
                "Buy Property",
                f" {player_names[current_player]}\nBuy {name} for ${price}?"
            )

            if buy and player_money[current_player] >= price:
                show_owner(new_pos, current_player)

                update_property_to_rent(        
                canvas,
                property_texts,
                new_pos,
                name,
                price
            )   

                player_money[current_player] -= price
                update_money_display()

                owned_properties[new_pos] = current_player
                messagebox.showinfo(
                "Property Bought",
                f" {player_names[current_player]} bought {name} for ${price}"
            )
                player_properties[current_player].append(name)
                property_label.config(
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

        else:


            owner = owned_properties[new_pos]

            if owner != current_player:
                rent = int(price * 0.25)
                if new_pos == awards.double_rent_property:
                    rent *= 2

                    messagebox.showinfo(
                "DOUBLE RENT",
                f"{name} has the Award bonus!"
            )
                player_money[current_player] -= rent
                player_money[owner] += rent

                messagebox.showinfo(
                    "Rent",
                    f" {player_names[current_player]} paid ${rent} rent to Player {owner+1}"
                )
                buy_price = int(price * 2)
                #buy owned property // new owner
            
                buy_land = messagebox.askyesno(
                "Buy Property",
                f"Do you want to buy {name} from Player {owner+1} for ${buy_price}?"
            )
                if buy_land:

                    if player_money[current_player] < buy_price:
                        messagebox.showinfo(
                        "Not Enough Money",
                        "You don't have enough money!"
                    )
                    else:
                        player_money[current_player] -= buy_price
                        player_money[owner] += buy_price

                        player_properties[owner].remove(name)
                        player_properties[current_player].append(name)

                        owned_properties[new_pos] = current_player

                        if new_pos in property_markers:
                            canvas.delete(property_markers[new_pos])

                        show_owner(new_pos, current_player)

                        winner = check_row_winner()

                        if winner is not None:
                            messagebox.showinfo(
                            "ROW MONOPOLY!",
                            f"{player_names[winner]} owns an entire side and wins!"
                        )
                            roll_button.config(state="disabled")
                            return
            else:
                messagebox.showinfo(
                "Your Property",
                f"You landed on your own {name}."
            )

            property_label.config(
                    text=
                    f"P1:{len(player_properties[0])}  "
                    f"P2:{len(player_properties[1])}  "
                    f"P3:{len(player_properties[2])}  "
                    f"P4:{len(player_properties[3])}"
                )
    
#bankrupt
    while player_money[current_player] < 0:

        sold = force_sell_property(
            current_player,
            player_money,
            owned_properties,
            player_properties,
            properties,
            property_markers,
            canvas
    )
        
        if not sold:
            break

    if player_money[current_player] < 0:

        player_money[current_player] = 0
        eliminated[current_player] = True

    # remove all owned properties
        for pos, owner in list(owned_properties.items()):
            if owner == current_player:

                del owned_properties[pos]
                name, price = properties[pos]

                restore_normal_rent(
                canvas,
                property_texts,
                pos,
                name,
                price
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
#delete award marker
    if awards.double_rent_property is not None:
        owner = owned_properties.get(awards.double_rent_property)

        if owner == current_player:
            canvas.delete(award_marker)
            award_marker = None
            awards.double_rent_property = None

        player_properties[current_player].clear()

        property_label.config(
        text=
        f"P1:{len(player_properties[0])}  "
        f"P2:{len(player_properties[1])}  "
        f"P3:{len(player_properties[2])}  "
        f"P4:{len(player_properties[3])}"
    )

        messagebox.showinfo(
        "Bankrupt",
        f" {player_names[current_player]} is out of the game!"
    )
    # Check winner
    alive = 0
    winner = -1

    for i in range(4):
        if not eliminated[i]:
            alive += 1
            winner = i

    if alive == 1:
        messagebox.showinfo(
            "Winner",
            f"{player_names[winner]} Wins!"
        )
        roll_button.config(state="disabled")
        return

    # Next player

    if dice1 == dice2:

        messagebox.showinfo(
        "Double!",
        f" {current_player+1} rolled doubles and gets another turn!"
    )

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

dice_label = canvas.create_text(
    380,
    165,
    text="⚀ ⚀",
    font=("Segoe UI Emoji", 55, "bold"),
    fill="navy"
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

player_frame = tk.Frame(side_frame)
player_frame.pack(anchor="n")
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

update_money_display()
determine_turn_order()

root.mainloop()
