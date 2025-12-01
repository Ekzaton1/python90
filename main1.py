# import telebot
#
# bot = telebot.TeleBot(token='ТВОЙ_ТОКЕН_СЮДА')
#
# @bot.message_handler(commands=['start'])
# # def start(message):
# #     bot.send_message(message.chat.id, "Привет! Я бот")
#
# def start(message):
#     name = message.from_user.first_name
#     bot.send_message(message.chat.id, f"Hello {name}")
#
# @bot.message_handler(content_types=['text'])
# def text(message):
#     bot.send_message(message.chat.id, message.text)
#
# bot.polling()
