import httpx
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.hero import Hero

_VERSIONS_URL = "https://ddragon.leagueoflegends.com/api/versions.json"
_CDN = "https://ddragon.leagueoflegends.com/cdn"


def _get_json(client: httpx.Client, url: str) -> dict:
    resp = client.get(url)
    resp.raise_for_status()
    return resp.json()


def sync_ddragon(db: Session) -> dict:
    with httpx.Client(timeout=30) as client:
        versions = _get_json(client, _VERSIONS_URL)
        version = versions[0]
        en = _get_json(client, f"{_CDN}/{version}/data/en_US/champion.json")["data"]
        zh = _get_json(client, f"{_CDN}/{version}/data/zh_CN/champion.json")["data"]

    created, updated = 0, 0
    for key, info in en.items():
        zh_info = zh.get(key, {})
        image_url = f"{_CDN}/{version}/img/champion/{info['image']['full']}"
        existing = db.scalar(select(Hero).where(Hero.hero_key == key))
        # 中文包字段语义与英文相反：title 是英雄本名（亚索），name 是称号（疾风剑豪）
        name_cn = zh_info.get("title")
        title_cn = zh_info.get("name") or info.get("title")
        if existing:
            existing.version = version
            existing.name_en = info["name"]
            existing.name_cn = name_cn
            existing.title = title_cn
            existing.roles = info.get("tags")
            existing.square_image_url = image_url
            updated += 1
        else:
            db.add(
                Hero(
                    hero_key=key,
                    version=version,
                    name_en=info["name"],
                    name_cn=name_cn,
                    title=title_cn,
                    roles=info.get("tags"),
                    positions=None,
                    square_image_url=image_url,
                    raw_data=info,
                )
            )
            created += 1
    db.commit()
    return {"version": version, "created": created, "updated": updated}
