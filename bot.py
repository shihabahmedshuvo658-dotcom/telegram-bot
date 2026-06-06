import telebot
from telebot import types

TOKEN = "8986060520:AAGvX6nxWOVkbq78ij6f9BmDS93uWej_wxM"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    markup.row(
        types.KeyboardButton("📞 Contact Us"),
        types.KeyboardButton("📧 Email")
    )

    markup.row(
        types.KeyboardButton("💬 WhatsApp"),
        types.KeyboardButton("🌐 Facebook")
    )

    markup.row(
        types.KeyboardButton("📢 Telegram")
    )

    bot.send_message(message.chat.id, "Welcome!", reply_markup=markup)

@bot.message_handler(func=lambda m: True)
def buttons(message):
    if message.text == "📞 Contact Us":
        bot.reply_to(message, "Telegram Contact: @Yourshuvo")

    elif message.text == "📧 Email":
        bot.reply_to(message, "shihabahmedshuvo658@gmail.com")

    elif message.text == "💬 WhatsApp":
        bot.reply_to(message, "https://wa.me/message/LM7C26RS65A5G1")

    elif message.text == "🌐 Facebook":
        bot.reply_to(message, "https://www.facebook.com/profile.php?id=61590488287057")

    elif message.text == "📢 Telegram":
        bot.reply_to(message, "https://t.me/Yourshuvo")

bot.infinity_polling()
