import os
import telebot

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "Bienvenue chez STANN SHOP ! 🛍️\n"
        "Découvrez notre catalogue.\n"
        "Écrivez /catalogue pour voir les catégories."
    )

@bot.message_handler(commands=["catalogue"])
def catalogue(message):
    bot.reply_to(
        message,
        "🍫 jaune mousseux\n"
        "🥦 cali us \n"
        "❄️ neige \n"
        "💊 extasi\n"
        "🧪 ghb"
    )

bot.infinity_polling()
