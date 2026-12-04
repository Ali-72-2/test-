from aiogram import  Router, F
from aiogram.types import Message, FSInputFile, CallbackQuery
from aiogram.filters import Command
from config import bot
import datetime
from handlers import buttons



router_commands = Router()

# =============== Обработчики ===============

@router_commands.message(Command('start'))
async def start_handler(message: Message):
    await message.answer('Привет. Что хотел ?', reply_markup=buttons.menu_inline)


@router_commands.message(F.text == 'привет')
async def hello_handler(message: Message):
    await message.answer(f'Привет. Твой телеграм ID - {message.from_user.id}')

@router_commands.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/image.png')
    await message.answer_photo(photo=photo, caption='описание')

    await bot.send_message(chat_id=995712956, text='Кто-то нажал на /mem')
@router_commands.message(Command('time'))
async def time_handler(message: Message):
    now = datetime.now()
    current_time = now.strftime("%H:%M:%S")
    await message.answer(f'Текущее время: {current_time}')

@router_commands.message(Command('random'))
async def random_handler(message: Message):
    import random
    random_number = random.randint(1, 100)
    await message.answer(f'Случайное число: {random_number}')

@router_commands.callback_query(F.data == 'mem')
async def mem_inline(call: CallbackQuery):
    photo = FSInputFile('media/image.png')
    await call.message.answer_photo(photo=photo, caption='описание')

@router_commands.message(Command('menu'))
async def menu_handler(message: Message):
    await message.answer(
        "📋 Список команд:\n\n"
        "/start — Запустить бота\n"
        "/menu — Показать список команд\n"
        "/mem — Получить картинку\n"
        "/time — Узнать текущее время\n"
        "/random — Случайное число\n\n"
        "Также напиши «привет», чтобы узнать свой Telegram ID.\n"
        "Также напиши «пока», чтобы попрощаться.", reply_markup=buttons.main_buttons
        )

@router_commands.callback_query(F.data == 'about')
async def info_inline(call: CallbackQuery):
    await call.message.answer('Это бот для получения информации.')

@router_commands.message(F.text == 'пока')
async def bye_handler(message: Message):
    await message.answer('До встречи!')