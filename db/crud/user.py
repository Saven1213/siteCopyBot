from sqlalchemy import select


from db.models import User

from db.database import async_session


async def add_user(tg_id: int):
    async with async_session() as session:
        user = User(
            tg_id=tg_id,
            sub_days=0,
            tokens=0
        )

        session.add(user)

        await session.commit()

async def get_user(tg_id: int):
    async with async_session() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()

        return user