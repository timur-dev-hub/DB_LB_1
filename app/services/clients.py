from sqlalchemy.exc import IntegrityError, DataError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exeption import ConstraintViolationError
from app.database.models.clients import Client

from app.schemas.client import ClientCreate

from app.database.crud.clients import client_create, db_get_clients, get_clients_with_subscriptions

async def add_client(session: AsyncSession, client_data: ClientCreate):

    try:
        client = Client(**client_data.model_dump())

        await client_create(session, client)
    except (IntegrityError, DataError) as error:
        await session.rollback()
        raise ConstraintViolationError from error
    except Exception:
        await session.rollback()
        raise

async def get_clients(session: AsyncSession) -> list[Client]:
    try:
        clients = await db_get_clients(session)
        return clients
    except Exception as e:
        raise e


async def get_clients_full_info(session: AsyncSession):
    try:
        clients = await get_clients_with_subscriptions(session)
        return clients
    except Exception as e:
        raise e