# 科普工坊 · scicomm-studio

本地命令行工具：给定一个科普选题，调用 [xAI Grok API](https://docs.x.ai)（OpenAI 兼容），一次产出三件可编辑交付物：

1. **编辑简报** — 受众、角度、需事实核对的表述、风险与主题出版挂钩点  
2. **附注释科普书单** — 书名 / 作者 / 入选理由 / 版本提示（并可导出 Excel）  
3. **短视频拍摄包** — 钩子、口播稿、花字、分镜表  

面向高校融媒体与主题出版编辑、科普图书策划，以及短视频科普创作者。  
**不是** xAI / Grok 官方产品界面；仅是开源本地工具。

English summary is below the Chinese section.

---

## 功能一览

| 能力 | 说明 |
|------|------|
| CLI | `scicomm new "量子纠缠"` |
| 导出 | Markdown、Excel（`.xlsx`，含「科普书单 / 编辑简报 / 短视频分镜」三表）、可选 JSON |
| 离线演示 | `--mock` 不访问网络，便于 CI 与试用 |
| 配置 | 仅通过环境变量 `XAI_API_KEY`（可选 `XAI_MODEL` / `XAI_BASE_URL`） |

无遥测、无账号体系、无强制联网（mock 模式）。

## 安装

需要 Python 3.11+。

```bash
cd scicomm-studio
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## API Key

1. 在 [console.x.ai](https://console.x.ai) 创建 API Key  
2. 复制 `.env.example` 为 `.env`，填入：

```bash
XAI_API_KEY=xai-...
```

或直接：

```bash
export XAI_API_KEY=xai-...
```

**切勿**把真实 key 提交进 Git。`.gitignore` 已忽略 `.env`。

### 模型

默认模型 id：`grok-4.7`（以 [xAI Models 文档](https://docs.x.ai/docs/models) 当前推荐为准）。

可用环境变量或参数覆盖：

```bash
export XAI_MODEL=grok-4.7
# 或
scicomm new "光合作用" --model grok-4.6
```

API 基址默认 `https://api.x.ai/v1`（`XAI_BASE_URL` 可改）。模型名会随 xAI 发布变更，上线前请再查一次官方文档。

## 用法

```bash
# 离线样例（无需 key）
scicomm new "量子纠缠" --mock -o out

# 真实调用 Grok
scicomm new "量子纠缠" -o out --audience "大学生与城市大众"

# 只出书单 + Excel
scicomm new "深蓝海洋塑料" --parts books -f xlsx -o out

# 短视频 45 秒包
scicomm new "日食" --parts video --duration 45 -o out
```

输出目录示例：`out/量子纠缠/package.md`、`package.xlsx`。

更多参数：`scicomm new --help`。

## 示例输出

仓库内 [`examples/quantum_entanglement/`](examples/quantum_entanglement/) 放了一份 **mock 模式**生成的样例（`package.md` / `package.xlsx`），用于展示结构，**不是**线上 API 实跑结果，书目中含一处刻意标注的占位条目以提醒人工核对。

## 开发与测试

```bash
pip install -e ".[dev]"
pytest
```

GitHub Actions（`.github/workflows/ci.yml`）会在 Python 3.11–3.13 上跑同一套测试。测试与 mock **不需要** `XAI_API_KEY`。

## 设计说明（给审稿 / Builder 申请）

- Prompt 按**科普编辑与主题出版**场景撰写：强制区分共识与争议、要求事实核对清单、书单要写「为何入选」与版本提示、分镜可直接交给拍摄。  
- 结构化输出用 Pydantic 校验，避免「一大段聊天记录」无法进工作流。  
- Excel 首表即「科普书单」，贴合编辑日常整理书单的习惯。  
- 默认走官方 `api.x.ai`，密钥只读环境变量。

## License

MIT © 2026 蔚 王

---

## English

**scicomm-studio** (*科普工坊*) is a local CLI that turns one science-communication topic into three editor-ready artifacts via the **xAI Grok API** (OpenAI-compatible `https://api.x.ai/v1`):

1. Editorial brief (audience, angles, claims to fact-check, risks)  
2. Annotated popular-science book list (exportable to Excel)  
3. Short-video package (hook, spoken script, on-screen text, shot list)

### Quick start

```bash
pip install -e ".[dev]"
cp .env.example .env   # set XAI_API_KEY
scicomm new "quantum entanglement" --mock -o out
```

Default model: **`grok-4.7`** — confirm current ids at https://docs.x.ai/docs/models  
Auth: **`XAI_API_KEY` only**. No telemetry. MIT licensed.

Sample mock output: `examples/quantum_entanglement/` (clearly labeled sample, not a live API run).
