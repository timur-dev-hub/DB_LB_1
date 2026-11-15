from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.clients import Client

from app.database.models.subscriptions import Subscription

async def client_create(
        session: AsyncSession,
        client: Client
):

    session.add(client)
    await session.commit()



async def db_get_clients(session: AsyncSession):
    stmt = select(Client)
    result = await session.execute(stmt)
    clients = result.scalars().all()
    return clients



async def db_get_get_client(session: AsyncSession, stmt):

    result = await session.execute(stmt)
    client = result.scalar_one_or_none()
    return client



async def get_clients_with_subscriptions(
    session: AsyncSession
):
    stmt = (
        select(
            Client,
            Subscription
        )
        .join(
            Subscription,
            Subscription.client_id == Client.id
        )
        .group_by(Client.id, Subscription.id)
    )

    result = await session.execute(stmt)

    return result.all()