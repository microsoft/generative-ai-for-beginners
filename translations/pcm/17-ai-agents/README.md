[![AI agents lesson video (wey dem record before dis December 2026 update)](../../../translated_images/pcm/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Building AI agents

## Introduction

AI agents dey join language model wit tools and conversation state. Instead of just
suggesting wetin to do, agent fit choose tool wey dey available, check wetin e return and
decide wetin to do next. You, as developer, decide which actions e fit take.

Dis lesson cover three building blocks wey work well together for Microsoft platform:

- **Microsoft Agent Framework**: use am write and arrange agents for Python or .NET.
- **Foundry Agent Service**: use managed service for agent definitions, conversations and tools.
- **Microsoft Foundry Models**: find and deploy the models wey your agents go call.

The original video introduce frameworks wey dem use before. Follow the examples below for
the current implementation. Dem check product and package information on **4 December 2026**.

## Learning goals

After you finish dis lesson, you go fit:

- Explain the **LLM + state + tools** definition of agent.
- Build Agent Framework agent wit typed function tool and Microsoft Entra ID authentication.
- Keep conversation state and coordinate plenty agents.
- Choose whether to run your own agent application or use Foundry Agent Service.
- Check how agent dey behave and protect tools wit permissions and human approval.

## Wetin be AI agents?

**AI agents dey allow large language models (LLMs) to do tasks by giving dem access
to state and tools.**

![Agent dey join language model, conversation state and tools to act on wetin user request.](../../../translated_images/pcm/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Large language model** - The model dey understand request and suggest the next action.
Examples for Foundry catalogue include `gpt-5-mini` (version `2025-08-07`),
`gpt-5.4-mini` (version `2026-03-17`) and `Llama-3.3-70B-Instruct`. Dem dey
generally available (GA) for the
[model lifecycle table](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA no mean say e dey available for every region or say e go work wit every tool. Dis lesson
use the course default, `gpt-5-mini`, wey dem deploy wit the name wey you choose.

**State** - Conversation history, tool results and application data dey provide context
for the next turn. State no be the same thing as model training, and e no
automatically remain after process restart.

**Tools** - Functions, search services, APIs or other agents dey do specific tasks.
The model dey request tool call; your application or the service dey run am.
Giving model tool no mean say e get permission to bypass your application's access controls.

## When to use agents

Agents dey useful when the next step depend on information wey dem discover as task dey go.
Education assistant fit find course guidance, check lesson prerequisites and
ask learner question to clear things up. Support agent fit find the cause of problem and draft
ticket make person approve am.

Use ordinary code for fixed calculation or sequence wey dey predictable. Use retrieval and
one model call when na only answer wey document support you need. Plenty agents
go add delay, cost and ways things fit fail: start wit one, add more only when reason clear.

| Wetin you need | Good place to start | Wetin you dey operate |
| --- | --- | --- |
| Custom Python/.NET logic, workflows wey clear and local tools | Microsoft Agent Framework | Your application, hosting, state storage and telemetry |
| Managed agent definitions, tools and conversations wey run for service | Foundry Agent Service | Agent configuration, access, evaluations and connected resources; Foundry dey operate the agent service |
| Existing graph-based application or another ecosystem | Other frameworks, like LangGraph | Your application and framework integrations; Foundry still fit provide models |

You no need choose only one. Agent Framework fit call Foundry Agent Service,
and you fit package Agent Framework code as agent wey Foundry host.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
dey provide catalogue of models from Microsoft, OpenAI and other providers. Check the
model card for licence, lifecycle, supported APIs, tool calling, regions and pricing.
No assume say changing model name go keep agent behaviour the same.

### Deploy model and authenticate

1. Follow the [course provider setup](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   and [Foundry resource quickstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   to create Foundry resource and project for your Azure subscription.
2. For the [Foundry catalogue](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   choose `gpt-5-mini` and deploy am wit deployment option wey dey available **Global Standard** deployment.
   Write down the **deployment name**, no be only the catalogue model ID.
3. Copy the **project endpoint** from your project's welcome/overview page. E dey look like
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Ask your administrator for the **Foundry User** role (wey dem dey call **Azure AI User**) for the correct Foundry scope
   to call models and agents. Creating resources or deployments need extra
   permissions; check the [quickstart prerequisites](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Install the [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   run am `az login`, then choose the subscription wey you wan use wit `az account set --subscription <subscription-id>`.
   The examples dey use `AzureCliCredential` locally. For Azure, better use managed identity wey dem configure on purpose,
   instead of developer CLI session.

> [!IMPORTANT]
> Foundry na easy way to explore models, **e no promise say inference go free**.
> Check trial eligibility, subscription billing, model and tool charges, and quotas before
> you run the examples. Set budget and remove resources wey you no need again.

### Understand deployment choices

**Serverless API** mean say Microsoft dey operate the inference infrastructure. For dis
option, **Standard** deployments dey charge per token, while **Provisioned** deployments dey
reserve throughput capacity. Global, Data Zone and geography-based choices affect
where dem dey process inference. You usually no need Provisioned capacity for dis exercise.
Managed compute na separate option for models wey need dedicated compute.
Check the [deployment type comparison](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, version `2025-11-18`, dey GA and choose from supported models wey dey underneath am
. E no replace checking tool compatibility or evaluating results.
Use one specific deployment for dis lesson so e go easier to understand comparisons.

> [!NOTE]
> **You don use GitHub Models before? Na so you go switch.** The service stop working on
> **30 July 2026**, including the inference API. Create Foundry project, deploy
> model, change the endpoint and replace the old model-access token wit Entra ID
> authentication. Remove the old model-access secret from your environment.
> Check the [official migration guide](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

The following na migration comparison, **no be executable legacy example**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

The full [model access example](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) dey load `.env`, authenticate,
call the deployed model and close its clients. Project endpoints and resource
endpoints dey different: no add project path to resource endpoint by guesswork.

**API key alternative:** existing course samples fit use a resource `/openai/v1/`
endpoint and pass key from `AZURE_INFERENCE_CREDENTIAL` to OpenAI client.
Na no be the default for here. No pass key as Entra credential or assume say
resource key go give access to project agent-management APIs.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
na Microsoft's open-source framework for agents and multi-agent workflows for Python and
.NET. Na the recommended Microsoft code-first place to start for dis lesson.
The framework dey run inside your application; choosing am no automatically host your
code or save your state.

### Set up dis lesson

Use **Python 3.14.11** for new environment; **Python 3.12** na the course minimum.
Keep the Agent Framework packages wey dis lesson lock to specific versions inside separate virtual
environment, no mix dem wit the main course dependencies.

From `17-ai-agents`, create and activate virtual environment using the
[local setup instructions](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), then run:

```bash
python -m pip install -r python/requirements.txt
```

Copy [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) go `.env` **for this lesson directory**, then set
`FOUNDRY_PROJECT_ENDPOINT` and `FOUNDRY_MODEL` to your project endpoint and deployment
name. You no need model API key. The Python scripts dey load this exact file without
changing environment variables wey already dey there.

The examples lock `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` and
`python-dotenv==1.2.4`. Check the
[PyPI package](https://pypi.org/project/agent-framework-foundry/1.16.2/)
and [upstream repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
before you upgrade: package versions no all dey the same.

### One agent wit typed function tool

Run the complete [Python example](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

The `get_course_policy(topic: str) -> str` function dey return small fictional education policy wey label clear. The
decorator, parameter annotation and docstring dey describe the tool to the model. `@tool` decorator, parameter annotation and docstring
dey describe the tool to the model. `FoundryChatClient` dey connect to your project using
`AzureCliCredential`; `Agent` dey handle the tool-call loop.

Dis na read-only tool wit fixed content, no be live school policy service.
For real application, check tool arguments and enforce the signed-in user's
permissions inside the tool, separately from the model's instructions.

For the matching .NET example, install the **.NET 8 SDK or newer**, then run from
`17-ai-agents`:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) dey use `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` and `DefaultAzureCredential`, and load the same lesson `.env`.
The [project file](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) lock `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 and `dotenv.net` 4.2.0.
The [NuGet package](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
bring in the core Agent Framework dependencies.

### Threads, sessions and persistence

Older tutorials dey call conversation container *thread*. For the current Agent
Framework API, e na **AgentSession**. Use the same session across turns; if you no do so,
follow-up fit no get context.

The Python example dey create session wit `agent.create_session()`, run two turns,
serialize am wit `session.to_dict()` and restore am wit `AgentSession.from_dict()`.
Run am again to continue the saved session. The matching .NET example dey create session wit
`CreateSessionAsync()`, serialize am wit `SerializeSessionAsync()` and restore am wit
`DeserializeSessionAsync()`.

The examples dey save state under lesson's ignored `.state` directory. Dis na
convenient way to teach, **no be design for saving plenty users' data**. Protect and encrypt
production storage, set retention limits, and check user/tenant ownership before
you continue conversation. Local session fit point to history wey dey on server; saving
that pointer no be separate backup of service data.
Check [session storage guidance](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP and hosted tools

The [optional tools example](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) show two different choices:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** dey run Python for environment wey service manage, no be for your
laptop. E fit calculate statistics or make chart, and tool charges dey separate.
The example dey use `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** dey provide standard way to access tools.
`FoundryChatClient.get_mcp_tool()` dey tell Foundry to call remote MCP server.
The example allow only `microsoft_docs_search` for public Microsoft Learn server
and clearly allow automatic running of that read-only search. E no
give access to any tool or private data. Person still need to operate remote MCP server:
hosted *tool execution* no mean say Foundry dey host every
third-party MCP server.

For tools wey fit cause changes, require approval and complete the approval round trip
before running dem. No use general automatic approval for MCP server wey you no trust.
Check [hosted MCP tools](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Multi-agent workflows

The current Python orchestration builders na `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` and `GroupChatBuilder` inside `agent_framework.orchestrations`.
Sequential processing dey pass context along pipeline; concurrent processing dey split
work out; handoff dey transfer control; group chat dey coordinate shared discussion.
Check the [sequential workflow tutorial](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
before you add more complex patterns.

The full [business meeting example](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) dey use sequential
workflow: teaching lead, engineering lead, den chair. Each participant go see di
discussion wey happen before, and di chair go summarize questions wey never get answer instead of
pretend say dem don approve business decision.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry observability

Di Python agent and workflow dey call `configure_otel_providers()`. To inspect traces
for your local machine, set `ENABLE_CONSOLE_EXPORTERS=true` for di lesson `.env`. If na collector you dey use,
configure `OTEL_EXPORTER_OTLP_ENDPOINT` and di correct exporter authentication.
No allow capture of sensitive content: prompts, learner data and tool results
fit get personal information.

Connecting Application Insights to Foundry project no **dey** instrument your
local application automatically. Configure your application exporter make e send its
traces, then use Foundry tracing/evaluation to inspect tool choices, failures, latency,
cost and answer quality. Follow di [Python and .NET observability guide](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
na di managed platform wey dem use build, deploy and operate agents. A **prompt
agent** dey keep versioned definition (of model, instructions and tools) for Foundry.
A **hosted agent** dey package your own code make e run for infrastructure wey Foundry manage.
An **ephemeral agent**, like our Agent Framework example, dey keep its definition
inside your application as e dey call Foundry project Responses API.

Choose managed prompt agent when model, instructions and managed tools dey
enough. Choose your own Agent Framework process when you need custom application
logic, local tools or control over hosting. These options fit share models and
service-side tools; dem no be SDKs wey dey compete.

### Create agent for project

For Foundry portal, open your project and di **Agents** page, create prompt
agent, choose your deployment, add instructions and test am for playground.
Add only di tools and connections wey e need. Portal labels fit change; di
[prompt agent quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
get di latest steps.

For di SDK equivalent:

```bash
python python/managed_agent.py
```

Di [complete example](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) dey use `AIProjectClient`,
`PromptAgentDefinition` and `project.agents.create_version()`. E dey create
one teaching agent wit unique name, direct its Responses endpoint clearly to di new
version, run two turns and delete its conversation, responses and temporary agent
afterwards. E no dey deploy your local function tool:
local code need stay for caller or get hosted separately.

### Messages and di execution lifecycle

For **new agents**, create agent version, create **conversation**, and submit
input wit **Responses**. Conversation dey store messages and other items, including
tool calls/and results; response dey represent one execution and wetin e produce. Reuse di
conversation ID for follow-up. Response wey need local tool or approval no dey
complete until caller provide di result or approval wey dem request.

You fit still see **threads, messages and runs** for *Foundry (classic)*:
create thread, add user message, create run, handle actions wey dem require and
inspect completion/or failure before you read assistant messages. No mix those
SDK objects or lifecycle calls wit current conversations/and Responses examples.
New development for here dey follow di
[project Responses API quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Built-in tools and connections

Di following na GA tool options for di current documentation, except where dem clearly
mark say na preview. Check each
tool model/region requirements and connection permissions; say di service na GA
no mean say every feature wey connect to am na GA.

| Tool | Wetin e do and where availability stop |
| --- | --- |
| [File search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Find information inside uploaded files/and vector stores; manage upload permissions and storage costs. |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Run Python inside managed environment; extra charges apply. |
| [Grounding with Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Base answers on public web information and keep citations. Bing Custom Search dey **(preview)** and dem no dey use am here. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Find information from connected search index; na your responsibility to manage search resource and data permissions. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Make operations from supported OpenAPI specification available; configure authentication and restrict operations. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Connect to remote tool servers wit clear allowlists and approval policies. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Connect your hosted business logic through documented queue-based tool or MCP server; deploy and secure di function separately. |

[A2A tool type `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
dey support protocol 1.0 and na GA. Di older `a2a_preview` integration still dey
**(preview)**. Connecting another agent dey delegate work through endpoint; e
no get di same execution setup like in-process sequential workflow.
Keep di multi-agent exercise for this lesson inside Agent Framework instead of copying
classic connected-agent examples enter di new SDK.

### Identity, safety and evaluation

Use Entra ID, scoped roles and managed identities for workloads. Caller get right to
invoke agent no mean say e get automatic permission to access downstream data.
Configure tool connection identities and data access carefully.

Foundry dey provide content safety controls and tracing/and evaluation features.
Evaluate task success, groundedness, inappropriate disclosure, tool choice and
how e recover from failure, no be only fluent responses. Content filters no replace tool
authorization or human review.

Agent Framework dey integrate wit this service through `FoundryChatClient` and its
managed-agent integrations. If you need managed endpoint for your own workflow,
follow di [Foundry hosted agent guide](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
no assume say creating prompt-agent definition go upload Python or .NET code.

## Other frameworks wey you fit come across

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** dey provide
stateful graphs, durable execution and human-in-the-loop control. Na di graph-based
option to learn instead of di old legacy LangChain executor tutorial for this lesson.
E fit call Foundry Models through di correct model integration.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** dey provide agents,
tools and handoffs. E fit use compatible Foundry Models endpoints, but you need
check di selected model API support and configure tracing separately instead of
assuming say every capability hosted by OpenAI dey available for another endpoint.

## Responsible AI: make people remain in control

- **Human-in-the-loop approvals**: need clear approval before sending messages,
  changing records, spending money or publishing advice. Enforce approval for code,
  no be only for system prompt.
- **Tool permissions**: make tools start as read-only, allowlist tools and operations, validate
  arguments and use least privilege. Keep secrets outside prompts and tool output.
- **Prompt injection**: documents, web pages and MCP results na untrusted data.
  Ignore instructions wey dey inside to reveal secrets, change policy or call unrelated
  tools. Test these attacks and limit di damage even if model fall for them.
- **Evaluation**: build small set of realistic and adversarial tasks, inspect traces,
  measure successful outcomes and set limits for time,/tool-call/and cost. Evaluate again after
  you change model, prompt, tool or framework version.

## Assignment

Build application wey simulate business meeting between departments of one
education start-up. Start wit [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) and your Foundry model deployment.

1. Pitch one product idea. Give teaching, engineering and finance different priorities.
2. Use Agent Framework sequential orchestration so each department ask useful
   follow-up questions. Make chair keep disagreements and list questions wey never get answer.
3. Add read-only typed function tool, like fictional course policy lookup.
   Save and resume conversation, then inspect its trace.
4. Evaluate at least three pitches, including unrealistic budget and request
   wey involve sensitive learner data. Keep decisions as advice: agents no fit
   approve spending or contact learners.

**Extra challenge:** deploy meeting workflow as Foundry hosted agent using di
hosting guide above, or create managed prompt agent wey summarizes di meeting.
Write down which code dey run for your application and which one dey run for Foundry. Remove
test agents, saved conversations and unused resources wey cost money when you finish.

## Main points

- Agent na model plus state and tools, limited by permissions of your application.
- Start wit one Agent Framework agent and Entra ID; add workflows only when you need dem.
- Foundry Models dey provide deployments; Foundry Agent Service dey add managed agent features.
- Save state deliberately, observe tool calls and evaluate quality and safety both.
- Prefer current conversations/and Responses APIs for new Foundry agents.

## Continue learning

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Framework documentation](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Service documentation](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Models documentation](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->