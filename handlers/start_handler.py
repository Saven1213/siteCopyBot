from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup
from languages import texts, keyboards


from db.crud.user import get_user, change_or_add_language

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



