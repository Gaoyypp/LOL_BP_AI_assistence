from datetime import datetime
from typing import Optional

from sqlalchemy import BigInteger, Boolean, DateTime, ForeignKey, SmallInteger, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class BPRoom(Base):
    __tablename__ = "bp_rooms"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    team_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("teams.id"), nullable=False)
    created_by: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id"), nullable=False)
    opponent_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    own_side: Mapped[str] = mapped_column(String(5), nullable=False)  # blue / red
    status: Mapped[str] = mapped_column(String(15), default="in_progress", nullable=False)
    current_step: Mapped[int] = mapped_column(SmallInteger, default=0, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)

    actions = relationship("BPAction", back_populates="room", cascade="all, delete-orphan",
                           order_by="BPAction.step_index")


class BPAction(Base):
    __tablename__ = "bp_actions"
    __table_args__ = (UniqueConstraint("room_id", "step_index", name="uq_room_step"),)

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    room_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("bp_rooms.id"), nullable=False)
    step_index: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    side: Mapped[str] = mapped_column(String(5), nullable=False)
    action_type: Mapped[str] = mapped_column(String(5), nullable=False)  # ban / pick
    hero_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("heroes.id"), nullable=False)
    is_external: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    room = relationship("BPRoom", back_populates="actions")
    hero = relationship("Hero")
