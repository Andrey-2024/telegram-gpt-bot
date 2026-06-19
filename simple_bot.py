from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackQueryHandler, ContextTypes
from dotenv import load_dotenv
import os

# Загрузка переменных окружения
load_dotenv()
TOKEN = os.getenv('TG_TOKEN')

# Переменная для хранения выбранного языка
user_language = {}

# Inline клавиатура для выбора языка
def get_language_keyboard():
    keyboard = [
        [InlineKeyboardButton("Русский", callback_data='lang_ru')],
        [InlineKeyboardButton("English", callback_data='lang_en')]
    ]
    return InlineKeyboardMarkup(keyboard)

# Обработчик команды /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        'Выберите язык / Choose a language:',
        reply_markup=get_language_keyboard()
    )

# Обработчик выбора языка
async def set_language(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'lang_ru':
        user_language[query.from_user.id] = 'ru'
        await query.edit_message_text(text="Язык установлен: Русский")
    else:
        user_language[query.from_user.id] = 'en'
        await query.edit_message_text(text="Language set to: English")

# Обработчик текстовых сообщений
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = user_language.get(update.message.from_user.id, 'en')
    
    if lang == 'ru':
        await update.message.reply_text('Текстовое сообщение получено!')
    else:
        await update.message.reply_text("We've received a message from you!")

# Обработчик голосовых сообщений
async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = user_language.get(update.message.from_user.id, 'en')

    # Определяем подпись в зависимости от языка
    if lang == 'ru':
        caption = 'Голосовое сообщение получено'
    else:
        caption = "We've received a voice message from you!"
    
    # Путь к изображению (используем абсолютный путь)
    image_path = 'C:/Users/THUNDEROBOT/Documents/бот/GPT_Lesson_13/images/bot_image.jpg'

    # Проверяем наличие файла изображения
    if os.path.exists(image_path):
        # Открываем файл и отправляем его
        with open(image_path, 'rb') as image:
            await update.message.reply_photo(photo=image, caption=caption)
    else:
        await update.message.reply_text('Изображение не найдено для отправки.')



# Обработчик фотографий
async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Сохраняем фотографию в папке photos
    photo = update.message.photo[-1]  # Получаем фото с наилучшим качеством
    file = await photo.get_file()
    
    if not os.path.exists('photos'):
        os.makedirs('photos')

    file_path = f"photos/photo_{update.message.message_id}.jpg"
    await file.download_to_drive(file_path)

    # Определяем язык и отправляем ответ
    lang = user_language.get(update.message.from_user.id, 'en')
    
    if lang == 'ru':
        await update.message.reply_text('Фотография сохранена!')
    else:
        await update.message.reply_text('Photo saved!')

def main():
    # Создаем приложение и передаем токен
    application = Application.builder().token(TOKEN).build()

    # Обработчики команд и сообщений
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(set_language))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    application.add_handler(MessageHandler(filters.VOICE, handle_voice))
    application.add_handler(MessageHandler(filters.PHOTO, handle_photo))

    # Запускаем бота
    print('Бот запущен...')
    application.run_polling()

if __name__ == '__main__':
    main()
