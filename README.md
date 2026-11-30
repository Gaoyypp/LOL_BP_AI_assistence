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

## 快速启动

```
# 1. 准备环境变量
cp deploy/.env.example deploy/.env

# 2. 构建并启动全部容器（需先启动 Docker Desktop）
docker compose -f deploy/docker-compose.yml up -d --build
```

启动后访问：

- 本机：http://localhost
- 局域网：http://主机局域网 IP
- 接口文档：http://localhost:8000/docs

## 当前状态

全栈初版已完成：登录鉴权、队伍与邀请码、英雄池、竞技征召 BP、AI 教练（当前为 Mock，可切换真实大模型）。

## 仓库

https://github.com/Gaoyypp/LOL_BP_AI_assistence
