import asyncio
import logging
import sys

from get_address import get_address

from aiogram import Bot, Dispatcher, Router, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

from Buttons import Sotibolish, keyboard, categories, create_product_btn, phone_number, manzil, tasdiqlash, inline
from saved import PRODUCTS, Cart
from state import BuyForm


bot = Bot(
    token="8776746973:AAGNFsUNCceoi22lZiKKqR0ONrUg6HPOWuo",
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)

group_id = -1003777122204
app = Router()


@app.message(Command("start"))
async def start_handler(message: Message):
    await message.answer(
        "Salom xush kelibsiz!\nKerakli bo‘limni tanlang ⬇",
        reply_markup=keyboard
    )


@app.message(F.text == "🛍️ Mahsulotlar")
async def products_handler(message: Message):
    await message.answer(
        "Kategoriyadan birini tanlang:",
        reply_markup=categories.as_markup()
    )


@app.callback_query(F.data.startswith("category_"))
async def category_handler(query: CallbackQuery):
    category = query.data.replace("category_", "")
    markup, text = create_product_btn(category)

    await query.message.answer(text=text, reply_markup=markup)
    await query.answer()


@app.callback_query(F.data.startswith("product_"))
async def product_handler(query: CallbackQuery, state: FSMContext):
    product_id = int(query.data.replace("product_", ""))

    await state.update_data(id=product_id)

    for category in PRODUCTS:
        for product in PRODUCTS[category]:
            if product["id"] == product_id:
                await query.message.answer_photo(
                    photo=product["photo"],
                    caption=f"🛒 <b>{product['name']}</b>\n\nID: {product['id']}",
                    reply_markup=Sotibolish
                )
                await query.answer()
                return


@app.callback_query(F.data == "buy_product")
async def buy_product_handler(query: CallbackQuery, state: FSMContext):
    data = await state.get_data()

    await state.set_state(BuyForm.full_name)
    await query.message.answer("To‘liq ismingizni kiriting:")
    await query.answer()


@app.message(BuyForm.full_name)
async def get_full_name(message: Message, state: FSMContext):
    await state.update_data(full_name=message.text)
    await state.set_state(BuyForm.phone_number)

    await message.answer(
        "Telefon raqamingizni yuboring:",
        reply_markup=phone_number
    )


@app.message(BuyForm.phone_number, F.contact)
async def get_phone_number(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.contact.phone_number)
    await state.set_state(BuyForm.manzil)

    await message.answer(
        "Manzilingizni yuboring:",
        reply_markup=manzil
    )


@app.message(BuyForm.manzil, F.location)
async def get_manzil(message: Message, state: FSMContext):
    await state.update_data(latitude=message.location.latitude)
    await state.update_data(longitude=message.location.longitude)

    data = await state.get_data()


    address = get_address(data["latitude"], data["longitude"])
    text = (
        "<b>Malumotlaringiz to'g'rimi?</b>\n\n"
        f"Ism: {data['full_name']}\n"
        f"Telefon: {data['phone_number']}\n"
        f"Manzil: {address}\n\n"
        f"Buyum id: {data['id']}"
    )

    await message.answer(text, reply_markup=tasdiqlash)


@app.callback_query(F.data == "confirm_order")
async def confirm_order(query: CallbackQuery, state: FSMContext):
    await query.message.answer(
        "To‘lovni amalga oshiring va screenshot yuboring.\n\n"
        "Karta: 8600 1234 5678 9012"
    )
    await state.set_state(BuyForm.screenshot)
    await query.answer()


@app.message(BuyForm.screenshot, F.photo)
async def get_screenshot(message: Message, state: FSMContext):
    data = await state.get_data()
    if "id" not in data or "latitude" not in data or "longitude" not in data:
        await message.answer("Xatolik: buyurtma ma'lumotlari to'liq emas. Iltimos, qayta boshlang.")
        await state.clear()
        return

    screenshot = message.photo[-1].file_id
    address = get_address(data["latitude"], data["longitude"])

    text = (
        f"<b>Yangi buyurtma</b>\n\n"
        f"Ism: {data['full_name']}\n"
        f"Telefon: {data['phone_number']}\n"
        f"Manzil: {address}\n"
        f"Mahsulot ID: {data['id']}"
    )

    await bot.send_photo(
        chat_id=group_id,
        photo=screenshot,
        caption=text,
        reply_markup=inline.as_markup() 
    )

    await message.answer(
        "Buyurtmangiz qabul qilindi, adminlar ko'rib chiqib siz bilan bog'lanishadi"
    )

    await state.clear()


@app.callback_query(F.data == "group_1")
async def accept_order(query: CallbackQuery):
    await query.message.edit_reply_markup()
    await query.message.answer("Buyurtma qabul qilindi ✅ \n\n\n\n Ertaga sizni buyurtmangiz yetkaziladi \n\n\n\n Admin numer: +998950957800")


@app.callback_query(F.data == "group_2")
async def reject_order(query: CallbackQuery):
    await query.message.edit_reply_markup()
    await query.message.answer("Buyurtma rad etildi ❌ \n\n\n\n Iltimos, buyurtmangizni qayta zakas qiling manimcha tulovda xatolik qilgansiz \n\n\n\n Admin numer: +998950957800")
@app.message(F.text == "👨‍💼 Admin")
async def admin(message: Message):
    await message.answer(
        "Admin Telefon raqami: +998950957800\n"
        "Telegram: @AmanUsmon"
    )


@app.callback_query(F.data == "➕ Savatchaga qo‘shish")
async def add_to_cart_handler(query: CallbackQuery):
    try:
        product_id = int(query.message.caption.split("\n")[1].replace("ID: ", ""))
    except Exception:
        await query.answer("Mahsulot topilmadi!", show_alert=True)
        return

    user_id = query.from_user.id

    if user_id not in Cart:
        Cart[user_id] = []

    Cart[user_id].append(product_id)

    await query.answer("Mahsulot savatchaga qo‘shildi", show_alert=True)


@app.message(F.text == "🛒 Savatcha")
async def view_cart(message: Message):
    user_id = message.from_user.id

    if user_id not in Cart or not Cart[user_id]:
        await message.answer("Savatchangiz bo‘sh")
        return

    text = "Savatchangizdagi mahsulotlar:\n\n"

    for product_id in Cart[user_id]:
        for category in PRODUCTS:
            for product in PRODUCTS[category]:
                if product["id"] == product_id:
                    text += f"{product['id']} - {product['name']}\n"
                    break

    await message.answer(text)


async def main():
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(app)

    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())