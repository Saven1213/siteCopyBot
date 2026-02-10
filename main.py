import asyncio
import logging
from datetime import datetime

# from include_routers import router

from handlers.handlers import router

from aiogram.client.default import DefaultBotProperties

from db.database import create_db



from aiogram import Bot, Dispatcher

import os
import sys
from dotenv import load_dotenv



load_dotenv()

TOKEN = str(os.getenv("BOT_TOKEN"))





bot = Bot(
    token=TOKEN,
    default=DefaultBotProperties(parse_mode='html')
)

dp = Dispatcher()


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    dp.include_router(router)


    await create_db()



    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


        await asyncio.sleep(0.1)










if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
