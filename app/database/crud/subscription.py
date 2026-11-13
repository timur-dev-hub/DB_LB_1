from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.subscriptions import Subscription


async def subscription_create(
        session: AsyncSession,
        client: Subscription
):
    try:
        session.add(client)
        await session.commit()
    except Exception as e:
        raise e


async def db_get_subscriptions(session: AsyncSession):

    try:
        stmt = select(Subscription)
        result = await session.execute(stmt)
        clients = result.scalars().all()
        return clients
    except Exception as e:
        raise e

async def db_get_subscription(session: AsyncSession, stmt):
    try:
        result = await session.execute(stmt)
        clients = result.scalar_one_or_none()
        return clients
    except Exception as e:
        raise e