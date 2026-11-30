# LOL BP AI Assistant（英雄联盟 BP AI 助手）

一个面向英雄联盟五人队伍的 BP 辅助 Web 应用：队员维护个人英雄池，AI 教练基于英雄池分析队员风格，并在实时 BP 房间中给出 Ban/Pick 建议。

## 技术栈

- 前端：Vue 3
- 后端：Python + FastAPI
- 数据库：PostgreSQL
- AI：大模型适配层（厂商可切换，兼容 OpenAI 协议）
- 部署：v1.0 支持本机/局域网访问，外网方案后续迭代

## 目录结构

```
├── docs/            文档（需求、架构）
│   ├── requirements/
│   └── architecture/
├── backend/         FastAPI 后端
├── frontend/        Vue3 前端
├── deploy/          部署与运维
└── scripts/         工具脚本
```

## 文档索引

- [项目上下文大纲（换 Agent 必读）](./AGENTS_CONTEXT.md)
- [需求分析 v1.1](./docs/requirements/需求分析_v1.0.md)
- [架构设计 v1.0](./docs/architecture/架构设计_v1.0.md)

## 当前状态

架构设计已完成，待评审，工程代码尚未开始。评审通过后按 Docker Compose 骨架 → 后端 → 前端的顺序开发。

## 仓库

https://github.com/Gaoyypp/LOL_BP_AI_assistence
