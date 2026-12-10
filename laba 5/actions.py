import random
from data import INGREDIENTS, POTIONS
from inventory import add_ingredient, add_potion


def give_daily_ingredients(bag):
    print("\nВи пішли в ліс і зібрали 5 інгредієнтів:")
    for _ in range(5):
        item = random.choice(INGREDIENTS)
        if add_ingredient(bag, item, 1):
            print(f" + {item}")


def brew_potion(bag, belt):
    try:
        can_craft = []
        for p_name, info in POTIONS.items():
            enough = True
            for ing, need_qty in info["need"].items():
                if bag.get(ing, 0) < need_qty:
                    enough = False
                    break
            if enough:
                can_craft.append(p_name)

        if not can_craft:
            raise LookupError("Не вистачає інгредієнтів для жодного зілля!")

        print("\nДоступні рецепти для варіння:")
        for i, name in enumerate(can_craft, 1):
            print(f"{i}. {name} (Ціна: {POTIONS[name]['price']} зол.)")

        choice = int(input("Оберіть номер зілля (0 - вихід): "))
        if choice == 0:
            return
        if choice < 1 or choice > len(can_craft):
            raise IndexError("Неправильний номер рецепта!")

        selected = can_craft[choice - 1]

        if add_potion(belt, selected, 1):
            for ing, need_qty in POTIONS[selected]["need"].items():
                bag[ing] -= need_qty
                if bag[ing] == 0:
                    del bag[ing]
            print(f"Успіх! Ви зварили {selected}!")

    except ValueError:
        print("[Помилка]: Потрібно ввести саме число!")
    except (LookupError, IndexError) as err:
        print(f"[Увага]: {err}")


def sell_potions(belt, gold):
    try:
        if not belt:
            print("\nНемає зілля для продажу.")
            return gold

        print("\nВаше зілля на продаж:")
        names = list(belt.keys())
        for i, name in enumerate(names, 1):
            print(f"{i}. {name} — {belt[name]} шт. (по {POTIONS[name]['price']} зол.)")

        choice = int(input("Що продаємо? (введіть номер або 0 щоб пропустити): "))
        if choice == 0:
            return gold
        if choice < 1 or choice > len(names):
            raise IndexError("Такого номера немає!")

        item_name = names[choice - 1]
        qty = int(input(f"Скільки штук продати (макс {belt[item_name]})?: "))

        if qty <= 0 or qty > belt[item_name]:
            raise ValueError("Некоректна кількість для продажу!")

        earned = qty * POTIONS[item_name]["price"]
        belt[item_name] -= qty
        if belt[item_name] == 0:
            del belt[item_name]

        print(f"Продано! Отримано +{earned} золота.")
        return gold + earned

    except ValueError as err:
        print(f"[Помилка введення]: {err}")
        return gold
    except IndexError as err:
        print(f"[Помилка вибору]: {err}")
        return gold