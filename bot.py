import config
from random import choice
import telebot
print(config.token)


bot = telebot.TeleBot(config.token)


# Handle '/start' and '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Hi there, I am EchoBot.
I am here to echo your kind words back to you. Just say anything nice and I'll say the exact same thing to you!\
""")
    
@bot.message_handler(commands=['joke'])
def joke_handler(message):
    joke = choice(["Почему французы едят улиток? — Они не любят фастфуд", "Я учусь с интересом. Мне очень интересно, зачем я учусь?"])
    bot.reply_to(message, joke)

@bot.message_handler(commands=['quote'])
def quote_handler(message):
    quote = choice(["Запомни: всего одна ошибка – и ты ошибся.", "Работа — это не волк. Работа — ворк. А волк — это ходить.", "Никогда не сдавайтесь, идите к своей цели! А если будет сложно – сдавайтесь.", "Из проведённых 64-х боёв у меня 64 победы. Все бои были с тенью.", "В жизни всегда есть две дороги: одна — первая, а другая — вторая.", "Сила – не в бабках. Ведь бабки – уже старые.", "Если заблудился в лесу, иди домой."])
    bot.reply_to(message, quote)

@bot.message_handler(commands=['coin'])
def coin_handler(message):
    coin = choice(["ОРЕЛ", "РЕШКА"])
    bot.reply_to(message, coin)

@bot.message_handler(commands=['info'])
def send_welcome(message):
    bot.reply_to(message, """\
в этом боте есть бот
""")

# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)


bot.infinity_polling()