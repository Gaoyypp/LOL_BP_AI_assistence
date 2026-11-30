# AGENTS_CONTEXT — 项目上下文大纲（换 Agent 必读）

> 本文件是项目的"交接手册"。任何新接手的 AI Agent 必须先完整阅读本文件，再阅读 `docs/requirements/需求分析_v1.0.md`。每次关键决策或阶段变化后，负责的 Agent 必须同步更新本文件。

最后更新：2026-11-30
当前文档版本：v1.7

---

## 1. 项目一句话定位

一个部署在负责人个人电脑上的英雄联盟 BP Web 应用：教练和队员登录后，队员维护个人英雄池，AI 基于英雄池分析队员风格，并在 BP 房间中辅助教练完成 Ban/Pick 决策。

## 2. 当前阶段

- 阶段：已上线腾讯云，公网可访问，全栈初版 + 真实 AI 验证通过，云端三容器运行中
- 已交付：需求分析 v1.1、架构设计 v1.0、本上下文文件、FastAPI 后端 + Vue3 前端 + Compose（db/backend/frontend 三容器）
- 公网访问：http://106.53.127.43 （腾讯云轻量，0元试用1个月，到期需续费或迁移）；后端 Swagger http://106.53.127.43:8000/docs
- 本地环境仍保留：本机 http://localhost（局域网 http://10.132.179.112）
- 下一步：按 backlog 迭代新功能；试用到期前决定续费或迁移
- 公网验证结论：前端首页、注册/登录/JWT、DDragon 同步（173）、建队/邀请码/入队/位置、英雄池（亚索5/劫3）、真实 DeepSeek 风格分析与 BP Ban 建议均通过；模型信息不足时如实说明不臆造

## 3. 已确认的关键决策（不可擅自更改，变更需负责人同意）

| 编号 | 决策项 | 结论 |
|---|---|---|
| D1 | 后端 | Python 3 + FastAPI |
| D2 | 前端 | Vue 3 |
| D3 | 数据库 | PostgreSQL |
| D4 | 角色 | 教练 + 队员双角色，均登录 |
| D5 | AI | 先做模型适配层，厂商可切换，密钥不入库 |
| D6 | 部署 | 初版仅本机/局域网，外网方案后续再定 |
| D7 | 版本管理 | 全量文件分类存放，每个版本提交并推送 GitHub |
| D8 | 英雄数据源 | Data Dragon 官方静态资源 + 自建中文映射表 |
| D9 | 熟练度 | 1–5 分整数评级 |
| D10 | BP 模式 | 竞技征召，每队轮流，共 5 Ban/5 Pick |
| D11 | 选人范围 | 不强制英雄池；池外仅作依附式建议，池内主列表始终可选，详见需求 F5.4 |
| D12 | 入队方式 | 邀请码 |

## 4. 负责人的工作规则（必须遵守）

1. **不臆想**：不清楚的需求必须向负责人确认，禁止自行假设后直接开发；未确认项在文档中显式标注"待确认"。
2. **先文档后代码**：需求 → 架构 → 编码，每个阶段有对应文档。
3. **文件必须分类**：按 `docs / backend / frontend / deploy / scripts` 归类，禁止在根目录堆放杂散文件。
4. **每个版本都要提交并推送 GitHub**，提交信息写清改动内容。
5. 密钥、API Key、数据库密码等通过环境变量/本地配置管理，禁止提交到仓库。
6. 负责人偏好：回复简洁、正式，少语气词；关键结论前置。

## 5. 仓库信息

- 远程仓库：https://github.com/Gaoyypp/LOL_BP_AI_assistence
- 初始状态：空仓库（由本项目完成首次提交）
- 本地工作目录（当前 Windows 环境）：`C:\Users\Administrator\Doubao\chats\2026-11-30\new-chat`
- Git 全局身份：xx <2147222526@qq.com>
- 推送认证：已解决，Windows 凭据管理器中已有有效凭据，首次推送成功（2026-11-30）
- 分支策略：v1.0 阶段直接使用 `main` 分支；后续如需协作再引入开发分支与规范

## 6. 目录结构与用途

```
├── AGENTS_CONTEXT.md        # 本文件：项目上下文与交接手册
├── README.md                # 项目说明与快速开始
├── docs/
│   ├── requirements/        # 需求文档（需求分析_v1.0.md）
│   └── architecture/        # 架构设计文档（待产出）
├── backend/                 # FastAPI 后端工程（待创建）
├── frontend/                # Vue3 前端工程（待创建）
├── deploy/                  # 部署、运维、内网穿透相关（待产出）
└── scripts/                 # 工具脚本（待产出）
```

## 7. 本地环境信息（Windows）

| 项 | 版本/说明 |
|---|---|
| 操作系统 | Windows，Shell 为 PowerShell 7（pwsh），Bash 不可用 |
| Git | 2.53 |
| Node.js | v22.23.2 |
| Python | 3.13.18 |
| Java | 21（本项目默认不用，仅环境中存在） |
| Docker | 已安装：Docker 29.6.2 + Compose v5.3.1；Docker Desktop 需保持运行 |
| PostgreSQL | 不原生安装，使用 Docker 容器 postgres:16-alpine，数据卷 pgdata，容器名 loll_bp_db |
| 镜像加速 | Docker Hub 直连不通，已在 C:\Users\Administrator\.docker\daemon.json 配置 registry-mirrors（daocloud/1ms/xuanyuan/rat.dev），加速器失效时需更换 |
| 后端容器 | 容器名 loll_bp_backend，宿主机 8000 端口，Swagger 文档 http://localhost:8000/docs |
| 前端容器 | 容器名 loll_bp_frontend，Nginx alpine，宿主机 80 端口，反代 /api → backend:8000 |
| 防火墙 | 已添加入站规则「LOL BP Web 80」放行 TCP 80，局域网可访问 |
| 局域网 IP | 以太网 10.132.179.112（其余为 WSL/VMware 虚拟网卡），IP 变化时访问地址需同步更新 |
| 大模型 | 已接入 DeepSeek：LLM_PROVIDER=openai_compatible，LLM_BASE_URL=https://api.deepseek.com/v1，LLM_MODEL=deepseek-chat；真实 Key 仅存于 deploy/.env（不入库），切换厂商只改 .env 无需改代码 |

### 腾讯云生产环境（已上线）

| 项 | 值 |
|---|---|
| 公网 IP | 106.53.127.43（轻量应用服务器，0元试用1个月，广州，Ubuntu 26.04） |
| 规格 | 2核 / 1.9G 内存 / 自带 2G swap / 39G 盘 |
| 部署路径 | /home/ubuntu/lol-bp（代码经 SCP 上传解压，该目录非 git 仓库；.env 位于 deploy/，权限 600） |
| 登录用户 | ubuntu（sudo 组，sudo 需密码）；root 密码登录被拒 |
| Docker | apt 装 docker.io 29.1.3 + docker-compose-v2 2.40.3（腾讯内网 apt 源），开机自启 |
| 镜像加速 | /etc/docker/daemon.json：mirror.ccs.tencentyun.com + daocloud/1ms/xuanyuan |
| 容器 | loll_bp_db(healthy)/loll_bp_backend/loll_bp_frontend，端口 5432/8000/80 |
| 安全组 | 控制台轻量防火墙放行 22、80（8000 也可按需放行，当前外部可访问 Swagger） |

关键代码变更：后端 Dockerfile 的 pip install 增加 `-i https://mirrors.aliyun.com/pypi/simple/`（官方 PyPI 在云国际出口无连接、超时重试，换源后构建约 1 分钟完成）；前端 Dockerfile 已用 npmmirror 无需改。

待优化：前端 Dockerfile 用 node:20，依赖 @vueuse/core 15 声明要求 node>=22（仅警告，构建运行正常），后续可升级为 node:22-alpine；npm install 耗时较长，可考虑锁 package-lock 或换 pnpm。

DDragon 关键坑（已修复）：中文包字段语义与英文相反，`name` 是称号（疾风剑豪）、`title` 才是英雄本名（亚索）；同步代码 name_cn 取 zh_CN 的 title。
待优化：MockLLMProvider 关键词判断较粗，仅作为离线/无 Key 回退使用，真实场景已由 DeepSeek 接管。

注意：PowerShell 中使用 `Test-Path`、`$env:变量名`；多命令用 `;` 或 `&&`，不要套用 Linux Bash 语法。

## 8. 待确认问题（摘要，完整版见需求文档第 8 节）

- Q1–Q5、Q11 已闭环（结论见 D8–D12 及需求文档第 8 节）
- Q6 回退/计时：初版不做，后续迭代
- Q7 克制来源：初版依赖模型知识，结构化克制表后续
- Q8 胜负录入初版不做；队员 BP 默认仅查看
- Q9 多队/兼任：初版不支持
- Q10 大模型厂商与 Key：已闭环，选用 DeepSeek（deepseek-chat），Key 走 .env 环境变量不入库
- Q12 后续功能：负责人持续补充，backlog 见需求文档第 9 节
- Q13 云服务器选型与部署：已闭环，腾讯云轻量 0 元试用，已上线，详情见上方「腾讯云生产环境」

### 云服务器选型与部署记录（2026-11-30，已完成）

负责人决定走云服务器部署、只用约半个月，且已用过阿里云 0 元试用；腾讯云、华为云为新用户。最终选腾讯云轻量 0 元试用 1 个月（广州/Ubuntu），华为云 Flexus 作为备选。部署中解决官方 PyPI 国际出口无连接问题（后端 Dockerfile 换阿里 pip 源）。长期若需续费：阿里云 ECS 学生机 99 元/年续费同价、腾讯云轻量学生机、2核4G 加钱档可选。

注意：试用到期实例停止、数据稍后销毁，到期前需备份数据库（pg_dump/卷导出）或决定续费。

## 9. 交接指引（给下一个 Agent）

1. 先读本文件，再读 `docs/requirements/需求分析_v1.0.md`，两份文档冲突时以更新日期较新的为准，并提醒负责人。
2. 检查 Git 状态：`git status`、`git log --oneline -10`，确认本地与远程是否同步。
3. 不要重复创建已存在的目录或文件；动手前先用 `git status` 和目录列举确认现状。
4. 任何"待确认"项闭环后，同步更新需求文档、本文件，并在 Git 提交信息中注明。
5. 每完成一个可交付阶段：更新文档 → git commit → git push，三步缺一不可。

## 10. 变更记录

| 日期 | 变更 |
|---|---|
| 2026-11-30 | 创建文件，记录需求分析阶段的全部决策与现状 |
| 2026-11-30 | 升级 v1.1：新增 D8–D12，更新待确认清单与推送认证状态，同步需求分析 v1.1 |
| 2026-11-30 | 确定 PostgreSQL 走 Docker 方案；产出架构设计 v1.0（库表/API/AI 适配层/Compose 部署）；补充 Docker 环境信息 |
| 2026-11-30 | 升级 v1.2：完成 FastAPI 后端全部初版功能并通过冒烟测试；配置 Docker 镜像加速器；修复 DDragon 中文 name/title 取反问题 |
| 2026-11-30 | 升级 v1.3：完成 Vue3 前端与 Nginx 容器，添加防火墙规则，全栈初版局域网可访问 |
| 2026-11-30 | 升级 v1.4：接入 DeepSeek 真实大模型，风格/Ban/Pick/阵容四类调用验证通过，补充 .env.example 配置示例 |
| 2026-11-30 | 升级 v1.5：完成云服务器性价比调研，新增 Q13；负责人明确只用约半个月，改为首推阿里云新用户 0 元 ECS 试用（约 15 天），次选 9.9 元/月学生轻量，待确认新用户身份 |
| 2026-11-30 | 升级 v1.6：确认负责人用过阿里云 0 元、腾讯云华为云为新用户，最终选定腾讯云轻量 0 元试用 1 个月（广州/Ubuntu），待负责人领取后 SSH 部署 |
| 2026-11-30 | 升级 v1.7：完成腾讯云上线，后端 Dockerfile 换阿里 pip 源，公网全链路与真实 DeepSeek 调用验证通过 |
