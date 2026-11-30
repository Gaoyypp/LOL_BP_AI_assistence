from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.deps import require_coach
from app.db.session import get_db
from app.models.hero import Hero
from app.models.user import User
from app.schemas.hero import HeroResponse
from app.services.hero_sync_service import sync_ddragon

router = APIRouter(prefix="/heroes", tags=["英雄数据"])


@router.get("", response_model=list[HeroResponse])
def list_heroes(search: str | None = None, db: Session = Depends(get_db)):
    stmt = select(Hero)
    if search:
        like = f"%{search}%"
        stmt = stmt.where(Hero.name_cn.ilike(like) | Hero.name_en.ilike(like))
    return db.scalars(stmt).all()


@router.get("/{hero_id}", response_model=HeroResponse)
def get_hero(hero_id: int, db: Session = Depends(get_db)):
    hero = db.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "英雄不存在")
    return hero


@router.post("/sync")
def sync(coach: User = Depends(require_coach), db: Session = Depends(get_db)):
    return sync_ddragon(db)
