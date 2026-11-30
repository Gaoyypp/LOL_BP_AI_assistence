# 竞技征召 20 步固定流程：(阵营, 操作类型)
# 0-5 一轮 Ban：蓝红蓝红蓝红
# 6-11 一轮 Pick：蓝 / 红红 / 蓝蓝 / 红
# 12-15 二轮 Ban：红蓝红蓝
# 16-19 二轮 Pick：蓝 / 红红 / 蓝
BP_FLOW: list[tuple[str, str]] = [
    ("blue", "ban"), ("red", "ban"), ("blue", "ban"), ("red", "ban"),
    ("blue", "ban"), ("red", "ban"),
    ("blue", "pick"),
    ("red", "pick"), ("red", "pick"),
    ("blue", "pick"), ("blue", "pick"),
    ("red", "pick"),
    ("red", "ban"), ("blue", "ban"), ("red", "ban"), ("blue", "ban"),
    ("blue", "pick"),
    ("red", "pick"), ("red", "pick"),
    ("blue", "pick"),
]

TOTAL_STEPS = len(BP_FLOW)

POSITION_CN = {
    "top": "上单",
    "jungle": "打野",
    "mid": "中单",
    "adc": "下路",
    "support": "辅助",
}

CN_POSITION = {v: k for k, v in POSITION_CN.items()}


def step_at(index: int) -> tuple[str, str]:
    return BP_FLOW[index]
