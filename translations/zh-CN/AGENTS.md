# AGENTS.md

## 项目概览

此仓库包含一套全面的 21 课课程，讲授生成式 AI 基础知识和应用开发。课程面向初学者，涵盖从基本概念到构建生产就绪应用的全部内容。

**关键技术:**
- Python 3.12+ (推荐使用 Python 3.14.11) 以及以下库： `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript，搭配 Node.js 和以下库： `openai` (Azure OpenAI 和 Microsoft Foundry Models，两者均通过 `/openai/v1/` 终结点)
- 测试版 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 已于 2026-08-26 停用；请勿使用它——请改用 `openai` 针对 Foundry 的 SDK `/openai/v1/` 终结点
- Azure OpenAI Service、OpenAI API 和 Microsoft Foundry Models (GitHub Models 已于 2026 年 7 月底停用)
- 用于交互式学习的 Jupyter Notebooks
- 用于保持开发环境一致的 Dev Containers

**仓库结构:**
- 21 个编号课程目录 (00-21) 包含 README、代码示例和作业
- 多种实现：Python、TypeScript，有时也提供 .NET 示例
- 翻译目录包含 40 多种语言版本
- 通过 `.env` 文件集中配置 (使用 `.env.copy` 作为模板)

## 设置命令

### 仓库初始设置

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python 环境设置

新建环境时请使用 Python 3.14.11。最低支持版本为 Python 3.12。
为课程创建单独的环境，并为其配置独立的 requirements 文件。

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/TypeScript 设置

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container 设置 (推荐)

仓库包含适用于 GitHub Codespaces 或 VS Code Dev Containers 的 `.devcontainer` 配置：

1. 在 GitHub Codespaces 或安装了 Dev Containers 扩展的 VS Code 中打开仓库
2. Dev Container 将自动：
   - 从以下文件安装 Python 依赖： `requirements.txt`
   - 运行创建后脚本 (`.devcontainer/post-create.sh`)
   - 设置 Jupyter 内核

## 开发工作流

### 环境变量

所有需要 API 访问的课程均使用以下文件中定义的环境变量： `.env`:

- `OPENAI_API_KEY` - 适用于 OpenAI API
- `AZURE_OPENAI_API_KEY` - 适用于 Microsoft Foundry 中的 Azure OpenAI (Azure OpenAI Service 现已成为 Microsoft Foundry 的一部分： https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI 终结点 URL (Foundry 资源终结点)
- `AZURE_OPENAI_DEPLOYMENT` - 聊天补全模型部署名称 (课程默认值： `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - 嵌入模型部署名称 (课程默认值： `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API 版本 (默认值： `2024-10-21`)
- `HUGGING_FACE_API_KEY` - 适用于 Hugging Face 模型
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry 资源基本 URL (例如 `https://<resource-name>.services.ai.azure.com`，不带 `/models` 后缀) 适用于多提供商模型目录；示例会附加 `/openai/v1/` 并使用 `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API 密钥 (替代已弃用的 `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - 非推理模型 (例如 `Llama-3.3-70B-Instruct`) 由以下内容使用 `temperature` 示例，因为推理模型不支持采样控制项

### 模型约定 (重要)

- **默认聊天模型为 `gpt-5-mini`** — 这是目前未弃用的 <strong>推理</strong> 模型。截至 2026 年，较旧的支持温度参数的“mini”模型 (`gpt-4o-mini`, `gpt-4.1-mini`) 正 <em>逐步弃用</em>, 因此课程统一采用 GPT-5 系列。
- **推理模型不接受 `temperature` 和 `top_p`**, ，并使用 `max_output_tokens` (Responses API) / `max_completion_tokens` (聊天补全) 而不是 `max_tokens`。请 <strong>勿</strong> 在调用以下接口的示例中添加 `temperature`/`top_p`/`max_tokens` ： `gpt-5-mini`.
- **为了演示 `temperature`**, ，示例使用 **Llama** 模型 (`Llama-3.3-70B-Instruct`) ，通过 Microsoft Foundry Models 终结点访问 (`AZURE_INFERENCE_CHAT_MODEL`)。应使用提示工程和推理控制来引导推理模型，而不是使用采样参数。
- **微调 (第 18 课)** 保留 `gpt-4.1-mini`：GPT-5 仅支持强化微调 (RFT)，不支持该课展示的监督微调 (SFT) 。
- 第 20 课 (Mistral) 和第 21 课 (Meta) 保留 `temperature`/`max_tokens` ，因为它们面向 Mistral/Llama 模型，这些模型支持上述参数。

### 运行 Python 示例

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### 运行 TypeScript 示例

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### 运行 Jupyter Notebook

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### 处理不同类型的课程

- **"学习”课程**: 重点介绍 README.md 文档和概念
- **"构建”课程**: 包含可运行的 Python 和 TypeScript 代码示例
- 每节课都有一个 README.md，包含理论、代码讲解和视频内容链接

## 代码风格指南

### Python

- 使用 `python-dotenv` 管理环境变量
- 导入 `openai` 库以与 API 交互
- 使用 `pylint` 进行代码检查 (为简化起见，部分示例包含 `# pylint: disable=all` 配置)
- 遵循 PEP 8 命名约定
- 将 API 凭据存储在 `.env` 文件中，切勿写入代码

### TypeScript

- 使用 `dotenv` 包来管理环境变量
- 在 `tsconfig.json` 为每个应用配置 TypeScript
- 使用 `openai` 包同时用于 Azure OpenAI 和 Microsoft Foundry Models (将客户端指向该 `/openai/v1/` 终结点)。调用 `client.responses.create` 用于 OpenAI 模型，例如 `gpt-5-mini`；对于非 OpenAI 模型，使用 `client.chat.completions.create` 用于 (例如 Llama、Mistral) 以及用于这些 `temperature` 演示
- 使用 `nodemon` 进行开发并启用自动重新加载
- 运行前先构建： `npm run build` 然后 `npm start`

### 通用约定

- 保持代码示例简单且具有教学性
- 添加注释解释关键概念
- 每节课的代码都应独立完整且可运行
- 使用一致的命名： `aoai-` 前缀用于 Azure OpenAI， `oai-` 用于 OpenAI API， `githubmodels-` 用于 Microsoft Foundry Models (保留自 GitHub Models 时代的旧前缀)

## 文档指南

### Markdown 风格

- 使用描述性 Markdown 链接，链接文本放在方括号中，URL 放在圆括号中
- 相对链接必须以 `./` 或 `../`
- 所有指向 Microsoft 域名的链接都必须包含跟踪 ID： `?WT.mc_id=academic-105485-koreyst`
- 指向生成的 `translations/` 目录的链接无需跟踪 ID；其目标文件仍必须存在
- URL 中不要使用特定国家/地区的区域设置 (避免 `/en-us/`)
- 图像存储在 `./images` 文件夹中，并使用描述性名称
- 文件名中使用英文字母、数字和连字符

### 翻译支持

- 仓库通过自动化 GitHub Actions 支持 40 多种语言
- 翻译内容存储在 `translations/` 目录中
- 请勿提交不完整的翻译
- 不接受机器翻译
- 翻译后的图片存储在 `translated_images/` 目录中

## 测试与验证

### 提交前检查

此仓库使用 GitHub Actions 进行验证。提交 PR 前：

1. **检查 Markdown 链接**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. <strong>手动测试</strong>:
   - 测试 Python 示例：激活 venv 并运行脚本
   - 测试 TypeScript 示例： `npm install`, `npm run build`, `npm start`
   - 验证环境变量配置正确
   - 检查 API 密钥能否与代码示例配合使用

3. <strong>代码示例</strong>:
   - 确保所有代码运行无误
   - 适用时，分别使用 Azure OpenAI 和 OpenAI API 进行测试
   - 在支持的情况下，验证示例可与 Microsoft Foundry Models 配合使用

### 自动化测试

从仓库根目录运行共享实用工具测试和科学示例回归检查：

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

科学检查会使用真实数值库和模拟的
提供方响应来运行笔记本代码。它们不会验证实时模型的可用性、凭据或
服务行为。请将实时提供方检查分开进行，绝不要提交相关机密信息。

## 拉取请求指南

### 提交前

1. 适用时，分别测试 Python 和 TypeScript 中的代码更改
2. 运行 Markdown 验证 (PR 会自动触发)
3. 确保所有 Microsoft URL 都包含跟踪 ID
4. 检查相对链接是否有效
5. 验证图片引用是否正确

### PR 标题格式

- 使用描述性标题： `[Lesson 06] Fix Python example typo` 或 `Update README for lesson 08`
- 适用时引用议题编号： `Fixes #123`

### PR 描述

- 说明更改了什么以及原因
- 链接到相关议题
- 对于代码更改，说明测试了哪些示例
- 对于翻译 PR，包含完整翻译所需的所有文件

### 贡献要求

- 签署 Microsoft CLA (首次提交 PR 时自动触发)
- 更改前将仓库复刻到自己的账户
- 每项逻辑更改提交一个 PR (不要合并无关的修复)
- 尽可能保持 PR 范围集中、规模较小

## 常见工作流

### 添加新的代码示例

1. 进入相应的课程目录
2. 在 `python/` 或 `typescript/` 子目录中创建示例
3. 遵循命名约定： `{provider}-{example-name}.{py|ts|js}`
4. 使用实际 API 凭据进行测试
5. 在课程 README 中记录所有新增环境变量

### 更新文档

1. 编辑课程目录中的 README.md
2. 遵循 Markdown 指南 (跟踪 ID、相对链接)
3. 翻译更新由 GitHub Actions 处理 (请勿手动编辑)
4. 测试所有链接是否有效

### 使用 Dev Container

1. 仓库包含 `.devcontainer/devcontainer.json`
2. 创建后脚本会自动安装 Python 依赖项
3. 已预配置 Python 和 Jupyter 扩展
4. 环境基于 `mcr.microsoft.com/devcontainers/universal:2.13`，并通过 Python 功能选择了 Python 3.14.11

## 部署与发布

这是一个学习仓库，没有部署流程。课程通过以下方式使用：

1. **GitHub 仓库**: 直接访问代码和文档
2. **GitHub Codespaces**: 即时获得预先配置的开发环境
3. **Microsoft Learn**: 内容可能会同步到官方学习平台
4. **docsify**: 基于 Markdown 构建的文档网站 (参见 `docsifytopdf.js` 和 `package.json`)

### 构建文档网站

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## 故障排除

### 常见问题

**Python 导入错误**:
- 确保已激活虚拟环境
- 运行 `pip install -r requirements.txt`
- 检查 Python 版本是否为 3.12 或更高版本 (推荐使用 3.14.11)

**TypeScript 构建错误**:
- 运行 `npm install` ，请在对应的应用目录中执行
- 检查 Node.js 版本是否兼容
- 清除 `node_modules` 并在必要时重新安装

**API 身份验证错误**:
- 验证 `.env` 文件存在且值正确
- 检查 API 密钥是否有效且未过期
- 确保终结点 URL 与所在区域相符

<strong>缺少环境变量</strong>:
- 将 `.env.copy` 复制到 `.env`
- 填写当前课程所需的所有值
- 更新后重启应用： `.env`

## 其他资源

- [课程设置指南](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [贡献指南](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [行为准则](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [安全政策](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord 社区](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [高级代码示例集](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## 项目特定说明

- 这是一个 <strong>教育仓库</strong> ，侧重学习，而非生产代码
- 示例有意保持简单，重点用于教授概念
- 代码质量与教学清晰度兼顾
- 每节课都独立完整，可以单独完成
- 仓库支持多个 API 提供商：Azure OpenAI、OpenAI、Microsoft Foundry Models，以及 Foundry Local 和 Ollama 等离线提供商
- 内容支持多种语言，并采用自动化翻译工作流
- 活跃的 Discord 社区可提供答疑和支持

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->