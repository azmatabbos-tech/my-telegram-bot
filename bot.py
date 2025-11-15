import os
from flask import Flask, request
from telegram import Update, Bot
from telegram.ext import Dispatcher, CommandHandler, MessageHandler, filters

BOT_TOKEN = os.environ.get("BOT_TOKEN")
WEBHOOK_URL_PATH = f"/{BOT_TOKEN}"
PORT = int(os.environ.get("PORT", 5000))

bot = Bot(token=BOT_TOKEN)
app = Flask(__name__)

# Dispatcher
dispatcher = Dispatcher(bot, None, workers=0)

# /start buyrug‘i
def start(update: Update, context):
    update.message.reply_text("Salom! Link yuboring va videoni yuklab beraman.")

# Xabar qabul qilganda
def handle_message(update: Update, context):
    text = update.message.text
    update.message.reply_text(f"Siz yuborgan link: {text}\nVideo yuklash funksiyasi hali qo‘shilishi mumkin.")

# Handlerlar
dispatcher.add_handler(CommandHandler("start", start))
dispatcher.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

# Webhook endpoint
@app.route(WEBHOOK_URL_PATH, methods=["POST"])
def webhook():
    update = Update.de_json(request.get_json(force=True), bot)
    dispatcher.process_update(update)
    return "ok"

# Test route
@app.route("/")
def index():
    return "Bot ishlayapti!", 200

if __name__ == "__main__":
    # Webhookni o‘rnatish
    webhook_url = os.environ.get("WEBHOOK_URL")
    bot.delete_webhook()
    bot.set_webhook(url=webhook_url)
    app.run(host="0.0.0.0", port=PORT)
