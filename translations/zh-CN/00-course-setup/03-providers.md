# 选择和配置 LLM 提供商 🔑

作业 <strong>可以</strong> 也配置为使用一个或多个大型语言模型 (LLM) 通过受支持的服务提供商（如 OpenAI、Azure 或 Hugging Face）部署。这些服务提供一个 _托管端点_ (API) 我们可以使用正确的凭据以编程方式访问 (API 密钥或令牌)。在本课程中，我们将介绍以下提供商：

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 提供多种模型，包括核心 GPT 系列。
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) 面向 OpenAI 模型，重点关注企业就绪性
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 提供来自 OpenAI、Meta、Mistral、Cohere、Microsoft 等厂商的模型，并根据端点支持情况通过 Microsoft Entra ID 或资源 API 密钥进行身份验证
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) 用于开源模型和推理服务器
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 或 [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 在初始下载后用于设备端推理，并需单独检查模型/运行时支持

<strong>这些练习需要使用你自己的帐户</strong>. 作业是可选的，因此你可以根据兴趣选择配置一个、全部或一个都不配置。以下是一些注册指南：

| 注册 | 费用 | API 密钥 | 游乐场 | 备注 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [定价](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [基于项目](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [无代码、Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 提供多种模型 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [定价](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK 快速入门](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio 快速入门](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [必须提前申请访问权限](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [定价](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [项目设置](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry 游乐场](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | 需要 Azure 订阅；请查看模型/工具费用、试用资格和配额 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [定价](https://huggingface.co/pricing) | [访问令牌](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat 的模型有限](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 在你的设备上运行；需要硬件和/存储空间 | 不需要 | [本地 CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | 预览版；下载后可离线推理，与云 API 不完全等同 |
| | | | | |

按照以下说明 _配置_ 此存储库以便与不同提供商配合使用。需要特定提供商的作业会在文件名中包含以下标记之一：

- `aoai` - 需要 Azure OpenAI endpoint 和密钥
- `oai` - 需要 OpenAI endpoint 和密钥
- `hf` - 需要 Hugging Face 令牌
- `githubmodels` - 旧版文件名前缀；这些示例使用 Microsoft Foundry Models。大多数示例需要密钥；独立的 Lesson 06 Python 配方脚本也支持 Entra ID。

你可以配置一个、全部或一个提供商都不配置。相关作业在缺少凭据时会报错。

## 模型生命周期回顾

部署前，请确认所选模型在你需要的时间范围内仍可用。 <strong>弃用</strong> 可能会导致新学员无法部署模型，即使现有部署仍可正常使用； <strong>退役</strong> 则会停止推理。本次回顾于 **2026 年 12 月 11 日** 进行，面向截至 **2027 年 6 月 11 日**.

的学习周期。以下选择依据目前已公布的信息，并不保证提供商不会发布新公告。Azure 和 OpenAI 直连的时间表不同。请检查确切的模型 <strong>版本</strong>, 托管服务、区域和部署类型 (即 Azure 提供模型服务和计费的方式)，而不要只根据模型名称判断。

| 示例路径 | 选择或现有限制 | 回顾结果 |
| --- | --- | --- |
| Azure/Foundry 文本、Responses API | `gpt-6-luna`，版本 `2026-09-22` | **符合常规政策生命周期窗口；有界实时文本检查已通过.** 其经核实的 GA 发布日期为 **2026 年 9 月 22 日** ，加上 Azure 的十二个月政策期限，得出 **根据政策推算的弃用时间界限：2027 年 9 月 22 日**. 此外，计划退役日期为 **2028 年 3 月 11 日**, ，已由时间表和 Models API 确认。两者都晚于本次回顾的截止日期；生命周期日期并不能验证整个实验。请参阅下方的冒烟检查范围。 |
| 温度练习，Lesson 04/06 | `gpt-6-luna` 至 Chat Completions | 设置 `reasoning_effort="none"` 并使用 `max_completion_tokens`。采样控制仍是练习的一部分；这不是适用于所有推理模型的通用规则。 |
| OpenAI 直连文本、Responses API | `gpt-6-luna` | 当前处于活动状态，已检查的时间表中没有公布停用计划；仅凭这一点 <strong>不足以证明未来六个月内不会弃用</strong>. OpenAI 直连 `gpt-5-mini` 将于 **2026 年 12 月 11 日**, 关闭，这与 Azure 的时间表不同。 |
| Azure 嵌入模型，包括 Lesson 20 | `text-embedding-3-small`，版本 `1` | 目前为 GA；计划退役日期 **2028 年 2 月 9 日** 支持在符合资格时进行部署的订阅覆盖推理窗口。 **学习周期内是否持续向新订阅开放，仍未得到验证.** 延长退役日期并不意味着延长新客户的访问权限。对文档和查询使用同一部署及匹配的维度；更换模型时，需重建所有已存储的向量和索引。 |
| 图像生成，Lesson 09 | Python/TypeScript： `gpt-image-2.5-flare` 通过 v1 Images API | **无法满足严格的生命周期窗口要求；只能离线迁移.** Azure 时间表列出的版本为 `2026-09-09` ，退役日期为 **2027 年 9 月 9 日**, 而 API 参考列出快照 `2026-09-08`；两者不可互换。检查的资源区域目录中没有 Flare 条目。OpenAI 直连列出了快照 `gpt-image-2.5-flare-2026-09-08` ，且没有公布停用计划，但图像模型的最低退役通知期只有三个月。.NET SDK 路径仍未验证。 |
| SFT 训练，Lesson 18 | 现有 `gpt-4.1-mini` 练习 | **无法满足要求.** OpenAI 直连的自助微调服务将于 **2026 年 12 月 15 日**. 关闭。Azure 列出的训练退役日期不早于 **2027 年 4 月 14 日** (（针对现有客户），) 微调部署的退役日期为 **2027 年 10 月 14 日**; 两者保证内容不同。仅用于推理的模型不能替代 SFT。 |
| Mistral 生成，Lesson 20 | 现有的 Mistral Small/和 Large 练习 | **无法满足要求.** `mistral-small-2503` 已弃用，退役日期为 **2027 年 2 月 15 日**. `Mistral-Large-3` 为预览版，且没有公布退役日期。建议替代的 Small 使用托管计算，并非经过验证的直接替代方案。 |
| Meta 托管推理，Lesson 21 | 现有的 Llama 3.3/和 4 提供项 | **无法满足要求.** 这些托管服务将于 **2027 年 2 月 3 日**. 退役。换成其他发布商的模型会改变本课的目标。 |
| 其他托管目录示例 | Phi-4 系列；Cohere v3 嵌入模型 | **在此时间窗口内不能作为替代方案.** 托管的 Phi-4 提供项将于 **2027 年 1 月 17 日**; 退役；Cohere v3 嵌入模型提供项将于 **2027 年 2 月 15 日**. 这些日期不适用于本地下载的权重。 |
| 已下载的模型/分词器，Lesson 19 和 Lesson 20 的本地部分/21 | 本地权重和分词器文件 | 托管服务的退役并不意味着这些下载内容也会 <strong>被</strong> 退役。请另行核实许可证、硬件和本地运行时；此处未对下载内容是否持续可用作出认证。 |
| Foundry Local，Lesson 19 诊断 | CLI `0.14.0`、缓存的 `Phi-4-mini-instruct-generic-cpu:5` | CLI 和 OpenAI SDK 文本请求均返回了非空响应。 **六个月支持审批仍未通过:** CLI/REST API 为预览版，其文档允许在不另行通知的情况下进行重大更改。这只能证明当前文本路径可用，并不构成生命周期承诺，也不代表完整课程已通过验证。 |

作为比较，Azure `gpt-5-mini` 版本 `2025-08-07` 目前为 GA，且
计划的推理退役日期为 **2027 年 7 月 13 日**. 该日期晚于截止日期，
但无法确定新客户从何时开始无法部署。OpenAI 直连
已宣布弃用 `gpt-5-mini` / `gpt-5-mini-2025-08-07` ，日期为 **2026 年 6 月 11 日**
并列出停用日期 **2026 年 12 月 11 日**. 这两个时间表不能互相替代。OpenAI 活跃的通用模型至少会提前六个月发出
退役通知，但受安全
合规例外情况影响；这并不保证/不会宣布弃用。
初步只读检查未发现模型部署。获得单独批准后，

使用临时部署进行的有界实时检查中，7 个文本请求和 4 个嵌入请求通过
**。测试使用了临时** Azure
和 `gpt-6-luna` 部署。 `text-embedding-3-small` 冒烟检查 **是对选定行为进行的小规模、限时测试，并非完整运行课程。两个** 临时部署均在测试后删除。
这些检查涵盖了无需密钥的 Lesson 06 配方、部分 Lesson 04
辅助函数、Lesson 08 嵌入比较，以及小型聊天

函数 API 探测。
这些检查/并未
验证示例中的所有路径、完整笔记本、TypeScript **示例或整套课程。笔记本辅助函数检查使用了由测试运行程序提供的 Entra ID 客户端，而非其基于密钥的设置单元。基于密钥的设置** 仍与禁用 API 密钥的资源不兼容，除非另行
调整。分享结果时，请对真实帐户、资源和端点的详细信息保密。
请同时参阅
Foundry 退役时间表
生命周期政策
以及

OpenAI 直连弃用信息 [。Azure 的标准政策规定，弃用期从 12 个月时开始，退役期从 18 个月时开始，但发布商特定的例外情况除外。不要根据模型版本字符串计算确切的弃用日期，也不要认为延长退役日期就会延长新客户的访问权限。](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [对于 Azure Luna，](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)官方 GA 发布公告 [确认了](https://developers.openai.com/api/docs/deprecations) 2026 年 9 月 22 日

这一日期，它独立于版本字符串。加上政策规定的十二个月，得到 [2027 年 9 月 22 日](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) 这是根据政策推算的时间界限，并非单独公布的特定模型弃用日期。请将计划退役日期 **2028 年 3 月 11 日** 单独列出，而不要重新计算。常规政策承诺足以作为本次回顾的规划依据；但这并不能排除区域容量限制或因安全原因提前退役的情况。 **Azure 对现有客户的定义依据**. 订阅和确切的模型版本：该订阅必须事先部署过此版本。同一租户中的新订阅不会自动继承访问权限。这对嵌入模型很重要：部署当前符合资格的版本，支持将其持续使用至计划退役日期，但无法确定未来学员的新订阅何时可以首次部署该版本。 <strong>检查你的部署</strong> 检查

以及每个 SKU 的 <strong>信息</strong> 见

• **Models API**: 。 `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` 完整生命周期政策的 API 映射 `deprecationDate` 明确规定 [表示 GA，](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)表示已弃用但现有客户仍可使用， [表示已退役。请结合状态和日期进行判断：](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) 是推理退役时间界限，而不是新客户开始无法部署的时间。请对照当前时间表，并区分已公布的日期、根据政策推算的时间界限和未确定的日期。 `GenerallyAvailable` 检查请求 `Deprecating` 确认 `Deprecated` 支持 Responses `deprecation.inference` 推理和采样参数
• **，并查看**: GPT-6 迁移指南 [。我们的简短示例限制了 token 数，并关闭推理，以便小预算也能生成可见文本。不要用](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [替代](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)尝试一个小型示例 [在运行整课之前，请在自己的部署上检查具有代表性的提示、函数调用、嵌入和图像输出。本地语法或模拟请求测试无法证明服务可用、回答质量或成本。](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)GPT-6 Luna 模型卡 `max_tokens` 将其描述为一种经济高效的选择；请查看提供商的实际价格和配额。 `max_output_tokens`.
• <strong>妥善保护配置</strong>: 真实密钥和端点只能放在已忽略的 [文件中。请在源代码、屏幕截图和笔记本输出中使用占位符。每次运行课程前都要重新检查生命周期日期，并关注提供商的公告。](https://developers.openai.com/api/docs/models/gpt-6-luna) 创建
• <strong>文件</strong>: 将实际密钥和端点仅放入已忽略的 `.env`文件中。分享时，请在源代码、屏幕截图和笔记本输出中使用占位符。每次运行课程前都要重新检查生命周期日期，并关注提供商的公告。

## 创建 `.env` 文件

假设您已阅读上述指南、在相关提供商处注册，并获取了所需的身份验证凭据 (API_KEY 或令牌)。对于 Azure OpenAI，我们还假设您已部署有效的 Azure OpenAI Service (终结点) ，其中至少部署了一个用于聊天补全的 GPT 模型。

下一步是按如下方式配置您的 <strong>本地环境变量</strong> ：

1. 在根目录中查找一个 `.env.copy` 文件，其内容应类似于：

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. 将该文件复制为 `.env` 使用以下命令。该文件已被 _加入 gitignore_, 以确保机密安全。

   ```bash
   cp .env.copy .env
   ```

3. 填写相应的值 (替换右侧的占位符 `=`) 如下一节所述。

4. (选项) 如果您使用 GitHub Codespaces，可以选择将环境变量保存为 _Codespaces 机密_ 并与此存储库关联。在这种情况下，您无需设置本地 .env 文件。 **但请注意，此选项仅适用于使用 GitHub Codespaces 的情况.** 如果改用 Docker Desktop，仍需设置 .env 文件。

## 填写 `.env` 文件

我们来快速了解一下这些变量名称的含义：

| 变量  | 描述  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | 这是您在个人资料中设置的用户访问令牌 |
| OPENAI_API_KEY | 这是用于通过非 Azure OpenAI 终结点使用该服务的授权密钥 |
| OPENAI_IMAGE_MODEL | 用于直接 OpenAI 脚本的可选图像快照覆盖项；其生命周期需单独审查 |
| AZURE_OPENAI_API_KEY | 这是用于使用该服务的授权密钥 |
| AZURE_OPENAI_ENDPOINT | 这是 Azure OpenAI 资源的已部署终结点 |
| AZURE_OPENAI_DEPLOYMENT | 这是 _文本生成_ 模型部署终结点 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | 这是 _文本嵌入_ 模型部署终结点 |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | 这是单独的 _图像生成_ Lesson 09 使用的部署名称 |
| AZURE_INFERENCE_ENDPOINT | 这是 Microsoft Foundry 资源的基础终结点 (例如 `https://<resource-name>.services.ai.azure.com`)，用于 Microsoft Foundry Models。示例会在其后附加 `/openai/v1/` 到该终结点 |
| AZURE_INFERENCE_CREDENTIAL | 基于密钥的 Microsoft Foundry 示例所用的资源 API 密钥，仅在允许的情况下使用 |
| AZURE_INFERENCE_AUTH | 只有独立的 Lesson 06 Python 示例会读取此可选开关： `key` (默认值) 或 `entra`。它不会更改其他笔记本或应用。 |
| AZURE_INFERENCE_CHAT_MODEL | 用于温度练习和独立 Lesson 06 配方脚本的部署名称，该脚本使用 `gpt-6-luna` 并禁用推理 |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Lesson 20 嵌入的部署名称；文档和查询请使用相同的模型 |
| | |

注意：Azure OpenAI 部署变量将文本、嵌入和图像模型分开。设置时请遵循各项作业的模型及生命周期指南；文本部署无法生成图像。

## 配置 Azure OpenAI：通过门户

> **注意:** Azure OpenAI Service 现已成为 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)的一部分。资源和部署仍会显示在 Azure 门户中，但日常模型管理 (（部署、游乐场、监视）) 现在改在 Foundry 门户中进行，而不是旧版独立的“Azure OpenAI Studio”。

Azure OpenAI 终结点和密钥值可在 [Azure 门户](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 中找到，因此我们从那里开始。

1. 前往 [Azure 门户](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 单击 <strong>密钥和终结点</strong> 侧边栏中的选项 (左侧).
1. 单击 <strong>显示密钥</strong> ——您应该会看到以下内容：KEY 1、KEY 2 和 Endpoint。
1. 将 KEY 1 的值用于 AZURE_OPENAI_API_KEY
1. 将 Endpoint 的值用于 AZURE_OPENAI_ENDPOINT

接下来，我们需要已部署的特定模型的终结点。

1. 单击 <strong>模型部署</strong> 侧边栏中的选项 (左侧菜单) （针对 Azure OpenAI 资源）。
1. 在目标页面中，单击 **转到 Microsoft Foundry 门户** (或 <strong>管理部署</strong>, 具体取决于您的资源类型)

这将带您进入 Microsoft Foundry 门户，我们将在其中找到下文所述的其他值。

## 配置 Azure OpenAI：通过 Microsoft Foundry 门户

1. 前往 [Microsoft Foundry 门户](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) <strong>您的资源</strong> 如上所述。
1. 单击 <strong>部署</strong> 选项卡 (左侧边栏) 以查看当前已部署的模型。
1. 如果所需模型尚未部署，请使用 <strong>部署模型</strong> 从 [模型目录](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 您需要一个 _文本生成_ 模型——使用 **gpt-6-luna**, 版本 **2026-09-22**, 完成上述生命周期检查后。
1. 您需要一个 _文本嵌入_ 模型——我们推荐 **text-embedding-3-small**

现在更新环境变量，使其反映所用的 _部署名称_ 。除非您明确更改过名称，否则通常会与模型名称相同。例如，您可能会有：

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**完成后别忘了保存 .env 文件**. 现在可以退出文件并返回笔记本运行说明。

## 配置 OpenAI：通过个人资料

您可以在 [OpenAI 账户](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)中找到 OpenAI API 密钥。如果您还没有账户，可以注册并创建 API 密钥。获得密钥后，可用它填写 `OPENAI_API_KEY` 文件中的 `.env` 变量。

## 配置 Hugging Face：通过个人资料

您可以在个人资料的 [访问令牌](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)下找到 Hugging Face 令牌。请勿公开发布或分享。请为此项目创建一个新令牌，并将其复制到 `.env` 文件中的 `HUGGING_FACE_API_KEY` 变量下。 _注意:_ 严格来说，这不是 API 密钥，而是用于身份验证，因此为保持一致，我们沿用这一命名约定。

## 配置 Microsoft Foundry Models：通过门户

> **注意:** Microsoft Foundry Models 提供多提供商模型目录。使用不一定免费：请查看订阅计费、模型定价和配额。现有课程示例通过资源的 `/openai/v1/` 终结点使用标准 OpenAI SDK。

1. 前往 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 并创建 (或打开) 一个 Foundry 项目。
1. 浏览 [模型目录](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 并部署 `gpt-6-luna` 版本 `2026-09-22` 在受支持的区域和部署类型中。
1. 复制 **资源基础 URL** 用于 `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`，不包含 `/models` 或 `/api/projects/...`.
1. 对于基于密钥的示例，仅当组织允许本地/密钥身份验证时才获取资源密钥，并设置 `AZURE_INFERENCE_CREDENTIAL`。如果禁用了密钥，请使用下方的无密钥示例，而不要更改资源的安全设置。示例会附加 `/openai/v1/`；每个模型仍需单独部署并检查兼容性。

### Lesson 06：无密钥文本生成

该 [独立配方示例](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
支持 **Microsoft Entra ID**, ，它使用您已登录的身份，而不是使用
存储的模型密钥。这使配方练习仍可在禁用密钥的资源上运行。其他
示例仍需要其文档中说明的密钥； `githubmodels-*` 此开关不会悄悄迁移它们。
使用具有调用模型权限的身份，例如

Cognitive Services **OpenAI 用户
在相应的资源范围内，并遵循** 无密钥请求示例
[如有需要，使用](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
登录 `az login` 并选择您的订阅。任何缺失的访问权限必须由管理员处理；此示例不会创建角色、资源或
部署。
在存储库被忽略的

中，设置： `.env`第一个值用于选择身份验证。第二个是资源地址，而不是

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

项目地址。第三个是一个
现有部署名称 **，它可能不同于**, 目录中的模型名称。
在 Entra 模式下会被忽略。 `AZURE_INFERENCE_CREDENTIAL` 创建本地设置指南中所述的独立 Lesson 06 Python 环境，

然后从存储库根目录运行以下命令：
此示例使用

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

以及适用于 `AzureCliCredential` 范围的可刷新的令牌提供程序。它会发出一次有计费的
`https://cognitiveservices.azure.com/.default` Responses 请求，并限制输出预算。若使用现有且获准的密钥配置，请保留基于密钥的默认方式。无效的身份验证选择会
明确报错，而不是回退到其他身份。
Lesson 17：无密钥代理设置
Lesson 17

### 使用

[项目](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 终结点 **而不是上述资源基础 URL。它需要 Python 3.12+
或 .NET 8**, SDK (、模型部署以及具有以下角色的 Entra 身份：
Foundry User)角色 <strong>之前</strong> Azure AI User
(在 **相应范围内。资源**) 部署创建需要额外权限。
按照/Foundry 资源快速入门
运行 [，选择您的订阅，然后复制 Lesson 17 的](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

到 `az login`该课程目录下：
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 请安装课程固定版本的依赖项，而不要将 Agent Framework 添加到整个课程共用的环境中。示例使用 `.env` Python 中的该项以及

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

.NET 中的该项。对于已部署的应用，请明确配置托管
身份。无需模型 API 密钥或 GitHub 凭据。 `AzureCliCredential` 离线
`DefaultAzureCredential` 本地提供程序
设备端推理是指模型在您的计算机上处理提示，而不是将提示发送到云资源。这有助于探索小型

## 语言模型，但安装本地运行时并不意味着课程中的每项 / 作业都与之兼容。

从
Lesson 19 文本诊断
开始，在您的本机上运行。Foundry Local 需要互联网连接，以便初次下载模型和
执行提供程序。它的

CLI [和](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
REST API
仍处于预览阶段；其支持期限尚未确定。 [课程目标](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
本次评估中的 Foundry Local 状态 [基础文本生成和简单提示](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
通过 CLI 和 OpenAI Chat Completions 成功完成缓存的 Phi 文本诊断；这仅是可选的预览路径。

| Lesson 04 中的温度比较 | 单次本地响应不构成比较练习，也不能验证模型质量。云端 GPT-6 采样路径仍然独立。 |
| --- | --- |
| Lesson 07 中的嵌入和 RAG | 尚未在本地验证。请检查实际的嵌入模型并重新生成所有存储的向量；仅支持文本生成并不足够。 |
| 图像生成/06 | Lesson 09 中的编辑 |
| 尚未验证等效的本地图像生成实验。视觉模型的图像输入不等于图像输出。/08/15/20 | Lesson 11 中的函数工具和托管代理 |
| 尚未在本地验证。目录中的/标志并不能证明工具调用可用。在本次评估中， | 带有该标志，但 Foundry Local 在请求包含函数工具时返回了服务器错误。没有任何本地工具循环、托管服务或状态管理测试通过。 |
| Lesson 18 中的 SFT/17 | 本地文本诊断未提供此功能；请勿用推理替代训练。 `supportsToolCalling` Lesson 20 中的 Mistral 生成 `mistral-nemo-12b-instruct-generic-cpu:1` 已下载的 |
| 变体 | 约 7 GB |
| 回答了一条简短提示和一条西班牙语翻译。它的函数工具请求失败。这些检查无法证明 Large | Small 比较或 RAG 练习可行。 `mistral-nemo-12b-instruct-generic-cpu:1` Meta 工具 (Lesson 21 中的视觉功能) 经检查的本地目录没有返回 Meta/Llama 条目。我们不声称 Foundry Local 有可替代方案。 |
| Ollama/是另一种本地 | 运行时，在 Lesson 19 中讨论。其模型支持情况和生命周期需要单独/检查；它并非适用于受阻 Foundry 实验的自动获批替代方案。 |

[检查](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 在 Lesson 19 中讨论的独立本地
运行时。其模型支持情况和生命周期需要单独
检查；它并非适用于受阻 Foundry 实验的自动获批替代方案。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->