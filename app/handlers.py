import asyncio
from aiogram import F, Router, types
from aiogram.filters import CommandStart
from aiogram.fsm import state
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message, CallbackQuery, user, ReplyKeyboardRemove

from .keyboards import topics_Algebra

import app.keyboards as kb
import app.database.requests as rq


router = Router()


class ProfileStates(StatesGroup):
    choosing_class = State()
    confirming_class = State()

class Form(StatesGroup):
    choosing_grade = State()


async def delete_after(message: types.Message, sleep_time: int):
    await asyncio.sleep(sleep_time)
    try:
        await message.delete()
    except Exception:
        # Хз че тут написано, обращаться к нейронке!
        pass


@router.message(F.text == 'Главное меню')
async def Back_in_main(message: Message):
    await message.answer(f"<b>👋 Привет! Это официальный бот «Изучалка | Учебник».</b>\n\n🎄 <b>Изучалка | Учебник</b> — это "
                         f"чат-бот,"
                         f"который поможет вам выучить тему и закрепить ее тестом. "
                         f"📖 Бот имеет темы по школьным предметам 5-9 класса и опрос в конце темы."
                         f"\n\n<b>С помощью Изучалки, вы сможете:</b> \n⚡ <em>Ознакомиться с темой внимательней, так как у вас "
                         f"не будет ограничено время для ознакомления с темой</em>;"
                         f"\n⚡ <em>Пройти тест, тем самым закрепить тему</em>;"
                         f"\n⚡ <em>Поиграть в интеллектуальную мини-игру</em>;"
                         f"\n\n\n☃️<b>Bot — «Изучалка | Учебник» (t.me/IZYCHALKA_BOOK_bot)</b>"
                         f"\n🎄<b>Channel — «Изучалка | Канал» (t.me/Izychalka_channel)</b>"
                         f"\n🎅<b>По всем вопросам — @ooverdz</b>", parse_mode='html')
    await message.answer(f'💠Выберите действие:', reply_markup=kb.main)





@router.message(CommandStart())
async def cmd_start(message: Message):
    await rq.set_user(message.from_user.id, message.from_user.username)
    await message.answer(f"<b>👋 Привет! Это официальный бот «Изучалка | Учебник».</b>\n\n🎄 <b>Изучалка | Учебник</b> — это "
                         f"чат-бот,"
                         f"который поможет вам выучить тему и закрепить ее тестом. "
                         f"📖 Бот имеет темы по школьным предметам 5-9 класса и опрос в конце темы."
                         f"\n\n<b>С помощью Изучалки, вы сможете:</b> \n⚡ <em>Ознакомиться с темой внимательней, так как у вас "
                         f"не будет ограничено время для ознакомления с темой</em>;"
                         f"\n⚡ <em>Пройти тест, тем самым закрепить тему</em>;"
                         f"\n⚡ <em>Поиграть в интеллектуальную мини-игру</em>;"
                         f"\n\n\n☃️<b>Bot — «Изучалка | Учебник» (t.me/IZYCHALKA_BOOK_bot)</b>"
                         f"\n🎄<b>Channel — «Изучалка | Канал» (t.me/Izychalka_channel)</b>"
                         f"\n🎅<b>По всем вопросам — @ooverdz</b>", parse_mode='html')
    await message.answer(f'💠Выберите действие:', reply_markup=kb.main)


@router.message(F.text == '👤Мой профиль')
async def Profile(message: Message):
    await message.answer(f"👤 <b>Профиль</b>\n\n"
        f"🆔 ID: <code>{message.from_user.id}.</code>\n"
        f"📛 Имя: <b>{message.from_user.full_name}</b>.\n"
        f"📊 Изучено тем: <b>-</b>\n", parse_mode='html', reply_markup=kb.main_back_keyboard)



@router.message(F.text == '🔍Выбрать предмет')
async def subjects(message: Message):
    msg = await message.answer('.', reply_markup=kb.main_back_keyboard)
    await message.answer('Список предметов для изучения ⏬', reply_markup=kb.subjects)


@router.callback_query(F.data == 'Algebra')
async def Algebra(callback: CallbackQuery, state: FSMContext):
    await callback.answer('Вы выбрали: Алгебра', show_alert=False)
    await state.set_state(Form.choosing_grade)
    await callback.message.answer(f"<b>Алгебра - школьный предмет, который преподается ученикам 7-9 классов. Один из трудных предметов.</b>"
                                  "\n\nВведите свой класс (7-9):", parse_mode='html', reply_markup=kb.main_back_keyboard)

@router.message(Form.choosing_grade)
async def check_grade(message: Message, state: FSMContext):
    text = message.text

    if text == "Главное меню":
        await state.clear()
        await message.answer("Вы вернулись в меню")
        return

    if text.isdigit() and 7 <= int(text) <= 9:
        await state.update_data(grade=text)
        await message.answer(
            f'<b>😊Отлично! Вы выбрали класс: {text}</b>',
            #'\n\nВот темы, которые ты можешь изучить:',
            parse_mode='html')
        if message.text in topics_Algebra:
            kb = topics_Algebra[message.text]
            await message.answer("<b>Вот темы, которые ты можешь изучить:</b>", parse_mode='html', reply_markup=kb)
        await state.clear()# Сбрасываем состояние
    else:
        await message.answer(
            '<b>❌Ошибка! Пожалуйста введите свой класс верно (от 7 до 9)</b>',
            parse_mode='html')


@router.callback_query(F.data == 't_A9_1')
async def t_A9_1(callback: CallbackQuery):
    await callback.message.answer('Перенаправляю вас на сайт Foxford')




@router.callback_query(F.data == 'Geometriya')
async def Geometriya(callback: CallbackQuery):
    await callback.answer('Вы выбрали: Геометрия', show_alert=False)
    await callback.message.answer(f"Недоступно🔒") #<b>Геометрия - школьный предмет, который преподается ученикам 7-9 классов. Один из трудных предметов.</b>
                                  #"\n\nВведите свой класс:", parse_mode='html')

@router.callback_query(F.data == 'Fisica')
async def Algebra(callback: CallbackQuery):
    await callback.answer('Вы выбрали: Физика', show_alert=False)
    await callback.message.answer(f"Недоступно🔒")  #<b>Физика - школьный предмет, который преподается ученикам 7-11 классов. Трудный предмет, дается не всем.</b>
                                  #"\n\nВведите свой класс:", parse_mode='html')

