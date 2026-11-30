from pydantic import BaseModel, ConfigDict, Field

from app.schemas.hero import HeroResponse


class PoolCreate(BaseModel):
    hero_id: int
    proficiency: int = Field(ge=1, le=5)


class PoolUpdate(BaseModel):
    proficiency: int = Field(ge=1, le=5)


class PoolResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    hero_id: int
    team_id: int
    proficiency: int
    hero: HeroResponse
