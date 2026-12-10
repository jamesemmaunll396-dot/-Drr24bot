from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN")

WELCOME_TEXT = """🔔បើកអាខោនឥឡូវនេះ ថែមជូន100% ភ្លាមៗ!

🔗បង្កើតអាខោន: https://t.me/SB24PT88B8168

🔗បង្កើតអាខោន: https://t.me/SB24PT88B8169"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # បង្កើតប៊ូតុង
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
    # ឆ្លើយតបបង្ហាញ Pop-up តូចមួយថាបានចុចរួចហើយ
    await query.answer(text="✅ អ្នកបានចុច!", show_alert=True)
    
    # ផ្ញើសារថ្មីទៅកាន់ DM (ផ្ទាល់) របស់អ្នកប្រើប្រាស់ ដែលមានលីង
    dm_text = """សូមចុចលីងខាងក្រោមដើម្បីបង្កើតអាខោន៖

🔗 https://t.me/SB24PT88B8168
🔗 https://t.me/SB24PT88B8169"""
    
    await query.message.reply_text(dm_text, disable_web_page_preview=True)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
