import os
from datetime import datetime
from decimal import Decimal

from dotenv import load_dotenv
from sqlalchemy import (
    BigInteger,
    DateTime,
    Float,
    Numeric,
    SmallInteger,
    Text,
    UniqueConstraint,
    create_engine,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.engine import URL
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

load_dotenv()

DATABASE_URL = URL.create(
    "postgresql+psycopg",
    username=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host=os.getenv("POSTGRES_HOST", "localhost"),
    port=int(os.getenv("POSTGRES_PORT", "5432")),
    database=os.environ["POSTGRES_DB"],
)

engine = create_engine(DATABASE_URL)


class Base(DeclarativeBase):
    pass


class ListingRaw(Base):
    __tablename__ = "listings_raw"
    __table_args__ = (
        UniqueConstraint("source", "external_id", name="uq_source_external_id"),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)

    # Идентификация объявления
    source: Mapped[str] = mapped_column(Text, nullable=False)
    external_id: Mapped[str] = mapped_column(Text, nullable=False)
    url: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str | None] = mapped_column(Text)
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    description: Mapped[str | None] = mapped_column(Text)

    # Цена и условия сделки
    price: Mapped[int | None] = mapped_column(BigInteger)
    price_per_meter: Mapped[int | None] = mapped_column(BigInteger)
    deal_type: Mapped[str | None] = mapped_column(Text)

    # Локация
    search_district: Mapped[str | None] = mapped_column(Text)
    okrug: Mapped[str | None] = mapped_column(Text)
    district: Mapped[str | None] = mapped_column(Text)
    street: Mapped[str | None] = mapped_column(Text)
    house_number: Mapped[str | None] = mapped_column(Text)
    address: Mapped[str | None] = mapped_column(Text)
    metro: Mapped[str | None] = mapped_column(Text)
    lat: Mapped[float | None] = mapped_column(Float)
    lon: Mapped[float | None] = mapped_column(Float)

    # Квартира
    rooms: Mapped[int | None] = mapped_column(SmallInteger)
    area_total: Mapped[Decimal | None] = mapped_column(Numeric(8, 2))
    area_living: Mapped[Decimal | None] = mapped_column(Numeric(8, 2))
    area_kitchen: Mapped[Decimal | None] = mapped_column(Numeric(8, 2))
    floor: Mapped[int | None] = mapped_column(SmallInteger)
    ceiling_height: Mapped[Decimal | None] = mapped_column(Numeric(4, 2))
    object_type: Mapped[str | None] = mapped_column(Text)
    finish_type: Mapped[str | None] = mapped_column(Text)

    # Дом
    floors_total: Mapped[int | None] = mapped_column(SmallInteger)
    year_built: Mapped[int | None] = mapped_column(SmallInteger)
    house_type: Mapped[str | None] = mapped_column(Text)
    residential_complex: Mapped[str | None] = mapped_column(Text)
    heating_type: Mapped[str | None] = mapped_column(Text)
    elevators: Mapped[str | None] = mapped_column(Text)
    parking: Mapped[str | None] = mapped_column(Text)

    # Полный ответ сайта и время сбора
    raw_data: Mapped[dict | None] = mapped_column(JSONB)
    scraped_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )


def init_db() -> None:
    Base.metadata.create_all(engine)


if __name__ == "__main__":
    init_db()
    print("Таблица listings_raw создана.")