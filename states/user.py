from aiogram.fsm.state import StatesGroup, State


class PartnerState(StatesGroup):
    fullname = State()
    age = State()
    job = State()
    contact = State()
    address = State()
    masul = State()
    vaqti = State()
    price = State()
    study_or_work = State()
    time = State()
    goal = State()

