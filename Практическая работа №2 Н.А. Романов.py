print('Ты: Где я?')
print('Какой сейчас год?')
print('Как я здесь оказался?')
print('Почему здесь так темно и где выход?')
print('*Ты находишь выключатель и находишь записку*')
print('*На ней написано: "Отгадай все загадки — и получишь сокровища. Иначе — останешься здесь навсегда."*')

def get_input(prompt):
    return input(prompt).strip()

def check_order(attempt, correct):
    return tuple(attempt.replace(" ", "").split(",")) == correct

def has_keys(inventory, required):
    return set(required).issubset(set(inventory))

inventory = []
solved = set()

print("\nПеред тобой три камня на пьедесталах.")
stones = ["green","red", "blue"]
correct_order = ("red", "green", "blue")

print("Надпись: 'Расставь камни в правильном порядке.'")
print("Доступные камни:", ", ".join(stones))
print("Введи их через запятую (например: blue, green, red)")

while True:
    answer = get_input("Твой ответ: ")
    if check_order(answer, correct_order):
        print("Камни засветились! Загадка решена.")
        solved.add("puzzle1")
        inventory.append("medallion")
        print("Из стены выпал медальон. Взято.")
        break
    else:
        print("Неверно. Камни потемнели.")
        print("Подсказка: вспомни цвета радуги, но не все!")

print("\nТы проходишь дальше. Перед тобой дверь с тремя замками.")
locks = {
    "left": "bronze_key",
    "middle": "silver_key",
    "right": "gold_key"
}

room_items = ["bronze_key", "gold_key", "dust", "silver_key", "book"]
print("На полу лежат предметы:", ", ".join(room_items))
item_choice = get_input("Что возьмёшь? ")

if item_choice in room_items:
    inventory.append(item_choice)
    print(f"Ты взял: {item_choice}")
else:
    print("Такого предмета нет.")

print("\nТы осматриваешь инвентарь:", ", ".join(inventory) if inventory else "пусто")

required_keys = list(locks.values())

if has_keys(inventory, required_keys):
    print("Все ключи найдены! Дверь открыта.")
    solved.add("puzzle2")
elif any(key in inventory for key in required_keys):
    found = [k for k in required_keys if k in inventory]
    print(f"У тебя есть ключи: {', '.join(found)}")
    print("Но нужно собрать все три!")
else:
    print("У тебя нет нужных ключей.")

while len(solved) < 2:
    print("\nТы возвращаешься в комнату с предметами.")
    print("На полу всё ещё лежат:", ", ".join(room_items))
    item_choice = get_input("Что возьмёшь теперь? ")
    if item_choice in room_items and item_choice not in inventory:
        inventory.append(item_choice)
        print(f"Ты взял: {item_choice}")
    elif item_choice in inventory:
        print("У тебя уже есть этот предмет.")
    else:
        print("Такого предмета нет.")
    
    if has_keys(inventory, required_keys):
        print("Все ключи собраны! Дверь открыта.")
        solved.add("puzzle2")
        break
    else:
        found_keys = [k for k in required_keys if k in inventory]
        if found_keys:
            print(f"У тебя есть ключи: {', '.join(found_keys)}")
            print("Продолжай искать остальные.")


print("\nЗа дверью — коридор. В конце — две двери: левая и правая.")
print("Рядом стоят два охранника: А и Б.")
print("Ты знаешь: один всегда лжёт, другой — всегда говорит правду.")
print("Ты можешь задать ОДИН вопрос одному из них.")

questions = [
    "1. Спросить у А: 'Какая дверь ведёт к выходу?'",
    "2. Спросить у Б: 'Какая дверь ведёт к выходу?'",
    "3. Спросить у А: 'Что бы сказал твой напарник о двери к выходу?'",
    "4. Спросить у Б: 'Что бы сказал твой напарник о двери к выходу?'"
]

for q in questions:
    print(q)

choice = get_input("Выбери номер вопроса (1-4): ")

if choice in ("3", "4"):
    print("Ты задал хитрый вопрос!")
    print("Независимо от ответа, ты понимаешь: нужно выбрать ДРУГУЮ дверь.")
    print("Ты открываешь правую дверь — за ней свет и свежий воздух!")
    solved.add("puzzle3")
else:
    print("Ты получил ответ... но не знаешь, правду ли сказал охранник.")
    print("Ты выбираешь наугад — и попадаешь в ловушку.")
    print("GAME OVER")
    exit()
    
print("\nТы видишь сундук. На нём надпись:")
print('"Чтобы открыть меня, скажи: сколько загадок ты решил?"')
puzzle_count = get_input("Твой ответ (цифра): ")

try:
    count = int(puzzle_count)
except:
    count = 0

if count == len(solved) and len(solved) == 3:
    print("Сундук распахнулся!")
    print("Внутри — золото, драгоценности и карта выхода!")
    print("Ты находишь путь наружу. Победа!")
elif len(solved) == 3:
    print("Ты решил обе загадки, но назвал неверное число.")
    print("Сундук остаётся закрытым. Ты уходишь ни с чем...")
else:
    print("Ты не справился со всеми загадками.")
    print("Свет гаснет. Ты остаёшься в темноте навсегда.")
    print("GAME OVER")

print("\nСпасибо за игру!")