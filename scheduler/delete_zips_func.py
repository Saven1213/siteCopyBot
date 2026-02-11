from datetime import timedelta

from aiogram import Bot
from datetime import datetime


from db.crud.site import get_active_messages, mark_as_deleted


async def delete_all_active_messages(bot: Bot):
    messages = await get_active_messages()
    if not messages:
        return

    for message in messages:
        message_date = message.date.replace(tzinfo=None)
        age_seconds = (datetime.utcnow() - message_date).total_seconds()

        if message.status == 'active' and age_seconds > 1800:
            try:
                await bot.delete_message(
                    chat_id=message.tg_id,
                    message_id=message.message_id
                )
                await mark_as_deleted(message.id)
            except Exception as e:
                print(f"Error deleting message {message.id}: {e}")
