from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.services import ai_service

router = APIRouter(prefix="/ai", tags=["AI教练"])


@router.post("/players/{user_id}/style")
def style(
    user_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):
    return {"content": ai_service.analyze_style(db, current, user_id)}


@router.post("/bp/rooms/{room_id}/recommend")
def recommend(
    room_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):
    return {"content": ai_service.recommend(db, current, room_id)}


@router.post("/bp/rooms/{room_id}/lineup")
def lineup(
    room_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):
    return {"content": ai_service.evaluate_lineup(db, current, room_id)}
