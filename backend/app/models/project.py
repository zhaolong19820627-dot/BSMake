from sqlalchemy import Date, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class Project(Base, TimestampMixin):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    project_name: Mapped[str] = mapped_column(String(255), index=True)
    tender_company: Mapped[str] = mapped_column(String(255))
    project_type: Mapped[str] = mapped_column(String(100))
    budget: Mapped[float | None] = mapped_column(Numeric(12, 2), nullable=True)
    deadline: Mapped[Date | None] = mapped_column(Date, nullable=True)
    status: Mapped[str] = mapped_column(String(50), default="draft")
    archived: Mapped[bool] = mapped_column(default=False)
    parsed_result: Mapped[str | None] = mapped_column(Text, nullable=True)

    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    owner = relationship("User", back_populates="projects")
    tender_files = relationship(
        "TenderFile", back_populates="project", cascade="all, delete-orphan"
    )
    outlines = relationship(
        "OutlineItem", back_populates="project", cascade="all, delete-orphan"
    )
    sections = relationship(
        "Section", back_populates="project", cascade="all, delete-orphan"
    )
    documents = relationship(
        "Document", back_populates="project", cascade="all, delete-orphan"
    )
