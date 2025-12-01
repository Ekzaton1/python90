# import telebot
# from telebot import types
# bot = telebot.TeleBot('8517116221:AAHHplDbt6QI2VQn2jcG2eHKK1MiGUWdj4s')

# @bot.message_handler(commands=['start'])
# def start(message):
#     name = message.from_user.first_name
#
#     kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
#
#     btn1 = types.KeyboardButton('Hello')
#     btn2 = types.KeyboardButton('Help')
#
#     kb.add(btn1, btn2)
#
#     bot.send_message(message.chat.id, f'Hello {name}', reply_markup=kb)
#
# @bot.message_handler(content_types=['text'])
# def text(message):
#     if message.text == 'Hello':
#         bot.send_message(message.chat.id, 'Hello')
#
#     elif message.text == 'Help':
#         bot.send_message(message.chat.id, 'Требуется улучшение')
#
#     else:
#         bot.send_message(message.chat.id, 'Click')
#
# bot.polling()

import telebot
from telebot import types

bot = telebot.TeleBot('8517116221:AAHHplDbt6QI2VQn2jcG2eHKK1MiGUWdj4s')

characters = {
    "Леви Акерман": {
        "photo": "https://i.pinimg.com/1200x/40/e4/f2/40e4f222740a74b3a284a900e3fdeead.jpg",
        "desc": "Леви Акерман — сильнейший боец человечества."
    },
    "Саэ Итоши": {
        "photo": "https://i.pinimg.com/736x/67/b7/d5/67b7d5552924651bfbcea340b04e7ec4.jpg",
        "desc": "Лучший молодой футболист Японии."
    },
    "Эл Лоулайт": {
        "photo": "https://i.pinimg.com/736x/c2/00/32/c20032ab1d33fc1d1bcd11d1e2f4345f.jpg",
        "desc": "Эл Лоулайт — лучший детектив в мире."
    }
}

@bot.message_handler(commands=['start'])
def start(message):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for name in characters:
        kb.add(types.KeyboardButton(name))
    bot.send_message(message.chat.id, "Выбери персонажа:", reply_markup=kb)

@bot.message_handler(content_types=['text'])
def send_info(message):
    if message.text in characters:
        bot.send_photo(
            message.chat.id,
            characters[message.text]["photo"],
            caption=characters[message.text]["desc"]
        )
    else:
        bot.send_message(message.chat.id, "Выбери персонажа кнопкой.")

bot.polling()


