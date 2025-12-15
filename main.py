import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message,BotCommand
from buttons import menu,kurslar
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import State , StatesGroup
from aiogram.fsm.context import FSMContext
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
ADMINS=[7485738561,5420496567]
dp = Dispatcher()


class RegisterState(StatesGroup):
    name=State()
    phone=State()

class Person:
    name:str
    phone:str

users=[]

async def set_commands(bot: Bot):
    commands = [
        BotCommand(command="start", description="Botni ishga tushirish"),
        BotCommand(command="help",description="Bot haqida"),
        BotCommand(command="users",description="...")
    ]
    await bot.set_my_commands(commands)

# Command handler
@dp.message(Command("help"))
async def command_help_handler(message: Message) -> None:
    await message.answer("Savolaringiz bolsa Mardiyevga aloqaga chiqing")


@dp.message(Command("start"))
async def command_start_handler(message: Message,state:FSMContext) -> None:
    await message.answer(f"""Assalomu aleykum. Iltimos sizga murojaat qilish uchun Ismingizni kiriting.
    """)
    await state.set_state(RegisterState.name)

@dp.message(Command("users"))
async def get_all_users(msg:Message):
    odamlar=""
    i=1
    if msg.from_user.id in ADMINS:
        for val in users:
            odamlar+=f"{i}.{val.name}  {val.phone}\n"
            i+=1
        await msg.answer(f"{odamlar}")

@dp.message(Command("addAdmin"))
async def get_all_users(msg:Message):
    await msg.answer("Yangi admin id sini kirit: ")
    if msg.from_user.id in ADMINS:
        ADMINS.append(int(msg.text))
        await msg.answer("Admin qoshildi")



@dp.message(RegisterState.name)
async def get_name(msg:Message,state:FSMContext):
    await state.update_data(name=msg.text)
    await msg.answer("Iltimos Adminlarimiz sizga bog'lanishi uchun nomeringizni kiriting.")
    await state.set_state(RegisterState.phone)

@dp.message(RegisterState.phone)
async def get_phone(msg:Message,state:FSMContext):
    await state.update_data(phone=msg.text)
    await msg.answer("Malumotlaringiz saqlandi Adminlarimiz Tez orada sizga aloqaga chiqishadi.",reply_markup=menu)

    user=await state.get_data()
    person1=Person()
    person1.name=user["name"]
    person1.phone=user["phone"]

    users.append(person1)
    await state.clear()




@dp.message(F.text=="IT live o'quv markazi haqida")
async def btn1_ans(msg:Message):
    await msg.answer("""Biz haqimizda
IT LIVE ACADEMY - 08.09.2022 yil tashkil etilgan va hozirgacha faoliyat olib kelmoqda. 
IT LIVE ACADEMY kompaniyasining asosiy faoliyat turi ikkiga bo'linadi, -Kelajak kasblariga o'qitish -IT sohasida xizmatlarini yetkazib berish dan iborat. 
Bizning akademiyamiz axborot texnologiyalarining barcha tendensiyalari bilan yaqindan tanishtiradi. 
Shinam o‘quv binosi va zamonaviy texnologiyalarga asoslangan kurslar dasturi bilan yurtimizning eng yirik, xalqaro kompaniyalarida IT karyerangizni boshlaysiz.""")

@dp.message(F.text=="Kurslar")
async def btn_kurslar(msg:Message):
    await msg.answer("Totini kurslari",reply_markup=kurslar)

@dp.message(F.text=="🔙")
async def btn_back(msg:Message):
    await msg.answer("Asosiy menu",reply_markup=menu)


@dp.message(F.text=="Lokatsiyamiz")
async def location1(msg:Message):
    await msg.answer("Bizning lokatsiyamiz")
    await msg.answer_location(40.48853314481806, 68.78047216908026)


@dp.message(lambda message: message.contact is not None)
async def contact_handler(msg:Message,bot:Bot):
    contac= msg.contact


    text=f"""Ismi:{contac.first_name}
Raqami:{contac.phone_number}"""
    for id in ADMINS:
        await bot.send_message(id,text)
    await msg.answer("Malumotlaringiz yuborildi.")

# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await set_commands(bot)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
