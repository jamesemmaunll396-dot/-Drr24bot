from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes
import os

# Get the bot token from Render environment variables
BOT_TOKEN = os.environ.get("BOT_TOKEN")

# The welcome message text
WELCOME_TEXT = """🔔បើកអាខោនឥឡូវនេះ ថែមជូន100% ភ្លាមៗ!

🔗បង្កើតអាខោន: https://t.me/SB24PT88B8168
🔗បង្កើតអាខោន: https://t.me/SB24PT88B8169"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Create inline buttons with direct URLs
    keyboard = [
        [InlineKeyboardButton("👉 បង្កើតអាខោន (លីង 1)", url="https://t.me/SB24PT88B8168")],
        [InlineKeyboardButton("👉 បង្កើតអាខោន (លីង 2)", url="https://t.me/SB24PT88B8169")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # Send the welcome message with the buttons
    await update.message.reply_text(
        WELCOME_TEXT,
        reply_markup=reply_markup,
        disable_web_page_preview=True
    )

def main():
    # Initialize the bot application
    app = Application.builder().token(BOT_TOKEN).build()
    
    # Add the /start command handler
    app.add_handler(CommandHandler("start", start))
    
    # Start the bot
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
