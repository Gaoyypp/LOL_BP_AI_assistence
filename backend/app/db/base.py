from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


# 导入全部模型，确保 Alembic autogenerate 与 create_all 能发现
from app.models import (  # noqa: E402,F401
    ai_analysis,
    bp,
    champion_pool,
    hero,
    team,
    user,
)
