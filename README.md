# AI Design Copilot

AI 电商海报设计助手 — **生成 → 智能分层编辑 → 设计师可微调导出（PNG/JPG/分层 PSD）**。

## 技术栈

- **前端** `web/`：Next.js 14 (App Router) + TypeScript + TailwindCSS + shadcn/ui + Konva.js
- **后端** `api/`：FastAPI + Python 3.11 + SQLAlchemy + Celery + Redis
- **数据 / 认证 / 存储**：Supabase（Auth + Postgres + Storage），文件层抽象，可迁移阿里 OSS
- **AI 模型**：阿里通义万相 wanx-v2（DashScope），通过 `ImageProvider` 抽象层可切换豆包/即梦
- **图像处理**：PaddleOCR（文字识别）、rembg（主体分割）、psd-tools（PSD 导出）

## 快速开始

```bash
# 1. 复制环境变量
cp .env.example .env
# 填写 DASHSCOPE_API_KEY / SUPABASE_URL / SUPABASE_ANON_KEY / SUPABASE_SERVICE_KEY

# 2. 一键启动（Postgres + Redis + api + web）
docker compose up -d

# 3. 或分别开发
cd api && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8000
cd web && pnpm install && pnpm dev
```

- Web: http://localhost:3000
- API: http://localhost:8000/docs

## 目录结构

```
ai-design-copilot/
├── web/         Next.js 前端
├── api/         FastAPI 后端
├── docker-compose.yml
├── .env.example
└── docs/        PRD、API 文档
```

## 里程碑

| 周 | 交付 |
|---|---|
| W1 | 仓库 + Supabase Auth + 项目 CRUD |
| W2 | 上传 + AI Brief + wanx 文生图，4 张初稿 |
| W3 | OCR + rembg 智能分层 → layers_json |
| W4 | Konva 编辑器 + 文字层 + 图层面板 |
| W5 | AI 局部重绘 + 版本历史 |
| W6 | PSD/PNG/JPG 导出 + 部署 |

详见 [`docs/PRD.md`](docs/PRD.md)。
