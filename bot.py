import telebot
import os

TOKEN = os.environ.get('BOT_TOKEN')
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Салом ака! Ман боти Руқия 🤖💰\n\nБот бомуваффақият ба кор даромад!\n\nКомандаҳо:\n/start - Оғоз\n/earn - Пул кор кардан\n/help - Ёрдам")

@bot.message_handler(commands=['earn'])
def earn(message):
    bot.reply_to(message, "💰 3 РОҲИ ПУЛ КОР КАРДАН:\n\n1. Канали Telegram + Реклама фурӯш\n2. Боти пулакӣ барои дигарон соз\n3. Обуначиёни VIP пулакӣ\n\nДере нагузашта боти ту ҳам пул медарорад!")

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.reply_to(message, "Ёрдам: /start пахш кун ва оғоз кун")

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, "Нафаҳмидам ака 😅\n/start пахш кун")

print("Бот оғоз ёфт...")
bot.polling()
