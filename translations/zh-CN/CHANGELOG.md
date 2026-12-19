# 变更日志

本文件记录了 Generative AI for Beginners 课程的所有重要变更。

格式基于 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)。由于这是一个
学习课程，而非采用版本管理的软件包，因此条目按日期分组。

## [2026-12-04] — 刷新第 17 课：智能体开发

### 变更

- 将 Microsoft Agent Framework 设为第 17 课的主要框架，取代旧版
  执行器和研究项目教程，改用 Foundry Models、受管理的智能体
  生命周期、工具权限、可观测性以及教育初创公司的工作流。
- 新增固定使用 Python 3.11+ 的示例，以及使用 Entra ID、类型化工具
  和持久化会话的 .NET 对应版本；更新了通用设置指南和图片替代文本。
- 已标记生成的翻译和图片元数据，以便重新运行工作流；
  翻译后的文件保持不变。

## [2026-11-03] — 迁移离开已停用的 Azure AI Inference SDK

### 变更

- 测试版 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 已于
  [2026-08-26 停用](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  第 04、06、07、08、11 和 21 课中的 Microsoft Foundry Models 示例 (`githubmodels-*` 以及
  `js-githubmodels`) 现在使用稳定版 `openai` SDK 连接 Foundry `/openai/v1/` 终结点：
  `client.responses.create()` 用于 `gpt-5-mini`，以及 `client.chat.completions.create()` 用于
  Llama `temperature` 演示和第 21 课的 Llama 模型。第 11 课的 JS 工具调用示例现在使用
  Responses API `function_call` / `function_call_output` 项目。
- `AZURE_INFERENCE_ENDPOINT` 现在是 Foundry 资源的基本 URL
  (`https://<resource-name>.services.ai.azure.com`，不再需要 `/models` 后缀)；示例会附加 `/openai/v1/`.
- 已从 `azure-ai-inference` 中移除 `requirements.txt`, `pyproject.toml`，并从开发容器
  环境和 `@azure-rest/ai-inference` / `@azure/core-auth` 根目录及
  `js-githubmodels` `package.json` 文件中移除。将 Python `openai` 最低版本提高到 `>=1.66.0` (Responses API).

## [2026-07-16] — 内容验证 + 第 09 课图片资源

### 变更

- **第 10 课 (低代码 AI 应用):** 更新了两个已停用的 `docs.microsoft.com/powerapps/...` Dataverse
  链接，改为当前有效的 `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (已验证可访问的).
- **第 17 课 (AI 智能体):** 更新了一个过时的模型示例 (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) 以及 Agent Framework 示例中的占位部署名称
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **根目录 `README.md`:** 补上了缺失的 `?WT.mc_id=academic-105485-koreyst` 跟踪 ID，用于
  *Microsoft for Startups* 链接。
- **第 09 课图片资源** 已使用 `gpt-image` 模型重新生成： `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`以及
  `images/startup.png` (编辑示例中的前后对比图由真实/调用生成，并使用生成的蒙版
  `client.images.edit` 完成).

### 已验证

- 审核了第 01、03、05、12、14 和 16 课的 README——均为最新版本 (Microsoft Foundry 名称和链接均正确
  且链接)；无需更改。
- 对仓库内全部 41 个 Markdown 文件进行了完整验证 (不包括翻译文件) 检查了
  已弃用的文档路径、 `/en-us/` Microsoft 区域设置、过时的产品/模型名称、缺失的跟踪
  ID 和失效的相对链接/以及图片。唯一需要处理的是 *Microsoft for Startups* 跟踪 ID 缺失问题
  ；其他所有标记都确认为误报 (包括自动生成的翻译链接、
  注释掉的占位内容以及第三方 `/en/` 结构性 URL).

## [2026-07-15] — 第 09 课 (图像应用) 针对 GPT Image 模型的重写

### 变更

- **重写了第 09 课“构建图像生成应用”"** ，使其围绕当前的 **`gpt-image`**
  模型系列 (默认模型 **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` 也已正式发布)，并替换了
  旧版 DALL·E 2/和 3 的内容。主要修正：
  - `gpt-image` 模型会以 **base64 (`b64_json`)**, 格式返回图像，而非 URL。所有示例均已更新为使用
    `base64.b64decode(...)` 而不是下载 `url` 并使用 `requests`.
  - 将图像 API 版本升级到 `2025-04-01-preview`.
  - 删除了虚构的“temperature”部分 (图像模型不接受此参数 `temperature`) 并将
    仅适用于 DALL·E 2 的图像 <strong>变体</strong> 内容替换为 <strong>图像编辑</strong> (蒙版/图像修复) 部分。
  - 已更新 `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`，包括
    作业笔记本 (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)以及 .NET `.dib` 笔记本。

### 已移除

- 删除了过时的 `python/aoai-app-variation.py` 和 `python/oai-app-variation.py` 示例
  (`images.create_variation` 仅适用于 DALL·E 2，且不受 `gpt-image`).
- 删除了 4 个与已移除的温度比较部分相关的孤立图片资源
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- 移除了不必要的 `requests` 依赖项，并从本课的 Python 示例和 requirements 中删除。

### 已验证

- 已针对已部署的 `aoai-app.py` 模型进行了端到端测试，并确认 base64 `gpt-image-1.5` 解码
  和保存流程可以生成 PNG。已确认笔记本是有效的 JSON。/。

## [2026-07-14] — 默认模型更新 + 推理模型指南

### 变更

- **默认聊天模型 `gpt-4o-mini` → `gpt-5-mini`** 已在课程中所有可运行示例中更新，
  并更新了文档和配置。此次更新是根据模型生命周期状态作出的：在 Microsoft Foundry 上，
  `gpt-4o-mini` (将于 2026-10-01 停用) 整个 `gpt-4.1` 系列 (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`将于 2026-10-14 停用) ；而 <strong>正在弃用</strong>, ， **GPT-5 系列
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) 已正式发布** (将于 2027-02-06 停用)。已更新：
  - `.env.copy`, `00-course-setup/03-providers.md` (建议使用的部署名称和 `az cognitiveservices`
    部署命令)，以及第 04、06、07 和 15 课的 README。
  - 第 06 课中的 Python 示例 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) 以及第 08 课的脚本。
  - TypeScript / 第 06、07 和 11 课中的 JavaScript 示例，以及 `.dib` .NET 笔记本
    （第 06 和 07 课）。
  - 第 04、06、07 和 11 课中的作业笔记本 (代码单元)，以及 `shared/python/api_utils.py`
    文档字符串示例。
- **推理模型参数指南 (新).** `gpt-5-mini` 是一种 <em>推理</em> 模型；它 <strong>不</strong>
  支持 `temperature`/`top_p`，而是使用 `max_completion_tokens` (聊天补全) /
  `max_output_tokens` (Responses API) 取代 `max_tokens`。相应地：
  - 已从示例中移除 `temperature`/`top_p`/`max_tokens` ，这些示例现在默认使用 `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`以及第 15 课 RAG README).
  - 新增了 **"推理模型不使用 `temperature`"** 说明，加入第 06 课，解释
    推理模型通过以下方式进行引导： **提示工程 + 推理控制** 而非
    采样参数；同时 `temperature`/`top_p` 在非推理模型上仍然有效
    (GPT-4.x、Mistral、Llama、Phi 和开放模型).
- **`gpt-5-mini` 未用于微调教程 (第 18 课).** GPT-5 仅支持
  强化微调 (RFT)；第 18 课中的监督微调 (SFT) 教程仍使用
  `gpt-4.1-mini`，它支持 SFT/和 DPO。
- **温度演示使用 Llama 模型.** 为了继续讲解 `temperature` (推理模型
  不接受)的内容，使用 Foundry Models 终结点调用 `Llama-3.3-70B-Instruct` 模型。新增了一个
  `AZURE_INFERENCE_CHAT_MODEL` 变量，用于 `.env.copy`；第 04 课的/06 `githubmodels` 笔记本和
  示例会读取该变量， `06` `js-githubmodels` 如果未设置则回退到 (，并保留其 `Llama-3.3-70B-Instruct`) 演示。
  `temperature`/`top_p`/`max_tokens` 。
- **JS / 已更新 .NET 示例以使用 GPT-5.** 已从 GPT-5 示例中移除 `temperature`/`top_p`/`max_tokens` ；
  示例 (`06` `recipe-app` TypeScript、 `06` `.dib` .NET——同时将 `MaxOutputTokenCount`
  调高，避免推理输出被截断)。 `06` `js-githubmodels` 示例现在使用 Llama，以保留其
  温度演示。 `.dib` 说明了 `Azure.AI.Inference` + Llama 模型是如何在 .NET 中
  演示 `Temperature` 的。
- 保留 `gpt-4o-mini` / `gpt-5-mini` 仍然准确的内容： `tiktoken` 令牌编码
  参考资料、模型目录中的可用性列表，以及第 02 课的语音模型 (`gpt-4o-transcribe`).
- 第 20 课的 (Mistral) 和第 21 课的 (Meta) 示例继续使用 `temperature`/`max_tokens` ，因为它们针对的是
  Mistral/和 Llama 模型，这些模型支持这些参数。

## [2026-07-06] — 内容现代化更新

全面更新内容，确保课程适用于 2026 年：采用现代 API、当前的产品名称和
模型名称，更新提供商指南，并加入新的开发者体验工具。

### 新增

- **Microsoft Agent Framework** 部分，位于第 `17-ai-agents` 课，涵盖单聊天智能体、
  工具、/函数调用、Azure OpenAI (和 Microsoft Foundry) 配置，以及多智能体
  工作流编排 (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** 作为离线 / 设备端提供商 (进行说明，与 Ollama 并列) 于
  `00-course-setup/03-providers.md` 课和第 `19-slm`.
- <strong>持续集成工作流</strong>:
  - `.github/workflows/code-quality.yml` —— Ruff + Black (已对维护中的 `shared/`
    模块强制执行，在课程其余部分作为建议)此外还加入了建议性 ESLint 检查和 pytest 任务。
  - `.github/workflows/security.yml` —— CodeQL 分析 (Python + JavaScript/TypeScript) 以及
    拉取请求中的依赖项审查。
- <strong>测试套件</strong> 使用 `tests/` —— 41 个 pytest 测试，用于覆盖共享实用程序模块。
- **Azure OpenAI → Responses API 迁移技能** 位于
  `.github/skills/azure-openai-to-responses/` ，用于指导 API 迁移。

### 变更

- **Chat Completions API → Responses API** 已应用于所有 Python 和 TypeScript 聊天示例
  (`client.responses.create(...)` → `response.output_text`)，包括第 04、06、07、11 课，
  以及第 15 和 18 课及其 README。
- **GitHub Models → Microsoft Foundry Models** 贯穿正文、链接和示例。GitHub Models
  将于 2026 年 7 月底停用；示例现已指向 Microsoft Foundry 模型目录，并使用
  以下 `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` 环境变量。
- **`.env.copy`, `AGENTS.md`以及提供商文档** 已更新，以反映 Azure OpenAI 现已成为 Microsoft Foundry 的一部分
  ，并将默认 API 版本升级至 `2024-10-21`.
- **TypeScript 示例** (第 06、07、08、11 课) 已从已弃用的 `@azure/openai`
  beta SDK 迁移至 `openai` 包 (聊天应用使用 Responses API；搜索应用使用
  embeddings 客户端).
- **.NET 笔记本** (`dotnet/*.dib`) 已统一使用 `Azure.AI.OpenAI` **2.1.0**: 第 06 和 07 课
  使用 `ChatClient` API，第 08 课使用 `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)，而
  第 09 课使用 `ImageClient` (`GenerateImage`) 并搭配 `gpt-image-1`，取代旧版
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` 来自 `1.0.0-beta.9`.
- <strong>产品名称现代化</strong>: "Azure AI Studio / 「Azure AI Foundry」→ **Microsoft Foundry**
  (第 14、16、17 课) 和「Bing」→ **Microsoft Copilot** (第 12 课)，这些名称指的是
  当前产品。
- **DevContainer** (`.devcontainer/`) 现已包含 Pylance、Black、Ruff、ESLint、Prettier 和 Copilot
  扩展，启用了保存时格式化，并安装了 `ruff`, `black`, `mypy`，且 `pytest` 因此 CI
  检查可以在本地复现。
- <strong>图像生成</strong> (第 09 课) 建议 `gpt-image-1` 用于 Azure 的 (Azure 目录已移除
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** 已更新，以反映已完成的工作 (API 迁移、CI、
  DevContainer、测试) 和当前事实 (翻译由
  Azure Co-op Translator 自动生成；Assistants API 已被 Responses API 取代).

### 已修复

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` 现在对于
  仅包含空白字符的输入会返回空字符串，而不会引发“过短”错误 (与
  `None` 情形一致)。新测试套件已发现并覆盖此问题。
- **第 09 课的图像示例** ——修复了实际存在的错误： `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  以及一个遮蔽了 `openai` 模块的变量。
- **第 15 课 RAG 笔记本** ——修复了客户端设置，替换了已移除的 `DataFrame.append`
  为 `pd.concat`，并更新了旧版 SDK 的用法。
- 已弃用的 / 已停用的模型名称 (`gpt-3.5-turbo`, `gpt-35-turbo`) 已替换为 `gpt-4o-mini`
  活跃示例中的名称；第 18 课中历史微调输出已保留并添加注释
  ，而未进行改写。

### 已弃用 / 说明

- **Microsoft Foundry Models 示例** 使用 `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) —— `githubmodels-*` 和 `js-githubmodels` 示例以及第 19、20
  和 21 课仍使用 Model Inference API，该 API <strong>不</strong> 支持 Responses API。这些示例
  特意继续使用该 SDK。
- `AzureOpenAI()` 在仍适用的情况下特意保留 (embeddings 和图像生成),
  ，因为这些工作流不属于 Responses API 迁移的范围。
- `text-embedding-ada-002` 如果预先计算的嵌入索引依赖这些引用，则予以保留。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->