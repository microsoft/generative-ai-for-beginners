[![Video wey teach AI agents (wey record before dis December 2026 update)](../../../translated_images/pcm/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Building AI agents

## Introduction

AI agents dey combine language model wit tools and conversation state. Instead make dem only
suggest wetin person suppose do, agent fit choose tool wey dey available, check wetin e return and
decide wetin to do next. Na you, as developer, go decide the actions wey e fit take.

Dis lesson cover three building blocks wey dey work together for Microsoft's platform:

- **Microsoft Agent Framework**: write and arrange agents for Python or .NET.
- **Foundry Agent Service**: use managed service for agent definitions, conversations and tools.
- **Microsoft Foundry Models**: find and deploy the models wey your agents go call.

The original video introduce frameworks wey come before. Follow the examples below for
the current implementation. We check product and package information on **4 December 2026**.

## Wetin you go learn

After you finish dis lesson, you go fit:

- Explain the **LLM + state + tools** definition of agent.
- Build Agent Framework agent wey get typed function tool and Microsoft Entra ID authentication.
- Keep conversation state and coordinate plenty agents.
- Choose whether to run your own agent application or use Foundry Agent Service.
- Check agent behaviour and protect tools wit permissions and human approval.

## Wetin be AI agents?

**AI agents let large language models (LLMs) do tasks by giving dem access
to state and tools.**

![Agent dey combine language model, conversation state and tools to act on wetin user request.](../../../translated_images/pcm/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Large language model** - The model dey understand request and suggest the next action.
The default version for the course text na `gpt-6-luna` (Azure version `2026-09-22`), wey deploy under
name wey you choose. Dem plan to retire am on **11 March 2028**. GA label no
mean say e dey available for every region, say e fit work wit every tool, or say dem guarantee am for six months.
Follow the [provider lifecycle review](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
then test the agent tools and conversation state for dis lesson on your deployment.
Use Responses for reasoning wit tools; function calls for Chat Completions need
`reasoning_effort="none"` for dis model.

**State** - Conversation history, tool results and application data dey provide context
for the next turn. State no be the same thing as model training, and e no
automatically remain after process restart.

**Tools** - Functions, search services, APIs or other agents dey do specific tasks.
The model dey request tool call; your application or the service go run am.
Giving model tool no mean say e get permission to bypass your application's access controls.

## When to use agents

Agents dey useful when the next step depend on information wey dem discover while doing task.
Education assistant fit find course guidance, check lesson prerequisites and
ask learner question to clear things. Support agent fit diagnose problem and prepare
ticket make person approve am.

Use ordinary code for fixed calculation or sequence wey dey predictable. Use retrieval and one
model call if na only answer wey rely on documents you need. Plenty agents dey add
delay, cost and ways things fit fail: start wit one, add more only if clear reason dey.

| Wetin you need | Good place to start | Wetin you go manage |
| --- | --- | --- |
| Custom Python/.NET logic, workflows wey you control, and local tools | Microsoft Agent Framework | Your application, hosting, state storage and telemetry |
| Agent definitions, tools and conversations wey service manage | Foundry Agent Service | Agent configuration, access, evaluations and connected resources; Foundry dey operate the agent service |
| Graph-based application wey you already get or another ecosystem | Other frameworks, like LangGraph | Your application and framework integrations; Foundry still fit provide models |

You no need choose only one. Agent Framework fit call Foundry Agent Service,
and you fit package Agent Framework code as Foundry hosted agent.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
dey provide catalogue of models from Microsoft, OpenAI and other providers. Check the
model card for licence, lifecycle, supported APIs, tool calling, regions and price.
No assume say changing model name go keep agent behaviour the same.

### Deploy model and sign in

1. Follow the [course provider setup](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   and [Foundry resource quickstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   to create Foundry resource and project inside your Azure subscription.
2. For the [Foundry catalogue](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   choose `gpt-6-luna` version `2026-09-22` and deploy am with one **Global Standard** deployment wey dey available.
   Write down the **deployment name**, no be only the catalogue model ID.
3. Copy the **project endpoint** from the welcome/overview page of your project. E dey look like
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Ask your administrator for the **Foundry User** role (wey dem call before **Azure AI User**) for the correct Foundry scope
   to use models and agents. Creating resources or deployments need extra
   permissions; check the [quickstart prerequisites](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Install the [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   run am `az login`, then choose the subscription wey you intend to use wit `az account set --subscription <subscription-id>`.
   The examples dey use `AzureCliCredential` for local use. For Azure, e better make you use managed identity wey dem
   configure on purpose, instead of developer CLI session.

> [!IMPORTANT]
> Foundry na easy way to explore models, **e no promise say inference go free**.
> Check trial eligibility, subscription billing, model and tool charges, and quotas before
> you run the examples. Set budget and remove resources wey you no need again.

### Understand deployment choices

**Serverless API** mean say Microsoft dey operate inference infrastructure. For dis
option, **Standard** deployment dey charge per token, while **Provisioned** deployment dey
reserve throughput capacity. Global, Data Zone and geography-based choices affect
where dem process inference. You usually no need Provisioned capacity for dis exercise.
Managed compute na separate option for models wey need dedicated compute.
See the [deployment type comparison](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, version `2025-11-18`, don reach GA and choose from supported underlying
models. E no replace checking tool compatibility or evaluating results.
Use specific deployment for dis lesson so say e go easier to understand comparisons.

> [!NOTE]
> **You dey use GitHub Models before? Na so you fit switch.** The service retire on
> **30 July 2026**, including its inference API. Create Foundry project, deploy
> model, change the endpoint and replace the old model-access token wit Entra ID
> authentication. Remove the old model-access secret from your environment.
> See the [official migration guide](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

The following na comparison to help migration, **no be old example wey you fit run**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

The complete [model access example](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) dey load `.env`, authenticate,
call the deployed model and close its clients. Project endpoints and resource
endpoints no be the same: no just add project path to resource endpoint by guesswork.

**API key alternative:** existing course samples wey use resource `/openai/v1/`
endpoint fit pass key from `AZURE_INFERENCE_CREDENTIAL` to OpenAI client.
Dis no be the default here. No pass key as Entra credential or assume say
resource key go give access to project agent-management APIs.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
na Microsoft's open-source framework for agents and multi-agent workflows for Python and
.NET. Na the recommended Microsoft code-first place to start for dis lesson.
The framework dey run inside your application; choosing am no mean say e go automatically host your
code or save your state.

### Set up dis lesson

Use **Python 3.14.11** for new environment; **Python 3.12** na the minimum version for the course.
Keep the Agent Framework packages pinned for dis lesson inside separate virtual
environment instead of mixing dem wit the main course dependencies.

From `17-ai-agents`, create and activate virtual environment using the
[local setup instructions](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), then run:

```bash
python -m pip install -r python/requirements.txt
```

Copy [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) go `.env` **for dis lesson directory**, then set
`FOUNDRY_PROJECT_ENDPOINT` and `FOUNDRY_MODEL` to your project endpoint and deployment
name. You no need model API key. The Python scripts dey load dis exact file without
changing environment variables wey already dey set.

The examples dey pin `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` and
`python-dotenv==1.2.4`. Check
[PyPI package](https://pypi.org/project/agent-framework-foundry/1.16.2/)
and [upstream repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
before you upgrade: the package versions no all be the same.

### One agent wit typed function tool

Run the complete [Python example](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

The `get_course_policy(topic: str) -> str` function dey return small fictional education policy wey clearly get label. The
decorator, parameter annotation and docstring `@tool` dey describe the tool to the model.
dey connect to your project wit `FoundryChatClient` dey handle the tool-call loop.
`AzureCliCredential`; `Agent` Dis na read-only tool wey get fixed content, no be live school policy service.

For real application, check tool arguments and enforce the signed-in user's
permissions inside the tool, separate from the model's instructions.
For the matching .NET example, install the

NET 8 SDK or newer **.then, from**, , run:
`17-ai-agents`Program.cs

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[dey use](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) and `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` , and load the same lesson `DefaultAzureCredential`The `.env`.
project file [dey pin](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 1.21.0 and `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` The `dotenv.net` 4.2.0.
NuGet package [dey include the main Agent Framework dependencies.](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
Threads, sessions and persistence

### Older tutorials dey call conversation container

thread *For the current Agent*. Framework API e be
AgentSession **Reuse session across turns; if no be so,**. follow-up fit no get context.
The Python example dey create session wit

, run two turns, `agent.create_session()`serialize am wit
and restore am wit `session.to_dict()` Run am again to continue the saved session. The .NET example dey create session wit `AgentSession.from_dict()`.
, serialize am wit
`CreateSessionAsync()`and restore am wit `SerializeSessionAsync()` The examples dey save state inside the lesson's ignored
`DeserializeSessionAsync()`.

directory. Dis na `.state` something wey make teaching easy,
no be design for saving data for plenty users **Protect and encrypt**. production storage, set retention limits, and check user
tenant ownership before/you continue conversation. Local session fit point to history wey dey for server; saving
that reference no be separate backup of the service data.
See
session storage guidance [MCP and hosted tools](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### The

optional tools example [dey show two different choices:](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) Code interpreter

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**dey run Python inside environment wey service manage, no be on your** laptop. E fit calculate statistics or create chart, and tool charges dey separate.
The example dey use
Model Context Protocol `FoundryChatClient.get_code_interpreter_tool()`.

**MCP (dey make tools available through standard interface.)** dey tell Foundry to call remote MCP server.
`FoundryChatClient.get_mcp_tool()` The example dey allow only
for the public Microsoft Learn server `microsoft_docs_search` and clearly allow automatic use of that read-only search. E no
give access to any tool or private data. Person still need to operate remote
MCP server: hosted
tool execution *no mean say Foundry dey host every* third-party MCP server.
For tools wey fit cause side effects, ask for approval and do the approval round trip

before you run am. No ever use automatic approval for untrusted MCP server.
See
hosted MCP tools [Multi-agent workflows](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### The current Python orchestration builders na

and `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` inside `GroupChatBuilder` Sequential processing dey pass context through pipeline; concurrent processing dey spread work out wid}} 21:45 `agent_framework.orchestrations`.
concurrent agents.
handover dey pass control; group chat dey help people coordinate one shared discussion.
See [sequential workflow tutorial](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
before you add more complex patterns.

The complete [business meeting example](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) dey use one sequential
workflow: teaching lead, engineering lead, then chair. Each participant fit see the
earlier discussion, and the chair dey summarise questions wey never get answer instead of
pretending say dem don approve business decision.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry monitoring

The Python agent and workflow dey call `configure_otel_providers()`. To check traces
for your own computer, set `ENABLE_CONSOLE_EXPORTERS=true` for the lesson `.env`. If na collector you dey use,
configure `OTEL_EXPORTER_OTLP_ENDPOINT` and the correct exporter authentication.
No allow sensitive content capture: prompts, learner data and tool results
fit get personal information.

Connecting Application Insights to one Foundry project no **dey** instrument your
local application by itself. Configure your application's exporter make e send
its traces, and use Foundry tracing/evaluation to check tool choices, failures, latency,
cost and answer quality. Follow the [Python and .NET observability guide](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
na the managed platform for building, deploying and operating agents. One **prompt
agent** dey store one versioned definition (of model, instructions and tools) inside Foundry.
One **hosted agent** dey package your own code to run for infrastructure wey Foundry manage.
One **ephemeral agent**, like our Agent Framework example, dey keep its definition
inside your application as e dey call Foundry project Responses API.

Choose managed prompt agent when model, instructions and managed tools
don reach. Choose your own Agent Framework process when you need custom application
logic, local tools or control over hosting. These options fit share models and
service-side tools; dem no be competing SDKs.

### Create agent inside project

For Foundry portal, open your project and its **Agents** page, create prompt
agent, choose your deployment, add instructions and test am for playground.
Add only the tools and connections wey e need. Portal labels fit change; the
[prompt agent quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
get the current steps.

For the SDK version:

```bash
python python/managed_agent.py
```

The [complete example](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) dey use `AIProjectClient`,
`PromptAgentDefinition` and `project.agents.create_version()`. E dey create one
teaching agent with unique name, clearly direct its Responses endpoint to the new
version, run two turns and delete its conversation, responses and temporary agent
afterwards. E no deploy your local function tool:
local code gats remain for caller or make dem host am separately.

### Messages and how execution dey happen

For **new agents**, create agent version, create **conversation**, and submit
input with **Responses**. Conversation dey store messages and other items, including
tool calls/and results; response dey represent one execution and wetin e produce. Reuse the
conversation ID for follow-up. Response wey need local tool or approval no
complete until caller provide the requested result or approval.

You fit still see **threads, messages and runs** for *Foundry (classic)*:
create thread, add user message, create run, handle actions wey dem request and
check say e don complete/or fail before you read assistant messages. No mix those
SDK objects or lifecycle calls with current conversations/and Responses examples.
New development here dey follow the
[project Responses API quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Built-in tools and connections

The following na GA tool options for current documentation, except where dem clearly
mark say na preview. Check each
tool's model/and region requirements and connection permissions; say service get GA status
no mean every related feature get GA status.

| Tool | Wetin e dey do and availability limit |
| --- | --- |
| [File search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Find information from uploaded files/and vector stores; manage upload permissions and storage costs. |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Run Python for managed environment; extra charges dey apply. |
| [Grounding with Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Ground answers for public web information and keep citations. Bing Custom Search dey **(preview)** and we no dey use am here. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Find information from connected search index; na you dey responsible for the search resource and permission to access its data. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Make operations from supported OpenAPI specification available; configure authentication and limit operations. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Connect remote tool servers with clear allowlists and approval policies. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Connect your hosted business logic through the documented queue-based tool or MCP server; deploy and secure the function separately. |

[A2A tool type `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
dey support protocol 1.0 and get GA status. The older `a2a_preview` integration still dey
**(preview)**. Connecting another agent dey delegate work across endpoint; e
no provide the same execution behaviour as sequential workflow wey dey run inside one process.
Keep this lesson's multi-agent exercise for Agent Framework instead of copying
classic connected-agent examples enter the new SDK.

### Identity, safety and evaluation

Use Entra ID, roles with limited scope and managed identities for workloads. Caller get right to
call agent no mean say dem automatically get permission to access its downstream data.
Configure tool connection identities and data access with care.

Foundry get content safety controls and tracing/evaluation features.
Evaluate whether task succeed, whether answers get grounding, whether dem reveal wrong things, tool choice and
how dem recover from failure—not only whether answers sound smooth. Content filters no replace tool
authorisation or human review.

Agent Framework dey connect with this service through `FoundryChatClient` and its
managed-agent integrations. If you need managed endpoint for your own workflow,
follow the [Foundry hosted agent guide](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
no assume say creating prompt-agent definition dey upload Python or .NET code.

## Other frameworks wey you fit see

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** dey provide
stateful graphs, durable execution and human-in-the-loop control. Na the graph-based
option wey you fit learn instead of this lesson's former legacy LangChain executor tutorial.
E fit call Foundry Models through the correct model integration.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** dey provide agents,
tools and handoffs. E fit use compatible Foundry Models endpoints, but you gats
check the API support for the model wey you choose and configure tracing separately instead of
assuming say every OpenAI-hosted feature dey available for another endpoint.

## Responsible AI: make people stay in control

- **Human-in-the-loop approvals**: need clear approval before sending messages,
  changing records, spending money or publishing advice. Enforce approval inside code,
  no be only for system prompt.
- **Tool permissions**: make you start with read-only, allowlist tools and operations, validate
  arguments and use only the minimum permissions wey dem need. Keep secrets outside prompts and tool output.
- **Prompt injection**: documents, web pages and MCP results na data wey you no fit trust.
  Ignore instructions inside dem wey tell you to reveal secrets, change policy or call unrelated
  tools. Test these attacks and limit the damage even if model fall for the trick.
- **Evaluation**: make small set of realistic tasks and tasks designed to attack the system, check traces,
  measure successful results and set limits for time,/tool-call/and cost. Evaluate again after
  you change model, prompt, tool or framework version.

## Assignment

Build application wey simulate business meeting between departments for one
education start-up. Start with [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) and your Foundry model deployment.

1. Pitch one product idea. Give teaching, engineering and finance different priorities.
2. Use Agent Framework sequential orchestration so each department ask useful
   follow-up questions. Make the chair keep disagreements and list questions wey never get answer.
3. Add read-only typed function tool, like lookup for fictional course policy.
   Save and continue conversation later, then check its trace.
4. Evaluate at least three pitches, including unrealistic budget and request
   wey involve sensitive learner data. Keep decisions as advice: agents no fit
   approve spending or contact learners.

**Extra challenge:** deploy the meeting workflow as Foundry hosted agent with the
hosting guide above, or create managed prompt agent wey dey summarise the meeting.
Write down which code dey run inside your application and which one dey run for Foundry. Remove
test agents, saved conversations and billable resources wey you no dey use when you finish.

## Main points

- Agent na model plus state and tools, with limits set by your application's permissions.
- Start with one Agent Framework agent and Entra ID; add workflows only when you need dem.
- Foundry Models dey provide deployments; Foundry Agent Service dey add managed agent features.
- Save state on purpose, observe tool calls and evaluate quality and safety both.
- For new Foundry agents,/prefer current conversations and Responses APIs.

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