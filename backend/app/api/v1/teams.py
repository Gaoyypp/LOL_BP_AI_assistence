from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.deps import get_current_user, require_coach
from app.db.session import get_db
from app.models.user import User
from app.schemas.team import JoinRequest, PositionUpdate, TeamCreate, TeamResponse
from app.services import team_service

router = APIRouter(prefix="/teams", tags=["队伍"])


@router.post("", response_model=TeamResponse)
def create_team(
    payload: TeamCreate,
    db: Session = Depends(get_db),
    coach: User = Depends(require_coach),
):
    return team_service.create_team(db, coach, payload.name)


@router.get("/my", response_model=TeamResponse | None)
def my_team(db: Session = Depends(get_db), current: User = Depends(get_current_user)):
    return team_service.get_my_team(db, current)


@router.post("/join", response_model=TeamResponse)
def join(
    payload: JoinRequest,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):
    return team_service.join_by_code(db, current, payload.invite_code)


@router.post("/{team_id}/invite-code/regenerate", response_model=TeamResponse)
def regenerate(
    team_id: int,
    db: Session = Depends(get_db),
    coach: User = Depends(require_coach),
):
    return team_service.regenerate_code(db, coach, team_id)


@router.get("/{team_id}/members")
def members(
    team_id: int,
    db: Session = Depends(get_db),
    coach: User = Depends(require_coach),
):
    return team_service.list_members(db, coach, team_id)


@router.delete("/{team_id}/members/{member_id}")
def remove_member(
    team_id: int,
    member_id: int,
    db: Session = Depends(get_db),
    coach: User = Depends(require_coach),
):
    team_service.remove_member(db, coach, team_id, member_id)
    return {"detail": "已移除"}


@router.put("/members/me")
def set_position(
    payload: PositionUpdate,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):
    team_service.set_my_position(db, current, payload.position)
    return {"detail": "位置已更新"}


@router.post("/{team_id}/leave")
def leave(
    team_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):
    team_service.leave(db, current, team_id)
    return {"detail": "已退出队伍"}
