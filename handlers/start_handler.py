from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup
from languages import texts, keyboards


from db.crud.user import get_user, change_or_add_language

router = Router()





