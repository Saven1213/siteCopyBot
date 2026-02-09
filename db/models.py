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



