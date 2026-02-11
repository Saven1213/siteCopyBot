from datetime import datetime

from sqlalchemy import String, Integer, Boolean, Float, DateTime, BigInteger
from sqlalchemy.orm import DeclarativeBase,Mapped, mapped_column

class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    tg_id: Mapped[int] = mapped_column(BigInteger, unique=True)

    tokens: Mapped[int] = mapped_column(Integer)

    sub_days: Mapped[int] = mapped_column(Integer)

    language: Mapped[str] = mapped_column(String, nullable=True)

class Payment(Base):
    __tablename__ = 'payments'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    tg_id: Mapped[int] = mapped_column(BigInteger)

    amount: Mapped[float] = mapped_column(Float)

    date: Mapped[datetime] = mapped_column(DateTime)

    payment_id: Mapped[str] = mapped_column(String)

    payment_payload: Mapped[str] = mapped_column(String)

class SiteCopy(Base):
    __tablename__ = 'site_copies'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    tg_id: Mapped[int] = mapped_column(BigInteger)

    url: Mapped[str] = mapped_column(String)

    date: Mapped[datetime] = mapped_column(DateTime)

    message_id: Mapped[int] = mapped_column(Integer)

    status: Mapped[bool] = mapped_column(Boolean, default=False)






