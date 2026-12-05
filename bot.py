import os
import logging

import certifi
from dotenv import load_dotenv
from telegram import Update, ReplyKeyboardMarkup, BotCommand
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

os.environ["SSL_CERT_FILE"] = certifi.where()
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logging.getLogger("httpx").setLevel(logging.WARNING)  # прячет токен из логов

# ================= TOKEN =================
load_dotenv()
TOKEN = os.getenv("TOKEN")

if not TOKEN:
    raise SystemExit("Токен не найден. Проверь файл .env (TOKEN=...)")


# ================= MENU =================
MAIN_MENU = ReplyKeyboardMarkup(
    [
        ["📋 Профиль", "ℹ️ О боте"],
        ["⚙️ Настройки", "❓ Помощь"],
    ],
    resize_keyboard=True,
)


# ================= HANDLERS =================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Выбери действие в меню ниже 👇",
        reply_markup=MAIN_MENU,
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Доступные команды:\n/start — главное меню\n/help — помощь",
        reply_markup=MAIN_MENU,
    )


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "📋 Профиль":
        user = update.effective_user
        await update.message.reply_text(f"Имя: {user.first_name}\nID: {user.id}")
    elif text == "ℹ️ О боте":
        await update.message.reply_text("Это мой первый бот на Python 🙂")
    elif text == "⚙️ Настройки":
        await update.message.reply_text("Настройки пока пустые, скоро добавим.")
    elif text == "❓ Помощь":
        await help_command(update, context)
    else:
        await update.message.reply_text("Не понял. Нажми кнопку в меню или отправь /start.")


async def setup_commands(application: Application):
    # список команд, который виден по кнопке «Меню» в Telegram
    await application.bot.set_my_commands(
        [
            BotCommand("start", "Главное меню"),
            BotCommand("help", "Помощь"),
        ]
    )


# ================= MAIN =================
def main():
    application = (
        Application.builder()
        .token(TOKEN)
        .post_init(setup_commands)
        .build()
    )
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    application.run_polling()


if __name__ == "__main__":
    main()