import random

current_event = None
event_turns_left = 0


EVENTS = [
    {
        "name": "Storm",
        "properties": ["Beach", "Island Resort"],
        "multiplier": 0.5,
        "message": "⛈ Storm!"
    },

    {
        "name": "Tourist Season",
        "properties": ["Airport"],
        "multiplier": 1.4,
        "message": "✈ Tourist Season!"
    },

    {
        "name": "Shopping Festival",
        "properties": ["Mall", "Coffee Shop", "Restaurant"],
        "multiplier": 1.5,
        "message": "🛍 Shopping Festival!"
    },

    {
        "name": "Economic Recession",
        "properties": ["Bank", "Casino"],
        "multiplier": 0.6,
        "message": "📉 Economic Recession!"
    },

    {
        "name": "Hospital Emergency",
        "properties": ["Hospital", "Pharmacy"],
        "multiplier": 1.7,
        "message": "🚑 Health Emergency!"
    },

    {
        "name": "Movie Premiere",
        "properties": ["Cinema"],
        "multiplier": 2.0,
        "message": "🎬 Movie Premiere!"
    },

    # NEW EVENTS
    {
        "name": "Fishing Season",
        "properties": ["River Town"],
        "multiplier": 1.4,
        "message": "🎣 Fishing Season!"
    },

    {
        "name": "Summer Season",
        "properties": ["Beach", "Island Resort"],
        "multiplier": 1.3,
        "message": "☀ Summer Season!"
    },

    {
        "name": "Animal Day",
        "properties": ["Zoo", "Pet Store"],
        "multiplier": 1.5,
        "message": "🐾 Animal Day!"
    },

    {
        "name": "Education Day",
        "properties": ["Library", "Museum"],
        "multiplier": 1.5,
        "message": "📚 Education Day!"
    },

    {
        "name": "Petroleum Crisis",
        "properties": ["Car Company"],
        "multiplier": 0.6,
        "message": "⛽ Petroleum Crisis!"
    },

    {
        "name": "World War",
        "properties": "ALL",
        "multiplier": 0.4,
        "message": "⚔ World War!"
    }
]


# =========================
# START EVENT
# =========================
def start_random_event():
    global current_event, event_turns_left

    current_event = random.choice(EVENTS)
    event_turns_left = 10

    return current_event


# =========================
# TURN DECREASE
# =========================
def decrease_event_turn():
    global current_event, event_turns_left

    if current_event is None:
        return

    event_turns_left -= 1

    if event_turns_left <= 0:
        current_event = None


# =========================
# MULTIPLIER LOGIC
# =========================
def get_event_multiplier(property_name):

    if current_event is None:
        return 1

    effect = current_event["properties"]

    if effect == "ALL":
        return current_event["multiplier"]

    if property_name in effect:
        return current_event["multiplier"]

    return 1


# =========================
# MAIN TRIGGER FUNCTION
# =========================
def trigger_world_event(
    canvas,
    property_texts,
    properties,
    owned_properties,
    property_levels,
    top_row,
    bottom_row,
    left_row,
    right_row
):
    from property_bonus import refresh_all_rents

    event = start_random_event()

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

    return event

def get_event_description():

    if current_event is None:
        return "No Active Event"

    if current_event["properties"] == "ALL":
        affected = "All Properties"
    else:
        affected = ", ".join(current_event["properties"])

    percent = int((current_event["multiplier"] - 1) * 100)

    if percent >= 0:
        effect = f"+{percent}% Rent"
    else:
        effect = f"{percent}% Rent"

    return (
        f"{current_event['name']}\n"
        f"Affected:\n{affected}\n"
        f"Effect: {effect}"
    )