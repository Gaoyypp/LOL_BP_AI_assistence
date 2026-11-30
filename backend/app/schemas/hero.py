from typing import Optional

from pydantic import BaseModel, ConfigDict


class HeroResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    hero_key: str
    name_en: str
    name_cn: Optional[str]
    title: Optional[str]
    roles: Optional[list]
    positions: Optional[list]
    square_image_url: Optional[str]
