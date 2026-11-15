from datetime import datetime

from sqlalchemy.exc import IntegrityError, DataError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Select


from app.database.models.subscriptions import Subscription
from app.database.models.visits import Visit

from app.core.exeption import NotFound, ConstraintViolationError

from app.database.crud.subscription import db_get_subscription
from app.database.crud.visits import db_add_visit, db_get_visits

async def add_visit(session: AsyncSession, subscription_id: int):

    try:

        stmt = Select(Subscription).where(Subscription.id == subscription_id)

        visit = await db_get_subscription(session, stmt)

        if not visit:
            raise NotFound

        visit = Visit(
            subscription_id=subscription_id,
            visited_at=datetime.today(),
        )

        await db_add_visit(session, visit)

    except (IntegrityError, DataError) as error:
        await session.rollback()
        raise ConstraintViolationError from error
    except Exception:
        await session.rollback()
        raise


async def get_visits(session: AsyncSession):
    try:

        visits = await db_get_visits(session)

        return visits
    except Exception as e:
        raise e

