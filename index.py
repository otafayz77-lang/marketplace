from aiogram import Bot, Dispatcher, Router, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

import asyncio
import logging
import sys

from aiogram.fsm.storage.memory import MemoryStorage

TOKEN = "8392551809:AAEybTvjEkBS3SyWTfZ0Emdl1Y9OMEzxmiQ"

app = Router()

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Aybni ko'rish")]
    ],
    resize_keyboard=True
)

@app.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Bu bot sizning oilangizdan biror kishining noqonuniy ish qilgan bo'lsa sizga aytib turadi.\n\nAybni ko'rish uchun ushbu tugmani bosing ⬇",
        reply_markup=keyboard
    )

@app.message(F.text == "Aybni ko'rish")
async def see_fault(message: Message):
    await message.answer("Mamajonov Umarxon hazil qilib lokatsiya va rasm noqonuniy sifatida olgani uchun O'zbekiston respublikasi jinoiy javobgarlikning 234 moddasiga asosan birov bir insonniy noqonuniy tarzda maumot olgani uchun 120.000so'mdan 1.400.000so'mgacha jarimaga tortiladi bu oogohlantirish xati agar bu narsa 2-marotaba takrorlansa jarimaga tortiladi 3-marotaba esa 15 sutkadan 3yilgacha qamoq jazosi tayyorlanadi")

async def main():
    bot = Bot(
        token=TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )

    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(app)

    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())