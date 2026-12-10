import os
import logging
from aiohttp import web
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

# Setup logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

BOT_TOKEN = os.environ.get("BOT_TOKEN")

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
    
    await update.message.reply_text(
        WELCOME_TEXT,
        reply_markup=reply_markup,
        disable_web_page_preview=True
    )

# Render Free Tier requires a web server to bind to a port
async def web_server():
    async def handle(request):
        return web.Response(text="Bot is running perfectly!")
    
    app = web.Application()
    app.router.add_get('/', handle)
    return app

def main():
    # 1. Initialize the bot
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    # 2. CRITICAL: Delete any old webhook connections that might be causing the Conflict error
    logging.info("Clearing old connections...")
    app.bot.delete_webhook(drop_pending_updates=True)

    # 3. Start the tiny web server for Render
    port = int(os.environ.get("PORT", 8080))
    logging.info(f"Starting web server on port {port}...")
    web.run_app(web_server(), host="0.0.0.0", port=port)

if __name__ == "__main__":
    main()
