from db.crud.user import get_active_subscriptions, update_subscription



async def reduce_days_sub():

    subscriptions = await get_active_subscriptions()

    for sub in subscriptions:
        if sub.days_left > 0:
            sub.days_left -= 1
            await update_subscription(sub.id, days_left=sub.days_left)