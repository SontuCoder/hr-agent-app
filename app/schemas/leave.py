from datetime import datetime, timezone, date
from decimal import Decimal
from uuid import UUID, uuid4
from enum import Enum
from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    Numeric,
    String,
    text,
    UniqueConstraint,
    ForeignKey,
    SmallInteger,
    Date,
    Enum as SAEnum,
    Text,
    Index
)
from sqlmodel import SQLModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class LeaveType(SQLModel, table=True):
    __tablename__ = "leave_types"

    __table_args__ = (
        CheckConstraint(
            "annual_allocation >= 0",
            name="ck_leave_types_annual_allocation_nonnegative"
        ),
        CheckConstraint(
            "max_carry_forward >= 0",
            name="ck_leave_types_max_carry_forward_nonnegative"
        ),
        CheckConstraint(
            "allow_carry_forward OR max_carry_forward = 0",
            name="ck_leave_types_carry_forward_consistency"
        ),
    )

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

    is_paid: bool = Field(
        default=True,
        nullable=False,
        sa_type=Boolean,
        sa_column_kwargs={"server_default": text("true")}
    )

    annual_allocation: Decimal = Field(
        sa_type=Numeric(5, 2),
        nullable=False,
        default=Decimal("0.00")
    )

    allow_carry_forward: bool = Field(
        default=False,
        nullable=False,
        sa_column_kwargs={"server_default": text("false")}
    )

    max_carry_forward: Decimal = Field(
        default=Decimal("0.00"),
        sa_type=Numeric(5, 2),
        nullable=False
    )

    allow_half_day: bool = Field(
        default=False,
        nullable=False,
        sa_column_kwargs={"server_default": text("false")}
    )

    created_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
        nullable=False,
        sa_column_kwargs={"server_default": text("CURRENT_TIMESTAMP")}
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


class EmployeeLeaveBalance(SQLModel, table=True):
    __tablename__ = "employee_leave_balances"

    __table_args__ = (
        UniqueConstraint(
            "employee_id",
            "leave_type_id",
            "leave_year",
            name="uq_employee_leave_balance_year",
        ),
        CheckConstraint(
            "allocated_days >= 0",
            name="ck_leave_balance_allocated_nonnegative",
        ),
        CheckConstraint(
            "carried_forward_days >= 0",
            name="ck_leave_balance_carried_nonnegative",
        ),
        CheckConstraint(
            "used_days >= 0",
            name="ck_leave_balance_used_nonnegative",
        ),
        CheckConstraint(
            "leave_year BETWEEN 2000 AND 2200",
            name="ck_leave_balance_valid_year",
        ),
    )

    id: UUID = Field(
        default_factory=uuid4,
        primary_key=True,
    )

    employee_id: UUID = Field(
        sa_column=__import__("sqlalchemy").Column(
            "employee_id",
            ForeignKey("employees.id", ondelete="RESTRICT"),
            nullable=False,
            index=True,
        )
    )

    leave_type_id: UUID = Field(
        sa_column=__import__("sqlalchemy").Column(
            "leave_type_id",
            ForeignKey("leave_types.id", ondelete="RESTRICT"),
            nullable=False,
            index=True,
        )
    )

    leave_year: int = Field(
        sa_type=SmallInteger,
        nullable=False,
    )

    allocated_days: Decimal = Field(
        default=Decimal("0.00"),
        sa_type=Numeric(6, 2),
        nullable=False,
        sa_column_kwargs={
            "server_default": text("0")
        },
    )

    carried_forward_days: Decimal = Field(
        default=Decimal("0.00"),
        sa_type=Numeric(6, 2),
        nullable=False,
        sa_column_kwargs={
            "server_default": text("0")
        },
    )

    used_days: Decimal = Field(
        default=Decimal("0.00"),
        sa_type=Numeric(6, 2),
        nullable=False,
        sa_column_kwargs={
            "server_default": text("0")
        },
    )

    created_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
        nullable=False,
        sa_column_kwargs={
            "server_default": text("CURRENT_TIMESTAMP")
        },
    )

    updated_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
        nullable=False,
        sa_column_kwargs={
            "server_default": text("CURRENT_TIMESTAMP"),
            "onupdate": utc_now,
        },
    )

    @property
    def available_days(self) -> Decimal:
        return (
            self.allocated_days
            + self.carried_forward_days
            - self.used_days
        )


class LeaveDayType(str, Enum):
    FULL_DAY = "full_day"
    HALF_DAY = "half_day"


class LeaveAndWFHRequestStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    CANCELLED = "cancelled"
    WITHDRAWN = "withdrawn"


class LeaveRequest(SQLModel, table=True):
    __tablename__ = "leave_requests"

    __table_args__ = (
        CheckConstraint(
            "end_date >= start_date",
            name="ck_leave_request_valid_date_range",
        ),
        CheckConstraint(
            "total_days > 0",
            name="ck_leave_request_positive_days",
        ),
        CheckConstraint(
            "char_length(btrim(reason)) > 0",
            name="ck_leave_request_reason_not_empty",
        ),
        Index(
            "ix_leave_requests_employee_status",
            "employee_id",
            "status",
        ),
        Index(
            "ix_leave_requests_approver_status",
            "approver_id",
            "status",
        ),
        Index(
            "ix_leave_requests_date_range",
            "start_date",
            "end_date",
        ),
    )

    id: UUID = Field(
        default_factory=uuid4,
        primary_key=True,
    )

    request_number: str = Field(
        sa_type=String(30),
        nullable=False,
        unique=True,
        index=True,
    )

    employee_id: UUID = Field(
        foreign_key="employees.id",
        nullable=False,
        index=True,
        ondelete="RESTRICT",
    )

    leave_type_id: UUID = Field(
        foreign_key="leave_types.id",
        nullable=False,
        index=True,
        ondelete="RESTRICT",
    )

    start_date: date = Field(
        sa_type=Date,
        nullable=False,
    )

    end_date: date = Field(
        sa_type=Date,
        nullable=False,
    )

    start_day_type: LeaveDayType = Field(
        default=LeaveDayType.FULL_DAY,
        sa_type=SAEnum(
            LeaveDayType,
            name="leave_day_type",
            values_callable=lambda enum: [item.value for item in enum],
        ),
        nullable=False,
    )

    end_day_type: LeaveDayType = Field(
        default=LeaveDayType.FULL_DAY,
        sa_type=SAEnum(
            LeaveDayType,
            name="leave_day_type",
            values_callable=lambda enum: [item.value for item in enum],
        ),
        nullable=False,
    )

    total_days: Decimal = Field(
        sa_type=Numeric(6, 2),
        nullable=False,
    )

    reason: str = Field(
        sa_type=Text,
        nullable=False,
    )

    status: LeaveAndWFHRequestStatus = Field(
        default=LeaveAndWFHRequestStatus.PENDING,
        sa_type=SAEnum(
            LeaveAndWFHRequestStatus,
            name="leave_request_status",
            values_callable=lambda enum: [item.value for item in enum],
        ),
        nullable=False,
        index=True,
        sa_column_kwargs={
            "server_default": text("'pending'")
        },
    )

    approver_id: UUID | None = Field(
        default=None,
        foreign_key="employees.id",
        nullable=True,
        index=True,
        ondelete="RESTRICT",
    )

    approval_comment: str | None = Field(
        default=None,
        sa_type=Text,
        nullable=True,
    )

    submitted_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
        nullable=False,
        sa_column_kwargs={
            "server_default": text("CURRENT_TIMESTAMP")
        },
    )

    decided_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),
        nullable=True,
    )

    created_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
        nullable=False,
        sa_column_kwargs={
            "server_default": text("CURRENT_TIMESTAMP")
        },
    )

    updated_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
        nullable=False,
        sa_column_kwargs={
            "server_default": text("CURRENT_TIMESTAMP"),
            "onupdate": utc_now,
        },
    )


class WorkFromHomeRequest(SQLModel, table=True):
    __tablename__ = "work_from_home_requests"

    __table_args__ = (
        CheckConstraint(
            "end_date >= start_date",
            name="ck_wfh_valid_date_range",
        ),
        CheckConstraint(
            "total_days > 0",
            name="ck_wfh_total_days_positive",
        ),
        CheckConstraint(
            "length(trim(reason)) > 0",
            name="ck_wfh_reason_not_empty",
        ),
        Index(
            "ix_wfh_employee_status",
            "employee_id",
            "status",
        ),
        Index(
            "ix_wfh_approver_status",
            "approver_id",
            "status",
        ),
        Index(
            "ix_wfh_date_range",
            "start_date",
            "end_date",
        ),
    )

    id: UUID = Field(
        default_factory=uuid4,
        primary_key=True,
    )

    request_number: str = Field(
        max_length=30,
        unique=True,
        nullable=False,
    )

    employee_id: UUID = Field(
        foreign_key="employees.id",
        ondelete="RESTRICT",
        nullable=False,
    )

    start_date: date = Field(nullable=False)
    end_date: date = Field(nullable=False)

    total_days: Decimal = Field(
        max_digits=6,
        decimal_places=2,
        nullable=False,
    )

    reason: str = Field(
        sa_type=Text,
        nullable=False,
    )

    status: LeaveAndWFHRequestStatus = Field(
        default=LeaveAndWFHRequestStatus.PENDING,
        sa_type=SAEnum(
            LeaveAndWFHRequestStatus,
            name="wfh_request_status",
            values_callable=lambda enum: [
                item.value for item in enum
            ],
        ),
        nullable=False,
    )

    approver_id: UUID | None = Field(
        default=None,
        foreign_key="employees.id",
        ondelete="RESTRICT",
    )

    approval_comment: str | None = Field(
        default=None,
        sa_type=Text,
        nullable=True,
    )

    submitted_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
    )

    decided_at: datetime | None = Field(
        default=None,
        nullable=True,
    )

    created_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
    )

    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
    )

