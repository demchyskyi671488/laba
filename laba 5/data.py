import random

words1 = [
    "Місячний", "Вогняний", "Крижаний", "Тіньовий", "Сонячний",
    "Отруйний", "Срібний", "Золотий", "Драконячий", "Болотний",
    "Гірський", "Примарний", "Кристальний", "Зелений", "Червоний",
    "Древній", "Дикий", "Грозовий", "Піщаний", "Лісовий"
]
words2 = [
    "корінь", "цвіт", "мох", "гриб", "пил",
    "кристал", "лист", "шип", "нектар", "попіл"
]

INGREDIENTS = []
for w1 in words1:
    for w2 in words2:
        INGREDIENTS.append(f"{w1} {w2}")

POTIONS = {}
random.seed(1)

for i in range(1, 51):
    name = f"Зілля №{i}"
    ing1, ing2 = random.sample(INGREDIENTS, 2)
    POTIONS[name] = {
        "need": {ing1: 1, ing2: 1},
        "price": 100 + i * 10
    }