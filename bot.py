from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN")

WELCOME_TEXT = """🔔បើកអាខោនឥឡូវនេះ ថែមជូន100% ភ្លាមៗ!

🔗បង្កើតអាខោន: https://t.me/SB24PT88B8168

🔗បង្កើតអាខោន: https://t.me/SB24PT88B8169"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Only ONE press option under the text
    keyboard = [
        [InlineKeyboardButton("👉 ចុចទីនេះ", callback_data="user_clicked")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        WELCOME_TEXT,
        reply_markup=reply_markup,
        disable_web_page_preview=False
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    # Show the popup alert
    await query.answer(text="✅ អ្នកបានចុច!", show_alert=True)
    
    # Send ONE link underneath as a press option
    follow_up_keyboard = [
        [InlineKeyboardButton("👉 ចុចទីនេះដើម្បីបង្កើតអាខោន", url="https://t.me/SB24PT88B8168")]
    ]
    follow_up_markup = InlineKeyboardMarkup(follow_up_keyboard)
    
    # Send the follow-up message
    await query.message.reply_text(
        "សូមចុចលីងខាងក្រោមដើម្បីបង្កើតអាខោន៖",
        reply_markup=follow_up_markup
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
