from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.bp import BPAction, BPRoom
from app.models.champion_pool import PlayerChampion
from app.models.hero import Hero
from app.models.team import Team
from app.models.user import User
from app.services.bp_flow import TOTAL_STEPS, step_at


def _owned_team(db: Session, coach: User) -> Team:
    team = db.scalar(select(Team).where(Team.coach_id == coach.id))
    if not team:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "请先创建队伍")
    return team


def create_room(
    db: Session, coach: User, opponent_name: str | None, own_side: str
) -> BPRoom:
    if own_side not in ("blue", "red"):
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "阵营取值无效")
    team = _owned_team(db, coach)
    room = BPRoom(
        team_id=team.id,
        created_by=coach.id,
        opponent_name=opponent_name,
        own_side=own_side,
    )
    db.add(room)
    db.commit()
    db.refresh(room)
    return room


def list_rooms(db: Session, user: User) -> list[BPRoom]:
    if user.role == "coach":
        team = db.scalar(select(Team).where(Team.coach_id == user.id))
        team_id = team.id if team else None
    else:
        from app.models.team import TeamMember

        member = db.scalar(select(TeamMember).where(TeamMember.user_id == user.id))
        team_id = member.team_id if member else None
    if team_id is None:
        return []
    return list(
        db.scalars(
            select(BPRoom).where(BPRoom.team_id == team_id).order_by(BPRoom.created_at.desc())
        ).all()
    )


def get_room(db: Session, user: User, room_id: int) -> BPRoom:
    room = db.get(BPRoom, room_id)
    if not room:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "房间不存在")
    _assert_team_access(db, user, room.team_id)
    return room


def _assert_team_access(db: Session, user: User, team_id: int) -> None:
    from app.models.team import TeamMember

    if user.role == "coach":
        team = db.get(Team, team_id)
        if not team or team.coach_id != user.id:
            raise HTTPException(status.HTTP_403_FORBIDDEN, "无权访问")
    else:
        member = db.scalar(
            select(TeamMember).where(
                TeamMember.team_id == team_id, TeamMember.user_id == user.id
            )
        )
        if not member:
            raise HTTPException(status.HTTP_403_FORBIDDEN, "无权访问")


def apply_action(
    db: Session, coach: User, room_id: int, hero_id: int, is_external: bool
) -> BPRoom:
    room = db.get(BPRoom, room_id)
    if not room or room.team_id != _owned_team(db, coach).id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "房间不存在")
    if room.status != "in_progress":
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "该房间 BP 已结束")
    if not db.get(Hero, hero_id):
        raise HTTPException(status.HTTP_404_NOT_FOUND, "英雄不存在")

    step = room.current_step
    side, action_type = step_at(step)

    used = db.scalar(
        select(BPAction).where(BPAction.room_id == room_id, BPAction.hero_id == hero_id)
    )
    if used:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "该英雄已被禁用或选用")

    is_own = room.own_side == side
    # 池外标记仅允许出现在己方 pick
    if is_external and not (is_own and action_type == "pick"):
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "当前步骤不允许标记池外选用")

    db.add(
        BPAction(
            room_id=room_id,
            step_index=step,
            side=side,
            action_type=action_type,
            hero_id=hero_id,
            is_external=is_external,
        )
    )
    room.current_step += 1
    if room.current_step >= TOTAL_STEPS:
        room.status = "completed"
        room.completed_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(room)
    return room


def get_suggestions(db: Session, user: User, room_id: int) -> dict:
    room = get_room(db, user, room_id)
    if room.status != "in_progress":
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "房间已结束")
    side, action_type = step_at(room.current_step)
    is_own_pick = room.own_side == side and action_type == "pick"

    used_hero_ids = {a.hero_id for a in room.actions}
    all_heroes = [h for h in db.scalars(select(Hero)).all() if h.id not in used_hero_ids]

    if not is_own_pick:
        # ban 或对方操作：全量英雄都在主列表，不做池外分区
        return {"internal": all_heroes, "external": []}

    pool_hero_ids = set(
        db.scalars(
            select(PlayerChampion.hero_id).where(PlayerChampion.team_id == room.team_id)
        ).all()
    )
    internal = [h for h in all_heroes if h.id in pool_hero_ids]
    external = [h for h in all_heroes if h.id not in pool_hero_ids]
    # 规则兜底：池内主列表必须存在；若队伍尚未建池，external 置空避免只剩池外
    if not internal:
        return {"internal": all_heroes, "external": []}
    return {"internal": internal, "external": external}
