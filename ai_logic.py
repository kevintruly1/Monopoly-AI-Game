# ai_logic.py
import awards
import random
import world_events

def greedy_buy(money, price):

    if money - price < 150:
        return False

    return True

def investor_buy(money, price):
    if price >= 250:
        return money >= price + 300

    return money >= price + 700

def defensive_buy(money, price):
    return money - price >= 700

def aggressive_buy(
    money,
    price,
    enemy_threat
):

    if enemy_threat:
        return True

    return money >= price

def ai_is_leading(
    player,
    player_money,
    player_properties
):

    my_score = (
        player_money[player]
        + len(player_properties[player]) * 200
    )

    for p in range(len(player_money)):

        if p == player:
            continue

        other_score = (
            player_money[p]
            + len(player_properties[p]) * 200
        )

        if other_score > my_score:
            return False

    return True

def ai_enemy_almost_wins(
    current_player,
    owned_properties,
    top_row,
    bottom_row,
    left_row,
    right_row
):
    """
    Returns True if another player is only ONE property
    away from completing an entire row.
    """

    rows = [
        top_row,
        bottom_row,
        left_row,
        right_row
    ]

    for row in rows:

        owner_count = {}

        for pos in row:

            owner = owned_properties.get(pos)

            if owner is None:
                continue

            if owner == current_player:
                continue

            owner_count[owner] = owner_count.get(owner, 0) + 1

        for owner, count in owner_count.items():

            if count >= len(row) - 1:
                return True

    return False

def ai_buy_property(
    player,
    position,
    price,
    player_money,
    player_properties,
    owned_properties,
    top_row,
    bottom_row,
    left_row,
    right_row,
    personality
):
    money = player_money[player]
    
    leading = ai_is_leading(
        player,
        player_money,
        player_properties
    )
    enemy_threat = ai_enemy_almost_wins(
        player,
        owned_properties,
        top_row,
        bottom_row,
        left_row,
        right_row
    )
    buy = False

    if personality == "greedy":
        buy = greedy_buy(money, price)

    elif personality == "investor":
        buy = investor_buy(money, price)

    elif personality == "aggressive":
        buy = aggressive_buy(
            money,
            price,
            enemy_threat
        )

    elif personality == "defensive":
        buy = defensive_buy(
            money,
            price
        )


    defensive = money <= 400

    if money < price:
        return False
    
    rows = [
            top_row,
            bottom_row,
            left_row,
            right_row
        ]
    # Is another player one property away from completing a row?
    for row in rows:

        enemy_owner = None
        enemy_count = 0

        for pos in row:

            owner = owned_properties.get(pos)

            if owner is None:
                continue

            if owner != player:

                if enemy_owner is None:
                    enemy_owner = owner
                    enemy_count = 1

                elif enemy_owner == owner:
                    enemy_count += 1

        if position in row and enemy_count >= len(row) - 1:

            # Buy it so the enemy cannot complete Monopoly
            return True
    # Another player is almost winning.
    # Be more defensive with money.
    if personality == "aggressive" and enemy_threat:

        for row in rows:

            if position in row:

                owners = {}

                for pos in row:

                    owner = owned_properties.get(pos)

                    if owner is None:
                        continue

                    if owner == player:
                        continue

                    owners[owner] = owners.get(owner, 0) + 1

                for owner, count in owners.items():

                    if count >= len(row) - 1:
                        return True

        # Otherwise save more cash.
        if money - price < 600:
            if buy:
                return True

            return False



    for row in rows:

        if position in row:

            owned_count = 0

            for pos in row:

                if owned_properties.get(pos) == player:
                    owned_count += 1

            if owned_count >= len(row) - 1:
                return True

            if owned_count >= len(row) // 2:
                return True

        # Early game: prefer cheap properties
    if defensive:

        # Only buy if it completes a row
        for row in rows:

            if position in row:

                owned_count = 0

                for pos in row:

                    if owned_properties.get(pos) == player:
                        owned_count += 1

                if owned_count >= len(row) - 1:
                    return True

        # Only buy very cheap property
        if price <= 100 and money - price >= 200:
            return True

        return False   
    if leading:

        if money - price >= 200:
            return True

        for row in rows:

            if position in row:

                owned_count = 0

                for pos in row:

                    if owned_properties.get(pos) == player:
                        owned_count += 1

                if owned_count >= len(row) - 2:
                    return True
                
    if money >= 800:

        if price <= 200:
            return True

        if price >= 300:
            return False

        return money - price >= 500

    # Mid/Late game
    if price <= 150:
        return True

    if price <= 250 and money >= price + 400:
        return True

    if price <= 350 and money >= price + 700:
        return True

    # Very expensive properties
    if price > 350 and money >= 1500:
        return True

    return False


def ai_choose_property_to_destroy(
    current_player,
    owned_properties,
    properties,
    top_row,
    bottom_row,
    left_row,
    right_row,
    personality
):
    
     # Check if any enemy property exists
    enemy_properties = []

    for pos, owner in owned_properties.items():

        if owner != current_player:
            enemy_properties.append(pos)

    if not enemy_properties:
        return None

    rows = [
        top_row,
        bottom_row,
        left_row,
        right_row
    ]

    target = None
    best_count = 0
    best_value = 0

    for row in rows:

        owners = {}

        for pos in row:

            owner = owned_properties.get(pos)

            if owner is not None:
                owners[owner] = owners.get(owner, 0) + 1

        for owner, count in owners.items():

            if owner == current_player:
                continue

            total_value = 0

            for pos2, owner2 in owned_properties.items():

                if owner2 == owner:
                    total_value += properties[pos2][1]

            if personality == "aggressive":

                # Attack whoever is closest to completing a row
                if count > best_count:
                    best_count = count
                    target = owner

            elif personality == "investor":

                # Attack the richest player
                if total_value > best_value:
                    best_value = total_value
                    target = owner

            elif personality == "defensive":

                # Stop the player closest to winning
                if count > best_count:
                    best_count = count
                    target = owner

            elif personality == "greedy":

                # Mostly attack the richest player
                score = (
                    total_value
                    + count * 50
                )

                if score > best_value:
                    best_value = score
                    target = owner
                if target is None:
                    return None

    target_props = []

    for pos, owner in owned_properties.items():

        if owner == target:
            target_props.append(pos)

    if not target_props:
        return None

    if personality == "aggressive":
        best = None
        best_count = -1

        for prop in target_props:

            for row in rows:

                if prop in row:

                    count = 0

                    for p in row:

                        if owned_properties.get(p) == target:
                            count += 1

                    if count > best_count:
                        best = prop
                        best_count = count

        return best

    elif personality == "investor":
        return max(
            target_props,
            key=lambda p: properties[p][1]
        )

    elif personality == "defensive":
        return min(target_props, key=lambda p: properties[p][1])

    elif personality == "greedy":
        return random.choice(target_props)


def ai_choose_property_to_shield(
    current_player,
    owned_properties,
    properties,
    property_shields,
    top_row,
    bottom_row,
    left_row,
    right_row,
    personality
):

    rows = [
        top_row,
        bottom_row,
        left_row,
        right_row
    ]
  
    best_property = None
    best_score = -1

    for pos, owner in owned_properties.items():

        if owner != current_player:
            continue
        score = 0

        if personality == "defensive":
            score += 800

        elif personality == "greedy":
            score += 100

        elif personality == "investor":
            score += 300

        elif personality == "aggressive":
            score += 50
        
        # Skip already shielded properties
        if pos in property_shields:
            continue

        # Property value
        score += properties[pos][1]

        # Double-rent property is extremely important
        if pos == awards.double_rent_property:
            score += 1000

        # Row completion bonus
        for row in rows:

            if pos in row:

                owned_count = 0

                for p in row:
                    if owned_properties.get(p) == current_player:
                        owned_count += 1

                if owned_count == len(row) - 1:
                    score += 800

                elif owned_count == len(row) - 2:
                    score += 500

                elif owned_count >= len(row) // 2:
                    score += 250

        if score > best_score:
            best_score = score
            best_property = pos

    return best_property

def ai_choose_free_parking_destination(
    player,
    owned_properties,
    properties,
    top_row,
    bottom_row,
    left_row,
    right_row
):

    rows = [
        top_row,
        bottom_row,
        left_row,
        right_row
    ]

    best_position = None
    best_score = -9999

    for pos in range(40):

        if pos in [0, 10, 20, 30]:
            continue

        score = 0

        # Unowned property
        if pos in properties and pos not in owned_properties:

            price = properties[pos][1]

            score += 300
            score += max(0, 400 - price)

            for row in rows:

                if pos in row:

                    owned_count = 0

                    for p in row:
                        if owned_properties.get(p) == player:
                            owned_count += 1

                    score += owned_count * 200

        # Enemy property
        elif pos in owned_properties:

            owner = owned_properties[pos]

            if owner != player:

                price = properties[pos][1]

                score -= 200
                score -= int(price * 0.25)

        else:

            score -= 50

        if score > best_score:
            best_score = score
            best_position = pos

    return best_position


# ai thinking logic for world events

def ai_should_upgrade_property(
    player,
    position,
    properties,
    owned_properties,
    property_levels,
    player_money,
    personality,
    current_event=None
):
    """
    Decide whether the AI should upgrade this property.
    """

    # already max level
    if property_levels.get(position, 0) >= 5:
        return False

    money = player_money[player]

    upgrade_cost = int(properties[position][1] * 0.5)
    
    price = properties[position][1]

    # can't afford
    if money < upgrade_cost:
        return False

    # keep emergency money
    if money - upgrade_cost < 350:
        return False

    # ---- WORLD EVENT ----
    if current_event:

        multiplier = world_events.get_event_multiplier(
        properties[position][0]
        )

        if multiplier < 1:
            return False

        if multiplier > 1:
            return True

    rows = [
    [21,22,24,26,28,29],
    [1,3,4,6,7,8],
    [11,13,14,15,17,18,19],
    [32,33,34,35,38,39]
    ]

    owned = 0

    for row in rows:

        if position in row:

            for p in row:

                if owned_properties.get(p) == player:
                    owned += 1

    # -------------------------
    # GREEDY AI
    # -------------------------

    if personality == "greedy":

        if money - upgrade_cost >= 150:
            return True

    # -------------------------
    # INVESTOR AI
    # -------------------------

    elif personality == "investor":

        if price >= 300 and money > upgrade_cost + 300:
            return True

        return False

    # -------------------------
    # DEFENSIVE AI
    # -------------------------

    elif personality == "defensive":

        row_size = 0

        for row in rows:

            if position in row:

                row_size = len(row)

                break

        if owned >= row_size - 1:
            return True

        if money - upgrade_cost < 600:
            return False

        if owned >= row_size - 2:
            return True

    # -------------------------
    # AGGRESSIVE AI
    # -------------------------

    elif personality == "aggressive":

        if owned >= 3:
            return True

        if price >= 250 and money - upgrade_cost >= 200:
            return True

        return False
#deflault
    return False