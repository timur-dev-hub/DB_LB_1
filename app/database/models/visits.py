from sqlalchemy import DateTime, Integer, ForeignKey
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from datetime import datetime, timezone

from app.database.db import Base

class Visit(Base):
    __tablename__ = 'visits'
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    subscription_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("subscriptions.id"),
        nullable=False
    )

    visited_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )