from aiogram import types, Router, F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from keyboard.default_keyboard import main_keyboard, back_keyboard
from states.user import PartnerState

router = Router()


@router.message(F.text == "Ish joyi kerak")
async def send_message(message: types.Message,  state: FSMContext):
    await message.answer("""<b>Ish joyi topish uchun ariza berish</b>

Hozir sizga birnecha savollar beriladi. 
Har biriga javob bering. 
Oxirida agar hammasi to`g`ri bo`lsa, HA tugmasini bosing va arizangiz Adminga yuboriladi.""",
                         reply_markup=back_keyboard(),
                         parse_mode="HTML")
    await message.answer("<b>Ism, familiyangizni kiriting?</b>",
                         parse_mode="HTML")
    await state.set_state(PartnerState.fullname)


@router.message(StateFilter("*"), F.text == "🔙 back")
async def get_name(message: types.Message,  state: FSMContext):
    await message.answer(text="Ortga",
                         reply_markup=main_keyboard())
    await state.clear()


@router.message(StateFilter(PartnerState.fullname))
async def send_message(message: types.Message,  state: FSMContext):
    await state.update_data(fullname=message.text)
    await message.answer(text="""<b>🕑 Yosh: </b>

Yoshingizni kiriting?
Masalan, 19""",
                         parse_mode="HTML")
    await state.set_state(PartnerState.age)


@router.message(StateFilter(PartnerState.age))
async def send_message(message: types.Message,  state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer(text="""<b>📚 Texnologiya:</b>

Talab qilinadigan texnologiyalarni kiriting?
Texnologiya nomlarini vergul bilan ajrating. Masalan, 

Java, C++, C#""",
                         parse_mode="HTML")
    await state.set_state(PartnerState.job)


@router.message(StateFilter(PartnerState.job))
async def send_message(message: types.Message,  state: FSMContext):
    await state.update_data(job=message.text)
    await message.answer(text="""📞 Aloqa: 

Bog`lanish uchun raqamingizni kiriting?
Masalan, +998 90 123 45 67""")
    await state.set_state(PartnerState.contact)


@router.message(StateFilter(PartnerState.contact))
async def send_message(message: types.Message,  state: FSMContext):
    await state.update_data(contact=message.text)
    await message.answer(text="""🌐 Hudud: 

Qaysi hududdansiz?
Viloyat nomi, Toshkent shahar yoki Respublikani kiriting.""")
    await state.set_state(PartnerState.address)


@router.message(StateFilter(PartnerState.address))
async def send_message(message: types.Message,  state: FSMContext):
    await state.update_data(address=message.text)
    await message.answer(text="""💰 Narxi:

Tolov qilasizmi yoki Tekinmi?
Kerak bo`lsa, Summani kiriting?""")
    await state.set_state(PartnerState.price)


@router.message(StateFilter(PartnerState.price))
async def send_message(message: types.Message, state: FSMContext):
    await state.update_data(price=message.text)
    await message.answer(text="""👨🏻‍💻 Kasbi: 

Ishlaysizmi yoki o`qiysizmi?
Masalan, Talaba""")
    await state.set_state(PartnerState.study_or_work)


@router.message(StateFilter(PartnerState.study_or_work))
async def send_message(message: types.Message,  state: FSMContext):
    await state.update_data(study_or_work=message.text)
    await message.answer(text="""🕰 Murojaat qilish vaqti: 

Qaysi vaqtda murojaat qilish mumkin?
Masalan, 9:00 - 18:00""")
    await state.set_state(PartnerState.time)


@router.message(StateFilter(PartnerState.time))
async def send_message(message: types.Message, state: FSMContext):
    await state.update_data(time=message.text)
    await message.answer(text="""🔎 Maqsad: 

Maqsadingizni qisqacha yozib bering.""")
    await state.set_state(PartnerState.goal)


@router.message(StateFilter(PartnerState.goal))
async def send_message(message: types.Message,  state: FSMContext):
    data = await state.get_data()
    fullname = data.get("fullname")
    age = data.get("age")
    job = data.get("job")
    contact = data.get("contact")
    address = data.get("address")
    price = data.get("price")
    study_or_work = data.get("study_or_work")
    time = data.get("time")
    goal = message.text

    await message.answer(text=f"""
👨‍💼 Xodim: <b>{fullname}</b>
🕑 Yosh: <b>{age}</b>
📚 Texnologiya: <b>{job}</b>
🇺🇿 Telegram: @{message.from_user.username}
📞 Aloqa: <b>{contact}</b>
🌐 Hudud: <b>{address}</b>
💰 Narxi: <b>{price}</b>
👨🏻‍💻 Kasbi: <b>{study_or_work}</b>
🕰 Murojaat qilish vaqti: <b>{time}</b>
🔎 Maqsad: <b>{goal}</b>

#xodim #{job} #{address}""",
                         reply_markup=main_keyboard(),
                         parse_mode="HTML")

    await state.clear()
