from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.clients import Client

from app.database.models.subscriptions import Subscription
from app.database.models.visits import Visit

async def client_create(
        session: AsyncSession,
        client: Client
):
    try:
        session.add(client)
        await session.commit()
    except Exception as e:
        raise e


async def db_get_clients(session: AsyncSession):

    try:
        stmt = select(Client)
        result = await session.execute(stmt)
        clients = result.scalars().all()
        return clients
    except Exception as e:
        raise e


async def db_get_get_client(session: AsyncSession, stmt):
    try:
        result = await session.execute(stmt)
        client = result.scalar_one_or_none()
        return client
    except Exception as e:
        raise e


async def get_clients_with_subscriptions(
    session: AsyncSession
):
    stmt = (
        select(
            Client,
            Subscription,
            func.count(Visit.id).label("visits_count")
        )
        .join(
            Subscription,
            Subscription.client_id == Client.id
        )
        .outerjoin(
            Visit,
            Visit.subscription_id == Subscription.id
        )
        .group_by(Client.id, Subscription.id)
    )

    result = await session.execute(stmt)

    return result.all()