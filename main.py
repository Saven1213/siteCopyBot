import asyncio
import logging
from datetime import datetime


# from include_routers import router

from handlers.handlers import router

from aiogram.client.default import DefaultBotProperties

from db.database import create_db
from apscheduler.schedulers.asyncio import AsyncIOScheduler




from aiogram import Bot, Dispatcher

import os
import sys
from dotenv import load_dotenv

from scheduler.delete_zips_func import delete_all_active_messages

load_dotenv()

TOKEN = str(os.getenv("BOT_TOKEN"))

scheduler = AsyncIOScheduler(timezone='UTC')



bot = Bot(
    token=TOKEN,
    default=DefaultBotProperties(parse_mode='html')
)

dp = Dispatcher()


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    dp.include_router(router)


    await create_db()


    scheduler.add_job(delete_all_active_messages, 'interval', seconds=10, args=[bot])

    scheduler.start()


    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        if scheduler.running:
            scheduler.shutdown()

        await asyncio.sleep(0.1)










if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
