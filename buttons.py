from telegram.ext import Application, CommandHandler, CallbackQueryHandler
from telegram import InlineKeyboardMarkup, Update, InlineKeyboardButton, ReplyKeyboardMarkup
from dotenv import load_dotenv
import os

# подгружаем переменные окружения
load_dotenv()

# токен бота
TOKEN = os.getenv('TG_TOKEN')

# INLINE
inline_frame = [[InlineKeyboardButton("Новая задача", callback_data="task")],
                [InlineKeyboardButton("История", callback_data="history")],
                [InlineKeyboardButton("Документация", callback_data="docs", url='https://docs.python-telegram-bot.org/en/v20.6/index.html')]]
inline_keyboard = InlineKeyboardMarkup(inline_frame)

# REPLY
reply_frame = [['Москва','Санкт-Петербург','Екатеринбург','Уфа']]
reply_keyboard = ReplyKeyboardMarkup(reply_frame, resize_keyboard=True, one_time_keyboard=True)

# функция-обработчик команды /start
async def start(update: Update, _):
    print("Команда /start получена")
    await update.message.reply_text('Пример inline клавиатуры:', reply_markup=inline_keyboard)

# функция-обработчик команды /city
async def city(update: Update, _):
    print("Команда /city получена")
    await update.message.reply_text('Пример reply клавиатуры:', reply_markup=reply_keyboard)

# функция-обработчик нажатий на inline-кнопки
async def button(update: Update, _):
    query = update.callback_query
    print(f"Нажата кнопка: {query.data}")
    await query.answer('Это всплывающее уведомление!')
    await query.edit_message_text(text=f"Вы нажали на кнопку: {query.data}")

def main():
    # создаем приложение и передаем в него токен
    application = Application.builder().token(TOKEN).build()
    print('Бот запущен...')

    # добавляем обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("city", city))
    application.add_handler(CallbackQueryHandler(button))

    # запускаем бота
    application.run_polling()
    print('Бот остановлен')

if __name__ == "__main__":
    main()
