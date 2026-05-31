from aiogram.fsm.state import State, StatesGroup

class BuyForm(StatesGroup):
    full_name = State()
    phone_number = State()
    manzil = State()
    screenshot = State()