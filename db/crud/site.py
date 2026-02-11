from datetime import datetime

import asyncio

from db.database import async_session
from db.models import SiteCopy

from sqlalchemy import select


async def add_site(tg_id, url, date, message_id, status):
    async with async_session() as session:
        site = SiteCopy(
            tg_id=tg_id,
            date=date,
            url=url,
            message_id=message_id,
            status=status
        )

        session.add(site)

        await session.commit()

async def get_active_messages():
    async with async_session() as session:
        res = await session.execute(
            select(SiteCopy).where(SiteCopy.status == 'active')
        )

        messages = res.scalars().all()

        return messages

async def mark_as_deleted(site_id):
    async with async_session() as session:
        result = await session.execute(
            select(SiteCopy).where(SiteCopy.id == site_id)
        )
        site = result.scalar_one_or_none()

        if site:
            site.status = 'deactive'
            await session.commit()

# async def add():
#     async with async_session() as session:
#         site = SiteCopy(
#             tg_id=873034839,
#             date=datetime.utcnow(),
#             url="https://www.golaika.ru/remont-bytovoy-tehniki/",
#             message_id=112,
#             status='active'
#         )
#
#         session.add(site)
#
#         await session.commit()

