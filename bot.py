import os
import telebot
from flask import Flask, request

TOKEN = os.environ.get("BOT_TOKEN")
URL = os.environ.get("RENDER_EXTERNAL_URL")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "Bienvenue chez STANN SHOP ! 🛍️\n"
        "Découvrez nos produits laitiers !\n"
        "Écrivez /catalogue pour voir nos produits."
    )

@bot.message_handler(commands=["catalogue"])
def catalogue(message):
    bot.reply_to(
        message,
        "📋 NOTRE CATALOGUE\n\n"
        "💊 exta\n"
        "❄️ neige\n"
        "🧪 ghb\n"
        "🍫 jaune\n"
        "🥦 cali us\n\n"
        "Contactez-nous pour commander !"
    )

@app.route("/webhook", methods=["POST"])
def webhook():
    update = telebot.types.Update.de_json(
        request.get_data().decode("utf-8")
    )
    bot.process_new_updates([update])
    return "OK", 200

@app.route("/", methods=["GET"])
def home():
    return "STANN SHOP fonctionne !", 200

if URL:
    bot.remove_webhook()
    bot.set_webhook(url=URL + "/webhook")
