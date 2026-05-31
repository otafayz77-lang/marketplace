from aiogram.types import InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from saved import PRODUCTS, Group

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🛒 Savat"),
            KeyboardButton(text="🛍️ Mahsulotlar")
        ],
        [
            KeyboardButton(text="🌐 Tilni o‘zgartirish")
        ],
        [
            KeyboardButton(text="👨‍💼 Admin")
        ]
    ],
    resize_keyboard=True
)

categories = InlineKeyboardBuilder()
for category in PRODUCTS:
    categories.add(
        InlineKeyboardButton(
            text=f"📦 {category}",
            callback_data=f"category_{category}"
        )
    )
categories.adjust(2)


def create_product_btn(category):
    products = InlineKeyboardBuilder()
    text = "🛍️ Mahsulotlar:\n\n"

    if category in PRODUCTS:
        for product in PRODUCTS[category]:
            text += f"<b>{product['id']} — {product['name']}</b>\n"
            products.add(
                InlineKeyboardButton(
                    text=f"{product['id']}",
                    callback_data=f"product_{product['id']}"
                )
            )

    products.adjust(2)
    return products.as_markup(), text


Sotibolish = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="💰 Sotib olish",
                callback_data="buy_product"
            )
        ],
        [
            InlineKeyboardButton(
                text="➕ Savatchaga qo‘shish",
                callback_data="add_to_cart"
            )
        ]
    ]
)


phone_number = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="📱 Telefon raqamni yuborish",
                request_contact=True
            )
        ]
    ],
    resize_keyboard=True
)

manzil = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="📍 Manzilni yuborish",
                request_location=True
            )
        ]
    ],
    resize_keyboard=True
)


tasdiqlash = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="✅ Tasdiqlash",
                callback_data="confirm_order"
            )
        ],
        [
            InlineKeyboardButton(
                text="❌ Bekor qilish",
                callback_data="cancel_order"
            )
        ]
    ]
)




inline = InlineKeyboardBuilder()
for i in Group:
    inline.add(
        InlineKeyboardButton(
            text=Group[i],
            callback_data=f"group_{i}"
        )
    )

inline.adjust(2)