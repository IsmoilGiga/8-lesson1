from aiogram import types, Router, F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from keyboard.default_keyboard import main_keyboard, back_keyboard
from states.user import PartnerState

router = Router()


@router.message(F.text == "Hodim kerak")
async def send_message(message: types.Message,  state: FSMContext):
    await message.answer("""<b>Xodim topish uchun ariza berish</b>

Hozir sizga birnecha savollar beriladi. 
Har biriga javob bering. 
Oxirida agar hammasi to`g`ri bo`lsa, HA tugmasini bosing va arizangiz Adminga yuboriladi.""",
                         reply_markup=back_keyboard(),
                         parse_mode="HTML")
    await message.answer("<b>Idora nomi?</b>",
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
    await message.answer(text="""✍️Mas'ul ism sharifi?""")
    await state.set_state(PartnerState.masul)


@router.message(StateFilter(PartnerState.masul))
async def send_message(message: types.Message,  state: FSMContext):
    await state.update_data(masul=message.text)
    await message.answer(text="""🕰 Murojaat qilish vaqti: 

Qaysi vaqtda murojaat qilish mumkin?
Masalan, 9:00 - 18:00""")
    await state.set_state(PartnerState.time)


@router.message(StateFilter(PartnerState.time))
async def send_message(message: types.Message,  state: FSMContext):
    await state.update_data(time=message.text)
    await message.answer(text="""🕰 Ish vaqtini kiriting?""")
    await state.set_state(PartnerState.vaqti)


@router.message(StateFilter(PartnerState.vaqti))
async def send_message(message: types.Message,  state: FSMContext):
    await state.update_data(vaqti=message.text)
    await message.answer(text="""💰 Maoshni kiriting?""")
    await state.set_state(PartnerState.price)


@router.message(StateFilter(PartnerState.price))
async def send_message(message: types.Message, state: FSMContext):
    await state.update_data(price=message.text)
    await message.answer(text="""‼️ Qo`shimcha ma`lumotlar?""")
    await state.set_state(PartnerState.goal)

@router.message(StateFilter(PartnerState.goal))
async def send_message(message: types.Message,  state: FSMContext):
    data = await state.get_data()
    fullname = data.get("fullname")
    job = data.get("job")
    contact = data.get("contact")
    address = data.get("address")
    masul = data.get("masul")
    time = data.get("time")
    vaqti = data.get("vaqti")
    price = data.get("price")
    goal = message.text

    await message.answer(text=f"""Xodim kerak:

🏢 Idora: <b>{fullname}</b>
📚 Texnologiya: <b>{job}</b> 
🇺🇿 Telegram: @{message.from_user.username} 
📞 Aloqa: <b>{contact}</b> 
🌐 Hudud: <b>{address}</b> 
✍️ Mas'ul: <b>{masul}</b>
🕰 Murojaat vaqti: <b>{time}</b> 
🕰 Ish vaqti: <b>{vaqti}</b>
💰 Maosh: <b>{price}</b>
‼️ Qo`shimcha: <b>{goal}</b>

#ishjoyi #{job} #{address}""",

                         reply_markup=main_keyboard(),
                         parse_mode="HTML")

    await state.clear()


