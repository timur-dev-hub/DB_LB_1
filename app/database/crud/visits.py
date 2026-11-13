from sqlalchemy import Select

from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.visits import Visit


async def db_add_visit(session: AsyncSession, visit: Visit):
    try:
        session.add(visit)
        await session.commit()
    except Exception as e:
        await session.rollback()
        raise e

async def db_get_visits(session: AsyncSession):
    try:
        stmt = Select(Visit)
        result = await session.execute(stmt)

        return result.scalars().all()
    except Exception as e:
        await session.rollback()
        raise e