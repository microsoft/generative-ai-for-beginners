# AGENTS.md

## 项目概述

此代码库包含一套全面的 21 课课程，教授生成式 AI 基础知识和应用开发。本课程面向初学者，涵盖从基本概念到构建可用于生产环境的应用的所有内容。

**关键技术:**
- Python 3.12+ (推荐使用 Python 3.14.11) 及其库： `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript，搭配 Node.js 及其库： `openai` (Azure OpenAI 和 Microsoft Foundry Models，均通过 `/openai/v1/` 终结点)
- beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 已于 2026-08-26 停用；请勿使用，改用 `openai` SDK 连接 Foundry `/openai/v1/` 终结点
- Azure OpenAI 服务、OpenAI API 和 Microsoft Foundry Models (GitHub Models 已于 2026 年 7 月底停用)
- 用于交互式学习的 Jupyter Notebooks
- 用于保持开发环境一致的 Dev Containers

**代码库结构:**
- 21 个编号的课程目录 (00-21) 其中包含 README、代码示例和作业
- 多种实现：Python、TypeScript，有时还包括 .NET 示例
- 包含 40 多种语言版本的翻译目录
- 通过以下文件集中管理配置： `.env` 文件 (使用 `.env.copy` 作为模板)

## 设置命令

### 初始代码库设置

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
对于有独立 requirements 文件的课程，请为其创建单独的环境。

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

代码库包含一个 `.devcontainer` 配置，可用于 GitHub Codespaces 或 VS Code Dev Containers：

1. 在 GitHub Codespaces 中打开代码库，或在安装了 Dev Containers 扩展的 VS Code 中打开
2. Dev Container 会自动执行以下操作：
   - 从以下位置安装 Python 依赖项： `requirements.txt`
   - 运行创建后脚本 (`.devcontainer/post-create.sh`)
   - 设置 Jupyter 内核

## 开发工作流

### 环境变量

所有需要 API 访问权限的课程都使用在以下位置定义的环境变量： `.env`:

- `OPENAI_API_KEY` - 用于 OpenAI API
- `OPENAI_IMAGE_MODEL` - 可选的 OpenAI 图像快照直接覆盖项 (默认值： `gpt-image-2.5-flare-2026-09-08`；生命周期门槛仍保持开放)
- `AZURE_OPENAI_API_KEY` - 用于 Microsoft Foundry 中的 Azure OpenAI (Azure OpenAI 服务现已成为 Microsoft Foundry 的一部分： https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI 终结点 URL (Foundry 资源终结点)
- `AZURE_OPENAI_DEPLOYMENT` - 文本模型部署名称 (课程候选项： `gpt-6-luna`，Azure 版本 `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - 嵌入模型部署名称 (课程默认值： `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - 第 09 课使用单独的图像部署；切勿使用文本部署
- `AZURE_OPENAI_API_VERSION` - API 版本 (默认值： `2024-10-21`)
- `HUGGING_FACE_API_KEY` - 用于 Hugging Face 模型
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry 资源基础 URL (例如 `https://<resource-name>.services.ai.azure.com`，不带 `/models` 后缀) 用于多提供程序模型目录；示例会附加 `/openai/v1/` 并使用 `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API 密钥 (取代已停用的 `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - 仅适用于独立的第 06 课 Python 配方示例： `key` (默认值) 或 `entra` 使用 Azure CLI 凭据。其他基于密钥的示例不会读取此开关。
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` 独立第 06 课配方和 `temperature` 中使用的部署，示例禁用了推理功能
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` 第 20 课中用于文档和查询嵌入的部署

### 模型约定 (重要)

- **分别审查弃用和停用情况.** 日期为 **2026-12-11** 的审查 **2027-06-11**. 针对目标进行审查。记录提供程序、托管路径、确切版本、部署类型、生命周期阶段和日期。标注为 GA 或缺少日期并不代表有支持保证。请参阅 [提供程序生命周期检查清单](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **文本迁移候选项为 `gpt-6-luna`**, 使用 Responses API。其经验证的 Azure GA 发布日期为 `2026-09-22` 加上常规的十二个月政策，得出政策推算的弃用界限为 `2027-09-22`；计划停用日期则另行标注为 `2028-03-11`。这为审查时段提供依据，但不代表实时实验已完成。不要仅凭版本字符串推断日期。嵌入版本 1 的停用日期并不能证明该版本在整个时段内都对新订阅开放。Direct OpenAI 有单独的生命周期。
- **采样支持因模型而异.** 第 04 课/第 06 课练习使用 `gpt-6-luna` 通过 Chat Completions，并使用 `reasoning_effort="none"`, `temperature`/`top_p` 和 `max_completion_tokens`。不要发送 `max_tokens` ，也不要假定其他推理模型接受这些设置。
- **确保较小的输出预算仍可用.** 令牌上限较低的简单文本练习会在 Responses 中禁用推理 (`reasoning={"effort": "none"}` 以用于 Responses)。对于需要推理的练习，预算时还要考虑推理令牌，而不仅是可见输出。返回函数结果时，请保留所有响应输出项。
- **保留受阻的学习目标.** 第 18 课的 SFT 练习以及第 20/和 21 课的 Mistral/和 Meta 生成在审查时段内仍受阻。推理支持或 RFT 不能替代 SFT；其他发布方也不能替代 Mistral/和 Meta 实验。第 20 课会重新生成所有文档/查询向量，并使用同一嵌入部署重建 FAISS 索引。
- **图像使用单独的部署和 API.** 第 09 课的候选 Python/TypeScript 迁移使用 `gpt-image-2.5-flare` 搭配 v1 Images API、中等质量和 PNG/base64 输出，不指定有日期的 API 版本，也不使用旧版 `response_format`。确切的生命周期和实时图像验证仍受阻；.NET 路径尚未验证。
- **Foundry Local 并非可直接替代的云终结点.** 经验证的 CLI 0.14.0 文本诊断使用 `/v1/chat/completions`而非云端 `/openai/v1/responses`。其预览版支持期限尚未明确。缓存的 Phi 文本响应不能验证嵌入、图像、托管代理、SFT、Mistral 或 Meta。切勿将 Azure 托管服务的停用日期套用于已下载的权重。
- **限制本地诊断的范围.** `19-slm/python/foundrylocal-chat.py` 可发现现有服务器的动态端口和缓存模型 ID，且不会启动服务器或下载模型。请使用本机主机，而不是 Codespace 或容器的环回接口。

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

### 运行 Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### 使用不同课程类型

- **"Learn"课程**: 重点关注 README.md 文档和概念
- **"Build"课程**: 包含可运行的 Python 和 TypeScript 代码示例
- 每节课都包含 README.md，其中介绍理论、代码讲解和视频内容链接

## 代码风格指南

### Python

- 使用 `python-dotenv` 管理环境变量
- 导入 `openai` 库以进行 API 交互
- 使用 `pylint` 进行代码检查 (某些示例包含 `# pylint: disable=all` 以简化操作)
- 遵循 PEP 8 命名约定
- 将 API 凭据存储在 `.env` 文件中，切勿将其写入代码

### TypeScript

- 使用 `dotenv` 包管理环境变量
- 为每个应用配置 TypeScript，配置位于 `tsconfig.json` 中
- 使用 `openai` 包处理 Azure OpenAI 和 Microsoft Foundry Models (将客户端指向 `/openai/v1/` 终结点)调用 `client.responses.create` 用于文本和函数调用示例，使用 `gpt-6-luna`；使用 `client.chat.completions.create` 处理特定提供程序的模型以及显式配置温度的演示
- 使用 `nodemon` 进行开发并启用自动重新加载
- 运行前先构建： `npm run build` 然后 `npm start`

### 通用约定

- 保持代码示例简单易懂
- 添加注释以解释关键概念
- 每节课的代码都应独立完整且可运行
- 使用一致的命名： `aoai-` Azure OpenAI 使用此前缀， `oai-` OpenAI API 使用此命名， `githubmodels-` Microsoft Foundry Models 使用此命名 (保留自 GitHub Models 时代的旧前缀)

## 文档指南

### Markdown 风格

- 使用描述性 Markdown 链接，链接文本放在方括号中，URL 放在圆括号中
- 相对链接必须以 `./` 或 `../`
- 所有指向 Microsoft 域的链接都必须包含跟踪 ID： `?WT.mc_id=academic-105485-koreyst`
- 指向生成的 `translations/` 目录的链接无需跟踪 ID；但目标文件必须确实存在
- URL 中不得使用特定国家/地区的区域设置 (避免使用 `/en-us/`)
- 将图像存储在 `./images` 文件夹中，并使用描述性名称
- 文件名使用英文字母、数字和连字符

### 翻译支持

- 代码库通过自动化 GitHub Actions 支持 40 多种语言
- 翻译存储在 `translations/` 目录中
- 请勿提交不完整的翻译
- 不接受机器翻译
- 翻译后的图像存储在 `translated_images/` 目录中

## 测试和验证

### 提交前检查

此代码库使用 GitHub Actions 进行验证。提交 PR 前：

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
   - 确认环境变量配置正确
   - 检查 API 密钥是否能与代码示例配合使用

3. <strong>代码示例</strong>:
   - 确保所有代码都能无错误运行
   - 在适用时同时使用 Azure OpenAI 和 OpenAI API 进行测试
   - 在支持的情况下，验证示例能否与 Microsoft Foundry Models 配合使用

### 自动化测试

从代码库根目录运行共享实用工具测试和科学示例回归检查：

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

科学检查会使用真实数值库运行 Notebook 代码，并使用合成的
提供程序响应。它们不会验证实时模型是否可用、凭据是否有效，或
服务行为。请将实时提供程序检查分开进行，且切勿提交相关机密。
模型请求测试使用真实的 Python OpenAI SDK 和模拟 HTTP 传输；
它们验证的是请求序列化和响应处理，而非托管推理。

## 拉取请求指南

### 提交前

1. 在适用时，分别使用 Python 和 TypeScript 测试代码更改
2. 运行 Markdown 验证 (会在 PR 上自动触发)
3. 确保所有 Microsoft URL 均包含跟踪 ID
4. 检查相对链接是否有效
5. 确认图像引用正确

### PR 标题格式

- 使用描述性标题： `[Lesson 06] Fix Python example typo` 或 `Update README for lesson 08`
- 在适用时引用问题编号： `Fixes #123`

### PR 描述

- 说明更改内容及原因
- 链接到相关问题
- 对于代码更改，说明测试过哪些示例
- 对于翻译 PR，请提供完整翻译所需的全部文件

### 贡献要求

- 签署 Microsoft CLA (首次提交 PR 时自动完成)
- 进行更改前，先将代码库复刻到自己的帐户
- 每个逻辑更改提交一个 PR (不要将无关的修复合并在一起)
- 尽可能让 PR 聚焦且规模较小

## 常见工作流

### 添加新的代码示例

1. 转到相应的课程目录
2. 在以下位置创建示例： `python/` 或 `typescript/` 子目录
3. 遵循命名约定： `{provider}-{example-name}.{py|ts|js}`
4. 使用实际 API 凭据进行测试
5. 在课程 README 中记录任何新的环境变量

### 更新文档

1. 编辑课程目录中的 README.md
2. 遵循 Markdown 指南 (跟踪 ID、相对链接)
3. 翻译更新由 GitHub Actions 处理 (不要手动编辑)
4. 测试所有链接是否有效

### 使用 Dev Containers

1. 代码库包含 `.devcontainer/devcontainer.json`
2. 创建后脚本会自动安装 Python 依赖项
3. 已预先配置 Python 和 Jupyter 扩展
4. 环境基于 `mcr.microsoft.com/devcontainers/universal:2.13`，并由 Python 功能选择 Python 3.14.11

## 部署和发布

这是一个学习代码库——没有部署流程。本课程通过以下方式使用：

1. **GitHub 代码库**: 直接访问代码和文档
2. **GitHub Codespaces**: 预配置环境的即时开发环境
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
- 运行 `npm install` 在特定应用目录中
- 检查 Node.js 版本是否兼容
- 清除 `node_modules` 并在需要时重新安装

**API 身份验证错误**:
- 确认 `.env` 文件存在且包含正确的值
- 检查 API 密钥是否有效且未过期
- 确保端点 URL 与所在区域相符

<strong>缺少环境变量</strong>:
- 复制 `.env.copy` 到 `.env`
- 填写当前课程所需的所有值
- 更新后重新启动应用程序 `.env`

## 其他资源

- [课程设置指南](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [贡献指南](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [行为准则](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [安全政策](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [高级代码示例合集](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## 项目专属说明

- 这是一个 <strong>教育性代码库</strong> 专注于学习，而非生产代码
- 示例有意保持简单，重点在于讲解概念
- 在代码质量与教学清晰度之间取得平衡
- 每节课程均可独立完成
- 该代码库支持多个 API 提供商：Azure OpenAI、OpenAI、Microsoft Foundry Models，以及 Foundry Local 和 Ollama 等离线提供商
- 内容提供多种语言，并采用自动化翻译工作流
- Discord 上有活跃的社区，可解答问题并提供支持

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->