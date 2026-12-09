# 更新日志

本文档记录了 Generative AI for Beginners 课程中所有值得注意的更改。

格式基于 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)。由于这是一个
学习课程，而非带版本号的软件包，因此条目按日期分组。

## [2026-12-04] — 刷新第 17 课：智能体开发

### 变更

- 将 Microsoft Agent Framework 设为第 17 课的主要框架，取代旧版
  执行器和研究项目教程，改为介绍 Foundry Models、托管智能体
  生命周期、工具权限、可观测性以及教育初创企业工作流。
- 新增固定使用 Python 3.11+ 的示例，以及使用 Entra ID、类型化工具
  和持久化会话的 .NET 对应示例；更新了通用设置指南和图像替代文本。
- 标记了需要通过工作流重新生成的机器翻译和图像元数据；
  已翻译文件保持不变。

## [2026-11-03] — 迁移离开已停用的 Azure AI Inference SDK

### 变更

- 测试版 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 已于
  [2026-08-26 停用](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  第 04、06、07、08、11 和 21 课中的 Microsoft Foundry Models 示例 (`githubmodels-*` 以及
  `js-githubmodels`) 现在使用稳定版 `openai` SDK，调用 Foundry `/openai/v1/` 终结点：
  `client.responses.create()` 用于 `gpt-5-mini`，以及 `client.chat.completions.create()` 用于
  Llama `temperature` 演示和第 21 课的 Llama 模型。第 11 课的 JS 工具调用示例现在使用
  Responses API `function_call` / `function_call_output` 项目。
- `AZURE_INFERENCE_ENDPOINT` 现在是 Foundry 资源的基本 URL
  (`https://<resource-name>.services.ai.azure.com`，不再需要 `/models` 后缀)；示例会追加 `/openai/v1/`.
- 移除了 `azure-ai-inference` 和 `requirements.txt`, `pyproject.toml`，以及开发容器
  环境中的内容，并从根目录和 `@azure-rest/ai-inference` / `@azure/core-auth` 文件中移除。将 Python
  `js-githubmodels` `package.json` 最低版本 `openai` 提高到 `>=1.66.0` (Responses API).

## [2026-07-16] — 内容验证 + 第 09 课图像资源

### 变更

- **第 10 课 (低代码 AI 应用):** 更新了两个已停用的 `docs.microsoft.com/powerapps/...` Dataverse
  链接，改为当前有效且经过 `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (验证的链接).
- **第 17 课 (AI 智能体):** 更新了过时的模型示例 (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) 以及 Agent Framework 示例中的占位部署名称
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **根目录 `README.md`:** 补上了缺失的 `?WT.mc_id=academic-105485-koreyst` 跟踪 ID，添加到
  *Microsoft for Startups* 链接中。
- **第 09 课的图像资源** 使用该 `gpt-image` 模型重新生成： `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`，并且
  `images/startup.png` (编辑示例中的前后对比图由真实/调用生成，使用了生成的遮罩
  `client.images.edit` 调用).

### 已验证

- 审查了第 01、03、05、12、14 和 16 课的 README——均为最新版本 (Microsoft Foundry 的正确命名
  和链接)；无需更改。
- 对仓库中的全部 41 个 Markdown 文件运行了完整验证 (不包括翻译文件) 检查
  已弃用的文档路径、 `/en-us/` Microsoft 区域设置、过时的产品/模型名称、缺失的跟踪
  ID 和失效的相对链接/及图像。只有一处 *Microsoft for Startups* 跟踪 ID 缺失问题
  需要处理；其他所有标记均确认为误报 (自动生成的翻译链接、
  注释掉的占位内容以及第三方 `/en/` 结构性 URL).

## [2026-07-15] — 第 09 课 (图像应用) 改写为 GPT Image 模型

### 变更

- **重写了第 09 课“构建图像生成应用"** ，围绕当前的 **`gpt-image`**
  模型系列 (默认模型 **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` 也已正式发布（GA）)，并替换了
  旧版 DALL·E 2/和 3 的内容。主要更正如下：
  - `gpt-image` 模型会以 **base64 (`b64_json`)**, 而非 URL 的形式返回图像。已更新所有示例，改为使用
    `base64.b64decode(...)` 而不是下载 `url` 的方式，并使用 `requests`.
  - 将图像 API 版本升级到 `2025-04-01-preview`.
  - 删除了杜撰的“temperature”部分 (图像模型不接受 `temperature`) 以及
    仅适用于 DALL·E 2 的图像 <strong>变体</strong> 内容，并改为介绍 <strong>图像编辑</strong> (遮罩/和图像修复) 部分。
  - 已更新 `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`、两本
    作业笔记本 (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)以及 .NET `.dib` 笔记本。

### 已移除

- 删除了过时的 `python/aoai-app-variation.py` 和 `python/oai-app-variation.py` 示例
  (`images.create_variation` 仅适用于 DALL·E 2，且不受 `gpt-image`).
- 支持删除了与已移除的 temperature 对比部分相关的 4 个孤立图像资源
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- 移除了不必要的 `requests` 依赖项，该依赖项原先存在于本课的 Python 示例和 requirements 文件中。

### 已验证

- 已对已部署的 `aoai-app.py` 模型进行端到端测试 `gpt-image-1.5` 并确认 base64
  解码/保存流程可生成 PNG。已确认笔记本是有效的 JSON。

## [2026-07-14] — 默认模型更新 + 推理模型指南

### 变更

- **默认聊天模型 `gpt-4o-mini` → `gpt-5-mini`** 已在课程中所有可运行的示例、
  文档和配置中更新。此次更新由模型生命周期状态变化推动：在 Microsoft Foundry 上，
  `gpt-4o-mini` (将于 2026-10-01 停用) ，整个 `gpt-4.1` 系列 (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`将于 2026-10-14 停用) 均处于 <strong>弃用中</strong>, ；而 **GPT-5 系列
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) 已正式发布（GA）** (将于 2027-02-06 停用)。更新内容包括：
  - `.env.copy`, `00-course-setup/03-providers.md` (推荐的部署和 `az cognitiveservices`
    部署命令)，以及第 04、06、07 和 15 课的 README。
  - 第 06 课的 Python 示例 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) 和第 08 课的脚本。
  - TypeScript / 第 06、07 和 11 课的 JavaScript 示例，以及 `.dib` 第 06 和 07 课的 .NET 笔记本。
    第 06 和 07 课。
  - 第 04、06、07 和 11 课的作业笔记本 (代码单元)以及 `shared/python/api_utils.py`
    文档字符串示例。
- **推理模型参数指南 (新模型).** `gpt-5-mini` 是一种 <em>推理</em> 模型：它 <strong>不</strong>
  支持 `temperature`/`top_p`，并且使用 `max_completion_tokens` (聊天补全) /
  `max_output_tokens` (Responses API) 而非 `max_tokens`。因此：
  - 移除了 `temperature`/`top_p`/`max_tokens` 在默认使用 `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`的示例中，以及第 15 课 RAG README 中的相关内容).
  - 新增了 **"推理模型不使用 `temperature`"** 说明，添加到第 06 课，解释
    推理模型通过以下方式进行引导： **提示工程 + 推理控制** 而非
    采样参数；同时说明 `temperature`/`top_p` 在非推理模型中仍然有效
    (GPT-4.x、Mistral、Llama、Phi 和开放模型).
- **`gpt-5-mini` 未用于微调教程 (第 18 课).** GPT-5 仅支持
  强化微调 (RFT)；第 18 课的监督微调 (SFT) 演示仍保留
  `gpt-4.1-mini`，它支持 SFT/和 DPO。
- **温度演示使用 Llama 模型.** 为了演示 `temperature` (哪些推理模型
  不接受)，通过 Foundry Models 终结点使用了一个 `Llama-3.3-70B-Instruct` 模型。新增了一个
  `AZURE_INFERENCE_CHAT_MODEL` 变量，用于 `.env.copy`；第 04 课的/06 `githubmodels` 笔记本和
  示例读取该变量 `06` `js-githubmodels` 读取它 (并回退到 `Llama-3.3-70B-Instruct`) ，同时保留它们的
  `temperature`/`top_p`/`max_tokens` 演示。
- **JS / 和 .NET 示例已更新为 GPT-5.** 从 GPT-5 示例中移除了 `temperature`/`top_p`/`max_tokens` 相关内容
  示例 (`06` `recipe-app` TypeScript、 `06` `.dib` .NET——这也提高了 `MaxOutputTokenCount`
  以避免推理输出被截断)。 `06` `js-githubmodels` 示例现在使用 Llama，以保留其
  温度演示。 `.dib` 说明指出， `Azure.AI.Inference` + Llama 模型是用于
  演示 `Temperature` 的方式（.NET）。
- 保留了 `gpt-4o-mini` / `gpt-5-mini` 仍然准确的内容： `tiktoken` 令牌编码
  参考资料、模型目录可用性列表以及第 02 课的语音模型 (`gpt-4o-transcribe`).
- 第 20 课中的 (Mistral) 和第 21 课中的 (Meta) 示例保留了 `temperature`/`max_tokens` 这些参数，因为它们面向
  Mistral/和 Llama 模型，这些模型支持这些参数。

## [2026-07-06] — 内容现代化更新

全面更新课程内容，确保其符合 2026 年的现状：采用现代 API、当前的产品名称和
模型名称，更新提供商指南，并加入新的开发者体验工具。

### 新增

- **Microsoft Agent Framework** 部分，位于第 `17-ai-agents` 课，涵盖单智能体聊天、
  工具、/函数调用、Azure OpenAI、 (Microsoft Foundry) 配置以及多智能体
  工作流编排 (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** 被记录为离线 / 设备端提供商 (与 Ollama 并列) 于
  `00-course-setup/03-providers.md` 和第 `19-slm`.
- <strong>课中</strong>:
  - `.github/workflows/code-quality.yml` — 使用 Ruff + Black (强制执行维护中的 `shared/`
    模块，课程其余部分则作为建议项)；还增加了建议性 ESLint 检查和 pytest 任务。
  - `.github/workflows/security.yml` — CodeQL 分析 (Python + JavaScript/和 TypeScript) 以及
    拉取请求中的依赖项审查。
- <strong>测试套件</strong> 使用 `tests/` — 41 个 pytest 测试，覆盖共享实用工具模块。
- **Azure OpenAI → Responses API 迁移技能** 在
  `.github/skills/azure-openai-to-responses/` 中使用，用于指导 API 迁移。

### 变更

- **Chat Completions API → Responses API** 已在所有 Python 和 TypeScript 聊天示例中完成迁移
  (`client.responses.create(...)` → `response.output_text`)，包括第 04、06、07、11 课，
  第 15 和 18 课，以及相应的 README。
- **GitHub Models → Microsoft Foundry Models** 贯穿正文、链接和示例。GitHub Models
  将于 2026 年 7 月底停止服务；示例现已指向 Microsoft Foundry 模型目录，并使用
  这些 `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` 环境变量。
- **`.env.copy`, `AGENTS.md`，以及提供程序文档** 已更新，以反映 Azure OpenAI 现已成为
  Microsoft Foundry 的一部分，且默认 API 版本已提升至 `2024-10-21`.
- **TypeScript 示例** (第 06、07、08、11 课) 已从已弃用的 `@azure/openai`
  beta SDK 迁移到 `openai` 包 (聊天应用使用 Responses API；搜索应用使用该
  embeddings 客户端).
- **.NET 笔记本** (`dotnet/*.dib`) 统一采用 `Azure.AI.OpenAI` **2.1.0**: 第 06 和 07 课
  使用 `ChatClient` API，第 08 课使用 `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)，而
  第 09 课使用 `ImageClient` (`GenerateImage`) 基于 `gpt-image-1`，取代旧版
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` 来自 `1.0.0-beta.9`.
- <strong>产品名称现代化</strong>: "“Azure AI Studio” / “Azure AI Foundry”→ **Microsoft Foundry**
  (第 14、16、17 课) 以及“Bing”→ **Microsoft Copilot** (第 12 课)，其中这些名称指的是
  当前产品。
- **DevContainer** (`.devcontainer/`) 现已预装 Pylance、Black、Ruff、ESLint、Prettier 和 Copilot
  扩展，启用保存时格式化，并安装 `ruff`, `black`, `mypy`，并 `pytest` 使 CI
  检查可在本地复现。
- <strong>图像生成</strong> (第 09 课) 推荐使用 `gpt-image-1` 用于 Azure (Azure 目录已下架
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** 已更新，以反映已完成的工作 (API 迁移、CI、
  DevContainer、测试) 以及当前事实 (翻译由
  Azure Co-op Translator 自动生成；Assistants API 已被 Responses API 取代).

### 已修复

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` 现在会返回一个
  空字符串，而不是在输入仅包含空白字符时抛出“过短”错误 (与该
  `None` 情况)一致。新的测试套件已发现并覆盖此问题。
- **第 09 课的图像示例** ——修复了实际错误： `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  以及一个遮蔽了该 `openai` 模块的变量。
- **第 15 课的 RAG 笔记本** ——修复了客户端设置，将已移除的 `DataFrame.append`
  替换为 `pd.concat`，并更新了旧版 SDK 的用法。
- 已弃用的 / 已停用的模型名称 (`gpt-3.5-turbo`, `gpt-35-turbo`) 替换为 `gpt-4o-mini`
  在仍在使用的示例中；第 18 课中的历史微调输出则予以保留并添加注释
  而非重写。

### 已弃用 / 说明

- **Microsoft Foundry Models 示例** 使用该 `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) ——这些 `githubmodels-*` 和 `js-githubmodels` 示例以及第 19、20 课
  以及第 21 课——仍使用 Model Inference API，该 API 不 <strong>不</strong> 支持 Responses API。它们
  有意继续使用该 SDK。
- `AzureOpenAI()` 在仍适用的情况下有意保留 (嵌入和图像生成),
  因为这些工作流不属于 Responses API 迁移范围。
- `text-embedding-ada-002` 如果预计算的嵌入索引依赖这些引用，则会予以保留。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->