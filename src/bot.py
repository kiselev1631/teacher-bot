import asyncio
import logging
import random
import string
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from database import Database

# Настройка логирования
logging.basicConfig(level=logging.INFO, filename="logs/bot.log", format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# Токен бота (замените на свой)
BOT_TOKEN = "8197207513:AAHYtjVS6LcfBytJ6n3LYbO5aTpgptXgpWw"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
db = Database()

class TeacherStates(StatesGroup):
    waiting_for_title = State()
    adding_questions = State()
    waiting_for_question = State()
    waiting_for_options = State()
    waiting_for_correct = State()

class StudentStates(StatesGroup):
    waiting_for_test_id = State()
    waiting_for_password = State()
    waiting_for_name = State()
    waiting_for_group = State()
    taking_test = State()

def generate_id(length=4):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def generate_password(length=4):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

@dp.message(Command("start"))
async def start_command(message: types.Message):
    # Кнопки для открытия Mini App
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🎓 Открыть приложение", web_app=WebAppInfo(url="https://uchenichok.ru"))]
        ],
        resize_keyboard=True
    )
    await message.answer("Добро пожаловать в Tiacher Bot!\nНажмите кнопку ниже, чтобы открыть приложение:", reply_markup=keyboard)

# Старые обработчики для текстовых команд теперь не нужны,
# так как все взаимодействие происходит через Mini App
# Но оставим их для обратной совместимости или резервного использования

async def main():
    logger.info("Бот запущен")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())