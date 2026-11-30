from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class TeamCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)


class TeamResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    coach_id: int
    invite_code: str


class JoinRequest(BaseModel):
    invite_code: str = Field(min_length=4, max_length=32)


class PositionUpdate(BaseModel):
    position: Optional[str] = None  # top/jungle/mid/adc/support


class MemberResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    position: Optional[str]
    username: str
    display_name: Optional[str]
