import telebot
from secret_token import secret_token
from telebot import types
import random
from compliments import  compliments

token = secret_token.get('Bot_API_token')
bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(message.chat.id, "Привет, {0.first_name}".format(message.from_user), reply_markup=markup)

@bot.message_handler(content_types=['text'])
def messaging(message):
    if (message.text == "Жги"):
        bot.send_message(message.chat.id, text=f"{random.choice(compliments)}")
    elif (message.text == "Бесоёбим"):
        bot.send_message(message.chat.id, text=f"{random.choice(compliments)}")
    elif (message.text == "Бесоебим"):
        bot.send_message(message.chat.id, text=f"{random.choice(compliments)}")

bot.polling(none_stop=True, interval=0)

