from aiogram import F, Router
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup

from languages import texts, keyboards

from db.crud.user import get_tokens, get_sub, get_user

router = Router()

# @router.callback_query(F.data == "copy_website")
# async def copy_website_handler(callback: CallbackQuery):
#     tg_id = callback.from_user.id
#     tokens = await get_tokens(tg_id)
#
#     user = await get_user(tg_id)
#     lang = user.language if user and user.language else 'en'
#
#     sub_days = await get_sub(tg_id)
#
#     if tokens == 0 and sub_days == 0:
#         text = texts.insufficient_funds_text.get('en')
#
#         keyboard = await keyboards.get_insufficient_keyboard(lang)
#
#         await callback.message.answer(text, reply_markup=keyboard)
#
#         return



