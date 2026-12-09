# 增强功能与改进路线图

本文档基于全面的代码审查和对行业最佳实践的分析，概述了针对 Generative AI for Beginners 课程的建议增强与改进措施。

## 执行摘要

我们已从安全性、代码质量和教育效果等方面对代码库进行了分析。本文档提供了针对即时修复、近期改进和未来增强功能的建议。

---

## 1. 安全增强 (优先级：严重)

### 1.1 即时修复 (已完成)

| 问题 | 受影响的文件 | 状态 |
|-------|----------------|--------|
| 硬编码的 SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | 已修复 |
| 缺少环境变量验证 | 多个 JS/TS 文件 | 已修复 |
| 不安全的函数调用 | `11-integrating-with-function-calling/js-githubmodels/app.js` | 已修复 |
| 文件句柄泄漏 | `08-building-search-applications/scripts/` | 已修复 |
| 缺少请求超时设置 | `09-building-image-applications/python/` | 已修复 |

### 1.2 建议增加的安全功能

1. <strong>速率限制示例</strong>
   - 添加示例代码，展示如何为 API 调用实现速率限制
   - 演示指数退避模式

2. **API 密钥轮换**
   - 添加有关 API 密钥轮换最佳实践的文档
   - 包含使用 Azure Key Vault 或类似服务的示例

3. <strong>内容安全集成</strong>
   - 添加使用 Azure Content Safety API 的示例
   - 演示输入/和输出审核模式

---

## 2. 代码质量改进

### 2.1 已添加的配置文件

| 文件 | 用途 |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScript lint 规则 |
| `.prettierrc` | 代码格式规范 |
| `pyproject.toml` | Python 工具配置 (Black、Ruff、mypy) |

### 2.2 已创建的共享实用工具

新增 `shared/python/` 模块，包含：
- `env_utils.py` - 环境变量处理
- `input_validation.py` - 输入验证和清理
- `api_utils.py` - 安全的 API 请求封装

### 2.3 建议的代码改进

1. <strong>类型提示覆盖率</strong>
   - 为所有 Python 文件添加类型提示
   - 在所有 TS 项目中启用严格 TypeScript 模式

2. <strong>文档规范</strong>
   - 为所有 Python 函数添加文档字符串
   - 为所有 JavaScript 函数添加 JSDoc 注释/TypeScript 函数

3. <strong>测试框架</strong>
   - 添加 pytest 配置和示例测试 _(已完成：pytest 配置位于 `pyproject.toml`；共享实用工具的示例测试位于 [`tests/`](../../../tests) 并在 CI 中运行)_
   - 为 JavaScript 添加 Jest 配置/TypeScript

---

## 3. 教学内容增强

### 3.1 新课程主题

1. **AI 应用中的安全** (建议作为第 22 课)
   - 提示注入攻击与防御
   - API 密钥管理
   - 内容审核
   - 速率限制和滥用防护

2. <strong>生产环境部署</strong> (建议作为第 23 课)
   - 使用 Docker 容器化
   - CI/CD 管道
   - 监控和日志记录
   - 成本管理

3. **高级 RAG 技术** (建议作为第 24 课)
   - 混合搜索 (关键词 + 语义)
   - 重排序策略
   - 多模态 RAG
   - 评估指标

### 3.2 现有课程改进

| 课程 | 建议的改进 |
|--------|------------------------|
| 06 - 文本生成 | 添加流式响应示例 |
| 07 - 聊天应用 | 添加对话记忆模式 |
| 08 - 搜索应用 | 添加向量数据库比较 |
| 09 - 图像生成 | 添加图像编辑/和变体示例 |
| 11 - 函数调用 | 添加并行函数调用 |
| 15 - RAG | 添加分块策略比较 |
| 17 - AI 智能体 | 添加多智能体编排 |

---

## 4. API 现代化

### 4.1 已弃用的 API 模式 (迁移已完成)

所有 Python 和 TypeScript <strong>聊天</strong> 示例均已从 Chat Completions API 迁移到 **Responses API** (`client.responses.create(...)` → `response.output_text`).

| 旧模式 | 新模式 | 状态 |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (聊天) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | 已完成 |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | 已完成 |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` 包 `client.responses.create()` → `response.output_text` | 已完成 |
| `df.append()` (pandas) | `pd.concat()` | 已完成 |

> **注意:** Beta 版 `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) 已于 2026-08-26 停用。Microsoft Foundry Models 示例现在使用 `openai` SDK 连接 Foundry `/openai/v1/` 端点： `client.responses.create()` 适用于 OpenAI 模型，例如 `gpt-5-mini`，以及 `client.chat.completions.create()` 适用于非 OpenAI 模型 (例如 Llama) 以及 `temperature` 演示。 `AzureOpenAI()` 在仍然有效的情况下有意保留 (嵌入和图像生成).

### 4.2 建议演示的新 API 功能

1. <strong>结构化输出</strong> (OpenAI)
   - JSON 模式
   - 使用严格架构进行函数调用

2. <strong>视觉功能</strong>
   - 使用 GPT-4o 分析图像 (视觉)
   - 多模态提示

3. **Responses API 内置工具** (取代旧版 Assistants API)
   - 代码解释器
   - 文件搜索
   - 网络搜索和自定义工具

---

## 5. 基础设施改进

### 5.1 CI/CD 增强

已在 [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml)中实现：Python lint/和格式化 (Ruff + Black) 已在 <strong>强制执行</strong> 维护中的 `shared/` 实用工具模块上运行 <strong>建议性检查</strong> 覆盖课程其余部分，并对 JavaScript/TypeScript 执行建议性的 ESLint 检查。示例基线如下：

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 安全扫描

已在 [`.github/workflows/security.yml`](../../../.github/workflows/security.yml)中实现：使用 CodeQL 分析 Python 和 JavaScript/TypeScript (在推送、拉取请求和每周计划触发时运行) 并在拉取请求中进行依赖项审查。示例基线如下：

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. 开发者体验改进

### 6.1 DevContainer 增强

已在 [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) 和 [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh)中实现：容器现在预装 Pylance、Black 格式化工具、Ruff、ESLint、Prettier 和 Copilot 扩展，启用保存时格式化，并连接到仓库的 Black/和 Prettier 配置，同时安装开发工具 (`ruff`, `black`, `mypy`, `pytest`) 以便 [代码质量工作流](../../../.github/workflows/code-quality.yml) 可在本地复现。 `mcr.microsoft.com/devcontainers/universal` 基础映像已包含 Python 和 Node，因此无需额外功能。示例基线如下：

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 交互式 Playground

考虑添加：
- 预填 API 密钥的 Jupyter 笔记本 (通过环境变量)
- Gradio/面向视觉学习者的 Streamlit 演示
- 用于知识评估的交互式测验

---

## 7. 多语言支持

### 7.1 当前语言覆盖情况

| 技术 | 覆盖的课程 | 状态 |
|------------|-----------------|--------|
| Python | 全部 | 完整 |
| TypeScript | 06-09, 11 | 部分 |
| JavaScript | 06-08, 11 | 部分 |
| .NET/C# | 部分 | 部分 |

### 7.2 建议新增的语言

1. **Go** - AI 中不断发展的/ML 工具
2. **Rust** - 对性能要求较高的应用
3. **Java/Kotlin** - 企业级应用

---

## 8. 性能优化

### 8.1 代码级优化

1. **异步/Await 模式**
   - 添加用于批处理的异步示例
   - 演示并发 API 调用

2. <strong>缓存策略</strong>
   - 添加嵌入缓存示例
   - 演示响应缓存模式

3. **Token 优化**
   - 添加 tiktoken 用法示例
   - 演示提示压缩技术

### 8.2 成本优化示例

添加以下方面的示例：
- 根据任务复杂度选择模型
- 通过提示工程提高 Token 使用效率
- 用于批量操作的批处理

---

## 9. 无障碍与国际化

### 9.1 当前翻译状态

所有翻译均已 <strong>完成</strong> 并由 [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst)自动生成。该工具会生成 50 多种语言版本的课程，并使其与英文源内容保持同步。翻译内容位于 `translations/` 本地化图片位于 `translated_images/`；所有可用语言的完整列表已发布在仓库 README 顶部。

| 方面 | 状态 |
|--------|--------|
| 翻译覆盖范围 | 完整 — 50 多种语言，涵盖所有课程 |
| 翻译方式 | 通过以下工具自动完成： [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| 与英文源内容保持同步 | 是 — 自动重新生成 |

### 9.2 无障碍改进

1. 为所有图像添加替代文本
2. 确保代码示例具有恰当的语法高亮
3. 为所有视频内容添加视频文字稿
4. 确保颜色对比度符合 WCAG 指南

---

## 10. 实施优先级

### 阶段 1：立即 (第 1–2 周)
- [x] 修复严重安全问题
- [x] 添加代码质量配置
- [x] 创建共享实用工具
- [x] 编写安全指南

### 阶段 2：短期 (第 3–4 周)
- [x] 更新已弃用的 API 模式 (Chat Completions → Responses API，Python + TypeScript)
- [ ] 为所有 Python 文件添加类型提示 (已在维护中的 `shared/` 模块中完成；课程示例保持简洁)
- [x] 添加 CI/代码质量 CD 工作流
- [x] 创建安全扫描工作流

### 阶段 3：中期 (第 2–3 个月)
- [ ] 添加新的安全课程
- [ ] 添加生产环境部署课程
- [x] 改进 DevContainer 设置
- [ ] 添加交互式演示

### 阶段 4：长期 (第 4 个月及以后)
- [ ] 添加高级 RAG 课程
- [ ] 扩大语言覆盖范围
- [ ] 添加全面的测试套件
- [ ] 创建认证计划

---

## 结论

本路线图为改进 Generative AI for Beginners 课程提供了结构化方案。通过解决安全问题、实现 API 现代化并添加教学内容，本课程将更好地帮助学生为真实世界的 AI 应用开发做好准备。

如有疑问或希望贡献内容，请在 GitHub 仓库中提交 issue。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->