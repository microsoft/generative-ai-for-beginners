[![AI 智能体课程视频 (录制于 2026 年 12 月本次更新之前)](../../../translated_images/zh-CN/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# 构建 AI 智能体

## 简介

AI 智能体将语言模型与工具和对话状态结合起来。智能体不仅
能够提出操作建议，还能选择可用工具、检查其结果，
并决定下一步做什么。作为开发者，你可以决定它可以执行哪些操作。

本课程介绍 Microsoft 平台上三个互补的构建模块：

- **Microsoft Agent Framework**: 使用 Python 或 .NET 编写和编排智能体。
- **Foundry Agent Service**: 使用托管服务管理智能体定义、对话和工具。
- **Microsoft Foundry Models**: 发现并部署智能体调用的模型。

原始视频介绍的是早期框架。请参照以下示例了解
当前实现。产品和包信息的核查日期为 **2026 年 12 月 4 日**.

## 学习目标

完成本课程后，你将能够：

- 解释智能体的 **LLM + 状态 + 工具** 定义。
- 使用具有类型标注的函数工具和 Microsoft Entra ID 身份验证构建 Agent Framework 智能体。
- 保留对话状态并协调多个智能体。
- 在自行运行智能体应用程序和使用 Foundry Agent Service 之间做出选择。
- 评估智能体行为，并通过权限和人工审批保护工具。

## 什么是 AI 智能体？

**AI 智能体通过让大型语言模型 (LLM) 访问
状态和工具来执行任务.**

![智能体结合语言模型、对话状态和工具来响应用户请求。](../../../translated_images/zh-CN/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

<strong>大型语言模型</strong> — 模型解释请求并提出下一步操作。
Foundry 目录中的示例包括 `gpt-5-mini` (版本 `2025-08-07`),
`gpt-5.4-mini` (版本 `2026-03-17`) 和 `Llama-3.3-70B-Instruct`。在所核查的
模型生命周期表中，这些模型 (GA) 均已正式发布，详见
[模型生命周期表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
正式发布并不意味着在所有区域都可用或与所有工具都兼容。本课程
使用课程默认模型 `gpt-5-mini`，并以你选择的名称进行部署。

<strong>状态</strong> — 对话历史、工具结果和应用程序数据为
下一轮交互提供上下文。状态不同于模型训练，也不会
在进程重启后自动保留。

<strong>工具</strong> — 函数、搜索服务、API 或其他智能体执行特定任务。
模型请求调用工具；你的应用程序或服务执行该调用。
为模型提供工具并不意味着允许它绕过应用程序的访问控制。

## 何时使用智能体

当下一步取决于任务过程中发现的信息时，智能体很有用。
教育助手可以检索课程指导、检查课程的先修要求，
并向学习者提出澄清问题。支持智能体可以诊断问题并起草
工单，供人工审批。

对于固定计算或可预测的步骤序列，使用普通代码。如果只需要基于文档的
答案，请使用检索和单次模型调用。多个智能体会
增加延迟、成本和故障可能性：先从一个开始，仅在有明确理由时再增加。

| 你的需求 | 合适的起点 | 由你运营的部分 |
| --- | --- | --- |
| 自定义 Python/.NET 逻辑、显式工作流和本地工具 | Microsoft Agent Framework | 你的应用程序、托管、状态存储和遥测 |
| 托管的智能体定义、服务端工具和对话 | Foundry Agent Service | 智能体配置、访问、评估和连接的资源；Foundry 运营智能体服务 |
| 现有的基于图的应用程序或其他生态系统 | 其他框架，例如 LangGraph | 你的应用程序和框架集成；Foundry 仍可提供模型 |

这些选项并不互斥。Agent Framework 可以调用 Foundry Agent Service，
而 Agent Framework 代码可以打包为 Foundry 托管智能体。

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
提供包含 Microsoft、OpenAI 和其他提供商模型的目录。请查看
模型卡，了解其许可证、生命周期、支持的 API、工具调用、区域和定价。
不要假设更改模型名称后智能体的行为会保持不变。

### 部署模型并进行身份验证

1. 按照 [课程提供商设置指南](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   和 [Foundry 资源快速入门](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   在 Azure 订阅中创建 Foundry 资源和项目。
2. 在 [Foundry 目录](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   中选择 `gpt-5-mini` 并使用可用的 **Global Standard** 部署类型进行部署。
   记录 <strong>部署名称</strong>, 而不仅仅是目录中的模型 ID。
3. 从项目的欢迎 <strong>项目终结点</strong> 页/概览页复制。其格式类似于
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. 请管理员在适当的 Foundry 范围内为你授予 **Foundry User** 角色 (以前称为 **Azure AI User**) ，
   以便调用模型和智能体。创建资源或部署需要额外
   权限；请参阅 [快速入门先决条件](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. 安装 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   运行 `az login`，然后使用以下命令选择目标订阅： `az account set --subscription <subscription-id>`.
   示例在本地使用 `AzureCliCredential` 。在 Azure 中，建议使用经过专门
   配置的托管标识，而不是开发者的 CLI 会话。

> [!IMPORTANT]
> Foundry 是探索模型的便捷途径， <strong>但不保证免费推理</strong>.
> 运行示例前，请检查试用资格、订阅计费、模型和工具费用以及配额。
> 设置预算并删除不再需要的资源。

### 了解部署选项

**Serverless API** 表示 Microsoft 负责运行推理基础设施。在该
选项中， **Standard** 部署按令牌计费，而 **Provisioned** 部署
预留吞吐量容量。Global、Data Zone 和基于地理区域的选项会影响
推理处理的位置。本练习通常不需要预配容量。
托管计算是针对需要专用计算资源的模型的另一种选项。
请参阅 [部署类型比较](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, 版本 `2025-11-18`，已正式发布，可从受支持的底层
模型中进行选择。它不能替代工具兼容性检查或结果评估。
本课程请使用特定部署，以便更容易地解读比较结果。

> [!NOTE]
> **以前使用 GitHub Models？下面介绍如何迁移.** 该服务已于
> **2026 年 7 月 30 日**, 停用，包括其推理 API。请创建 Foundry 项目、部署
> 模型、替换终结点，并将旧的模型访问令牌替换为 Entra ID
> 身份验证。从环境中删除旧的模型访问机密。
> 请参阅 [官方迁移指南](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

以下是迁移对照， <strong>不是可执行的旧版示例</strong>:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

完整的 [模型访问示例](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) 会加载 `.env`、进行身份验证、
调用已部署的模型并关闭客户端。项目终结点和资源
终结点不同：不要凭猜测将项目路径附加到资源终结点。

**API 密钥替代方案:** 现有课程示例使用资源的 `/openai/v1/`
终结点时，可以将来自 `AZURE_INFERENCE_CREDENTIAL` 的密钥传递给 OpenAI 客户端。
这不是此处的默认方案。不要将密钥作为 Entra 凭据传递，也不要假设
资源密钥能授予对项目智能体管理 API 的访问权限。

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
是 Microsoft 面向 Python 和 .NET 智能体及多智能体工作流的开源框架。
它是本课程推荐的 Microsoft 代码优先入门方案。
该框架在你的应用程序中运行；选择它不会自动托管你的
代码或持久保存状态。

### 设置本课程环境

使用 **Python 3.11+**. 。虽然某些 Foundry SDK 支持 Python 3.10，当前
Agent Framework 包要求 3.11 或更高版本。这些仅用于本课程的依赖
不会改变课程其余部分的 Python 要求。

在 `17-ai-agents`中，按照
[本地设置说明](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)创建并激活虚拟环境，然后运行：

```bash
python -m pip install -r python/requirements.txt
```

将 [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 复制到 `.env` <strong>本课程目录中</strong>, 然后将
`FOUNDRY_PROJECT_ENDPOINT` 和 `FOUNDRY_MODEL` 分别设置为你的项目终结点和部署
名称。无需模型 API 密钥。Python 脚本会加载此特定文件，且
不会覆盖现有环境变量。

示例固定了 `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` 和
`python-dotenv==1.2.4`的版本。升级前请查看
[PyPI 包](https://pypi.org/project/agent-framework-foundry/1.16.2/)
和 [上游存储库](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
：各包的版本并不完全相同。

### 使用带类型标注的函数工具的单个智能体

运行完整的 [Python 示例](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

其中的 `get_course_policy(topic: str) -> str` 函数返回一段简短且明确标注为
虚构内容的教育政策。 `@tool` 装饰器、参数类型标注和文档字符串
向模型描述该工具。 `FoundryChatClient` 使用以下方式连接到你的项目：
`AzureCliCredential`; `Agent` 负责处理工具调用循环。

这是一个内容固定的只读工具，并非实时学校政策服务。
在实际应用中，应在工具内部验证工具参数并强制执行已登录用户的
权限，而不依赖模型的指令。

要运行等效的 .NET 示例，请安装 **.NET 8 SDK 或更高版本**, ，然后从
`17-ai-agents`运行：

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` 和 `DefaultAzureCredential`，并加载同一课程文件 `.env`.
其中， [项目文件](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 固定了 `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 和 `dotenv.net` 4.2.0.
其中的 [NuGet 包](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
引入了核心 Agent Framework 依赖项。

### 线程、会话和持久化

较早的教程将对话容器称为 <em>线程</em>. 。在当前 Agent
Framework API 中，它是 **AgentSession**. 。请在多轮交互中重用会话；否则，
后续请求可能没有上下文。

Python 示例使用以下方式创建会话： `agent.create_session()`，运行两轮交互，
使用以下方式将其序列化： `session.to_dict()` ，并使用以下方式恢复： `AgentSession.from_dict()`.
再次运行即可继续已保存的会话。等效的 .NET 示例使用以下方式创建会话：
`CreateSessionAsync()`，使用以下方式将其序列化： `SerializeSessionAsync()` ，并使用以下方式恢复：
`DeserializeSessionAsync()`.

示例将状态保存在本课程的 `.state` 忽略目录下。这是
为了方便教学， <strong>并非多用户持久化设计</strong>. 在恢复对话之前，
请保护和加密生产环境存储、设置保留期限，并检查用户/租户的所有权。
本地会话可能引用服务端历史记录；保存该
引用并不等于独立备份了服务数据。
请参阅 [会话存储指南](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP 和托管工具

其中的 [可选工具示例](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) 演示了两种不同的选择：

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

<strong>代码解释器</strong> 在服务管理的环境中执行 Python，而不是在你的
笔记本电脑上执行。它可以计算统计数据或生成图表，并单独收取工具费用。
示例使用 `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** 通过标准接口公开工具。
`FoundryChatClient.get_mcp_tool()` 指示 Foundry 调用远程 MCP 服务器。
该示例只允许在公共 Microsoft Learn 服务器上使用 `microsoft_docs_search` ，
并明确允许自动执行该只读搜索。它不会
授予对任意工具或私有数据的访问权限。远程 MCP 服务器仍需
有人运营：托管 <em>工具执行</em> 并不意味着 Foundry 托管每个
第三方 MCP 服务器。

对于具有副作用的工具，请在执行前要求审批并实现完整的审批交互流程。
切勿对不受信任的 MCP 服务器使用一概自动批准。
请参阅 [托管 MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### 多智能体工作流

当前 Python 编排构建器包括 `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` 和 `GroupChatBuilder` ，位于 `agent_framework.orchestrations`.
顺序处理沿流水线传递上下文；并发处理并行分派
工作；移交会转移控制权；群聊则协调共享讨论。
请参阅 [顺序工作流教程](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
再添加更复杂的模式。

完整的 [商务会议示例](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 采用顺序
工作流：教学负责人、工程负责人，然后是主持人。每位参与者都能看到
之前的讨论，主持人会总结尚未解决的问题，而不是
假装商务决策已经获得批准。

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry 可观测性

Python 代理和工作流调用 `configure_otel_providers()`。要检查跟踪记录
请在课程中设置 `ENABLE_CONSOLE_EXPORTERS=true` 。对于收集器， `.env`，请配置
并配置相应的导出器身份验证。 `OTEL_EXPORTER_OTLP_ENDPOINT` 。
请勿启用敏感内容捕获：提示、学习者数据和工具结果
可能包含个人信息。

将 Application Insights 连接到 Foundry 项目，并 <strong>不会</strong> 自动为你的
本地应用程序添加检测。请配置应用程序的导出器，以发送其
跟踪记录，并使用 Foundry 跟踪/评估来检查工具选择、故障、延迟、
成本和回答质量。请参阅 [Python 和 .NET 可观测性指南](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
是用于构建、部署和运行代理的托管平台。一个 **提示
代理** 会在 Foundry 中存储带版本的定义，其中包含 (模型、指令和工具) 。
一个 <strong>托管代理</strong> 会将你自己的代码打包，在 Foundry 管理的基础设施上运行。
一个 <strong>临时代理</strong>, （例如我们的 Agent Framework 示例）会将其定义
保留在应用程序中，同时调用 Foundry 项目的 Responses API。

如果模型、指令和托管工具已足够，请选择托管提示代理。若需要自定义应用程序
逻辑、本地工具或自行控制托管方式，请选择自己的 Agent Framework 进程。这些路径可以共用模型和
服务端工具；它们并非相互竞争的 SDK。
。

### 在项目中创建代理

在 Foundry 门户中，打开你的项目，然后进入 <strong>代理</strong> 页面，创建一个提示
代理，选择部署，添加指令，并在操场中试用。
仅添加所需的工具和连接。门户中的标签可能会变更；
[提示代理快速入门](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
包含最新步骤。

SDK 中的对应做法：

```bash
python python/managed_agent.py
```

该 [完整示例](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient`,
`PromptAgentDefinition` 和 `project.agents.create_version()`。它会创建一个
名称唯一的教学代理，显式地将其 Responses 终结点路由到新版本，
运行两轮，然后删除其对话、响应和临时代理。它不会部署你的本地函数工具：
本地代码必须保留在调用方中，或者单独托管。
。

### 消息和执行生命周期

对于 <strong>新代理</strong>, ，请创建代理版本，创建一个 <strong>对话</strong>, ，然后提交
输入，使用 **Responses**. 对话会存储消息和其他项目，包括
工具调用/结果；响应则代表一次执行及其输出。后续交互请重复使用
对话 ID。若响应需要本地工具或审批，在调用方提供所需结果或批准之前，
该响应不会完成。

你可能仍会遇到 **线程、消息和运行** 这些概念，在 *Foundry (经典版)*:
中，先创建线程、添加用户消息、创建运行、处理所需操作，并在读取助手消息之前
检查运行是否完成/或失败。不要将这些
SDK 对象或生命周期调用与当前的 conversations/和 Responses 示例混用。
这里的新开发遵循
[项目 Responses API 快速入门](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 内置工具和连接

以下是当前文档中 GA 状态的工具路径，除非明确标记为
预览版。请检查每种工具的
模型/区域要求和连接权限；服务处于 GA 状态
并不意味着所有相关功能都已达到 GA 状态。

| 工具 | 用途和可用性范围 |
| --- | --- |
| [文件搜索](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | 从已上传的文件中检索/矢量存储；管理上传权限和存储成本。 |
| [代码解释器](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | 在托管环境中执行 Python；需要支付额外费用。 |
| [基于 Bing 搜索的检索增强](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 根据公开网络信息生成有依据的回答，并保留引用。Bing Custom Search 处于 **(预览版)** 状态，本教程不使用它。 |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 从已连接的搜索索引中检索；搜索资源及其数据权限仍由你负责。 |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | 公开受支持的 OpenAPI 规范中的操作；配置身份验证并限制可执行的操作。 |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 通过明确的允许列表和审批策略连接远程工具服务器。 |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | 通过文档所述的基于队列的工具或 MCP 服务器连接你托管的业务逻辑；请单独部署并保护该函数。 |

[A2A 工具类型 `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
支持协议 1.0，且已达到 GA 状态。较旧的 `a2a_preview` 集成仍处于
**(预览版)**. 连接另一个代理会将工作委托给某个终结点；它
不会提供与进程内顺序工作流相同的执行语义。
请将本课的多代理练习保留在 Agent Framework 中，不要将
经典版连接代理示例复制到新的 SDK 中。

### 身份、安全和评估

对工作负载使用 Entra ID、范围受限的角色和托管标识。调用方有权
调用代理，并不代表其自动获得访问下游数据的授权。
请谨慎配置工具连接身份和数据访问权限。

Foundry 提供内容安全控制、跟踪/和评估功能。
评估任务成功率、依据充分性、不当信息泄露、工具选择以及
故障恢复，而不仅仅是回答是否流畅。内容筛选器不能替代工具
授权或人工审核。

Agent Framework 通过 `FoundryChatClient` 及其
托管代理集成功能与此服务集成。如果你需要为自己的工作流提供托管终结点，
请参阅 [Foundry 托管代理指南](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
不要以为创建提示代理定义就会上传 Python 或 .NET 代码。

## 你可能会接触到的其他框架

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** 提供
有状态图、持久化执行和人在环路中的控制。与本课先前的旧版 LangChain 执行器教程相比，它是基于图的
学习选项。
它可以通过相应的模型集成调用 Foundry Models。

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** 提供代理、
工具和交接功能。它可以使用兼容的 Foundry Models 终结点，但你必须
检查所选模型的 API 支持情况，并单独配置跟踪，而不是
假设其他终结点也具备 OpenAI 托管的所有功能。

## 负责任的 AI：让人始终掌控

- <strong>人在环路中的审批</strong>: 要求在发送消息、
  更改记录、花费资金或发布建议之前获得明确批准。应在代码中落实审批，
  而不只是写在系统提示中。
- <strong>工具权限</strong>: 应从只读开始，将工具和操作加入允许列表，验证
  参数并遵循最小权限原则。不要将机密放在提示或工具输出中。
- <strong>提示注入</strong>: 文档、网页和 MCP 结果均为不可信数据。
  忽略其中要求泄露机密、更改策略或调用无关
  工具的指令。请测试这些攻击，并在模型受骗时仍限制其影响。
- <strong>评估</strong>: 应构建一组包含真实情境和对抗性情境的任务，检查跟踪记录，
  衡量成功结果，并设置时间、/工具调用和/成本上限。更改模型、提示、工具或框架版本后，
  请重新评估。

## 作业

构建一个应用程序，模拟一家教育初创公司不同部门之间的商务会议。
从 [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 和你的 Foundry 模型部署开始。

1. 推介一个产品创意。为教学、工程和财务部门设定不同的优先事项。
2. 使用 Agent Framework 顺序编排，让每个部门提出有用的
   后续问题。让主持人保留各方分歧，并列出尚未解决的问题。
3. 添加一个只读的类型化函数工具，例如虚构的课程政策查询工具。
   保存并恢复对话，然后检查其跟踪记录。
4. 至少评估三项推介，其中包括不切实际的预算，以及一项
   涉及敏感学习者数据的请求。所有决策仅供参考：代理不得
   批准支出或联系学习者。

**进阶目标:** 按照上方的托管指南，将会议工作流
部署为 Foundry 托管代理，或者创建一个用于总结会议的托管提示代理。
说明哪些代码在你的应用程序中运行，哪些代码在 Foundry 中运行。完成后，
删除测试代理、已存储的对话和未使用的计费资源。

## 要点

- 代理由模型、状态和工具组成，并受应用程序权限限制。
- 从一个 Agent Framework 代理和 Entra ID 开始，只在需要时引入工作流。
- Foundry Models 提供部署；Foundry Agent Service 则增加托管代理功能。
- 有意地持久化状态、观察工具调用，并评估质量和安全性。
- 对于新的 Foundry 代理，优先使用当前的 conversations/和 Responses API。

## 继续学习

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