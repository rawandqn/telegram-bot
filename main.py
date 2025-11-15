import telebot

# ضعِ التوكن هنا بين علامتي الاقتباس
TOKEN = "8596475372:AAHd48MLJOH2V9s8pDDpWNGnzmkN0AmqMRs"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً بك في بوت التكنولوجيا! 😊\nاكتبي سؤالك من الكتاب وأنا سأجيبك.")

@bot.message_handler(func=lambda msg: True)
def echo_all(message):
    # هنا لاحقاً سنضيف كود قراءة الكتاب
    bot.reply_to(message, f"تم استقبال سؤالك: {message.text}")

bot.polling()