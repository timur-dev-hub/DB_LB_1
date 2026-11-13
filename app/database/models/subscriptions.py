from sqlalchemy import Date, Integer, Numeric, ForeignKey
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from datetime import date
from decimal import Decimal

from app.database.db import Base


class Subscription(Base):
    __tablename__ = 'subscriptions'
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )
    client_id: Mapped[int] = mapped_column(
        ForeignKey("clients.id"),
        nullable=False
    )
    start_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )
    end_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )
    purchase_price: Mapped[Decimal] = mapped_column(
        Numeric(10,2),
        nullable=False
    )