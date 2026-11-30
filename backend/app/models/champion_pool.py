from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, SmallInteger, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.mixins import TimestampMixin


class PlayerChampion(TimestampMixin, Base):
    __tablename__ = "player_champions"
    __table_args__ = (
        UniqueConstraint("user_id", "team_id", "hero_id", name="uq_player_hero"),
        CheckConstraint("proficiency between 1 and 5", name="ck_proficiency_range"),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id"), nullable=False)
    team_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("teams.id"), nullable=False)
    hero_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("heroes.id"), nullable=False)
    proficiency: Mapped[int] = mapped_column(SmallInteger, nullable=False)

    hero = relationship("Hero")
