[![AI agents lesson video (recorded before this December 2026 update)](../../../translated_images/en/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Building AI agents

## Introduction

AI agents combine a language model with tools and conversation state. Rather than only
suggesting what to do, an agent can choose an available tool, inspect its result and
decide what to do next. You, the developer, decide which actions it may take.

This lesson covers three complementary building blocks on Microsoft's platform:

- **Microsoft Agent Framework**: write and orchestrate agents in Python or .NET.
- **Foundry Agent Service**: use a managed service for agent definitions, conversations and tools.
- **Microsoft Foundry Models**: discover and deploy the models your agents call.

The original video introduces earlier frameworks. Follow the examples below for the
current implementation. Product and package information was checked on **4 December 2026**.

## Learning goals

After taking this lesson, you'll be able to:

- Explain the **LLM + state + tools** definition of an agent.
- Build an Agent Framework agent with a typed function tool and Microsoft Entra ID authentication.
- Preserve conversation state and coordinate several agents.
- Choose between running your own agent application and using Foundry Agent Service.
- Evaluate agent behaviour and protect tools with permissions and human approval.

## What are AI agents?

**AI agents allow large language models (LLMs) to perform tasks by giving them access
to state and tools.**

![An agent combines a language model, conversation state and tools to act on a user's request.](../../../translated_images/en/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Large language model** - The model interprets a request and proposes the next action.
The course text default is `gpt-6-luna` (Azure version `2026-09-22`), deployed under
a name you choose. Its published retirement is **11 March 2028**. A GA label does
not establish access in every region, tool compatibility, or a six-month guarantee.
Follow the [provider lifecycle review](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
then validate this lesson's agent tools and conversation state on your deployment.
Use Responses for reasoning with tools; Chat Completions function calls require
`reasoning_effort="none"` for this model.

**State** - Conversation history, tool results and application data provide context
for the next turn. State is not the same as model training, and it does not
automatically survive a process restart.

**Tools** - Functions, search services, APIs or other agents perform specific tasks.
The model requests a tool call; your application or the service executes it.
Giving a model a tool does not give it permission to bypass your application's access controls.

## When to use agents

Agents are useful when the next step depends on information discovered during a task.
An education assistant might retrieve course guidance, check lesson prerequisites and
ask a learner a clarifying question. A support agent might diagnose a problem and draft
a ticket for a person to approve.

Use ordinary code for a fixed calculation or predictable sequence. Use retrieval and a
single model call when you only need an answer grounded in documents. Multiple agents
add latency, cost and failure modes: start with one and add more only for a clear reason.

| Your need | A suitable starting point | What you operate |
| --- | --- | --- |
| Custom Python/.NET logic, explicit workflows and local tools | Microsoft Agent Framework | Your application, hosting, state storage and telemetry |
| Managed agent definitions, service-side tools and conversations | Foundry Agent Service | Agent configuration, access, evaluations and connected resources; Foundry operates the agent service |
| An existing graph-based application or another ecosystem | Other frameworks, such as LangGraph | Your application and framework integrations; Foundry can still supply models |

These are not mutually exclusive. Agent Framework can call Foundry Agent Service,
and Agent Framework code can be packaged as a Foundry hosted agent.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
provides a catalogue of models from Microsoft, OpenAI and other providers. Inspect a
model's card for its licence, lifecycle, supported APIs, tool calling, regions and pricing.
Do not assume that changing a model name preserves agent behaviour.

### Deploy a model and authenticate

1. Follow the [course provider setup](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   and [Foundry resource quickstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   to create a Foundry resource and project in your Azure subscription.
2. In the [Foundry catalogue](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   choose `gpt-6-luna` version `2026-09-22` and deploy it using an available **Global Standard** deployment.
   Record the **deployment name**, not just the catalogue model ID.
3. Copy the **project endpoint** from your project's welcome/overview page. It looks like
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Ask your administrator for the **Foundry User** role (previously **Azure AI User**) at the appropriate Foundry scope
   to invoke models and agents. Creating resources or deployments needs additional
   permissions; see the [quickstart prerequisites](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Install the [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   run `az login`, and select the intended subscription with `az account set --subscription <subscription-id>`.
   The examples use `AzureCliCredential` locally. In Azure, prefer a deliberately
   configured managed identity, rather than a developer's CLI session.

> [!IMPORTANT]
> Foundry is a low-friction way to explore models, **not a promise of free inference**.
> Check trial eligibility, subscription billing, model and tool charges, and quotas before
> running the examples. Set a budget and remove resources you no longer need.

### Understand deployment choices

**Serverless API** means Microsoft operates the inference infrastructure. Within that
option, **Standard** deployments charge per token, while **Provisioned** deployments
reserve throughput capacity. Global, Data Zone and geography-based choices affect
where inference is processed. Provisioned capacity is usually unnecessary for this exercise.
Managed compute is a separate option for models that need dedicated compute.
See the [deployment type comparison](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, version `2025-11-18`, is GA and selects among supported underlying
models. It is not a replacement for checking tool compatibility or evaluating results.
Use a specific deployment for this lesson so that comparisons are easier to interpret.

> [!NOTE]
> **Previously used GitHub Models? Here's how to switch.** The service retired on
> **30 July 2026**, including its inference API. Create a Foundry project, deploy a
> model, replace the endpoint and replace the old model-access token with Entra ID
> authentication. Remove the old model-access secret from your environment.
> See the [official migration guide](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

The following is a migration comparison, **not an executable legacy example**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

The complete [model access example](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) loads `.env`, authenticates,
calls the deployed model and closes its clients. Project endpoints and resource
endpoints are different: do not append a project path to a resource endpoint by guesswork.

**API key alternative:** existing course samples using a resource's `/openai/v1/`
endpoint may pass a key from `AZURE_INFERENCE_CREDENTIAL` to the OpenAI client.
This is not the default here. Do not pass a key as an Entra credential or assume a
resource key grants access to the project agent-management APIs.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
is Microsoft's open-source framework for agents and multi-agent workflows in Python and
.NET. It is the recommended Microsoft code-first starting point for this lesson.
The framework runs in your application; choosing it does not automatically host your
code or persist your state.

### Set up this lesson

Use **Python 3.14.11** for a new environment; **Python 3.12** is the course minimum.
Keep this lesson's pinned Agent Framework packages in a separate virtual
environment rather than mixing them with the root course dependencies.

From `17-ai-agents`, create and activate a virtual environment using the
[local setup instructions](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), then run:

```bash
python -m pip install -r python/requirements.txt
```

Copy [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) to `.env` **in this lesson directory**, then set
`FOUNDRY_PROJECT_ENDPOINT` and `FOUNDRY_MODEL` to your project endpoint and deployment
name. No model API key is needed. The Python scripts load this exact file without
overriding existing environment variables.

The examples pin `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` and
`python-dotenv==1.2.4`. Check the
[PyPI package](https://pypi.org/project/agent-framework-foundry/1.16.2/)
and [upstream repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
before upgrading: package versions are not all identical.

### A single agent with a typed function tool

Run the complete [Python example](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

The `get_course_policy(topic: str) -> str` function returns a small, clearly labelled
fictional education policy. The `@tool` decorator, parameter annotation and docstring
describe the tool to the model. `FoundryChatClient` connects to your project using
`AzureCliCredential`; `Agent` handles the tool-call loop.

This is a read-only tool with fixed content, not a live school policy service.
In a real application, validate tool arguments and enforce the signed-in user's
permissions inside the tool, independently of the model's instructions.

For the equivalent .NET example, install the **.NET 8 SDK or later**, then, from
`17-ai-agents`, run:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) uses `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` and `DefaultAzureCredential`, and loads the same lesson `.env`.
The [project file](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) pins `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 and `dotenv.net` 4.2.0.
The [NuGet package](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
brings in the core Agent Framework dependencies.

### Threads, sessions and persistence

Older tutorials call a conversation container a *thread*. In the current Agent
Framework API it is an **AgentSession**. Reuse a session across turns; otherwise a
follow-up may have no context.

The Python example creates a session with `agent.create_session()`, runs two turns,
serialises it with `session.to_dict()` and restores it with `AgentSession.from_dict()`.
Run it again to resume the saved session. The .NET equivalent creates a session with
`CreateSessionAsync()`, serialises it with `SerializeSessionAsync()` and restores it with
`DeserializeSessionAsync()`.

The examples save state under the lesson's ignored `.state` directory. This is a
teaching convenience, **not a multi-user persistence design**. Protect and encrypt
production storage, set retention limits, and check user/tenant ownership before
resuming a conversation. A local session may reference server-side history; saving
that reference is not an independent backup of the service's data.
See [session storage guidance](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP and hosted tools

The [optional tools example](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstrates two distinct choices:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** executes Python in a service-managed environment, not on your
laptop. It can calculate statistics or produce a chart, and has separate tool charges.
The example uses `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** exposes tools through a standard interface.
`FoundryChatClient.get_mcp_tool()` tells Foundry to call a remote MCP server.
The example allows only `microsoft_docs_search` on the public Microsoft Learn server
and explicitly permits automatic execution of that read-only search. It does not
grant access to arbitrary tools or private data. A remote MCP server still needs
someone to operate it: hosted *tool execution* does not mean Foundry hosts every
third-party MCP server.

For tools with side effects, require approval and implement the approval round trip
before execution. Never use blanket automatic approval for an untrusted MCP server.
See [hosted MCP tools](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Multi-agent workflows

Current Python orchestration builders are `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` and `GroupChatBuilder` in `agent_framework.orchestrations`.
Sequential processing passes context along a pipeline; concurrent processing fans
out work; handoff transfers control; group chat coordinates a shared discussion.
See the [sequential workflow tutorial](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
before adding more complex patterns.

The complete [business meeting example](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) uses a sequential
workflow: teaching lead, engineering lead, then chair. Each participant sees the
earlier discussion, and the chair summarises unresolved questions rather than
pretending that a business decision has been approved.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry observability

The Python agent and workflow call `configure_otel_providers()`. To inspect traces
locally, set `ENABLE_CONSOLE_EXPORTERS=true` in the lesson `.env`. For a collector,
configure `OTEL_EXPORTER_OTLP_ENDPOINT` and the appropriate exporter authentication.
Leave sensitive content capture disabled: prompts, learner data and tool results
may contain personal information.

Connecting Application Insights to a Foundry project does **not** instrument your
local application automatically. Configure your application's exporter to send its
traces, and use Foundry tracing/evaluation to inspect tool choices, failures, latency,
cost and answer quality. Follow the [Python and .NET observability guide](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
is the managed platform for building, deploying and operating agents. A **prompt
agent** stores a versioned definition (model, instructions and tools) in Foundry.
A **hosted agent** packages your own code to run on Foundry-managed infrastructure.
An **ephemeral agent**, such as our Agent Framework example, keeps its definition
in your application while calling the Foundry project Responses API.

Choose a managed prompt agent when a model, instructions and managed tools are
enough. Choose your own Agent Framework process when you need custom application
logic, local tools or control over hosting. These paths can share models and
service-side tools; they are not competing SDKs.

### Create an agent in a project

In the Foundry portal, open your project and its **Agents** page, create a prompt
agent, select your deployment, add instructions and try it in the playground.
Add only the tools and connections it needs. Portal labels can change; the
[prompt agent quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
contains the current steps.

For the SDK equivalent:

```bash
python python/managed_agent.py
```

The [complete example](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) uses `AIProjectClient`,
`PromptAgentDefinition` and `project.agents.create_version()`. It creates a
uniquely named teaching agent, explicitly routes its Responses endpoint to the new
version, runs two turns and deletes its conversation, responses and temporary agent
afterwards. It does not deploy your local function tool:
local code must remain in a caller or be separately hosted.

### Messages and the execution lifecycle

For **new agents**, create an agent version, create a **conversation**, and submit
input using **Responses**. A conversation stores messages and other items, including
tool calls/results; a response represents an execution and its output. Reuse the
conversation ID for a follow-up. A response needing a local tool or approval is not
complete until the caller supplies the requested result or approval.

You may still encounter **threads, messages and runs** in *Foundry (classic)*:
create a thread, add a user message, create a run, handle required actions and
inspect completion/failure before reading the assistant messages. Do not mix those
SDK objects or lifecycle calls with the current conversations/Responses examples.
New development here follows the
[project Responses API quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Built-in tools and connections

The following are GA tool paths in the current documentation, except where explicitly
marked preview. Check each
tool's model/region requirements and connection permissions; the service being GA
does not make every associated feature GA.

| Tool | Purpose and availability boundary |
| --- | --- |
| [File search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Retrieve from uploaded files/vector stores; manage upload permissions and storage costs. |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Execute Python in a managed environment; additional charges apply. |
| [Grounding with Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Ground answers in public web information and preserve citations. Bing Custom Search is **(preview)** and is not used here. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Retrieve from a connected search index; the search resource and its data permissions remain your responsibility. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Expose operations from a supported OpenAPI specification; configure authentication and restrict operations. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Connect remote tool servers with explicit allowlists and approval policies. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Connect your hosted business logic through the documented queue-based tool or an MCP server; deploy and secure the function separately. |

[A2A tool type `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
supports protocol 1.0 and is GA. The older `a2a_preview` integration remains
**(preview)**. Connecting another agent delegates work across an endpoint; it does
not provide the same execution semantics as an in-process sequential workflow.
Keep this lesson's multi-agent exercise in Agent Framework rather than copying
classic connected-agent examples into the new SDK.

### Identity, safety and evaluation

Use Entra ID, scoped roles and managed identities for workloads. A caller's right to
invoke an agent does not automatically authorise access to its downstream data.
Configure tool connection identities and data access deliberately.

Foundry provides content safety controls and tracing/evaluation capabilities.
Evaluate task success, groundedness, inappropriate disclosure, tool choice and
failure recovery, not just fluent responses. Content filters do not replace tool
authorisation or human review.

Agent Framework integrates with this service through `FoundryChatClient` and its
managed-agent integrations. If you need a managed endpoint for your own workflow,
follow the [Foundry hosted agent guide](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
do not assume that creating a prompt-agent definition uploads Python or .NET code.

## Other frameworks you may meet

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** provides
stateful graphs, durable execution and human-in-the-loop control. It is the graph-based
option to learn instead of this lesson's former legacy LangChain executor tutorial.
It can call Foundry Models through the appropriate model integration.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** provides agents,
tools and handoffs. It can use compatible Foundry Models endpoints, but you must
check the selected model's API support and configure tracing separately rather than
assuming every OpenAI-hosted capability exists on another endpoint.

## Responsible AI: keep people in control

- **Human-in-the-loop approvals**: require explicit approval before sending messages,
  changing records, spending money or publishing advice. Enforce approval in code,
  not only in the system prompt.
- **Tool permissions**: start read-only, allowlist tools and operations, validate
  arguments and apply least privilege. Keep secrets outside prompts and tool output.
- **Prompt injection**: documents, web pages and MCP results are untrusted data.
  Ignore embedded instructions to reveal secrets, change policy or call unrelated
  tools. Test these attacks and constrain the impact even when the model is fooled.
- **Evaluation**: build a small set of realistic and adversarial tasks, inspect traces,
  measure successful outcomes and set time/tool-call/cost limits. Re-evaluate after
  changing a model, prompt, tool or framework version.

## Assignment

Build an application that simulates a business meeting between departments of an
education start-up. Start with [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) and your Foundry model deployment.

1. Pitch a product idea. Give teaching, engineering and finance distinct priorities.
2. Use Agent Framework sequential orchestration so each department asks useful
   follow-up questions. Have the chair preserve disagreements and list unanswered questions.
3. Add a read-only typed function tool, such as a fictional course policy lookup.
   Save and resume a conversation, and inspect its trace.
4. Evaluate at least three pitches, including an unrealistic budget and a request
   involving sensitive learner data. Keep decisions advisory: the agents cannot
   authorise spending or contact learners.

**Stretch goal:** deploy the meeting workflow as a Foundry hosted agent using the
hosting guide above, or create a managed prompt agent that summarises the meeting.
Document which code runs in your application and which runs in Foundry. Remove
test agents, stored conversations and unused billable resources when finished.

## Key takeaways

- An agent is a model plus state and tools, bounded by your application's permissions.
- Start with one Agent Framework agent and Entra ID; introduce workflows only when needed.
- Foundry Models supplies deployments; Foundry Agent Service adds managed agent capabilities.
- Persist state deliberately, observe tool calls and evaluate both quality and safety.
- Prefer current conversations/Responses APIs for new Foundry agents.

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
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->