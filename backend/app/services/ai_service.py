from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.llm.factory import get_provider
from app.models.ai_analysis import AIAnalysis
from app.models.bp import BPAction, BPRoom
from app.models.champion_pool import PlayerChampion
from app.models.team import Team, TeamMember
from app.models.user import User
from app.prompts import templates
from app.services.bp_flow import step_at


def _same_team(db: Session, user: User, target_team_id: int) -> None:
    if user.role == "coach":
        team = db.get(Team, target_team_id)
        if not team or team.coach_id != user.id:
            raise HTTPException(status.HTTP_403_FORBIDDEN, "无权访问")
        return
    member = db.scalar(
        select(TeamMember).where(
            TeamMember.team_id == target_team_id, TeamMember.user_id == user.id
        )
    )
    if not member:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "无权访问")


def _player_payload(db: Session, target: User) -> dict:
    membership = db.scalar(select(TeamMember).where(TeamMember.user_id == target.id))
    entries = db.scalars(
        select(PlayerChampion).where(PlayerChampion.user_id == target.id)
    ).all()
    return {
        "username": target.username,
        "position": membership.position if membership else None,
        "champions": [
            {
                "hero": e.hero.name_cn or e.hero.name_en,
                "proficiency": e.proficiency,
                "roles": e.hero.roles,
            }
            for e in entries
        ],
    }


def _save(
    db: Session,
    team_id: int,
    analysis_type: str,
    context: dict,
    content: str,
    user_id: int | None,
) -> str:
    record = AIAnalysis(
        user_id=user_id,
        team_id=team_id,
        analysis_type=analysis_type,
        context=context,
        content=content,
        model_name=get_provider().name,
    )
    db.add(record)
    db.commit()
    return content


def analyze_style(db: Session, current: User, target_user_id: int) -> str:
    target = db.get(User, target_user_id)
    if not target:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "队员不存在")
    membership = db.scalar(select(TeamMember).where(TeamMember.user_id == target.id))
    if not membership:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "该用户尚未入队")
    _same_team(db, current, membership.team_id)

    payload = _player_payload(db, target)
    content = get_provider().chat(templates.style_messages(payload))
    return _save(db, membership.team_id, "style", payload, content, target.id)


def _room_context(db: Session, room: BPRoom) -> dict:
    actions = db.scalars(
        select(BPAction).where(BPAction.room_id == room.id).order_by(BPAction.step_index)
    ).all()
    return {
        "own_side": room.own_side,
        "opponent_name": room.opponent_name,
        "current_step": room.current_step,
        "actions": [
            {
                "step": a.step_index,
                "side": a.side,
                "type": a.action_type,
                "hero": a.hero.name_cn or a.hero.name_en,
                "is_external": a.is_external,
            }
            for a in actions
        ],
    }


def recommend(db: Session, current: User, room_id: int) -> str:
    room = db.get(BPRoom, room_id)
    if not room:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "房间不存在")
    _same_team(db, current, room.team_id)
    ctx = _room_context(db, room)
    _, action_type = step_at(room.current_step) if room.status == "in_progress" else (None, "pick")
    if action_type == "ban":
        messages = templates.ban_messages(ctx)
        analysis_type = "ban"
    else:
        # 附带己方英雄池数据，便于模型区分池内/池外
        ctx["team_pool"] = [
            {
                "hero": e.hero.name_cn or e.hero.name_en,
                "proficiency": e.proficiency,
            }
            for e in db.scalars(
                select(PlayerChampion).where(PlayerChampion.team_id == room.team_id)
            ).all()
        ]
        messages = templates.pick_messages(ctx)
        analysis_type = "pick"
    content = get_provider().chat(messages)
    return _save(db, room.team_id, analysis_type, ctx, content, None)


def evaluate_lineup(db: Session, current: User, room_id: int) -> str:
    room = db.get(BPRoom, room_id)
    if not room:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "房间不存在")
    _same_team(db, current, room.team_id)
    ctx = _room_context(db, room)
    content = get_provider().chat(templates.lineup_messages(ctx))
    return _save(db, room.team_id, "lineup", ctx, content, None)
