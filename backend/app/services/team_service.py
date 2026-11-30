import secrets

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.team import Team, TeamMember
from app.models.user import User

_VALID_POSITIONS = {"top", "jungle", "mid", "adc", "support"}


def _new_invite_code(db: Session) -> str:
    while True:
        code = secrets.token_hex(6)
        if not db.scalar(select(Team).where(Team.invite_code == code)):
            return code


def create_team(db: Session, coach: User, name: str) -> Team:
    existing = db.scalar(select(Team).where(Team.coach_id == coach.id))
    if existing:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "该教练已创建队伍")
    team = Team(name=name, coach_id=coach.id, invite_code=_new_invite_code(db))
    db.add(team)
    db.commit()
    db.refresh(team)
    return team


def get_my_team(db: Session, user: User) -> Team | None:
    if user.role == "coach":
        return db.scalar(select(Team).where(Team.coach_id == user.id))
    member = db.scalar(select(TeamMember).where(TeamMember.user_id == user.id))
    if not member:
        return None
    return db.get(Team, member.team_id)


def join_by_code(db: Session, player: User, invite_code: str) -> Team:
    if player.role != "player":
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "教练账号无需加入队伍")
    team = db.scalar(select(Team).where(Team.invite_code == invite_code))
    if not team:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "邀请码无效")
    already = db.scalar(
        select(TeamMember).where(
            TeamMember.team_id == team.id, TeamMember.user_id == player.id
        )
    )
    if already:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "你已在该队伍中")
    db.add(TeamMember(team_id=team.id, user_id=player.id))
    db.commit()
    return team


def regenerate_code(db: Session, coach: User, team_id: int) -> Team:
    team = db.get(Team, team_id)
    if not team or team.coach_id != coach.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "队伍不存在")
    team.invite_code = _new_invite_code(db)
    db.commit()
    db.refresh(team)
    return team


def list_members(db: Session, coach: User, team_id: int):
    team = db.get(Team, team_id)
    if not team or team.coach_id != coach.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "队伍不存在")
    members = db.scalars(
        select(TeamMember).where(TeamMember.team_id == team_id)
    ).all()
    result = []
    for m in members:
        u = db.get(User, m.user_id)
        result.append(
            {
                "id": m.id,
                "user_id": m.user_id,
                "position": m.position,
                "username": u.username,
                "display_name": u.display_name,
            }
        )
    return result


def remove_member(db: Session, coach: User, team_id: int, member_id: int) -> None:
    team = db.get(Team, team_id)
    if not team or team.coach_id != coach.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "队伍不存在")
    member = db.get(TeamMember, member_id)
    if not member or member.team_id != team_id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "队员不存在")
    db.delete(member)
    db.commit()


def set_my_position(db: Session, player: User, position: str | None) -> None:
    if position is not None and position not in _VALID_POSITIONS:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "位置取值无效")
    member = db.scalar(select(TeamMember).where(TeamMember.user_id == player.id))
    if not member:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "你尚未加入队伍")
    member.position = position
    db.commit()


def leave(db: Session, player: User, team_id: int) -> None:
    member = db.scalar(
        select(TeamMember).where(
            TeamMember.user_id == player.id, TeamMember.team_id == team_id
        )
    )
    if not member:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "你不在该队伍中")
    db.delete(member)
    db.commit()
