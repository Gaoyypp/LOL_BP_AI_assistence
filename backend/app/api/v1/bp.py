from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.deps import get_current_user, require_coach
from app.db.session import get_db
from app.models.user import User
from app.schemas.bp import (
    BPActionCreate,
    BPRoomCreate,
    BPRoomResponse,
    SuggestionResponse,
)
from app.services import bp_service

router = APIRouter(prefix="/bp", tags=["BP房间"])


@router.post("/rooms", response_model=BPRoomResponse)
def create_room(
    payload: BPRoomCreate,
    db: Session = Depends(get_db),
    coach: User = Depends(require_coach),
):
    return bp_service.create_room(db, coach, payload.opponent_name, payload.own_side)


@router.get("/rooms", response_model=list[BPRoomResponse])
def list_rooms(db: Session = Depends(get_db), current: User = Depends(get_current_user)):
    return bp_service.list_rooms(db, current)


@router.get("/rooms/{room_id}", response_model=BPRoomResponse)
def get_room(
    room_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):
    return bp_service.get_room(db, current, room_id)


@router.post("/rooms/{room_id}/actions", response_model=BPRoomResponse)
def apply(
    room_id: int,
    payload: BPActionCreate,
    db: Session = Depends(get_db),
    coach: User = Depends(require_coach),
):
    return bp_service.apply_action(
        db, coach, room_id, payload.hero_id, payload.is_external
    )


@router.get("/rooms/{room_id}/suggestions", response_model=SuggestionResponse)
def suggestions(
    room_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):
    return bp_service.get_suggestions(db, current, room_id)
