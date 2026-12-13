from datetime import date, datetime, timezone
from uuid import UUID, uuid4

from sqlalchemy import DateTime, String, UniqueConstraint, text
from sqlmodel import SQLModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Holiday(SQLModel, table=True):
    __tablename__ = "holidays"

    __table_args__ = (
        UniqueConstraint(
            "holiday_date",
            name="uq_holidays_holiday_date"
        ),
    )

    id: UUID = Field(
        default_factory=uuid4,
        primary_key=True
    )

    name: str = Field(
        sa_type=String(150),
        nullable=False
    )

    holiday_date: date = Field(
        nullable=False,
        index=True
    )

    description: str | None = Field(
        default=None,
        sa_type=String(255),
        nullable=True
    )

    created_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
        nullable=False,
        sa_column_kwargs={
            "server_default": text("CURRENT_TIMESTAMP")
        }
    )

    updated_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
        nullable=False,
        sa_column_kwargs={
            "server_default": text("CURRENT_TIMESTAMP"),
            "onupdate": utc_now
        }
    )
