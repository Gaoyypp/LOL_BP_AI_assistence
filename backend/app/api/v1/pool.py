from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.pool import PoolCreate, PoolResponse, PoolUpdate
from app.services import pool_service

router = APIRouter(prefix="/pool", tags=["英雄池"])


@router.get("/me", response_model=list[PoolResponse])
def my_pool(db: Session = Depends(get_db), current: User = Depends(get_current_user)):
    return pool_service.list_my_pool(db, current)


@router.post("/me", response_model=PoolResponse)
def add(
    payload: PoolCreate,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):
    return pool_service.add_champion(db, current, payload.hero_id, payload.proficiency)


@router.put("/me/{pool_id}", response_model=PoolResponse)
def update(
    pool_id: int,
    payload: PoolUpdate,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):
    return pool_service.update_proficiency(db, current, pool_id, payload.proficiency)


@router.delete("/me/{pool_id}")
def delete(
    pool_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):
    pool_service.remove(db, current, pool_id)
    return {"detail": "已删除"}


@router.get("/teams/{team_id}/overview")
def overview(
    team_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):
    return pool_service.team_overview(db, current, team_id)
