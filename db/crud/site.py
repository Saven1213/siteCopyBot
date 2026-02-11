from db.database import async_session
from db.models import SiteCopy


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