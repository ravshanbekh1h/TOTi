from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="IT live o'quv markazi haqida")],
    [KeyboardButton(text="Kurslar"),KeyboardButton(text="Mentorlar")],
    [KeyboardButton(text="Nomer qoldirish",request_contact=True),KeyboardButton(text="Lokatsiyamiz",request_location=True)],
],resize_keyboard=True)


kurslar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Foundation"),KeyboardButton(text="Frontend")],
    [KeyboardButton(text="Backend"),KeyboardButton(text="Kiberxavfsizlik")],
    [KeyboardButton(text="Suniy intelekt"),KeyboardButton(text="Robototexnika")],
    [KeyboardButton(text="🔙")]
],resize_keyboard=True)

