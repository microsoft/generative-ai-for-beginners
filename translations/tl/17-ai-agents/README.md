[![Video ng aralin tungkol sa mga AI agent (naitala bago ang update na ito noong Disyembre 2026)](../../../translated_images/tl/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Pagbuo ng mga AI agent

## Panimula

Pinagsasama ng mga AI agent ang isang language model, mga tool at estado ng pag-uusap. Sa halip na
magmungkahi lamang ng gagawin, maaaring pumili ang isang agent ng available na tool, suriin ang resulta nito at
magpasya sa susunod na gagawin. Ikaw, bilang developer, ang magpapasya kung anong mga aksyon ang maaari nitong gawin.

Saklaw ng araling ito ang tatlong magkakatugmang bahagi ng platform ng Microsoft:

- **Microsoft Agent Framework**: magsulat at mag-orchestrate ng mga agent sa Python o .NET.
- **Foundry Agent Service**: gumamit ng managed service para sa mga depinisyon ng agent, pag-uusap at tool.
- **Microsoft Foundry Models**: tuklasin at i-deploy ang mga model na tinatawag ng iyong mga agent.

Ipinapakilala ng orihinal na video ang mga naunang framework. Sundin ang mga halimbawa sa ibaba para sa
kasalukuyang implementasyon. Ang impormasyon tungkol sa produkto at package ay nasuri noong **4 Disyembre 2026**.

## Mga layunin sa pagkatuto

Pagkatapos ng araling ito, magagawa mong:

- Ipaliwanag ang **LLM + estado + mga tool** bilang depinisyon ng isang agent.
- Bumuo ng Agent Framework agent na may typed function tool at Microsoft Entra ID authentication.
- Panatilihin ang estado ng pag-uusap at pag-ugnayin ang ilang agent.
- Pumili sa pagitan ng pagpapatakbo ng sarili mong agent application at paggamit ng Foundry Agent Service.
- Suriin ang gawi ng agent at protektahan ang mga tool gamit ang mga pahintulot at pag-apruba ng tao.

## Ano ang mga AI agent?

**Binibigyang-daan ng mga AI agent ang malalaking language model (LLM) na magsagawa ng mga gawain sa pamamagitan ng pagbibigay sa kanila ng access
sa estado at mga tool.**

![Pinagsasama ng isang agent ang language model, estado ng pag-uusap at mga tool upang tumugon sa kahilingan ng user.](../../../translated_images/tl/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Malaking language model** - Binibigyang-kahulugan ng model ang isang kahilingan at nagmumungkahi ng susunod na aksyon.
Kabilang sa mga halimbawa sa katalogo ng Foundry ang `gpt-5-mini` (bersyon `2025-08-07`),
`gpt-5.4-mini` (bersyon `2026-03-17`) at `Llama-3.3-70B-Instruct`. Ang mga ito ay
karaniwang available (GA) sa sinuring
[talahanayan ng lifecycle ng mga model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
Hindi nangangahulugan ang GA na available sa bawat rehiyon o compatible sa bawat tool. Ginagamit ng araling ito
ang default ng kurso, `gpt-5-mini`, na naka-deploy sa ilalim ng pangalang pinili mo.

**Estado** - Nagbibigay ng konteksto ang history ng pag-uusap, mga resulta ng tool at data ng application
para sa susunod na turn. Ang estado ay hindi katulad ng model training, at hindi ito
awtomatikong nananatili matapos i-restart ang isang proseso.

**Mga tool** - Nagsasagawa ng mga partikular na gawain ang mga function, search service, API o iba pang agent.
Humihiling ang model ng tool call; isinasagawa ito ng iyong application o ng service.
Ang pagbibigay ng tool sa isang model ay hindi nagbibigay rito ng pahintulot na lampasan ang mga access control ng iyong application.

## Kailan gagamit ng mga agent

Kapaki-pakinabang ang mga agent kapag nakadepende ang susunod na hakbang sa impormasyong natuklasan habang gumagawa ng isang gawain.
Maaaring kumuha ang isang education assistant ng gabay sa kurso, suriin ang mga prerequisite ng aralin at
magtanong sa mag-aaral upang linawin ang isang bagay. Maaaring mag-diagnose ang isang support agent ng problema at gumawa ng draft
ng ticket para aprubahan ng isang tao.

Gumamit ng ordinaryong code para sa isang nakapirming pagkalkula o predictable na pagkakasunod-sunod. Gumamit ng retrieval at
isang model call kapag sagot lamang na nakabatay sa mga dokumento ang kailangan mo. Ang maraming agent
ay nagdaragdag ng latency, gastos at mga posibleng pagkabigo: magsimula sa isa at magdagdag lamang kung may malinaw na dahilan.

| Ang iyong pangangailangan | Angkop na panimulang punto | Ang iyong pinapatakbo |
| --- | --- | --- |
| Custom na Python/.NET na lohika, tahasang workflow at mga lokal na tool | Microsoft Agent Framework | Ang iyong application, hosting, imbakan ng estado at telemetry |
| Mga managed na depinisyon ng agent, service-side na tool at pag-uusap | Foundry Agent Service | Configuration ng agent, access, mga pagsusuri at nakakonektang resource; ang Foundry ang nagpapatakbo ng agent service |
| Isang umiiral na graph-based na application o ibang ecosystem | Iba pang framework, gaya ng LangGraph | Ang iyong application at mga integrasyon ng framework; maaari pa ring magbigay ng mga model ang Foundry |

Hindi kailangang isa lamang sa mga ito ang piliin. Maaaring tawagin ng Agent Framework ang Foundry Agent Service,
at maaaring i-package ang Agent Framework code bilang Foundry hosted agent.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
ay nagbibigay ng katalogo ng mga model mula sa Microsoft, OpenAI at iba pang provider. Suriin ang
card ng isang model para sa lisensya, lifecycle, mga sinusuportahang API, tool calling, mga rehiyon at pagpepresyo nito.
Huwag ipagpalagay na mananatiling pareho ang gawi ng agent kapag binago ang pangalan ng model.

### Mag-deploy ng model at mag-authenticate

1. Sundin ang [setup ng provider ng kurso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   at [quickstart ng Foundry resource](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   upang gumawa ng Foundry resource at project sa iyong Azure subscription.
2. Sa [katalogo ng Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   piliin ang `gpt-5-mini` at i-deploy ito gamit ang isang available na **Global Standard** deployment.
   Itala ang **pangalan ng deployment**, hindi lamang ang model ID sa katalogo.
3. Kopyahin ang **project endpoint** mula sa welcome/overview page ng iyong project. Ganito ang hitsura nito:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Hilingin sa iyong administrator ang **Foundry User** na role (dating **Azure AI User**) sa naaangkop na Foundry scope
   upang tumawag ng mga model at agent. Nangangailangan ng karagdagang
   pahintulot ang paggawa ng mga resource o deployment; tingnan ang [mga prerequisite ng quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. I-install ang [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   patakbuhin ang `az login`, at piliin ang nilalayong subscription gamit ang `az account set --subscription <subscription-id>`.
   Gumagamit ang mga halimbawa ng `AzureCliCredential` nang lokal. Sa Azure, mas mainam ang sadyang
   na-configure na managed identity kaysa sa CLI session ng developer.

> [!IMPORTANT]
> Madaling paraan ang Foundry upang tuklasin ang mga model, **hindi ito pangako ng libreng inference**.
> Suriin ang eligibility sa trial, pagsingil sa subscription, mga singil sa model at tool, at mga quota bago
> patakbuhin ang mga halimbawa. Magtakda ng budget at alisin ang mga resource na hindi mo na kailangan.

### Unawain ang mga pagpipilian sa deployment

**Serverless API** ay nangangahulugang Microsoft ang nagpapatakbo ng inference infrastructure. Sa ilalim ng
pagpipiliang iyon, ang mga **Standard** deployment ay naniningil kada token, samantalang ang mga **Provisioned** deployment
ay naglalaan ng throughput capacity. Ang mga pagpipiliang Global, Data Zone at nakabatay sa heograpiya ay nakakaapekto sa
kung saan pinoproseso ang inference. Karaniwang hindi kailangan ang provisioned capacity para sa pagsasanay na ito.
Hiwalay na pagpipilian ang managed compute para sa mga model na nangangailangan ng dedikadong compute.
Tingnan ang [paghahambing ng mga uri ng deployment](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, bersyon `2025-11-18`, ay GA at pumipili mula sa mga sinusuportahang underlying model.
Hindi nito pinapalitan ang pagsuri sa compatibility ng tool o pagsusuri sa mga resulta.
Gumamit ng partikular na deployment para sa araling ito upang mas madaling bigyang-kahulugan ang mga paghahambing.

> [!NOTE]
> **Nagamit mo na ba ang GitHub Models? Narito kung paano lumipat.** Itinigil ang service noong
> **30 Hulyo 2026**, kasama ang inference API nito. Gumawa ng Foundry project, mag-deploy ng
> model, palitan ang endpoint at palitan ang lumang model-access token ng Entra ID
> authentication. Alisin ang lumang model-access secret sa iyong environment.
> Tingnan ang [opisyal na gabay sa migration](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Ang sumusunod ay paghahambing para sa migration, **hindi isang napapatakbong legacy na halimbawa**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Ang kumpletong [halimbawa ng model access](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) ay naglo-load ng `.env`, nag-a-authenticate,
tumatawag sa naka-deploy na model at nagsasara ng mga client nito. Magkaiba ang mga project endpoint at resource
endpoint: huwag magdagdag ng project path sa resource endpoint sa pamamagitan lamang ng paghula.

**Alternatibong API key:** ang mga umiiral na sample ng kurso na gumagamit ng `/openai/v1/`
endpoint ng isang resource ay maaaring magpasa ng key mula sa `AZURE_INFERENCE_CREDENTIAL` patungo sa OpenAI client.
Hindi ito ang default dito. Huwag magpasa ng key bilang Entra credential o ipagpalagay na ang
resource key ay nagbibigay ng access sa mga API para sa pamamahala ng project agent.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
ay open-source framework ng Microsoft para sa mga agent at multi-agent workflow sa Python at
.NET. Ito ang inirerekomendang code-first na panimulang punto ng Microsoft para sa araling ito.
Tumatakbo ang framework sa iyong application; hindi awtomatikong iho-host ng pagpili rito ang iyong
code o pananatilihin ang iyong estado.

### I-set up ang araling ito

Gumamit ng **Python 3.11+**. Bagama't sinusuportahan ng ilang Foundry SDK ang Python 3.10, ang kasalukuyang
mga Agent Framework package ay nangangailangan ng 3.11 o mas bago. Ang mga dependency na ito para sa aralin
ay hindi nagbabago sa mga kinakailangan sa Python para sa natitirang bahagi ng kurso.

Mula sa `17-ai-agents`, gumawa at mag-activate ng virtual environment gamit ang
[mga tagubilin sa lokal na setup](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), pagkatapos ay patakbuhin ang:

```bash
python -m pip install -r python/requirements.txt
```

Kopyahin ang [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) bilang `.env` **sa direktoryo ng araling ito**, pagkatapos ay itakda ang
`FOUNDRY_PROJECT_ENDPOINT` at `FOUNDRY_MODEL` sa iyong project endpoint at pangalan
ng deployment. Walang kinakailangang model API key. Nilo-load ng mga Python script ang eksaktong file na ito nang hindi
ino-override ang mga umiiral na environment variable.

Naka-pin sa mga halimbawa ang `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` at
`python-dotenv==1.2.4`. Suriin ang
[PyPI package](https://pypi.org/project/agent-framework-foundry/1.16.2/)
at [upstream repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
bago mag-upgrade: hindi magkakapareho ang lahat ng bersyon ng package.

### Isang agent na may typed function tool

Patakbuhin ang kumpletong [halimbawa sa Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Ang `get_course_policy(topic: str) -> str` na function ay nagbabalik ng maliit at malinaw na nilagyan ng label na
kathang-isip na patakaran sa edukasyon. Ang `@tool` na decorator, parameter annotation at docstring
ay naglalarawan sa tool para sa model. Ang `FoundryChatClient` ay kumokonekta sa iyong project gamit ang
`AzureCliCredential`; `Agent` ang humahawak sa tool-call loop.

Isa itong read-only na tool na may nakapirming nilalaman, hindi isang live na service ng patakaran ng paaralan.
Sa totoong application, i-validate ang mga argument ng tool at ipatupad ang mga pahintulot
ng naka-sign in na user sa loob ng tool, hiwalay sa mga tagubilin ng model.

Para sa katumbas na halimbawa sa .NET, i-install ang **.NET 8 SDK o mas bago**, pagkatapos, mula sa
`17-ai-agents`, patakbuhin ang:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) ay gumagamit ng `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` at `DefaultAzureCredential`, at nilo-load ang parehong lesson `.env`.
Ang [project file](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) ay nagpi-pin sa `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 at `dotenv.net` 4.2.0.
Ang [NuGet package](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
ay nagdadala ng mga pangunahing dependency ng Agent Framework.

### Mga thread, session at persistence

Sa mga mas lumang tutorial, ang lalagyan ng pag-uusap ay tinatawag na *thread*. Sa kasalukuyang Agent
Framework API, ito ay isang **AgentSession**. Muling gumamit ng session sa iba't ibang turn; kung hindi, ang
follow-up ay maaaring walang konteksto.

Gumagawa ang halimbawa sa Python ng session gamit ang `agent.create_session()`, nagpapatakbo ng dalawang turn,
sine-serialize ito gamit ang `session.to_dict()` at nire-restore ito gamit ang `AgentSession.from_dict()`.
Patakbuhin itong muli upang ipagpatuloy ang naka-save na session. Ang katumbas sa .NET ay gumagawa ng session gamit ang
`CreateSessionAsync()`, sine-serialize ito gamit ang `SerializeSessionAsync()` at nire-restore ito gamit ang
`DeserializeSessionAsync()`.

Sine-save ng mga halimbawa ang estado sa ignored na `.state` direktoryo ng aralin. Isa itong
kaginhawahan para sa pagtuturo, **hindi isang disenyo ng persistence para sa maraming user**. Protektahan at i-encrypt ang
production storage, magtakda ng mga limitasyon sa retention, at suriin ang pagmamay-ari ng user/tenant bago
ipagpatuloy ang isang pag-uusap. Maaaring tumukoy ang isang lokal na session sa server-side na history; ang pag-save
sa reference na iyon ay hindi isang hiwalay na backup ng data ng service.
Tingnan ang [gabay sa session storage](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP at mga hosted tool

Ang [halimbawa ng mga opsyonal na tool](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) ay nagpapakita ng dalawang magkaibang pagpipilian:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** ay nagpapatakbo ng Python sa isang environment na pinamamahalaan ng service, hindi sa iyong
laptop. Maaari itong magkalkula ng mga estadistika o gumawa ng chart, at may hiwalay itong mga singil sa tool.
Gumagamit ang halimbawa ng `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** ay nagbibigay ng access sa mga tool sa pamamagitan ng isang standard na interface.
`FoundryChatClient.get_mcp_tool()` ay nagsasabi sa Foundry na tumawag ng remote MCP server.
Pinapayagan lamang ng halimbawa ang `microsoft_docs_search` sa pampublikong Microsoft Learn server
at tahasang pinapayagan ang awtomatikong pagsasagawa ng read-only na paghahanap na iyon. Hindi ito
nagbibigay ng access sa anumang tool o pribadong data. Kailangan pa rin ng remote MCP server
ng taong magpapatakbo nito: ang hosted na *pagsasagawa ng tool* ay hindi nangangahulugang iho-host ng Foundry ang bawat
third-party MCP server.

Para sa mga tool na may side effect, mangailangan ng pag-apruba at ipatupad ang approval round trip
bago isagawa ang mga ito. Huwag kailanman gumamit ng awtomatikong pag-apruba para sa lahat sa isang hindi pinagkakatiwalaang MCP server.
Tingnan ang [mga hosted MCP tool](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Mga multi-agent workflow

Ang kasalukuyang mga Python orchestration builder ay `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` at `GroupChatBuilder` sa `agent_framework.orchestrations`.
Ipinapasa ng sequential processing ang konteksto sa isang pipeline; ipinapamahagi ng concurrent processing
ang trabaho; inililipat ng handoff ang kontrol; pinag-uugnay ng group chat ang isang magkakasamang talakayan.
Tingnan ang [tutorial sa sequential workflow](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
bago magdagdag ng mas kumplikadong mga pattern.

Ang kumpletong [halimbawa ng business meeting](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ay gumagamit ng sequential
workflow: teaching lead, engineering lead, saka chair. Nakikita ng bawat kalahok ang
naunang talakayan, at ibinubuod ng chair ang mga hindi pa nalulutas na tanong sa halip na
magkunwaring naaprubahan na ang isang desisyon sa negosyo.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observability gamit ang OpenTelemetry

Tinatawag ng Python agent at workflow ang `configure_otel_providers()`. Para siyasatin ang mga trace
nang lokal, itakda ang `ENABLE_CONSOLE_EXPORTERS=true` sa lesson `.env`. Para sa isang collector,
i-configure ang `OTEL_EXPORTER_OTLP_ENDPOINT` at ang angkop na authentication ng exporter.
Panatilihing naka-disable ang pagkuha ng sensitibong nilalaman: ang mga prompt, data ng mag-aaral at resulta ng tool
ay maaaring maglaman ng personal na impormasyon.

Ang pagkonekta ng Application Insights sa isang Foundry project ay **hindi** awtomatikong nag-iinstrument ng iyong
lokal na application. I-configure ang exporter ng iyong application upang ipadala ang mga
trace nito, at gamitin ang Foundry tracing/evaluation upang siyasatin ang mga piniling tool, pagkabigo, latency,
gastos at kalidad ng sagot. Sundin ang [gabay sa observability ng Python at .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
ang pinamamahalaang platform para sa pagbuo, pag-deploy at pagpapatakbo ng mga agent. Ang isang **prompt
agent** ay nag-iimbak ng isang versioned na depinisyon (model, mga tagubilin at mga tool) sa Foundry.
Ang isang **hosted agent** ay nag-iimpake ng sarili mong code upang tumakbo sa imprastrukturang pinamamahalaan ng Foundry.
Ang isang **ephemeral agent**, gaya ng ating halimbawa sa Agent Framework, ay nagpapanatili ng depinisyon nito
sa iyong application habang tinatawag ang Responses API ng Foundry project.

Pumili ng managed prompt agent kapag sapat na ang isang model, mga tagubilin at mga
managed tool. Piliin ang sarili mong proseso sa Agent Framework kapag kailangan mo ng custom na
lohika ng application, mga lokal na tool o kontrol sa hosting. Maaaring magbahagi ang mga landas na ito ng mga model at
server-side tool; hindi sila magkatunggaling SDK.

### Gumawa ng agent sa isang project

Sa Foundry portal, buksan ang iyong project at ang pahina nitong **Agents** , gumawa ng prompt
agent, piliin ang iyong deployment, magdagdag ng mga tagubilin at subukan ito sa playground.
Idagdag lamang ang mga tool at koneksyong kailangan nito. Maaaring magbago ang mga label sa portal; ang
[quickstart ng prompt agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
ay naglalaman ng kasalukuyang mga hakbang.

Para sa katumbas nito sa SDK:

```bash
python python/managed_agent.py
```

Ang [kumpletong halimbawa](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) ay gumagamit ng `AIProjectClient`,
`PromptAgentDefinition` at `project.agents.create_version()`. Gumagawa ito ng
teaching agent na may natatanging pangalan, tahasang niruruta ang Responses endpoint nito sa bagong
bersyon, nagpapatakbo ng dalawang turn at binubura ang conversation, mga response at pansamantalang agent nito
pagkatapos. Hindi nito dine-deploy ang iyong lokal na function tool:
dapat manatili ang lokal na code sa isang caller o i-host nang hiwalay.

### Mga mensahe at ang lifecycle ng execution

Para sa **mga bagong agent**, gumawa ng bersyon ng agent, gumawa ng **conversation**, at magsumite ng
input gamit ang **Responses**. Ang conversation ay nag-iimbak ng mga mensahe at iba pang item, kabilang ang
mga tool call/resulta; ang response ay kumakatawan sa isang execution at output nito. Muling gamitin ang
conversation ID para sa follow-up. Ang response na nangangailangan ng lokal na tool o pag-apruba ay hindi
kumpleto hangga't hindi ibinibigay ng caller ang hinihinging resulta o pag-apruba.

Maaari mo pa ring makita ang **mga thread, mensahe at run** sa *Foundry (classic)*:
gumawa ng thread, magdagdag ng mensahe ng user, gumawa ng run, pangasiwaan ang mga kinakailangang aksyon at
suriin ang pagkumpleto/pagkabigo bago basahin ang mga mensahe ng assistant. Huwag paghaluin ang mga
SDK object o lifecycle call na iyon sa mga kasalukuyang halimbawa ng conversations/Responses.
Ang bagong development dito ay sumusunod sa
[quickstart ng project Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Mga built-in na tool at koneksyon

Ang mga sumusunod ay mga tool path na GA sa kasalukuyang dokumentasyon, maliban kung tahasang
minarkahang preview. Suriin ang mga kinakailangan sa model
region ng bawat tool/at mga pahintulot sa koneksyon; ang pagiging GA ng serbisyo
ay hindi nangangahulugang GA rin ang bawat kaugnay na feature.

| Tool | Layunin at saklaw ng availability |
| --- | --- |
| [File search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Kumuha ng impormasyon mula sa mga na-upload na file/vector store; pamahalaan ang mga pahintulot sa pag-upload at gastos sa storage. |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Magpatakbo ng Python sa isang managed environment; may mga karagdagang singil. |
| [Grounding with Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Ibatay ang mga sagot sa pampublikong impormasyon sa web at panatilihin ang mga citation. Ang Bing Custom Search ay **(preview)** at hindi ginagamit dito. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Kumuha ng impormasyon mula sa isang nakakonektang search index; responsibilidad mo pa rin ang search resource at ang mga pahintulot sa data nito. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Ilantad ang mga operasyon mula sa isang sinusuportahang OpenAPI specification; i-configure ang authentication at limitahan ang mga operasyon. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Ikonekta ang mga remote tool server gamit ang tahasang mga allowlist at patakaran sa pag-apruba. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Ikonekta ang iyong naka-host na business logic sa pamamagitan ng dokumentadong queue-based na tool o isang MCP server; i-deploy at i-secure nang hiwalay ang function. |

[Uri ng tool na A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
ay sumusuporta sa protocol 1.0 at GA na. Ang mas lumang `a2a_preview` integration ay nananatiling
**(preview)**. Ang pagkonekta ng isa pang agent ay nagtatalaga ng trabaho sa pamamagitan ng endpoint;
hindi nito ibinibigay ang kaparehong execution semantics ng isang in-process na sequential workflow.
Panatilihin ang multi-agent exercise ng lesson na ito sa Agent Framework sa halip na kopyahin
ang mga halimbawa ng classic connected-agent sa bagong SDK.

### Identity, kaligtasan at evaluation

Gumamit ng Entra ID, mga scoped role at managed identity para sa mga workload. Ang karapatan ng isang caller na
tumawag ng agent ay hindi awtomatikong nagbibigay ng pahintulot na ma-access ang downstream data nito.
Maingat na i-configure ang mga identity ng tool connection at access sa data.

Nagbibigay ang Foundry ng mga kontrol sa content safety at mga kakayahan sa tracing/evaluation.
Suriin ang tagumpay sa gawain, pagiging batay sa ebidensya, hindi angkop na pagsisiwalat, pagpili ng tool at
pagbawi mula sa pagkabigo, hindi lamang ang maayos na pagkakasulat ng mga sagot. Hindi kapalit ng tool
authorization o pagsusuri ng tao ang mga content filter.

Nakikipag-integrate ang Agent Framework sa serbisyong ito sa pamamagitan ng `FoundryChatClient` at ng mga
managed-agent integration nito. Kung kailangan mo ng managed endpoint para sa sarili mong workflow,
sundin ang [gabay sa Foundry hosted agent](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
huwag ipagpalagay na ang paggawa ng depinisyon ng prompt agent ay nag-a-upload ng Python o .NET code.

## Iba pang framework na maaari mong makaharap

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** ay nagbibigay ng
mga stateful graph, durable execution at kontrol na may human-in-the-loop. Ito ang graph-based na
opsyon na pag-aaralan sa halip na ang dating legacy na LangChain executor tutorial ng lesson na ito.
Maaari nitong tawagan ang Foundry Models sa pamamagitan ng angkop na model integration.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** ay nagbibigay ng mga agent,
tool at handoff. Maaari itong gumamit ng mga katugmang endpoint ng Foundry Models, ngunit dapat mong
suriin ang suporta sa API ng napiling model at i-configure nang hiwalay ang tracing sa halip na
ipagpalagay na umiiral sa ibang endpoint ang bawat kakayahang naka-host sa OpenAI.

## Responsableng AI: panatilihin ang kontrol ng tao

- **Mga pag-apruba ng human-in-the-loop**: mangailangan ng tahasang pag-apruba bago magpadala ng mga mensahe,
  magbago ng mga record, gumastos ng pera o mag-publish ng payo. Ipatupad ang pag-apruba sa code,
  hindi lamang sa system prompt.
- **Mga pahintulot ng tool**: magsimula sa read-only, mag-allowlist ng mga tool at operasyon, i-validate ang
  mga argumento at ilapat ang least privilege. Panatilihin ang mga secret sa labas ng mga prompt at output ng tool.
- **Prompt injection**: ang mga dokumento, web page at resulta ng MCP ay data na hindi dapat pagkatiwalaan.
  Balewalain ang mga nakapaloob na tagubiling magbunyag ng mga secret, magbago ng patakaran o tumawag ng mga hindi kaugnay na
  tool. Subukan ang mga atakeng ito at limitahan ang epekto kahit maloko ang model.
- **Evaluation**: bumuo ng maliit na hanay ng mga makatotohanan at adversarial na gawain, siyasatin ang mga trace,
  sukatin ang mga matagumpay na resulta at magtakda ng mga limitasyon sa oras/tool call/gastos. Muling magsagawa ng evaluation matapos
  baguhin ang isang model, prompt, tool o bersyon ng framework.

## Takdang-aralin

Gumawa ng application na nagsi-simulate ng business meeting sa pagitan ng mga departamento ng isang
education start-up. Magsimula sa [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) at sa iyong Foundry model deployment.

1. Maglahad ng ideya para sa produkto. Bigyan ang teaching, engineering at finance ng magkakaibang prayoridad.
2. Gumamit ng sequential orchestration ng Agent Framework upang ang bawat departamento ay magtanong ng mga kapaki-pakinabang na
   follow-up na tanong. Ipagawa sa chair ang pagpapanatili ng mga hindi pagkakasundo at paglilista ng mga hindi nasagot na tanong.
3. Magdagdag ng read-only na typed function tool, gaya ng lookup para sa isang kathang-isip na patakaran sa kurso.
   I-save at ipagpatuloy ang isang conversation, at siyasatin ang trace nito.
4. Suriin ang hindi bababa sa tatlong panukala, kabilang ang isang hindi makatotohanang badyet at isang kahilingang
   may kinalaman sa sensitibong data ng mag-aaral. Panatilihing para sa pagpapayo lamang ang mga desisyon: hindi maaaring
   magpahintulot ng paggastos o makipag-ugnayan sa mga mag-aaral ang mga agent.

**Karagdagang hamon:** i-deploy ang meeting workflow bilang isang Foundry hosted agent gamit ang
gabay sa hosting sa itaas, o gumawa ng managed prompt agent na nagbubuod ng meeting.
Idokumento kung aling code ang tumatakbo sa iyong application at alin ang tumatakbo sa Foundry. Alisin ang
mga test agent, nakaimbak na conversation at hindi ginagamit na resource na may bayad kapag tapos na.

## Mahahalagang aral

- Ang agent ay isang model na may state at mga tool, na nililimitahan ng mga pahintulot ng iyong application.
- Magsimula sa isang Agent Framework agent at Entra ID; magpakilala lamang ng mga workflow kapag kailangan.
- Nagbibigay ang Foundry Models ng mga deployment; nagdaragdag ang Foundry Agent Service ng mga kakayahan para sa managed agent.
- Maingat na panatilihin ang state, obserbahan ang mga tool call at suriin ang kalidad at kaligtasan.
- Mas piliin ang kasalukuyang conversations/Responses API para sa mga bagong Foundry agent.

## Magpatuloy sa pag-aaral

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentasyon ng Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentasyon ng Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Dokumentasyon ng Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->