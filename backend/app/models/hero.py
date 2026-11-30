from typing import Optional

from sqlalchemy import BigInteger, String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Hero(Base):
    __tablename__ = "heroes"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    hero_key: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    version: Mapped[str] = mapped_column(String(20), nullable=False)
    name_en: Mapped[str] = mapped_column(String(100), nullable=False)
    name_cn: Mapped[Optional[str]] = mapped_column(String(100), index=True, nullable=True)
    title: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    roles: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    positions: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    square_image_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    raw_data: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
