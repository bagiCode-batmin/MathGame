import random
import telebot
import secretconfigz as sc

keyzz = telebot.TeleBot(sc.token)


points = {
    "comp": 0,
    "player": 0
}

while True:
    a = random.randint(10, 90)
    b = random.randint(10, 90)
    op = random.choice(("+", "-"))
    if op == "+":
        ans = a + b
        user = input(f"{a} + {b} = ")
    else:
        ans = a - b
        user = input(f"{a} - {b} = ")

    if user == str(ans):
        print("Верно!")
        points["player"] += 1
    else:
        print("Ты ошибся. Попрбуй ещё разок")
        points["comp"] += 1

    print(f'Счëт: {points["player"]}:{points["comp"]}')
