from aiogram.types import Message, CallbackQuery
from aiogram import F, Router

from db.crud.user import get_user
from languages import texts, keyboards

router = Router()

@router.callback_query(F.data == "deposit")
async def deposit_funds_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id

    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'


