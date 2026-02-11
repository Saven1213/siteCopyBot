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

async def change_or_add_language(tg_id: int, language: str):
    async with async_session() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()

        if user:
            user.language = language
        else:
            user = User(
                tg_id=tg_id,
                sub_days=0,
                tokens=0,
                language=language
            )
            session.add(user)

        await session.commit()

async def get_tokens(tg_id: int):
    async with async_session() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()

        return user.tokens if user else 0

async def get_sub(tg_id: int):
    async with async_session() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()

        return user.sub_days if user else 0

async def reduce_tokens(tg_id: int, amount: int):
    async with async_session() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()

        if user:
            user.tokens = max(user.tokens - amount, 0)
            await session.commit()

async def add_sub(tg_id: int, days: int):
    async with async_session() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()

        if user:
            user.sub_days += days
            await session.commit()

async def add_tokens(tg_id, amount) -> None:
    async with async_session() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()

        if user:
            user.tokens += amount
            await session.commit()

async def reduce_tokens(tg_id, amount) -> None:
    async with async_session() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()

        if user:
            user.tokens = max(user.tokens - amount, 0)
            await session.commit()

async def get_active_subscriptions():
    async with async_session() as session:
        res = await session.execute(select(User).where(User.sub_days > 0))
        users = res.scalars().all()

        return users

async  def update_subscription(user_id: int, days_left: int):
    async with async_session() as session:
        res = await session.execute(select(User).where(User.id == user_id))
        user = res.scalar_one_or_none()

        if user:
            user.sub_days = days_left
            await session.commit()

