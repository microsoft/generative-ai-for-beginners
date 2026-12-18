[![AI 智能体课程视频 (录制于 2026 年 12 月本次更新之前)](../../../translated_images/zh-CN/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# 构建 AI 智能体

## 简介

AI 智能体将语言模型与工具和对话状态相结合。智能体不只是
建议该做什么，还可以选择可用工具、检查其结果，并
决定接下来该做什么。开发者可以决定它能够采取哪些操作。

本课程介绍 Microsoft 平台上的三个互补构建模块：

- **Microsoft Agent Framework**: 使用 Python 或 .NET 编写和编排智能体。
- **Foundry Agent Service**: 使用托管服务管理智能体定义、对话和工具。
- **Microsoft Foundry Models**: 发现并部署智能体调用的模型。

原始视频介绍的是较早的框架。请按照以下示例了解
当前实现。产品和包信息已于 **2026 年 12 月 4 日**.

## 学习目标

完成本课程后，你将能够：

- 解释智能体的 **LLM + 状态 + 工具** 定义。
- 使用类型化函数工具和 Microsoft Entra ID 身份验证构建 Agent Framework 智能体。
- 保留对话状态并协调多个智能体。
- 选择自行运行智能体应用还是使用 Foundry Agent Service。
- 评估智能体行为，并通过权限和人工审批保护工具。

## 什么是 AI 智能体？

**AI 智能体让大型语言模型 (LLM) 能够执行任务，方法是让它们访问
状态和工具.**

![智能体将语言模型、对话状态和工具结合起来，以处理用户请求。](../../../translated_images/zh-CN/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

<strong>大型语言模型</strong> - 模型会解读请求并提出下一步操作。
Foundry 目录中的示例包括 `gpt-5-mini` (版本 `2025-08-07`),
`gpt-5.4-mini` (版本 `2026-03-17`) 和 `Llama-3.3-70B-Instruct`。这些模型
已正式发布 (GA) ，详见已核查的
[模型生命周期表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
正式发布并不意味着在所有区域均可用，也不意味着与所有工具兼容。本课程
使用课程默认模型， `gpt-5-mini`并以你选择的名称进行部署。

<strong>状态</strong> - 对话历史记录、工具结果和应用数据为
下一轮对话提供上下文。状态不同于模型训练，也不会
在进程重启后自动保留。

<strong>工具</strong> - 函数、搜索服务、API 或其他智能体可以执行特定任务。
模型会请求调用工具；你的应用或服务负责执行该调用。
向模型提供工具，并不意味着它可以绕过应用的访问控制。

## 何时使用智能体

当任务中的下一步取决于执行过程中发现的信息时，智能体就很有用。
教育助手可以检索课程指南、检查课程先修要求，并
向学习者提出澄清问题。支持智能体可以诊断问题并起草
工单，交由人工审批。

对于固定计算或可预测的步骤序列，请使用普通代码。如果只需要基于文档生成答案，可使用检索和
单次模型调用。多个智能体会增加延迟、成本和故障模式：先从一个开始，只有在有充分理由时才增加更多智能体。
多个智能体会增加延迟、成本和故障模式：先从一个开始，只有在有充分理由时才增加更多智能体。

| 你的需求 | 适合的起点 | 由你负责运营的内容 |
| --- | --- | --- |
| 自定义 Python/.NET 逻辑、显式工作流和本地工具 | Microsoft Agent Framework | 你的应用、托管环境、状态存储和遥测 |
| 托管的智能体定义、服务端工具和对话 | Foundry Agent Service | 智能体配置、访问权限、评估和连接的资源；Foundry 负责运营智能体服务 |
| 现有的基于图的应用或其他生态系统 | 其他框架，例如 LangGraph | 你的应用和框架集成；Foundry 仍可提供模型 |

这些方案并非互斥。Agent Framework 可以调用 Foundry Agent Service，
Agent Framework 代码也可以打包为由 Foundry 托管的智能体。

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
提供来自 Microsoft、OpenAI 和其他提供商的模型目录。请查看
模型卡，了解其许可证、生命周期、支持的 API、工具调用、区域和定价。
不要假定更换模型名称后，智能体行为仍会保持不变。

### 部署模型并进行身份验证

1. 按照 [课程提供商设置说明](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   和 [Foundry 资源快速入门](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   在 Azure 订阅中创建 Foundry 资源和项目。
2. 在 [Foundry 目录](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   中选择 `gpt-5-mini` 并使用可用的 **Global Standard** 部署进行部署。
   记下 <strong>部署名称</strong>, 而不只是目录中的模型 ID。
3. 从项目的欢迎 <strong>概览页中复制</strong> 项目终结点。它看起来类似于/此格式。
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. 请管理员为你分配相应 Foundry 范围内的 **Foundry User** 角色 (该角色以前称为 **Azure AI User**) ，以便调用模型和智能体。
   创建资源或部署需要额外权限；请参阅
   快速入门先决条件 [了解详情。](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. 安装 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   运行 `az login`，并使用 `az account set --subscription <subscription-id>`.
   选择目标订阅。示例使用 `AzureCliCredential` 作为本地身份验证方式。在 Azure 中，应优先使用经过专门
   配置的托管标识，而不是开发人员的 CLI 会话。

> [!IMPORTANT]
> Foundry 是探索模型的便捷方式， <strong>但不代表推理免费</strong>.
> 运行示例之前，请检查试用资格、订阅计费、模型和工具费用以及配额。
> 请设置预算，并删除不再需要的资源。

### 了解部署选项

**无服务器 API** 表示由 Microsoft 运营推理基础设施。在此
选项中， **Standard** 部署按令牌收费，而 **Provisioned** 部署
会预留吞吐量容量。Global、Data Zone 和基于地理区域的选项会影响
推理的处理位置。对于本练习，通常无需使用 Provisioned 容量。
托管计算是另一种独立选项，适用于需要专用计算资源的模型。
请参阅 [部署类型比较](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, 版本 `2025-11-18`已正式发布，可在受支持的底层模型中进行选择。它不能替代对工具兼容性的检查或对结果的评估。
本课程使用特定部署，以便更轻松地解读比较结果。
本课程使用特定部署，以便更轻松地解读比较结果。

> [!NOTE]
> **以前使用过 GitHub Models？以下是切换方法.** 该服务已于
> **2026 年 7 月 30 日**, 停用，包括其推理 API。请创建 Foundry 项目，部署一个
> 模型，替换终结点，并将旧的模型访问令牌替换为 Entra ID
> 身份验证。从环境中删除旧的模型访问密钥。
> 请参阅 [官方迁移指南](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

以下内容是迁移对比， <strong>而不是可执行的旧版示例</strong>:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

完整的 [模型访问示例](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) 会加载 `.env`、进行身份验证、
调用已部署的模型并关闭其客户端。项目终结点和资源终结点并不相同：不要凭猜测将项目路径附加到资源终结点。
项目终结点和资源终结点并不相同：不要凭猜测将项目路径附加到资源终结点。

**API 密钥替代方案：:** 现有课程示例使用资源的 `/openai/v1/`
终结点，可能会从 `AZURE_INFERENCE_CREDENTIAL` 向 OpenAI 客户端传入密钥。
这里不采用这种方式。不要将密钥作为 Entra 凭据传入，也不要假定资源密钥可以
授予对项目智能体管理 API 的访问权限。

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
是 Microsoft 推出的开源框架，用于在 Python 和
.NET 中构建智能体和多智能体工作流。对于本课程，它是 Microsoft 推荐的代码优先起点。
该框架在你的应用中运行；选择它并不会自动托管你的
代码或持久化你的状态。

### 设置本课程环境

新建环境时使用 **Python 3.14.11** ； **Python 3.12** 是课程要求的最低版本。
请将本课程固定版本的 Agent Framework 包安装在单独的虚拟
环境中，不要与课程根目录的依赖混用。

从 `17-ai-agents`创建并激活虚拟环境，遵循
[本地设置说明](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)，然后运行：

```bash
python -m pip install -r python/requirements.txt
```

复制 [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 到 `.env` <strong>此课程目录下</strong>, 然后设置
`FOUNDRY_PROJECT_ENDPOINT` 和 `FOUNDRY_MODEL` 为你的项目终结点和部署
名称。无需模型 API 密钥。Python 脚本会加载此确切文件，且不会
覆盖现有环境变量。

示例固定使用 `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` 和
`python-dotenv==1.2.4`。升级前请检查
[PyPI 包](https://pypi.org/project/agent-framework-foundry/1.16.2/)
和 [上游代码库](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
：这些包的版本并不完全相同。

### 使用类型化函数工具构建单个智能体

运行完整的 [Python 示例](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

该 `get_course_policy(topic: str) -> str` 函数会返回简短且标注清晰的
虚构教育政策。 `@tool` 装饰器、参数注释和文档字符串
会向模型描述此工具。 `FoundryChatClient` 使用
`AzureCliCredential`; `Agent` 连接到你的项目并处理工具调用循环。

这是一个内容固定的只读工具，并非实时的学校政策服务。
在实际应用中，应验证工具参数，并在工具内部独立于模型指令之外，
强制执行已登录用户的权限。

对于对应的 .NET 示例，请安装 **.NET 8 SDK 或更高版本**, 然后从
`17-ai-agents`运行：

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` 和 `DefaultAzureCredential`，并加载相同的课程 `.env`.
该 [项目文件](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 固定使用 `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 和 `dotenv.net` 4.2.0.
该 [NuGet 包](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
会引入 Agent Framework 核心依赖项。

### 线程、会话和持久化

较早的教程将对话容器称为 <em>线程</em>. 在当前 Agent
Framework API 中，它是一个 **AgentSession**. 在多轮对话中重复使用同一个会话；否则，
后续对话可能没有上下文。

Python 示例使用 `agent.create_session()`创建会话并进行两轮对话，
使用 `session.to_dict()` 将其序列化，并通过 `AgentSession.from_dict()`.
恢复。再次运行即可继续已保存的会话。对应的 .NET 示例使用
`CreateSessionAsync()`创建会话，使用 `SerializeSessionAsync()` 将其序列化，并通过
`DeserializeSessionAsync()`.

恢复。示例会将状态保存在课程忽略的 `.state` 目录中。这是
教学上的便利做法， <strong>并非多用户持久化设计</strong>. 请保护并加密
生产环境存储，设置保留期限，并在/恢复对话前检查用户的
租户归属。本地会话可能引用服务器端历史记录；保存
该引用并不等于对服务端数据进行独立备份。
请参阅 [会话存储指南](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP 和托管工具

该 [可选工具示例](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) 演示了两种截然不同的选择：

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

<strong>代码解释器</strong> 会在服务管理的环境中执行 Python，而不是在你的
笔记本电脑上执行。它可以计算统计数据或生成图表，并会产生单独的工具费用。
此示例使用 `FoundryChatClient.get_code_interpreter_tool()`.

**模型上下文协议 (MCP)** 通过标准接口公开工具。
`FoundryChatClient.get_mcp_tool()` 指示 Foundry 调用远程 MCP 服务器。
此示例只允许使用 `microsoft_docs_search` Microsoft Learn 公共服务器上的搜索工具
并明确允许自动执行这个只读搜索。它不会
授予对任意工具或私人数据的访问权限。远程 MCP 服务器仍需要有人负责
运营：托管的 <em>工具执行</em> 并不意味着 Foundry 会托管所有
第三方 MCP 服务器。

对于有副作用的工具，应要求审批，并在执行前
实现审批往返流程。切勿对不可信的 MCP 服务器一概启用自动审批。
请参阅 [托管 MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### 多智能体工作流

当前的 Python 编排构建器包括 `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` 和 `GroupChatBuilder` 。 `agent_framework.orchestrations`.
顺序处理会沿着流水线传递上下文；并发处理会并行分发任务；移交会转移控制权；群聊则会协调共同讨论。
顺序处理会沿着流水线传递上下文；并发处理会并行分发任务；移交会转移控制权；群聊则会协调共同讨论。
请先参阅 [顺序工作流教程](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
再添加更复杂的模式。

完整的 [商务会议示例](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 使用顺序
工作流：教学负责人、工程负责人，然后是主席。每位参与者都能看到
之前的讨论，而主席会总结尚未解决的问题，而不是
假装商务决策已经获批。

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry 可观测性

Python 代理和工作流调用 `configure_otel_providers()`。若要检查跟踪
，请在课程中设置 `ENABLE_CONSOLE_EXPORTERS=true` 。如果使用收集器， `.env`，
请配置 `OTEL_EXPORTER_OTLP_ENDPOINT` 以及相应的导出器身份验证。
请保持敏感内容捕获处于禁用状态：提示、学习者数据和工具结果
可能包含个人信息。

将 Application Insights 连接到 Foundry 项目 <strong>不会</strong> 自动为你的
本地应用程序启用检测。请配置应用程序的导出器，以发送其
跟踪，并使用 Foundry 跟踪/评估工具选择、故障、延迟、
成本和回答质量。请参阅 [Python 和 .NET 可观测性指南](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
是用于构建、部署和运行代理的托管平台。一个 **提示
代理** 会存储带版本的定义，其中包含 (模型、指令和工具) 并位于 Foundry 中。
一个 <strong>托管代理</strong> 会将你自己的代码打包，在 Foundry 管理的基础设施上运行。
一个 <strong>临时代理</strong>, （例如我们的 Agent Framework 示例）会将其定义保留
在应用程序中，同时调用 Foundry 项目的 Responses API。

如果模型、指令和托管工具已足够，请选择托管提示代理。
如果需要自定义应用程序
逻辑、本地工具或托管控制权，请选择自己的 Agent Framework 进程。这些路径可以共用模型和
服务端工具；它们并非相互竞争的 SDK。

### 在项目中创建代理

在 Foundry 门户中，打开你的项目及其 <strong>代理</strong> 页面，创建一个提示
代理，选择部署，添加指令，然后在操场中试用。
仅添加所需的工具和连接。门户中的标签可能会变化；
[提示代理快速入门](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
包含最新步骤。

对应的 SDK 用法：

```bash
python python/managed_agent.py
```

这个 [完整示例](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient`,
`PromptAgentDefinition` 和 `project.agents.create_version()`。它会创建一个
名称唯一的教学代理，明确将其 Responses 终结点路由到新
版本，运行两轮，然后删除其对话、响应和临时代理。它不会部署你的本地函数工具：
本地代码必须留在调用方中，或单独托管。
本地代码必须留在调用方中，或单独托管。

### 消息和执行生命周期

对于 <strong>新代理</strong>, ，请创建代理版本、创建一个 <strong>对话</strong>, 并提交
输入，使用 **Responses**. 对话会存储消息和其他条目，包括
工具调用/及其结果；响应则表示一次执行及其输出。后续调用时重用
对话 ID。需要本地工具或审批的响应，在调用方提供所请求的结果或批准之前，
都不算完成。

你可能仍会遇到 **线程、消息和运行** 这些概念，在 *Foundry (经典版中，)*:
需创建线程、添加用户消息、创建运行、处理所需操作，并在读取助手消息前检查
完成状态/或失败情况。请勿将这些
SDK 对象或生命周期调用与当前的对话/和 Responses 示例混用。
这里的新开发应遵循
[项目 Responses API 快速入门](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 内置工具和连接

以下是当前文档中 GA 版工具的使用路径，除非明确
标注为预览版。请检查每种
工具的模型/区域要求和连接权限；服务已达到 GA
并不意味着所有相关功能也都达到 GA。

| 工具 | 用途和可用性限制 |
| --- | --- |
| [文件搜索](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | 从已上传的文件中检索/向量存储；管理上传权限和存储成本。 |
| [代码解释器](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | 在托管环境中执行 Python；需支付额外费用。 |
| [基于 Bing 搜索的依据](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 基于公开网络信息提供回答依据并保留引文。Bing Custom Search 处于 **(预览版)** ，此处不使用。 |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 从已连接的搜索索引中检索；搜索资源及其数据权限仍由你负责。 |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | 通过受支持的 OpenAPI 规范公开操作；配置身份验证并限制可用操作。 |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 连接远程工具服务器，并明确设置允许列表和审批策略。 |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | 通过文档所述的基于队列的工具或 MCP 服务器连接你托管的业务逻辑；请另行部署并保护函数。 |

[A2A 工具类型 `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
支持协议 1.0，且已达到 GA。较早的 `a2a_preview` 集成仍处于
**(预览版)**. 连接另一个代理可将工作委派到某个终结点；它
并不提供与进程内顺序工作流相同的执行语义。
请在 Agent Framework 中完成本课程的多代理练习，不要照搬
经典 SDK 中的已连接代理示例。

### 身份、安全和评估

对工作负载使用 Entra ID、范围限定的角色和托管标识。调用方有权
调用代理，并不意味着其自动获准访问下游数据。
请有意配置工具连接的身份和数据访问权限。

Foundry 提供内容安全控制、跟踪/和评估功能。
评估任务成功率、依据充分性、不当信息披露、工具选择和
故障恢复，而不仅是回答是否流畅。内容筛选器不能替代工具
授权或人工审核。

Agent Framework 通过 `FoundryChatClient` 以及其
托管代理集成功能与此服务集成。如果你需要为自己的工作流提供托管终结点，
请参阅 [Foundry 托管代理指南](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
不要假设创建提示代理定义会上传 Python 或 .NET 代码。

## 你可能会接触到的其他框架

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** 提供
有状态图、持久执行和人在回路中的控制。它是基于图的
选择，可替代本课程旧版的 LangChain 执行器教程。
它可以通过相应的模型集成调用 Foundry Models。

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** 提供代理、
工具和交接功能。它可以使用兼容的 Foundry Models 终结点，但你必须
检查所选模型的 API 支持情况，并单独配置跟踪，不要
假设所有由 OpenAI 托管的功能在其他终结点上都可用。

## 负责任的 AI：让人始终掌控

- <strong>人在回路中的审批</strong>: 要求在发送消息、
  更改记录、花费资金或发布建议之前获得明确批准。请在代码中强制执行审批，
  而不仅仅是在系统提示中说明。
- <strong>工具权限</strong>: 从只读权限开始，将工具和操作加入允许列表，并验证
  参数，遵循最小权限原则。请勿将机密放入提示或工具输出中。
- <strong>提示注入</strong>: 文档、网页和 MCP 结果都是不可信数据。
  忽略其中要求泄露机密、更改策略或调用无关
  工具的指令。请测试这些攻击，并限制其影响，即使模型受骗也不例外。
- <strong>评估</strong>: 构建一小组真实且具有对抗性的任务，检查跟踪，
  衡量成功结果，并设置时间、/工具调用和/成本上限。在更改模型、提示、工具或框架版本后
  重新评估。

## 作业

构建一个应用程序，模拟教育初创公司各部门之间的商务会议。
从 [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 和你的 Foundry 模型部署开始。

1. 推介一个产品创意。让教学、工程和财务部门各有不同的优先事项。
2. 使用 Agent Framework 顺序编排，让每个部门提出有价值的
   后续问题。让主席保留不同意见，并列出尚未解答的问题。
3. 添加一个只读的类型化函数工具，例如查询虚构课程政策的工具。
   保存并恢复对话，然后检查其跟踪。
4. 评估至少三个产品推介，其中包括一个不切实际的预算，以及一个
   涉及敏感学习者数据的请求。决策仅供参考：代理不能
   批准支出或联系学习者。

**进阶目标:** 使用上面的托管指南，将会议工作流
部署为 Foundry 托管代理，或创建一个用于总结会议的托管提示代理。
记录哪些代码在应用程序中运行，哪些代码在 Foundry 中运行。完成后删除
测试代理、已存储的对话和未使用的计费资源。

## 要点

- 代理由模型、状态和工具组成，并受应用程序权限限制。
- 从单个 Agent Framework 代理和 Entra ID 开始；仅在需要时引入工作流。
- Foundry Models 提供部署；Foundry Agent Service 添加托管代理功能。
- 有意持久化状态，观察工具调用，并评估质量和安全性。
- 对于新的 Foundry 代理，/优先使用当前的 conversations

## 和 Responses API。

- [面向初学者的 AI 代理](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Framework 文档](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Service 文档](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Models 文档](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->