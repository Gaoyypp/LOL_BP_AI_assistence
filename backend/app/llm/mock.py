from app.llm.base import ChatMessage, LLMProvider


class MockLLMProvider(LLMProvider):
    name = "mock"

    _TEMPLATES = {
        "style": (
            "【模拟分析】该队员英雄池以{detail}为主，整体偏向{style}风格。"
            "建议关注其英雄池深度与版本强势英雄的补充，后续接入真实模型后可获得完整画像。"
        ),
        "pick": (
            "【模拟建议】当前局面优先考虑英雄池内熟练度较高的英雄；"
            "池外参考英雄仅作拓展思路，最终决策请结合队员熟练度与阵容需求。"
        ),
        "ban": "【模拟建议】建议优先禁用对方当前阵容的核心节奏点与版本强势英雄，ban 位留给难以处理的开团/Carry 点。",
        "lineup": "【模拟评估】当前阵容结构基本完整，请注意伤害类型搭配与前后期节奏，真实模型接入后提供详细评估。",
    }

    def chat(self, messages: list[ChatMessage], temperature: float = 0.7) -> str:
        joined = " ".join(m.content for m in messages)
        if "风格" in joined or "style" in joined:
            return self._TEMPLATES["style"].format(detail="所选英雄", style="团队配合")
        if "禁用" in joined or "ban" in joined.lower():
            return self._TEMPLATES["ban"]
        if "阵容" in joined:
            return self._TEMPLATES["lineup"]
        return self._TEMPLATES["pick"]
