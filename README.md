# AI Bid Document Generator (SaaS)

企业级 `AI标书自动编制系统`，支持从招标文件解析到标书导出的完整链路。

## 1. 核心能力

- 招标文件解析（PDF/DOC/DOCX）
- 评分点提取与结构化 JSON 输出
- AI 自动目录生成（支持编辑和排序）
- 按章节自动编写/重写 + 手工编辑 + 版本管理
- RAG 知识库（pgvector）
- 风险检测（评分覆盖、缺项、合规风险）
- 自动排版（封面、目录、章节）
- 导出 DOCX/PDF
- 支持模型：OpenAI / Claude / DeepSeek / Ollama 本地模型

## 2. 技术栈

### 前端
- Next.js 14 + React + TypeScript
- TailwindCSS
- Shadcn 风格组件
- React Query + Axios

### 后端
- Python + FastAPI
- SQLAlchemy + PostgreSQL
- Redis + Celery
- MinIO (S3)
- LangChain + LLM Gateway
- python-docx + pandoc

## 3. 项目结构

```text
ai-bid-saas/
  frontend/
  backend/
  docker-compose.yml
  .env.example
```

## 4. 快速启动

1) 复制环境变量

```bash
cp .env.example .env
```

2) 启动

```bash
docker compose up --build
```

3) 访问

- 前端: `http://localhost:3000`
- 后端: `http://localhost:8000/docs`
- MinIO Console: `http://localhost:9001`

## 5. 关键 API

- `POST /api/auth/register`
- `POST /api/auth/login`
- `POST /api/project/create`
- `GET /api/project/list`
- `POST /api/tender/parse`
- `POST /api/outline/generate`
- `POST /api/section/generate`
- `POST /api/section/generate_all`
- `GET /api/risk/analyze/{project_id}`
- `POST /api/document/export`

## 6. AI 生成流程

1. 上传招标文件
2. AI 解析招标文件
3. 生成评分点和结构化需求
4. 生成标书目录
5. 逐章节生成标书
6. 风险检测
7. 自动排版
8. 导出 DOCX / PDF

## 7. 本地模型 (Ollama)

在 `.env` 中配置：

```env
LLM_DEFAULT_PROVIDER=ollama
LLM_DEFAULT_MODEL=qwen2.5:14b
OLLAMA_BASE_URL=http://host.docker.internal:11434
```

在前端页面 `AI生成控制页` 中可直接选择 `Ollama（本地部署）`。

## 8. Prompt 模板系统

后端内置 3 套模板：
- 技术方案
- 实施方案
- 服务方案

管理员可通过 Prompt API 动态维护模板。

## 9. 生产建议

- 使用 Alembic 管理数据库迁移
- 补充对象存储下载签名 URL
- 接入审计日志与操作留痕
- 将文档导出与大模型生成任务改为异步队列
- 增加团队协作（成员邀请、项目共享）
