from datetime import date, timedelta

from sqlalchemy.exc import IntegrityError, DataError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Select


from app.database.models.subscriptions import Subscription
from app.database.models.clients import Client

from app.schemas.subscription import SubscriptionCreate
from app.core.exeption import NotFound, ConstraintViolationError

from app.database.crud.subscription import subscription_create, db_get_subscriptions
from app.database.crud.clients import db_get_get_client


async def add_subscription(session: AsyncSession, subscription_data: SubscriptionCreate):

    try:

        stmt = Select(Client).where(Client.phone == subscription_data.phone)

        client = await db_get_get_client(session, stmt)

        if not client:
            raise NotFound

        subscription = Subscription(
            client_id=client.id,
            start_date=date.today(),
            end_date=date.today() + timedelta(
                days=subscription_data.number_of_days
            ),
            purchase_price=subscription_data.price
        )

        await subscription_create(session, subscription)

    except (IntegrityError, DataError) as error:
        await session.rollback()
        raise ConstraintViolationError from error
    except Exception:
        await session.rollback()
        raise


async def get_subscriptions(session: AsyncSession) -> list[Subscription]:
    try:
        clients = await db_get_subscriptions(session)
        return clients
    except Exception as e:
        raise e