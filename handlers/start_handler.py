from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup

from db.crud.user import get_user

router = Router()

@router.message(CommandStart())
async def start(message: Message):

    tg_id = message.from_user.id

    user = await get_user(tg_id)

    if not user:
        text = "Приветствую тебя в нашем боте! Я помогу тебе с покупкой подписки и управлением ей. Нажми на кнопку ниже, чтобы узнать больше о наших тарифах и начать использовать бота."
