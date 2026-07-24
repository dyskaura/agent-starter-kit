# Agent Starter Kit

一个面向 Python 新手的中文 AI Agent 学习型脚手架。它把 Python 基础、LangChain、工具调用、对话记忆和 FastAPI 服务放在同一个小项目里：既可以按教程逐步学习，也可以直接作为自己的 Agent 项目起点。

> 设计目标：像常见后台脚手架一样结构清晰、配置集中、模块可替换；但不过度封装，初学者可以顺着代码看懂每一步。

## 你能学到什么

- Python 项目的目录、虚拟环境、类型标注和异常处理
- FastAPI 路由、请求模型、依赖注入和自动 API 文档
- LangChain 的模型、Prompt、Tool、Agent 和 Memory
- 如何新增一个工具、一个 Agent、一个 API
- 如何通过测试保证修改没有破坏已有功能

## 功能

- `GET /api/v1/health`：健康检查
- `GET /api/v1/tools`：查看已注册工具
- `POST /api/v1/chat`：普通问答
- `POST /api/v1/agent/run`：让 Agent 自主选择计算器、当前时间等工具
- 按 `session_id` 保存短期对话上下文
- 未配置 API Key 时自动进入 Demo 模式，新手也能先跑通
- Swagger 在线调试：`http://127.0.0.1:8000/docs`

## 目录结构

```text
agent-starter-kit/
├─ app/
│  ├─ api/                 # HTTP 接口
│  ├─ core/                # 配置、日志
│  ├─ schemas/             # 请求/响应数据结构
│  ├─ services/            # Chat 与 Agent 业务逻辑
│  ├─ tools/               # Agent 可调用的工具
│  └─ main.py              # FastAPI 入口
├─ docs/                   # 中文学习教程
├─ examples/               # 从简单到完整的代码示例
├─ tests/                  # 自动化测试
├─ .env.example            # 环境变量模板
└─ pyproject.toml          # 依赖与工具配置
```

请求的流向：

```text
浏览器/客户端 → FastAPI 路由 → Service → LangChain Agent → 大模型
                                           └→ Tools
```

## 5 分钟启动

### 1. 准备环境

需要 Python 3.10 或更高版本。

```bash
python -m venv .venv
```

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS / Linux：

```bash
source .venv/bin/activate
```

### 2. 安装依赖

```bash
python -m pip install -U pip
pip install -e ".[dev]"
```

### 3. 配置

```bash
copy .env.example .env
```

macOS / Linux 使用 `cp .env.example .env`。

不填写 Key 也能启动，此时使用 Demo 模式。要连接 OpenAI 兼容接口，请编辑 `.env`：

```dotenv
OPENAI_API_KEY=你的密钥
OPENAI_MODEL=gpt-4.1-mini
OPENAI_BASE_URL=
```

`OPENAI_BASE_URL` 留空时使用 OpenAI 官方接口；使用其他兼容服务时再填写。

### 4. 启动

```bash
uvicorn app.main:app --reload
```

打开：

- 首页：<http://127.0.0.1:8000>
- Swagger 文档：<http://127.0.0.1:8000/docs>
- 健康检查：<http://127.0.0.1:8000/api/v1/health>

## 第一次调用

普通聊天：

```bash
curl -X POST http://127.0.0.1:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d "{\"message\":\"用一句话解释 Python 列表\",\"session_id\":\"demo\"}"
```

Agent 工具调用：

```bash
curl -X POST http://127.0.0.1:8000/api/v1/agent/run \
  -H "Content-Type: application/json" \
  -d "{\"message\":\"请计算 (12 + 8) * 3\",\"session_id\":\"demo\"}"
```

Demo 模式会识别简单算式和“时间”问题；配置模型后，Agent 会使用大模型自主决定是否调用工具。

## 学习路线

建议按顺序阅读：

1. [Python 项目基础](docs/01-python-basics.md)
2. [LangChain 核心概念](docs/02-langchain-basics.md)
3. [Agent 是怎样工作的](docs/03-agent-basics.md)
4. 运行 `examples/` 中的三个示例
5. 阅读 `app/api/routes.py`，沿调用链看到 `services/`
6. 仿照 `app/tools/builtin.py` 添加自己的工具

## 如何新增工具

下面是最小示例：

```python
from langchain_core.tools import tool


@tool
def word_count(text: str) -> int:
    """统计一段文本包含多少个字符。"""
    return len(text)
```

把它加入 `app/tools/registry.py` 的 `get_tools()` 返回列表，重启后即可在 `/api/v1/tools` 看到它。工具的 docstring 会告诉大模型“何时应该使用这个工具”，所以要写清楚。

## 配置说明

| 变量 | 默认值 | 作用 |
|---|---|---|
| `APP_NAME` | `Agent Starter Kit` | 应用名称 |
| `APP_ENV` | `dev` | 当前环境 |
| `OPENAI_API_KEY` | 空 | 模型服务密钥 |
| `OPENAI_MODEL` | `gpt-4.1-mini` | 模型名称 |
| `OPENAI_BASE_URL` | 空 | OpenAI 兼容接口地址 |
| `MEMORY_MAX_MESSAGES` | `12` | 每个会话保留的最大消息数 |

## 测试

```bash
pytest
```

代码检查：

```bash
ruff check .
```

## 常见问题

**为什么返回 `[Demo 模式]`？**  
没有读取到 `OPENAI_API_KEY`。先用 Demo 模式验证项目能运行，再配置真实模型。

**修改 `.env` 后没有生效？**  
重启服务，并确认文件名确实是 `.env`，不是 `.env.txt`。

**模型没有调用我的工具？**  
先确认工具已加入注册表，再把 docstring 写得具体，清楚描述适用场景、参数和返回值。

**这套代码可以直接用于生产吗？**  
它首先是教学脚手架。上线前还应加入数据库持久化、身份认证、限流、审计、监控和更严格的安全策略。

## 后续可扩展方向

- PostgreSQL / Redis 持久化会话
- 用户、角色、权限（RBAC）
- RAG 知识库和文件上传
- LangGraph 多 Agent 工作流
- Web 管理界面和运行轨迹可视化
- Docker、CI/CD 和云端部署

## 参与贡献

欢迎提交 Issue 或 Pull Request。请让示例保持短小、中文说明清楚，并为新增行为补充测试。

## License

[MIT](LICENSE)
