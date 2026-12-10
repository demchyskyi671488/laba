from inventory import show_inventory
from actions import give_daily_ingredients, brew_potion, sell_potions


def main():
    bag = {}
    belt = {}
    gold = 100
    day = 1

    print("=== ГРА АЛХІМІК ===")
    print("Мета: назбирати 2000 золота за 20 днів (оренда лавки — 30 зол./день).")
    give_daily_ingredients(bag)

    while day <= 20:
        try:
            print(f"\n=== ДЕНЬ {day}/20 | Золото: {gold}/2000 ===")
            print("1. Показати інвентар")
            print("2. Зварити зілля")
            print("3. Завершити день (ринок + сон)")
            print("0. Вийти")

            cmd = int(input("Дія: "))

            if cmd == 1:
                show_inventory(bag, belt)
            elif cmd == 2:
                brew_potion(bag, belt)
            elif cmd == 3:
                gold = sell_potions(belt, gold)

                if gold >= 2000:
                    print(f"\nПЕРЕМОГА! Ви назбирали {gold} золота і викупили вежу алхіміка!")
                    return

                gold -= 30
                print(f"Оренда лавки: -30 зол. Залишилось: {gold} зол.")

                if gold < 0:
                    print("\nПРОГРАШ! У вас закінчилося золото на оренду.")
                    return

                day += 1
                if day <= 20:
                    give_daily_ingredients(bag)

            elif cmd == 0:
                print("Вихід з гри.")
                return
            else:
                print("Оберіть цифру від 0 до 3!")

        except ValueError:
            print("[Помилка]: Вводьте лише цифри меню!")
        except Exception as e:
            print(f"[Невідома помилка]: {e}")

    print(f"\nПРОГРАШ! Минуло 20 днів, а ви зібрали лише {gold} золота.")


if __name__ == "__main__":
    main()