from db.database import async_session
from db.models import Payment
from datetime import datetime


async def add_payment(tg_id, payment_id, payment_payload, payment_currency, amount):
    async with async_session() as session:
        payment = Payment(
            tg_id=tg_id,
            amount=amount,
            date=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            payment_id=payment_id,
            payment_payload=payment_payload,
            payment_currency=payment_currency
        )

        session.add(payment)

        await session.commit()