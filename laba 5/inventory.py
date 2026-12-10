def count_slots(items_dict, max_in_stack):
    slots = 0
    for count in items_dict.values():
        slots += (count + max_in_stack - 1) // max_in_stack
    return slots


def add_ingredient(bag, name, amount=1):
    try:
        new_count = bag.get(name, 0) + amount
        temp_bag = bag.copy()
        temp_bag[name] = new_count

        if count_slots(temp_bag, 25) > 25:
            raise ValueError("Сумка інгредієнтів повна (макс. 25 слотів по 25 шт)!")

        bag[name] = new_count
        return True
    except ValueError as err:
        print(f"[Помилка інвентарю]: {err}")
        return False


def add_potion(belt, name, amount=1):
    try:
        new_count = belt.get(name, 0) + amount
        temp_belt = belt.copy()
        temp_belt[name] = new_count

        if count_slots(temp_belt, 10) > 10:
            raise ValueError("Пояс для зілля повний (макс. 10 слотів по 10 шт)!")

        belt[name] = new_count
        return True
    except ValueError as err:
        print(f"[Помилка інвентарю]: {err}")
        return False


def show_inventory(bag, belt):
    print(f"\n--- ІНГРЕДІЄНТИ (Слотів: {count_slots(bag, 25)}/25) ---")
    if not bag:
        print("Порожньо")
    for name, qty in bag.items():
        print(f"- {name}: {qty} шт.")

    print(f"\n--- ЗІЛЛЯ (Слотів: {count_slots(belt, 10)}/10) ---")
    if not belt:
        print("Порожньо")
    for name, qty in belt.items():
        print(f"- {name}: {qty} шт.")