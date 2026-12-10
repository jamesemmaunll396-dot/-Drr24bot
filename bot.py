import os
import logging
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")

WELCOME_TEXT = """🔔បើកអាខោនឥឡូវនេះ ថែមជូន100% ភ្លាមៗ!

🔗បង្កើតអាខោន: https://t.me/SB24PT88B8168
🔗បង្កើតអាខោន: https://t.me/SB24PT88B8169"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("👉 បង្កើតអាខោន (លីង 1)", url="https://t.me/SB24PT88B8168")],
        [InlineKeyboardButton("👉 បង្កើតអាខោន (លីង 2)", url="https://t.me/SB24PT88B8169")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        WELCOME_TEXT,
        reply_markup=reply_markup,
        disable_web_page_preview=True
    )

async def main():
    # 1. Build the application
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    # 2. Properly clear any old connections causing the Conflict error
    logger.info("Clearing old Telegram connections...")
    await app.bot.delete_webhook(drop_pending_updates=True)
    logger.info("Connections cleared!")

    # 3. Start polling for messages
    logger.info("Starting bot polling...")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    
    # Keep the bot running forever
    await asyncio.Event().wait()

if __name__ == "__main__":
    try:
        # Run the async main function
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user.")
