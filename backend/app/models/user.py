from sqlalchemy import Boolean, Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    full_name: Mapped[str] = mapped_column(String(255))
    hashed_password: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(
        Enum("admin", "enterprise", "user", name="user_role"), default="user"
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    team_name: Mapped[str | None] = mapped_column(String(255), nullable=True)

    projects = relationship("Project", back_populates="owner")
