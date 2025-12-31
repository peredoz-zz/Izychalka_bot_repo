from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

main_back_keyboard = ReplyKeyboardMarkup(keyboard=[
                                    [KeyboardButton(text='Главное меню')]], resize_keyboard=True)

main = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='🔍Выбрать предмет')],
                                     [KeyboardButton(text='📄FAQ'),
                                     KeyboardButton(text='👤Мой профиль')]],
                           resize_keyboard=True,
                           input_field_placeholder='Выберите действие:')


subjects = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Алгебра', callback_data='Algebra')],
    [InlineKeyboardButton(text='🔒Геометрия(в разработке)', callback_data='Geometriya')],
    [InlineKeyboardButton(text='🔒Физика(в разработке)', callback_data='Fisica')]])



topics_Algebra = {
    "7": InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Линейная функция", callback_data="t_A7_1", url='https://foxford.ru/wiki/matematika/linejnaya-funkciya-ee-svojstva-i-grafik')],
        [InlineKeyboardButton(text="Формулы сокращённого умножения", callback_data="t_A7_2", url='https://foxford.ru/wiki/matematika/formuly-sokraschennogo-umnozheniya')],
        [InlineKeyboardButton(text="Степень с натуральным показателем", callback_data="t_A7_3", url='https://foxford.ru/wiki/matematika/ponyatie-stepeni-s-naturalnym-pokazatelem')],
        [InlineKeyboardButton(text="Алгебраические выражения", callback_data="t_A7_4", url='https://foxford.ru/wiki/matematika/algebraicheskie-vyrazheniya')],
        [InlineKeyboardButton(text="Многочлены и одночлены", callback_data="t_A7_5", url='https://foxford.ru/wiki/matematika/mnogochleny')],
    ]),

    "8": InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Степень с целым показателем", callback_data="t_A8_1", url='https://foxford.ru/wiki/matematika/stepen-s-tselym-pokazatelem')],
        [InlineKeyboardButton(text="Квадратные уравнения", callback_data="t_A8_2", url='https://foxford.ru/wiki/matematika/kvadratnye-uravneniya')],
        [InlineKeyboardButton(text="Теорема Виета", callback_data="t_A8_3", url='https://foxford.ru/wiki/matematika/teorema-vieta')],
        [InlineKeyboardButton(text="Числовые неравенства", callback_data="t_A8_4", url='https://foxford.ru/wiki/matematika/chislovyye-neravenstva-ikh-svoystva')],
        [InlineKeyboardButton(text="Линейные неравенства", callback_data="t_A8_5", url='https://foxford.ru/wiki/matematika/lineynye-neravenstva-s-odnim-neizvestnym')],
    ]),

    "9": InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Квадратные неравенства", callback_data="t_A9_1", url='https://foxford.ru/wiki/matematika/kvadratnye-neravenstva')],
        [InlineKeyboardButton(text="Степени", callback_data="t_A9_2", url='https://foxford.ru/wiki/matematika/stepenchislasnaturalnympokazatelem')],
        [InlineKeyboardButton(text="Рациональные уравнения и неравенства", callback_data="t_A9_3", url='https://foxford.ru/wiki/matematika/ratsionalnye-neravenstva')],
        [InlineKeyboardButton(text="Однородные системы уравнений", callback_data="t_A9_4", url='https://foxford.ru/wiki/matematika/odnorodnye-sistemy-uravneniy')],
        [InlineKeyboardButton(text="Графики функций", callback_data="t_A9_5", url='https://foxford.ru/wiki/matematika/grafik-funktsii')],
    ])
}