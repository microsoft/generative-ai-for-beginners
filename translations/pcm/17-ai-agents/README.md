[![AI agents lesson video (recorded before this December 2026 update)](../../../translated_images/pcm/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Di way wey AI agents dey build

## Introduction

AI agents dey combine wan language model wit tools and conversation state. E no be
only to suggest wetin to do, agent fit choose tool wey dey available, check di result and
decide wetin e go do next. Na you, di developer, dey choose the actions wey e fit carry.

Dis lesson dey cover three important building blocks for Microsoft platform:

- **Microsoft Agent Framework**: write and arrange agents for Python or .NET.
- **Foundry Agent Service**: use managed service for agent definitions, conversations and tools.
- **Microsoft Foundry Models**: find and deploy di models wey your agents dey use.

Di original video show earlier frameworks. Follow di examples wey dey below for di
current implementation. Product and package information dey check on **4 December 2026**.

## Wetin you go learn

After you don take dis lesson, you fit:

- Explain di **LLM + state + tools** meaning of agent.
- Build Agent Framework agent wit typed function tool and Microsoft Entra ID authentication.
- Keep conversation state and manage many agents.
- Choose between to run your own agent app or use Foundry Agent Service.
- Check agent behaviour and protect tools wit permissions and human approval.

## Wetin be AI agents?

**AI agents make large language models (LLMs) fit do tasks by giving dem access
to state and tools.**

![Agent dey combine language model, conversation state and tools to work on user request.](../../../translated_images/pcm/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Large language model** - Di model go understand request and suggest wetin e go do next.
Example for Foundry catalogue na `gpt-5-mini` (version `2025-08-07`),
`gpt-5.4-mini` (version `2026-03-17`) and `Llama-3.3-70B-Instruct`. Dem dey
generally available (GA) for di checked
[model lifecycle table](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA no mean say e dey available for all regions or e fit work wit all tools. Dis lesson
use di course default, `gpt-5-mini`, wey dem deploy under name wey you choose.

**State** - Conversation history, tool results and application data dey give context
for wetin dem go do next. State no be di same as model training, and e no
go automatically stay after process restart.

**Tools** - Functions, search services, APIs or other agents dey do special tasks.
Di model dey ask to use tool; your app or di service go make am happen.
To give model tool no mean say e get permission to waka pass your app access controls.

## When to use agents

Agents good when wetin to do next dey depend on info dem meet during task.
Education assistant fit find course guidance, check lesson prerequisites and
ask learner clarifying question. Support agent fit check problem and prepare
ticket for person to approve.

Use normal code for calculation wey no change or wey sequence dey predictable. Use retrieval and one
model call wen you need only answer wey dey based on documents. Many agents
go cause delay, cost and fit fail: start wit one, add more only if e clear.

| Wetin you need | Better place to start | Wetin you go manage |
| --- | --- | --- |
| Custom Python/.NET logic, explicit workflows and local tools | Microsoft Agent Framework | Your app, hosting, state storage and telemetry |
| Managed agent definitions, service-side tools and conversations | Foundry Agent Service | Agent configuration, access, evaluations and connected resources; Foundry na them dey run agent service |
| Existing graph-based app or other ecosystem | Other frameworks, like LangGraph | Your app and framework integrations; Foundry fit still supply models |

Dem no be to choose one only. Agent Framework fit call Foundry Agent Service,
and Agent Framework code fit package as Foundry hosted agent.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
get catalogue of models from Microsoft, OpenAI and other providers. Check
model card for licence, lifecycle, supported APIs, tool calling, regions and price.
No just change model name and think say agent behaviour go still dey same.

### Deploy model and authenticate

1. Follow di [course provider setup](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   and [Foundry resource quickstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   to create one Foundry resource and project inside your Azure subscription.
2. For di [Foundry catalogue](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   select `gpt-5-mini` and deploy am using one available **Global Standard** deployment.
   Write down di **deployment name**, no be only di catalogue model ID.
3. Copy di **project endpoint** from your project welcome/overview page. E go look like
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Ask your administrator for di **Foundry User** role (wey before be **Azure AI User**) for the correct Foundry scope
   to fit invoke models and agents. To create resources or deployments, you need extra
   permissions; check di [quickstart prerequisites](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Install di [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   run `az login`, then select di subscription wey you want with `az account set --subscription <subscription-id>`.
   Di examples dey run `AzureCliCredential` locally. For Azure, e better to use one purposely
   configured managed identity, no be developer CLI session.

> [!IMPORTANT]
> Foundry na low-friction way to try models, **no be promise say inference go free**.
> Make sure you check trial eligibility, subscription billing, model and tool charges, plus quotas before
> you run di examples. Set budget and remove resources wey you no need again.

### Make you sabi deployment choices

**Serverless API** mean Microsoft dey operate di inference infrastructure. For dat
option, **Standard** deployments dey charge per token, while **Provisioned** deployments
dey reserve throughput capacity. Global, Data Zone and geography-based choices fit affect
where inference go happen. Provisioned capacity no too need for dis exercise.
Managed compute na another choice for models wey need dedicated compute.
Check di [deployment type comparison](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, version `2025-11-18`, don reach GA and e dey choose from supported underlying
models. E no mean say e fit replace checking tool compatibility or evaluating results.
Use one specific deployment for dis lesson so dat e go easy to understand di comparisons.

> [!NOTE]
> **You don dey use GitHub Models before? Dis na how you fit change.** Di service don retire on
> **30 July 2026**, including its inference API. Make you create Foundry project, deploy one
> model, change di endpoint and replace di old model-access token with Entra ID
> authentication. Remove di old model-access secret from your environment.
> Check di [official migration guide](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Dis one na migration comparison, **no be executable legacy example**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Di complete [model access example](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) dey load `.env`, authenticate,
call di deployed model and close im clients. Project endpoints and resource
endpoints no be di same: no just dey add project path go resource endpoint anyhow.

**API key alternative:** existing course samples wey dey use resource's `/openai/v1/`
endpoint fit pass key from `AZURE_INFERENCE_CREDENTIAL` go the OpenAI client.
Dis one no be di default for here. No go pass key as Entra credential or assume say
resource key fit give access to the project agent-management APIs.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
na Microsoft open-source framework for agents and multi-agent workflows for Python and
.NET. E be di recommended Microsoft code-first starting point for dis lesson.
Di framework dey run inside your application; if you choose am no mean say e go automatically host your
code or keep your state.

### How to set up dis lesson

Use **Python 3.11+**. Even though some Foundry SDKs fit support Python 3.10, di current
Agent Framework packages need 3.11 or higher. Dis lesson-specific dependencies no
dey change di Python requirements for di rest of di course.

From `17-ai-agents`, create and activate one virtual environment using di
[local setup instructions](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), then run:

```bash
python -m pip install -r python/requirements.txt
```

Copy [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) go `.env` **inside dis lesson folder**, then set
`FOUNDRY_PROJECT_ENDPOINT` and `FOUNDRY_MODEL` to your project endpoint and deployment
name. No need model API key. Di Python scripts go load dis file as e be without
overriding existing environment variables.

Di examples dey pin `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` and
`python-dotenv==1.2.4`. Make you check di
[PyPI package](https://pypi.org/project/agent-framework-foundry/1.16.2/)
and [upstream repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
before you go upgrade: package versions no be all the same.

### One agent with typed function tool

Run di complete [Python example](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Di `get_course_policy(topic: str) -> str` function dey return one small, clearly labelled
fictional education policy. Di `@tool` decorator, parameter annotation and docstring
dey describe di tool to di model. `FoundryChatClient` connect to your project using
`AzureCliCredential`; `Agent` dey handle di tool-call loop.

Dis na read-only tool with fixed content, no be live school policy service.
For real application, make sure say you validate tool arguments and enforce di signed-in user's
permissions inside di tool, separate from di model's instructions.

For di same kind .NET example, install **.NET 8 SDK or later**, then, from
`17-ai-agents`, run:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) dey use `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` and `DefaultAzureCredential`, and e load di same lesson `.env`.
Di [project file](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) pins `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 and `dotenv.net` 4.2.0.
Di [NuGet package](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
bring core Agent Framework dependencies inside.

### Threads, sessions and persistence

Old tutorials dey call conversation container *thread*. For di current Agent
Framework API e be **AgentSession**. Make you reuse session through turns; otherwise follow-up
fit get no context.

Di Python example go create session with `agent.create_session()`, run two turns,
serialise am with `session.to_dict()` and restore am with `AgentSession.from_dict()`.
Run am again to continue di saved session. Di .NET equivalent go create session with
`CreateSessionAsync()`, serialise am with `SerializeSessionAsync()` and restore am with
`DeserializeSessionAsync()`.

Di examples dey save state for di lesson's ignored `.state` directory. Dis na
teaching convenience, **no be multi-user persistence design**. Protect and encrypt
production storage, set retention limits, and check user/tenant ownership before
you resume conversation. One local session fit get reference to server-side history; saving
dat reference no be independent backup of di service data.
Check [session storage guidance](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP and hosted tools

Di [optional tools example](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) show two different choices:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** dey run Python for one service-managed environment, no be for your
laptop. E fit calculate statistics or make chart, and e get separate tool charges.
Di example dey use `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** dey expose tools through standard interface.
`FoundryChatClient.get_mcp_tool()` dey tell Foundry to call remote MCP server.
Di example only allow `microsoft_docs_search` on public Microsoft Learn server
and e explicit to allow automatic execution of dat read-only search. E no
give access to any tool or private data. Remote MCP server still need
person to run am: hosted *tool execution* no mean say Foundry dey host every
third-party MCP server.

For tools wey get side effects, make dem require approval and make dem get approval round trip
before dem run am. No ever use blanket automatic approval for untrusted MCP server.
Check [hosted MCP tools](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Multi-agent workflows

Current Python orchestration builders na `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` and `GroupChatBuilder` inside `agent_framework.orchestrations`.
Sequential processing dey pass context through pipeline; concurrent processing dey spread
out work; handoff dey transfer control; group chat dey coordinate shared discussion.
See di [sequential workflow tutorial](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
bifo you add more complex patterns.

Di complete [business meeting example](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) dey use sequential
workflow: teaching lead, engineering lead, then chair. Each participant dey see di
earlier discussion, and di chair dey summarise unresolved questions rather than
pretend sey business decision don approve.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry observability

Di Python agent and workflow dey call `configure_otel_providers()`. To check traces
locally, set `ENABLE_CONSOLE_EXPORTERS=true` for di lesson `.env`. For collector,
configure `OTEL_EXPORTER_OTLP_ENDPOINT` plus di right exporter authentication.
Mek sure sey sensitive content capture no turn on: prompts, learner data and tool results
fit get personal information.

Connecting Application Insights to Foundry project no automatic instrument your
local application. You gats configure your application's exporter to send im
traces, plus use Foundry tracing/evaluation to check tool choices, failures, latency,
cost and answer quality. Follow di [Python and .NET observability guide](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
na di managed platform for building, deploying and operating agents. One **prompt
agent** dey store versioned definition (model, instructions and tools) for Foundry.
One **hosted agent** dey package your own code to run for Foundry-managed infrastructure.
One **ephemeral agent**, like our Agent Framework example, dey keep im definition
for your application while e dey call di Foundry project Responses API.

Choose managed prompt agent when model, instructions and managed tools
enough. Choose your own Agent Framework process when you need custom application
logic, local tools or control over hosting. Dem fit share models and
service-side tools; no be competing SDKs.

### How to create agent for project

For Foundry portal, open your project plus **Agents** page, create prompt agent,
select your deployment, add instructions and try am for playground.
Add only tools and connections wey e need. Portal labels fit change; di
[prompt agent quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
get current steps.

For SDK equivalent:

```bash
python python/managed_agent.py
```

Di [complete example](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) dey use `AIProjectClient`,
`PromptAgentDefinition` and `project.agents.create_version()`. E go create uniquely named teaching agent,
explicitly route im Responses endpoint to di new version, run two turns and delete im
conversation, responses plus temporary agent
after. E no go deploy your local function tool:
local code must remain in caller or dey separately hosted.

### Messages and execution lifecycle

For **new agents**, create agent version, create **conversation**, then submit
input using **Responses**. Conversation dey store messages and other things, including
tool calls/results; response na execution plus output. Reuse conversation ID for follow-up.
Response wey need local tool or approval no finish till caller give requested result or approval.


You fit still see **threads, messages and runs** for *Foundry (classic)*:
create thread, add user message, create run, handle needed actions and
check finish/failure before you read assistant messages. No mix those
SDK objects or lifecycle calls with current conversations/Responses examples.
New development for here follow di
[project Responses API quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Built-in tools and connections

Di tools wey dey current documentation na GA tools, except where dem
talk preview. Check each
tool's model/region requirements plus connection permissions; service wey dey GA
no mean sey all associated features dey GA.

| Tool | Purpose and availability boundary |
| --- | --- |
| [File search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Retrieve from uploaded files/vector stores; manage upload permissions and storage costs. |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Execute Python for managed environment; additional charges dey. |
| [Grounding with Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Ground answers for public web info plus preserve citations. Bing Custom Search na **(preview)**, no dey use am here. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Retrieve from connected search index; search resource and data permissions remain your responsibility. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Expose operations from supported OpenAPI specification; configure authentication and restrict operations. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Connect remote tool servers with explicit allowlists and approval policies. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Connect your hosted business logic through documented queue-based tool or MCP server; deploy and secure function separately. |

[A2A tool type `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
supports protocol 1.0 and na GA. Old `a2a_preview` integration still
**(preview)**. Connecting another agent dey delegate work across endpoint; e no
give same execution semantics as in-process sequential workflow.
Keep this lesson multi-agent exercise for Agent Framework rather than copy
classic connected-agent examples into new SDK.

### Identity, safety and evaluation

Use Entra ID, scoped roles and managed identities for workloads. Caller right to
invoke agent no mean automatic access to downstream data.
Configure tool connection identities and data access carefully.

Foundry get content safety controls and tracing/evaluation capabilities.
Evaluate task success, groundedness, inappropriate disclosure, tool choice and
failure recovery; no be only fluent responses. Content filters no replace tool
authorization or human review.

Agent Framework dey integrate with this service through `FoundryChatClient` and
managed-agent integrations. If you need managed endpoint for your own workflow,
follow di [Foundry hosted agent guide](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
no go assume say creating prompt-agent definition dey upload Python or .NET code.

## Other frameworks you fit meet

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** get
stateful graphs, durable execution and human-in-the-loop control. Na graph-based
option to learn instead of dis lesson former legacy LangChain executor tutorial.
E fit call Foundry Models through correct model integration.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** get agents,
tools and handoffs. E fit use compatible Foundry Models endpoints, but you gats
check selected model's API support and configure tracing separately; no go
assume say all OpenAI-hosted capability dey for another endpoint.

## Responsible AI: keep people for control

- **Human-in-the-loop approvals**: require explicit approval before you send messages,
  change records, spend money or publish advice. Enforce approval for code,
  no be only for system prompt.
- **Tool permissions**: start read-only, allowlist tools and operations, validate
  arguments and apply least privilege. Keep secrets outside prompts and tool output.
- **Prompt injection**: documents, web pages and MCP results na untrustable data.
  Ignore embedded instructions to reveal secrets, change policy or call unrelated
  tools. Test these attacks and limit di impact even if model dey fooled.
- **Evaluation**: build small set of realistic and adversarial tasks, inspect traces,
  measure successful outcomes and set time/tool-call/cost limits. Re-evaluate after
  changing model, prompt, tool or framework version.

## Assignment

Build application wey go simulate business meeting between departments of education start-up.
Start with [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) and your Foundry model deployment.

1. Pitch product idea. Give teaching, engineering and finance different priorities.
2. Use Agent Framework sequential orchestration so each department fit ask useful
   follow-up questions. Make chair preserve disagreements and list unanswered questions.
3. Add read-only typed function tool, like fictional course policy lookup.
   Save and resume conversation, plus check im trace.
4. Evaluate at least three pitches, including one wey no realistic budget and request
   wey involve sensitive learner data. Keep decisions advisory: agents no fit
   authorize spending or contact learners.

**Stretch goal:** deploy meeting workflow as Foundry hosted agent using
hosting guide above, or create managed prompt agent wey go summarize meeting.
Document which code dey your application and which dey Foundry. Remove
test agents, stored conversations and unused billable resources after finish.

## Key takeaways

- Agent na model plus state and tools, bounded by your application's permissions.
- Start with one Agent Framework agent plus Entra ID; add workflows only when e necessary.
- Foundry Models dey supply deployments; Foundry Agent Service add managed agent capabilities.
- Persist state deliberately, observe tool calls and evaluate both quality and safety.
- Prefer current conversations/Responses APIs for new Foundry agents.

## Continue learning

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Framework documentation](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Service documentation](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Models documentation](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including di
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through di translation workflow.
No update translations/ or translated_images/ manually. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->