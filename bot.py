import telebot

TOKEN = "9096890508:AAElGRMii7L0ax01Q3_GPupe6fG0HpLidfU"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "اهلا فيك! البوت شغال ✅")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.reply_to(message, "وصلتني رسالتك: " + message.text)

print("البوت شغال...")
bot.polling()
