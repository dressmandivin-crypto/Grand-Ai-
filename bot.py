import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler, ContextTypes
)
from config import TELEGRAM_BOT_TOKEN, DATABASE_PATH
from services.cache import SmartCache

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s"
)
logger = logging.getLogger("GrandAI")

SPORTS = ["Football", "Basketball", "Cricket", "Tennis", "Ice Hockey"]

def main_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⚽ Football", callback_data="sport:Football"),
         InlineKeyboardButton("🏀 Basketball", callback_data="sport:Basketball")],
        [InlineKeyboardButton("🏏 Cricket", callback_data="sport:Cricket"),
         InlineKeyboardButton("🎾 Tennis", callback_data="sport:Tennis")],
        [InlineKeyboardButton("🏒 Ice Hockey", callback_data="sport:Ice Hockey")],
        [InlineKeyboardButton("📅 Today's Matches", callback_data="today"),
         InlineKeyboardButton("🔴 Live Scores", callback_data="live")],
        [InlineKeyboardButton("🤖 AI Match Analysis", callback_data="analysis"),
         InlineKeyboardButton("🎯 Correct Score", callback_data="correct")],
        [InlineKeyboardButton("📊 Prediction History", callback_data="history"),
         InlineKeyboardButton("📈 Accuracy & Stats", callback_data="stats")],
        [InlineKeyboardButton("⚙️ Settings", callback_data="settings")]
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👑 GRAND AI\n\nAI Sports Prediction System\n\n"
        "Select a sport or feature below.",
        reply_markup=main_menu()
    )

async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    action = query.data

    if action.startswith("sport:"):
        sport = action.split(":", 1)[1]
        await query.edit_message_text(
            f"🏆 GRAND AI — {sport}\n\n"
            "Sport engine selected.\n"
            "Live fixture and prediction integration is being configured. "
            "No unverified predictions will be generated.",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("⬅️ Main Menu", callback_data="menu")]
            ])
        )
    elif action == "menu":
        await query.edit_message_text(
            "👑 GRAND AI\nSelect an option:",
            reply_markup=main_menu()
        )
    else:
        await query.edit_message_text(
            "This feature is being connected to verified sports data. "
            "No fake results or predictions will be shown.",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("⬅️ Main Menu", callback_data="menu")]
            ])
        )

async def post_init(application):
    cache = SmartCache(DATABASE_PATH)
    await cache.initialize()
    application.bot_data["cache"] = cache
    logger.info("Grand AI database and cache initialized")

def main():
    if not TELEGRAM_BOT_TOKEN:
        raise RuntimeError("Set TELEGRAM_BOT_TOKEN in your environment.")

    app = Application.builder().token(TELEGRAM_BOT_TOKEN).post_init(post_init).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("menu", start))
    app.add_handler(CallbackQueryHandler(menu_callback))

    logger.info("Starting Grand AI Telegram bot...")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
