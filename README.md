# Lab Agent · 智能实验室预约系统

面向实验室设备查询、预约管理与自然语言预约的 Web 应用，当前处于开发初期。

## 当前进度

| 模块 | 状态 | 当前实现 |
| --- | --- | --- |
| 后端基础 | 已有代码 | FastAPI 路由、SQLAlchemy 用户模型、MySQL 连接、Pydantic 请求与响应模型 |
| 登录接口 | 已有代码 | 按账号查询用户、bcrypt 密码校验、账号状态检查、签发 JWT |
| 前端页面 | 部分完成 | Vue 3、Element Plus、登录与注册表单、管理布局和页面路由 |
| 登录联调 | 待完成 | 当前登录按钮使用定时器模拟成功跳转，尚未调用后端登录接口 |
| 注册与鉴权 | 待完成 | 注册页面尚未提交请求，后端注册接口与登录态保护待补充 |
| 实验室与预约 | 待开发 | 实验室页面目前为空，尚无设备、时段或预约业务实现 |
| AI Agent | 待开发 | 尚未接入大模型、RAG、LangGraph 或工具调用 |

## 后续实现目标

- [ ] 接通前后端登录，完成注册、Token 保存及受保护接口访问。
- [ ] 建立实验室、设备、开放时段和预约记录的数据模型与管理接口。
- [ ] 实现空闲时段查询、预约提交、冲突校验和取消预约。
- [ ] 接入大模型 API，使用 LangGraph 管理预约对话和缺失信息追问。
- [ ] 使用 LangChain / ChromaDB 构建预约规则知识库，支持 RAG 问答。
- [ ] 将设备与时段查询、预约操作封装为工具，在用户确认后提交预约。
- [ ] 使用 SSE 展示流式回答，补充接口测试、演示截图与部署说明。

## 当前技术栈

Python · FastAPI · SQLAlchemy · MySQL · Pydantic · bcrypt · JWT · Vue 3 · Element Plus · Vite

LangGraph、LangChain、ChromaDB 和 SSE 属于后续计划，尚未集成。

## 目录

```text
backend/app/    后端接口、模型、配置与认证工具
frontend/src/   前端页面、布局、路由与样式
```

## 当前使用边界

前后端目前可分别开发和调试，尚未形成完整预约流程。测试后端登录需要先在本地数据库准备用户记录，密码字段须使用 bcrypt 哈希；当前不提供注册接口或预置账号。

## 本地启动

需要 MySQL 8、Python 3.12+，以及满足 `frontend/package.json` 中 engines 要求的 Node.js。

1. 在 MySQL 中创建一个空数据库，将数据库连接信息写入后端配置。
2. 配置并启动后端（macOS / Linux）：

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# 编辑 .env，填写自己的数据库连接和随机 JWT 密钥
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Windows 可使用 `.venv\Scripts\activate` 激活虚拟环境。后端启动时根据模型创建缺失的表；接口文档位于 `http://127.0.0.1:8000/docs`。

3. 在另一个终端启动前端：

```bash
cd frontend
npm ci
npm run dev
```

前端地址以 Vite 终端输出为准，通常为 `http://localhost:5173`。

## 配置与数据

仓库仅提供 `.env.example` 配置示例，不包含本地 `.env`、真实数据库数据、上传文件、依赖目录和构建产物。请在本地配置数据库密码和 JWT 密钥。

## 进度说明

以上进度根据 2026-12-08 的代码整理；“已实现”表示已有对应代码，不代表已完成全部联调、自动化测试或生产部署验证。后续目标尚未实现，具体技术选型可能随开发调整。
