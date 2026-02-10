from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup


from db.crud.user import get_tokens, get_sub, get_user, change_or_add_language

from languages import texts, keyboards


router = Router()


@router.message(CommandStart())
async def start(message: Message):

    tg_id = message.from_user.id

    user = await get_user(tg_id)

    if not user:
        text = "Choose language / Выберите язык"


        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text="English", callback_data="lang_en")
                ],
                [
                    InlineKeyboardButton(text="Русский", callback_data="lang_ru")
                ],
                [
                    InlineKeyboardButton(text="Português", callback_data="lang_pt")
                ],
                [
                    InlineKeyboardButton(text="Français", callback_data="lang_fr")
                ],
                [
                    InlineKeyboardButton(text="Italiano", callback_data="lang_it")
                ]
            ]
        )
        await message.answer(text, reply_markup=keyboard)

    else:
        lang = user.language if user.language else 'en'
        if lang == 'en':
            text = texts.main_menu_text['en']
        elif lang == 'ru':
            text = texts.main_menu_text['ru']
        elif lang == 'pt':
            text = texts.main_menu_text['pt']
        elif lang == 'fr':
            text = texts.main_menu_text['fr']
        else:
            text = texts.main_menu_text['it']

        keyboard = await keyboards.get_main_menu_keyboard(lang)

        await message.answer(text, reply_markup=keyboard)




@router.callback_query(F.data.startswith("lang_"))
async def lang_callback(callback: CallbackQuery):
    lang = callback.data.split("_")[1]
    if lang == 'en':
        text = texts.main_menu_text['en']
    elif lang == 'ru':
        text = texts.main_menu_text['ru']
    elif lang == 'pt':
        text = texts.main_menu_text['pt']
    elif lang == 'fr':
        text = texts.main_menu_text['fr']
    else:
        text = texts.main_menu_text['it']

    keyboard = await keyboards.get_main_menu_keyboard(lang)

    await change_or_add_language(callback.from_user.id, lang)

    await callback.message.edit_text(text, reply_markup=keyboard)

@router.callback_query(F.text == "main")
async def main(callback: CallbackQuery):
    tg_id = callback.from_user.id

    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    if lang == 'en':
        text = texts.main_menu_text['en']
    elif lang == 'ru':
        text = texts.main_menu_text['ru']
    elif lang == 'pt':
        text = texts.main_menu_text['pt']
    elif lang == 'fr':
        text = texts.main_menu_text['fr']
    else:
        text = texts.main_menu_text['it']

    keyboard = await keyboards.get_main_menu_keyboard(lang)

    await callback.message.edit_text(text, reply_markup=keyboard)


class CopyState(StatesGroup):
    waiting_for_url = State()

@router.callback_query(F.data == "copy_website")
async def copy_website_handler(callback: CallbackQuery, state: FSMContext):
    tg_id = callback.from_user.id
    tokens = await get_tokens(tg_id)

    user = await get_user(tg_id)

    lang = user.language if user and user.language else 'en'


    sub_days = await get_sub(tg_id)

    if tokens == 0 and sub_days == 0:
        text = texts.insufficient_funds_text.get(lang, 'en')


        keyboard = await keyboards.get_insufficient_keyboard(lang)

        await callback.message.answer(text, reply_markup=keyboard)

        return

    else:
        text = texts.send_url_text.get(lang, texts.send_url_text['en'])

        await state.update_data(lang=lang)

        await state.set_state(CopyState.waiting_for_url)

        await callback.message.answer(text)

@router.message(CopyState.waiting_for_url)
async def process_url(message: Message, state: FSMContext):
    data = await state.get_data()
    lang = data.get('lang', 'en')

    url = message.text


    if not url.startswith("http://") and not url.startswith("https://"):
        text = texts.invalid_url.get(lang, texts.invalid_url['en'])

        await message.answer(text)
        return


    await state.clear()
    await message.answer("URL received: " + url)

    #ПОЗЖЕ ДОПИШЬ ЛОГИКУ КОПИРОВАНИЯ САЙТА




#ПРОФИЛЬ

@router.callback_query(F.data == "profile")
async def profile_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id

    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    tokens = await get_tokens(tg_id)
    sub_days = await get_sub(tg_id)



    text = await texts.get_profile_text(lang, tokens, sub_days)

    await callback.message.edit_text(text, reply_markup=await keyboards.get_profile_keyboard(lang))



#Депозит

@router.callback_query(F.data == "deposit_funds")
async def deposit_funds_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id

    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    text = texts.deposit_funds_text.get(lang, texts.deposit_funds_text['en'])

    await callback.message.edit_text(text)


@router.callback_query(F.data == "deposit")
async def deposit_funds_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id

    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'





