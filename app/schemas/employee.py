from sqlmodel import SQLModel, Field
from sqlalchemy import DateTime, text, String
from enum import Enum
from datetime import datetime, timezone, date
from uuid import UUID, uuid4


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Department(SQLModel, table=True):
    __tablename__ = "departments"

    id: int | None = Field(default=None, primary_key=True)

    name: str = Field(
        max_length=100,
        unique=True,
        nullable=False,
        index=True
    )


class EmploymentStatus(str, Enum):
    ACTIVE = "active"
    ON_LEAVE = "on_leave"
    WORK_FROM_HOME = "work_from_home"
    NOTICE_PERIOD = "notice_period"
    TERMINATED = "terminated"
    INACTIVE = "inactive"

class Designation(SQLModel, table=True):
    __tablename__ = "designations"

    id: UUID = Field(
        default_factory=uuid4,
        primary_key=True
    )

    name: str = Field(
        sa_type=String(100),
        nullable=False,
        unique=True,
        index=True
    )

    description: str | None = Field(
        default=None,
        sa_type=String(255),
        nullable=True
    )

    is_active: bool = Field(
        default=True,
        nullable=False,
        sa_column_kwargs={
            "server_default": text("true")
        }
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

class Employee(SQLModel, table=True):
    __tablename__ = "employees"

    id: UUID = Field(
        default_factory=uuid4,
        primary_key=True
    )

    user_id: UUID = Field(
        foreign_key="users.id",
        nullable=False,
        unique=True,
        index=True,
        ondelete="RESTRICT"
    )

    employee_code: str = Field(
        max_length=50,
        nullable=False,
        unique=True,
        index=True
    )

    first_name: str = Field(
        max_length=100,
        nullable=False
    )

    last_name: str = Field(
        max_length=100,
        nullable=False
    )

    phone: str | None = Field(
        default=None,
        max_length=20
    )

    department_id: int | None = Field(
        default=None,
        foreign_key="departments.id",
        index=True,
        ondelete="SET NULL"
    )

    designation_id: UUID | None = Field(
        default=None,
        foreign_key="designations.id",
        index=True,
        ondelete="RESTRICT"
    )

    manager_id: UUID | None = Field(
        default=None,
        foreign_key="employees.id",
        index=True,
        ondelete="SET NULL"
    )

    date_of_joining: date = Field(
        nullable=False
    )

    employment_status: EmploymentStatus = Field(
        default=EmploymentStatus.INACTIVE,
        nullable=False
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

