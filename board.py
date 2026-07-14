import tkinter as tk
from property_panel import PropertyPanel
from event_display import create_event_display
from paint_utils import (
    paint_property,
    DEFAULT_PROPERTY,
    CHANCE_COLOR,
    MONEY_GAIN,
    MONEY_LOSS
)
root =  tk.Tk()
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

property_blocks = {}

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

property_panel = PropertyPanel(side_frame)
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
top_positions = [21,22,23,24,25,26,27,28,29]

for i, pos in enumerate(top_positions):

    x1 = margin + corner + i * space
    x2 = x1 + space

    if pos == 27:
        color = CHANCE_COLOR
    elif pos == 23:
        color = MONEY_LOSS
    elif pos == 25:
        color = MONEY_GAIN
    else:
        color = DEFAULT_PROPERTY

    block = canvas.create_rectangle(
        x1,
        margin,
        x2,
        margin + corner,
        fill=color,
        outline="#555555",
        width=2
    )

    property_blocks[pos] = block

# BOTTOM
bottom_positions = [9,8,7,6,5,4,3,2,1]

for i, pos in enumerate(bottom_positions):

    x1 = margin + corner + i * space
    x2 = x1 + space

    if pos == 2:
        color = CHANCE_COLOR
    elif pos == 9:
        color = MONEY_LOSS
    elif pos == 5:
        color = MONEY_GAIN
    else:
        color = DEFAULT_PROPERTY

    block = canvas.create_rectangle(
        x1,
        margin + board - corner,
        x2,
        margin + board,
        fill=color,
        outline="#555555",
        width=2
    )

    property_blocks[pos] = block

# LEFT
left_positions = [19,18,17,16,15,14,13,12,11]

for i, pos in enumerate(left_positions):

    y1 = margin + corner + i * space
    y2 = y1 + space

    if pos == 16:
        color = MONEY_LOSS
    elif pos == 12:
        color = MONEY_GAIN
    else:
        color = DEFAULT_PROPERTY

    block = canvas.create_rectangle(
        margin,
        y1,
        margin + corner,
        y2,
        fill=color,
        outline="#555555",
        width=2
    )

    property_blocks[pos] = block

# RIGHT
right_positions = [31,32,33,34,35,36,37,38,39]

for i, pos in enumerate(right_positions):

    y1 = margin + corner + i * space
    y2 = y1 + space

    if pos == 36:
        color = MONEY_LOSS
    elif pos == 31 or pos == 37:
        color = MONEY_GAIN
    else:
        color = DEFAULT_PROPERTY

    block = canvas.create_rectangle(
        margin + board - corner,
        y1,
        margin + board,
        y2,
        fill=color,
        outline="#555555",
        width=2
    )

    property_blocks[pos] = block
# Right side (top -> bottom)
for i in range(9):
    x = margin + board - corner/2
    y = margin + corner + i * space + space/2
    positions.append((x, y))
    
#create player
start_x, start_y = positions[0]

player_colors = ["red", "blue", "green", "orange"]
players = []

offsets = [
    (-10, -10),
    (10, -10),
    (-10, 10),
    (10, 10)
]

TOKEN_RADIUS = 8

for i in range(4):

    dx, dy = offsets[i]

    token = canvas.create_oval(
        start_x + dx - TOKEN_RADIUS,
        start_y + dy - TOKEN_RADIUS,
        start_x + dx + TOKEN_RADIUS,
        start_y + dy + TOKEN_RADIUS,
        fill=player_colors[i],
        outline="white",
        width=2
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
    "Car\nCompany\nPrice: 330$"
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
    "Zoo\nPrice: 270$",
    "Cinema\nPrice: 250$",
    "Pharmacy\nPrice: 220$",
    "Gift\nGot: 80$",
    "Villa\nHouse\nPrice: 300$",
    "Pet\nStore\nPrice: 180$",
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
    "Casino\nPrice: 290$",
    "Beach\nPrice: 320$",
    "Lost\nNecklace\nLost: 100$",
    "Insurance\nCompany\nPrice: 240$",
    "Hotel\nPrice: 270$",
    "Restaurant\nPrice: 150$",
    "Salary Day\nGot: 180$",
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
    "Scholarship\nGot: 120$",
    "Coffee Shop\nPrice: 120$",
    "Aquarium\nPrice: 230$",
    "Island\nResort\nPrice: 290$",
    "Stadium\nPrice: 330$",
    "Go To Ariana\nConcert\nPay: 110$",
    "Found Wallet\nGot: 75$",
    "Flower Store\nPrice: 130$",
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
logo_x = margin + board / 2
logo_y = margin + board / 2

canvas.create_text(
    logo_x,
    logo_y,
    text="MONOPOLY",
    font=("Arial", 48, "bold"),
    fill="red"
)

# Event panel location
event_board_frame = tk.Frame(
    canvas,
    bg="#FFF9D9",
    bd=2,
    relief="ridge"
)

canvas.create_window(
    logo_x,
    logo_y + 150,
    window=event_board_frame
)
create_event_display(event_board_frame)