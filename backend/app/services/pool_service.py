from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.champion_pool import PlayerChampion
from app.models.hero import Hero
from app.models.team import Team, TeamMember
from app.models.user import User


def _member_team_id(db: Session, user: User) -> int:
    member = db.scalar(select(TeamMember).where(TeamMember.user_id == user.id))
    if not member:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "请先加入队伍再维护英雄池")
    return member.team_id


def list_my_pool(db: Session, user: User) -> list[PlayerChampion]:
    return list(
        db.scalars(
            select(PlayerChampion).where(PlayerChampion.user_id == user.id)
        ).all()
    )


def add_champion(
    db: Session, user: User, hero_id: int, proficiency: int
) -> PlayerChampion:
    team_id = _member_team_id(db, user)
    if not db.get(Hero, hero_id):
        raise HTTPException(status.HTTP_404_NOT_FOUND, "英雄不存在")
    duplicate = db.scalar(
        select(PlayerChampion).where(
            PlayerChampion.user_id == user.id, PlayerChampion.hero_id == hero_id
        )
    )
    if duplicate:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "该英雄已在你的英雄池中")
    entry = PlayerChampion(
        user_id=user.id, team_id=team_id, hero_id=hero_id, proficiency=proficiency
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


def update_proficiency(
    db: Session, user: User, pool_id: int, proficiency: int
) -> PlayerChampion:
    entry = db.get(PlayerChampion, pool_id)
    if not entry or entry.user_id != user.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "记录不存在")
    entry.proficiency = proficiency
    db.commit()
    db.refresh(entry)
    return entry


def remove(db: Session, user: User, pool_id: int) -> None:
    entry = db.get(PlayerChampion, pool_id)
    if not entry or entry.user_id != user.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "记录不存在")
    db.delete(entry)
    db.commit()


def team_overview(db: Session, user: User, team_id: int) -> dict:
    team = db.get(Team, team_id)
    if not team:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "队伍不存在")
    # 教练须为该队创建者，队员须属于该队
    if user.role == "coach":
        if team.coach_id != user.id:
            raise HTTPException(status.HTTP_403_FORBIDDEN, "无权查看该队伍")
    else:
        member = db.scalar(
            select(TeamMember).where(
                TeamMember.team_id == team_id, TeamMember.user_id == user.id
            )
        )
        if not member:
            raise HTTPException(status.HTTP_403_FORBIDDEN, "无权查看该队伍")

    members = db.scalars(
        select(TeamMember).where(TeamMember.team_id == team_id)
    ).all()
    overview = {}
    for m in members:
        u = db.get(User, m.user_id)
        entries = db.scalars(
            select(PlayerChampion).where(
                PlayerChampion.team_id == team_id, PlayerChampion.user_id == m.user_id
            )
        ).all()
        overview[m.position or "unassigned"] = {
            "user_id": m.user_id,
            "username": u.username,
            "display_name": u.display_name,
            "champions": [
                {
                    "pool_id": e.id,
                    "hero_id": e.hero_id,
                    "hero_name": e.hero.name_cn or e.hero.name_en,
                    "proficiency": e.proficiency,
                }
                for e in entries
            ],
        }
    return overview
