import json

from app.llm.base import ChatMessage

SYSTEM_PROMPT = (
    "你是一名资深英雄联盟职业教练，擅长基于队员英雄池分析选手风格，并在 BP 环节给出"
    "专业、克制的 Ban/Pick 建议。回答使用简体中文，结论先行，理由简洁。"
    "英雄池之外的推荐必须单独标注为“池外参考”，不得与队员熟练英雄混为一谈。"
)


def _msg(role: str, content: str) -> ChatMessage:
    return ChatMessage(role=role, content=content)


def style_messages(player: dict) -> list[ChatMessage]:
    return [
        _msg("system", SYSTEM_PROMPT),
        _msg(
            "user",
            "请基于以下队员数据进行风格分析，包括打法倾向、英雄池深度与短板：\n"
            + json.dumps(player, ensure_ascii=False),
        ),
    ]


def pick_messages(context: dict) -> list[ChatMessage]:
    return [
        _msg("system", SYSTEM_PROMPT),
        _msg(
            "user",
            "请根据当前 BP 局面给出选人建议，池内英雄为主，池外英雄单独标注：\n"
            + json.dumps(context, ensure_ascii=False),
        ),
    ]


def ban_messages(context: dict) -> list[ChatMessage]:
    return [
        _msg("system", SYSTEM_PROMPT),
        _msg(
            "user",
            "请根据对方已知信息给出禁用优先级建议：\n"
            + json.dumps(context, ensure_ascii=False),
        ),
    ]


def lineup_messages(context: dict) -> list[ChatMessage]:
    return [
        _msg("system", SYSTEM_PROMPT),
        _msg(
            "user",
            "请评估双方阵容的伤害结构、开团保护与节奏曲线：\n"
            + json.dumps(context, ensure_ascii=False),
        ),
    ]
