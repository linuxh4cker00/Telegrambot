# @PythonPortalz
import requests
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes, CommandHandler

API_URL = "https://naira-v1-gf-api.vercel.app/api/?message="

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hey! Kaise ho? 🥰")

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    res = requests.get(API_URL + text).json()
    output = res.get("output", "Sorry, kuch samajh nahi aaya 😅")
    await update.message.reply_text(output)

app = Application.builder().token("YOUR_TELEGRAM_BOT_TOKEN").build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), reply))
app.run_polling()
