
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from handlers import buttons

router_fsm = Router()


# Стадии анкеты
class TrialForm(StatesGroup):
    name = State()
    age = State()
    phone = State()


# Запуск анкеты
@router_fsm.message(Command("form"))
async def start_form(message: Message, state: FSMContext):
    await message.answer("Как тебя зовут?")
    await state.set_state(TrialForm.name)


# Шаг 1: Имя
@router_fsm.message(TrialForm.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)

    await message.answer("Сколько тебе лет?")
    await state.set_state(TrialForm.age)


# Шаг 2: Возраст
@router_fsm.message(TrialForm.age)
async def get_age(message: Message, state: FSMContext):

    if not message.text.isdigit():
        await message.answer("Введи возраст цифрами!")
        return

    age = int(message.text)

    if age < 5 or age > 100:
        await message.answer("Введи корректный возраст от 5 до 100!")
        return

    await state.update_data(age=age)

    await message.answer("Введи свой номер телефона:")
    await state.set_state(TrialForm.phone)


# Шаг 3: Телефон
@router_fsm.message(TrialForm.phone)
async def get_phone(message: Message, state: FSMContext):
    await state.update_data(phone=message.text)

    data = await state.get_data()

    await message.answer(
        f"Анкета заполнена!\n\n"
        f"Имя: {data['name']}\n"
        f"Возраст: {data['age']}\n"
        f"Телефон: {data['phone']}"
    )

    await state.clear()
