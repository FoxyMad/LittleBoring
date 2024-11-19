import telebot
from secret_token import secret_token
from telebot import types
import random
from compliments import  compliments

token = secret_token.get('Bot_API_token')
bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def start_message(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    start_button = types.KeyboardButton("Старт")
    action_button = types.KeyboardButton("Комплимент")
    markup.add(start_button, action_button)
    bot.send_message(message.chat.id, "Привет, {0.first_name}".format(message.from_user), reply_markup=markup)

@bot.message_handler(content_types=['text'])
def buttons(message):
    if (message.text == "Старт"):
        bot.send_message(message.chat.id, text="Могу сказать что-то приятное, просто попроси")
    elif (message.text == "Комплимент"):
        bot.send_message(message.chat.id, text=f"{random.choice(compliments)}")


bot.polling(none_stop=True, interval=0)

