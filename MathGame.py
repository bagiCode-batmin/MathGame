import random
import telebot
import secretconfigz as sc

bot = telebot.TeleBot(sc.token)


points = {
    "comp": 0,
    "player": 0
}

@bot.message_handler(commands=['start'])
def main(msg):
    while True:
        a = random.randint(10, 90)
        b = random.randint(10, 90)
        op = random.choice(("+", "-"))
        if op == "+":
            ans = a + b
            bot.send_message(msg.chat.id, f"{a} + {b} = ")
            user = msg.reply_to_message

        else:
            ans = a - b
            bot.send_message(msg.chat.id, f"{a} - {b} = ")
            user = msg.reply_to_message

        if user == str(ans):
            print("Верно!")
            points["player"] += 1
        else:
            print("Ты ошибся. Попрбуй ещё разок")
            points["comp"] += 1

        print(f'Счëт: {points["player"]}:{points["comp"]}')

bot.infinity_polling()
