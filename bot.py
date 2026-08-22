import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Replace with your actual token from BotFather
TOKEN = os.getenv("BOT_TOKEN", "8814500172:AAF4Uf8oICAsWFNlAxisQbZT_R44qsuysHc")

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "⚽ *Welcome to your AI FPL Analyst Bot!*\n\n"
        "Send me your current squad list, transfer questions, or captaincy choices, "
        "and I'll analyze fixtures, DEFCON form, and player statistics to give you recommendations!"
    )
    await update.message.reply_text(welcome_text, parse_mode='Markdown')

async def analyze(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    
    # Simple reply logic (we can connect live FPL data / AI responses here!)
    response = (
        f"📋 *Received your FPL query:*\n\"{user_message}\"\n\n"
        "💡 *Analysis:* I've logged your request. Make sure to prioritize high DEFCON defenders "
        "and keep an eye on Gameweek deadline injury updates!"
    )
    await update.message.reply_text(response, parse_mode='Markdown')

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), analyze))
    
    print("Bot is running...")
    app.run_polling()
