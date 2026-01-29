from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام 👋 ربات فعال است")

async def receive_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.video or update.message.document:
        await update.message.reply_text("✅ فایل دریافت شد")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.COMMAND, start))
app.add_handler(MessageHandler(filters.ALL, receive_file))
app.run_polling()
