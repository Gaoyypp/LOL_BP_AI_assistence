from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.hero import HeroResponse


class BPRoomCreate(BaseModel):
    opponent_name: Optional[str] = Field(default=None, max_length=100)
    own_side: str  # blue / red


class BPActionCreate(BaseModel):
    hero_id: int
    is_external: bool = False


class BPActionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    step_index: int
    side: str
    action_type: str
    hero_id: int
    is_external: bool
    hero: HeroResponse


class BPRoomResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    team_id: int
    opponent_name: Optional[str]
    own_side: str
    status: str
    current_step: int
    created_at: datetime
    completed_at: Optional[datetime]
    actions: list[BPActionResponse]


class SuggestionResponse(BaseModel):
    """池内主列表与池外参考分区，保证池内始终存在。"""
    internal: list[HeroResponse]
    external: list[HeroResponse]
