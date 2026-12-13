from sqlmodel import SQLModel, Field
from datetime import datetime, timezone
from uuid import UUID, uuid4


class User(SQLModel, table=True):
    __tablename__ = "users"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    email: str = Field(max_length=255, nullable=False, unique=True, index=True)
    password_hash: str = Field(max_length=255, nullable=False)
    is_active: bool = Field(default=False, nullable=False)
    created_at: datetime = Field(default_factory= lambda: datetime.now(timezone.utc), nullable=False)
    updated_at: datetime = Field(default_factory= lambda: datetime.now(timezone.utc), nullable=False)


class Roles(SQLModel, table=True):
    __tablename__ = "roles"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str= Field(max_length=50, unique=True, nullable=False, index=True)
    description: str= Field(max_length=255, nullable=False, default=None)
    created_at: datetime = Field(default_factory= lambda: datetime.now(timezone.utc), nullable=False)
    updated_at: datetime = Field(default_factory= lambda: datetime.now(timezone.utc), nullable=False)

class UserRoles(SQLModel, table=True):
    __tablename__ = "user_role"
    user_id: UUID = Field(primary_key=True, foreign_key="users.id", ondelete="CASCADE")
    role_id: UUID = Field(primary_key=True, foreign_key="roles.id", ondelete="CASCADE")

