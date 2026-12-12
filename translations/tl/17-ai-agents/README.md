[![Video ng aralin tungkol sa mga AI agent (naitala bago ang update na ito noong Disyembre 2026)](../../../translated_images/tl/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Pagbuo ng mga AI agent

## Panimula

Pinagsasama ng mga AI agent ang isang language model, mga tool at estado ng pag-uusap. Sa halip na
magmungkahi lamang ng gagawin, maaaring pumili ang isang agent ng available na tool, suriin ang resulta nito at
magpasya kung ano ang susunod na gagawin. Ikaw, ang developer, ang magpapasya kung aling mga pagkilos ang maaari nitong gawin.

Tinatalakay ng araling ito ang tatlong magkakaugnay na bahagi sa platform ng Microsoft:

- **Microsoft Agent Framework**: sumulat at mag-orkestra ng mga agent sa Python o .NET.
- **Foundry Agent Service**: gumamit ng pinamamahalaang serbisyo para sa mga depinisyon ng agent, pag-uusap at tool.
- **Microsoft Foundry Models**: tuklasin at i-deploy ang mga model na tinatawag ng iyong mga agent.

Ipinapakilala ng orihinal na video ang mga naunang framework. Sundin ang mga halimbawa sa ibaba para sa
kasalukuyang implementasyon. Sinuri ang impormasyon tungkol sa produkto at package noong **4 Disyembre 2026**.

## Mga layunin sa pagkatuto

Pagkatapos ng araling ito, magagawa mong:

- Ipaliwanag ang **LLM + estado + mga tool** bilang depinisyon ng isang agent.
- Bumuo ng Agent Framework agent na may typed function tool at Microsoft Entra ID authentication.
- Panatilihin ang estado ng pag-uusap at mag-ugnay ng ilang agent.
- Pumili sa pagitan ng pagpapatakbo ng sarili mong agent application at paggamit ng Foundry Agent Service.
- Suriin ang gawi ng agent at protektahan ang mga tool gamit ang mga pahintulot at pag-apruba ng tao.

## Ano ang mga AI agent?

**Binibigyang-daan ng mga AI agent ang mga large language model (LLMs) na magsagawa ng mga gawain sa pamamagitan ng pagbibigay sa mga ito ng access
sa estado at mga tool.**

![Pinagsasama ng isang agent ang isang language model, estado ng pag-uusap at mga tool upang tumugon sa kahilingan ng user.](../../../translated_images/tl/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Large language model** - Binibigyang-kahulugan ng model ang isang kahilingan at nagmumungkahi ng susunod na pagkilos.
Kabilang sa mga halimbawa sa katalogo ng Foundry ang `gpt-5-mini` (bersyon `2025-08-07`),
`gpt-5.4-mini` (bersyon `2026-03-17`) at `Llama-3.3-70B-Instruct`. Ang mga ito ay
karaniwang available (GA) sa sinuring
[talahanayan ng lifecycle ng model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
Ang GA ay hindi nangangahulugang available sa bawat rehiyon o tugma sa bawat tool. Ginagamit sa araling ito
ang default ng kurso na `gpt-5-mini`, na naka-deploy sa ilalim ng pangalang pipiliin mo.

**Estado** - Nagbibigay ng konteksto ang kasaysayan ng pag-uusap, mga resulta ng tool at data ng application
para sa susunod na turn. Ang estado ay hindi katulad ng pagsasanay ng model, at hindi ito
awtomatikong napapanatili kapag na-restart ang proseso.

**Mga tool** - Nagsasagawa ng mga partikular na gawain ang mga function, serbisyo sa paghahanap, API o iba pang agent.
Humihiling ang model ng tool call; isinasagawa ito ng iyong application o ng serbisyo.
Ang pagbibigay ng tool sa isang model ay hindi nangangahulugang pinahihintulutan itong lampasan ang mga access control ng iyong application.

## Kailan gagamit ng mga agent

Kapaki-pakinabang ang mga agent kapag nakadepende ang susunod na hakbang sa impormasyong natuklasan habang ginagawa ang isang gawain.
Maaaring kumuha ng gabay sa kurso ang isang education assistant, suriin ang mga prerequisite ng aralin at
magtanong sa isang mag-aaral upang linawin ang isang bagay. Maaaring mag-diagnose ng problema ang isang support agent at gumawa
ng draft ng ticket para aprubahan ng isang tao.

Gumamit ng ordinaryong code para sa nakapirming kalkulasyon o mahuhulaang pagkakasunod-sunod. Gumamit ng retrieval at
isang model call kapag sagot lamang na nakabatay sa mga dokumento ang kailangan mo. Ang maraming agent ay
nagdaragdag ng latency, gastos at mga posibleng pagkabigo: magsimula sa isa at magdagdag lamang kung may malinaw na dahilan.

| Ang iyong pangangailangan | Angkop na panimulang opsyon | Ang iyong pinapatakbo |
| --- | --- | --- |
| Custom na Python/lohiya sa .NET, tahasang mga workflow at lokal na mga tool | Microsoft Agent Framework | Ang iyong application, hosting, imbakan ng estado at telemetry |
| Pinamamahalaang mga depinisyon ng agent, mga tool sa panig ng serbisyo at mga pag-uusap | Foundry Agent Service | Configuration ng agent, access, mga pagsusuri at nakakonektang mga resource; Foundry ang nagpapatakbo ng serbisyo ng agent |
| Isang umiiral na graph-based na application o ibang ecosystem | Iba pang framework, gaya ng LangGraph | Ang iyong application at mga integrasyon ng framework; maaari pa ring magbigay ng mga model ang Foundry |

Hindi nagbubukod ang mga opsyong ito. Maaaring tumawag ang Agent Framework sa Foundry Agent Service,
at maaaring i-package ang Agent Framework code bilang isang Foundry hosted agent.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
ay nagbibigay ng katalogo ng mga model mula sa Microsoft, OpenAI at iba pang provider. Suriin ang
card ng isang model para sa lisensya, lifecycle, mga sinusuportahang API, tool calling, rehiyon at pagpepresyo nito.
Huwag ipagpalagay na mananatili ang gawi ng agent kapag binago ang pangalan ng model.

### Mag-deploy ng model at mag-authenticate

1. Sundin ang [setup ng provider ng kurso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   at ang [quickstart para sa Foundry resource](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   upang gumawa ng Foundry resource at project sa iyong Azure subscription.
2. Sa [katalogo ng Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   piliin ang `gpt-5-mini` at i-deploy ito gamit ang isang available na **Global Standard** deployment.
   Itala ang **pangalan ng deployment**, hindi lamang ang model ID sa katalogo.
3. Kopyahin ang **project endpoint** mula sa welcome/overview page ng iyong project. Ganito ang hitsura nito
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Hilingin sa iyong administrator ang **Foundry User** na role (dating **Azure AI User**) sa naaangkop na saklaw ng Foundry
   upang tumawag ng mga model at agent. Nangangailangan ng karagdagang
   pahintulot ang paggawa ng mga resource o deployment; tingnan ang [mga prerequisite sa quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. I-install ang [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   patakbuhin ang `az login`, at piliin ang nilalayong subscription gamit ang `az account set --subscription <subscription-id>`.
   Ginagamit ng mga halimbawa ang `AzureCliCredential` sa lokal. Sa Azure, mas piliin ang isang sadyang
   na-configure na managed identity kaysa sa CLI session ng isang developer.

> [!IMPORTANT]
> Madaling gamitin ang Foundry upang tuklasin ang mga model, **ngunit hindi ito pangako ng libreng inference**.
> Suriin ang pagiging kwalipikado para sa trial, pagsingil sa subscription, singil sa model at tool, at mga quota bago
> patakbuhin ang mga halimbawa. Magtakda ng badyet at alisin ang mga resource na hindi mo na kailangan.

### Unawain ang mga pagpipilian sa deployment

**Serverless API** ay nangangahulugang Microsoft ang nagpapatakbo ng imprastraktura para sa inference. Sa loob ng
opsyong iyon, ang mga **Standard** deployment ay naniningil kada token, samantalang ang mga **Provisioned** deployment ay
naglalaan ng kapasidad para sa throughput. Naaapektuhan ng mga pagpipiliang Global, Data Zone at batay sa heograpiya
kung saan pinoproseso ang inference. Karaniwang hindi kailangan ang provisioned capacity para sa pagsasanay na ito.
Ang managed compute ay hiwalay na opsyon para sa mga model na nangangailangan ng dedicated compute.
Tingnan ang [paghahambing ng mga uri ng deployment](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, bersyon `2025-11-18`, ay GA at pumipili sa mga sinusuportahang pinagbabatayang
model. Hindi ito kapalit ng pagsuri sa pagiging tugma ng tool o pagsusuri ng mga resulta.
Gumamit ng isang partikular na deployment para sa araling ito upang mas madaling bigyang-kahulugan ang mga paghahambing.

> [!NOTE]
> **Gumamit na ba ng GitHub Models? Narito kung paano lumipat.** Itinigil ang serbisyo noong
> **30 Hulyo 2026**, kasama ang inference API nito. Gumawa ng Foundry project, mag-deploy ng
> model, palitan ang endpoint at palitan ang lumang model-access token ng Entra ID
> authentication. Alisin ang lumang model-access secret sa iyong environment.
> Tingnan ang [opisyal na gabay sa paglipat](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Ang sumusunod ay paghahambing para sa paglipat, **hindi isang napapatakbong lumang halimbawa**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Ang kumpletong [halimbawa ng pag-access sa model](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) ay naglo-load ng `.env`, nag-a-authenticate,
tumatawag sa naka-deploy na model at nagsasara ng mga client nito. Magkaiba ang mga project endpoint at
resource endpoint: huwag manghula at magdagdag ng project path sa isang resource endpoint.

**Alternatibong API key:** maaaring magpasa sa OpenAI client ang mga umiiral na halimbawa sa kurso na gumagamit ng `/openai/v1/`
endpoint ng isang resource ng key mula sa `AZURE_INFERENCE_CREDENTIAL` .
Hindi ito ang default dito. Huwag magpasa ng key bilang Entra credential o ipagpalagay na ang
resource key ay nagbibigay ng access sa mga API para sa pamamahala ng agent ng project.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
ay open-source framework ng Microsoft para sa mga agent at multi-agent workflow sa Python at
.NET. Ito ang inirerekomendang code-first na panimulang opsyon ng Microsoft para sa araling ito.
Tumatakbo ang framework sa iyong application; ang pagpili rito ay hindi awtomatikong nagho-host ng iyong
code o nagpapanatili ng iyong estado.

### I-set up ang araling ito

Gumamit ng **Python 3.14.11** para sa isang bagong environment; ang **Python 3.12** ang minimum para sa kurso.
Panatilihin ang mga naka-pin na Agent Framework package ng araling ito sa isang hiwalay na virtual
environment sa halip na ihalo ang mga ito sa mga dependency ng root course.

Mula sa `17-ai-agents`, gumawa at mag-activate ng virtual environment gamit ang
[mga tagubilin sa lokal na setup](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), pagkatapos ay patakbuhin ang:

```bash
python -m pip install -r python/requirements.txt
```

Kopyahin ang [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) sa `.env` **direktoryo ng araling ito**, pagkatapos ay itakda ang
`FOUNDRY_PROJECT_ENDPOINT` at `FOUNDRY_MODEL` sa endpoint ng iyong project at pangalan
ng deployment. Hindi kailangan ng model API key. Nilo-load ng mga Python script ang eksaktong file na ito nang hindi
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

Ang `get_course_policy(topic: str) -> str` function ay nagbabalik ng maikli at malinaw na nilagyan ng label na
hindi totoong patakaran sa edukasyon. Inilalarawan ng `@tool` decorator, parameter annotation at docstring
ang tool sa model. Ang `FoundryChatClient` ay kumokonekta sa iyong project gamit ang
`AzureCliCredential`; `Agent` ang humahawak sa tool-call loop.

Isa itong read-only na tool na may nakapirming nilalaman, hindi isang live na serbisyo para sa patakaran ng paaralan.
Sa isang tunay na application, i-validate ang mga argument ng tool at ipatupad ang mga pahintulot
ng naka-sign in na user sa loob ng tool, hiwalay sa mga tagubilin ng model.

Para sa katumbas na halimbawa sa .NET, i-install ang **.NET 8 SDK o mas bago**, pagkatapos, mula sa
`17-ai-agents`, patakbuhin ang:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) ay gumagamit ng `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` at `DefaultAzureCredential`, at nilo-load ang parehong `.env`.
ng aralin. Ang [project file](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) ay naka-pin sa `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 at `dotenv.net` 4.2.0.
Ang [NuGet package](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
ay nagdadala ng mga pangunahing dependency ng Agent Framework.

### Mga thread, session at persistence

Tinatawag ng mga mas lumang tutorial ang isang lalagyan ng pag-uusap na *thread*. Sa kasalukuyang
Agent Framework API, ito ay isang **AgentSession**. Muling gamitin ang isang session sa bawat turn; kung hindi, maaaring walang konteksto ang
isang follow-up.

Gumagawa ang halimbawa sa Python ng session gamit ang `agent.create_session()`, nagpapatakbo ng dalawang turn,
isini-serialize ito gamit ang `session.to_dict()` at nire-restore ito gamit ang `AgentSession.from_dict()`.
Patakbuhin itong muli upang ipagpatuloy ang naka-save na session. Gumagawa ng session ang katumbas sa .NET gamit ang
`CreateSessionAsync()`, isini-serialize ito gamit ang `SerializeSessionAsync()` at nire-restore ito gamit ang
`DeserializeSessionAsync()`.

Sine-save ng mga halimbawa ang estado sa hindi sinusubaybayang `.state` direktoryo ng aralin. Isa itong
kaginhawahan para sa pagtuturo, **hindi isang disenyo ng persistence para sa maraming user**. Protektahan at i-encrypt ang
production storage, magtakda ng mga limitasyon sa retention, at suriin ang pagmamay-ari ng user/tenant bago
ipagpatuloy ang isang pag-uusap. Maaaring tumukoy ang isang lokal na session sa kasaysayan sa panig ng server; ang pag-save
sa reference na iyon ay hindi isang hiwalay na backup ng data ng serbisyo.
Tingnan ang [gabay sa pag-iimbak ng session](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP at mga hosted tool

Ang [halimbawa ng mga opsyonal na tool](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) ay nagpapakita ng dalawang magkaibang pagpipilian:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** ay nagpapatakbo ng Python sa isang environment na pinamamahalaan ng serbisyo, hindi sa iyong
laptop. Maaari itong magkalkula ng mga estadistika o gumawa ng chart, at may hiwalay na singil para sa tool.
Ginagamit ng halimbawa ang `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** ay nagbibigay ng access sa mga tool sa pamamagitan ng isang standard na interface.
`FoundryChatClient.get_mcp_tool()` ang nagsasabi sa Foundry na tumawag sa isang remote na MCP server.
Pinapayagan lamang ng halimbawa ang `microsoft_docs_search` sa pampublikong Microsoft Learn server
at tahasang pinapahintulutan ang awtomatikong pagpapatakbo ng read-only na paghahanap na iyon. Hindi ito
nagbibigay ng access sa anumang tool o pribadong data. Kailangan pa rin ng isang remote na MCP server
ng taong magpapatakbo nito: ang naka-host na *pagpapatakbo ng tool* ay hindi nangangahulugang hino-host ng Foundry ang bawat
third-party na MCP server.

Para sa mga tool na may side effect, mangailangan ng pag-apruba at ipatupad ang buong proseso ng pag-apruba
bago ang pagpapatakbo. Huwag kailanman gumamit ng pangkalahatang awtomatikong pag-apruba para sa isang hindi pinagkakatiwalaang MCP server.
Tingnan ang [mga hosted MCP tool](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Mga multi-agent workflow

Ang kasalukuyang mga Python orchestration builder ay `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` at `GroupChatBuilder` sa `agent_framework.orchestrations`.
Ipinapasa ng sequential processing ang konteksto sa isang pipeline; ipinapamahagi ng concurrent processing
ang trabaho; inililipat ng handoff ang kontrol; at iniuugnay ng group chat ang isang magkakasamang talakayan.
Tingnan ang [tutorial sa sunod-sunod na workflow](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
bago magdagdag ng mas kumplikadong mga pattern.

Ang kumpletong [halimbawa ng business meeting](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ay gumagamit ng sunod-sunod na
workflow: lead sa pagtuturo, lead sa engineering, at pagkatapos ay tagapangulo. Nakikita ng bawat kalahok ang
naunang talakayan, at ibinubuod ng tagapangulo ang mga hindi pa nalulutas na tanong sa halip na
magkunwaring naaprubahan na ang isang pasya sa negosyo.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observability ng OpenTelemetry

Tawagin ng Python agent at workflow ang `configure_otel_providers()`. Para siyasatin ang mga trace
nang lokal, itakda ang `ENABLE_CONSOLE_EXPORTERS=true` sa lesson `.env`. Para sa isang collector,
i-configure ang `OTEL_EXPORTER_OTLP_ENDPOINT` at ang naaangkop na pagpapatotoo ng exporter.
Huwag paganahin ang pagkuha ng sensitibong content: maaaring maglaman ng personal na impormasyon ang mga prompt, data ng mag-aaral at resulta ng tool.
maaaring maglaman ng personal na impormasyon.

Ang pagkonekta ng Application Insights sa isang Foundry project ay **hindi** awtomatikong nagbibigay-instrumentasyon sa iyong
lokal na application. I-configure ang exporter ng iyong application para ipadala ang mga
trace nito, at gamitin ang pagsusuri ng tracing ng Foundry/para siyasatin ang mga pagpili ng tool, pagkabigo, latency,
gastos at kalidad ng sagot. Sundin ang gabay sa observability para sa [Python at .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
ay ang pinamamahalaang platform para bumuo, mag-deploy at magpatakbo ng mga agent. Ang isang **prompt
agent** ay nag-iimbak ng may bersyong depinisyon ng (modelo, mga tagubilin at tool) sa Foundry.
Ang isang **naka-host na agent** ay naglalagay sa package ng sarili mong code para tumakbo sa imprastrakturang pinamamahalaan ng Foundry.
Ang isang **pansamantalang agent**, gaya ng halimbawa namin sa Agent Framework, ay nagpapanatili ng depinisyon nito
sa iyong application habang tinatawag ang Responses API ng Foundry project.

Pumili ng pinamamahalaang prompt agent kapag sapat na ang isang modelo, mga tagubilin at pinamamahalaang tool.
Piliin ang sarili mong proseso ng Agent Framework kapag kailangan mo ng pasadyang lohika ng application, mga lokal na tool o kontrol sa pagho-host.
Maaaring gumamit ang mga paraang ito ng iisang mga modelo at tool sa panig ng serbisyo;
hindi magkatunggaling SDK ang mga ito.

### Gumawa ng agent sa isang project

Sa Foundry portal, buksan ang iyong project at ang pahina nitong **Mga Agent** , gumawa ng prompt
agent, piliin ang iyong deployment, magdagdag ng mga tagubilin at subukan ito sa playground.
Idagdag lamang ang mga tool at koneksiyong kailangan nito. Maaaring magbago ang mga label sa portal; nasa
[quickstart para sa prompt agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
ang mga kasalukuyang hakbang.

Para sa katumbas nito sa SDK:

```bash
python python/managed_agent.py
```

Ang [kumpletong halimbawa](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) ay gumagamit ng `AIProjectClient`,
`PromptAgentDefinition` at `project.agents.create_version()`. Gumagawa ito ng
natatanging pinangalanang teaching agent, tahasang itinuturo ang Responses endpoint nito sa bagong
bersyon, nagpapatakbo ng dalawang turn, at pagkatapos ay nagtatanggal ng conversation nito, mga response at pansamantalang agent
pagkatapos. Hindi nito dine-deploy ang lokal mong function tool:
dapat manatili ang lokal na code sa caller o i-host nang hiwalay.

### Mga mensahe at siklo ng pagpapatakbo

Para sa **mga bagong agent**, gumawa ng bersyon ng agent, gumawa ng **conversation**, at magsumite ng
input gamit ang **Responses**. Nag-iimbak ang isang conversation ng mga mensahe at iba pang item, kabilang ang
mga tawag sa tool/at mga resulta; kinakatawan ng isang response ang pagpapatakbo at output nito. Muling gamitin ang
conversation ID para sa kasunod na mensahe. Hindi kumpleto ang response na nangangailangan ng lokal na tool o pag-apruba
hangga't hindi ibinibigay ng caller ang hiniling na resulta o pag-apruba.

Maaari mo pa ring makita ang **mga thread, mensahe at run** sa *classic na (Foundry)*:
gumawa ng thread, magdagdag ng mensahe ng user, gumawa ng run, tugunan ang mga kinakailangang aksyon at
siyasatin kung nakumpleto/o nabigo ito bago basahin ang mga mensahe ng assistant. Huwag paghaluin ang mga
SDK object o tawag sa siklo ng mga ito sa kasalukuyang mga halimbawa ng/conversations at Responses.
Sinusunod ng bagong development dito ang
[quickstart para sa project Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Mga built-in na tool at koneksyon

GA ang mga sumusunod na landas ng tool sa kasalukuyang dokumentasyon, maliban kung tahasang
minarkahang preview. Suriin ang
mga kinakailangan ng modelo ng tool/para sa rehiyon at mga pahintulot sa koneksyon; hindi nangangahulugan ang pagiging GA ng serbisyo na GA na rin
ang lahat ng kaugnay na feature.

| Tool | Layunin at hangganan ng availability |
| --- | --- |
| [Paghahanap ng file](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Kumuha ng impormasyon mula sa mga na-upload na file/at vector store; pamahalaan ang mga pahintulot sa pag-upload at gastos sa storage. |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Magpatakbo ng Python sa pinamamahalaang kapaligiran; may karagdagang singil. |
| [Pag-ground gamit ang Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | I-ground ang mga sagot sa pampublikong impormasyon sa web at panatilihin ang mga citation. Nasa **(preview)** ang Bing Custom Search at hindi ito ginagamit dito. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Kumuha ng impormasyon mula sa nakakonektang search index; ikaw pa rin ang responsable sa resource ng paghahanap at mga pahintulot sa data nito. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Ipakita ang mga operasyon mula sa sinusuportahang OpenAPI specification; i-configure ang pagpapatotoo at limitahan ang mga operasyon. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Kumonekta sa mga remote tool server gamit ang tahasang mga allowlist at patakaran sa pag-apruba. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Ikonekta ang naka-host mong lohika sa negosyo sa pamamagitan ng dokumentadong tool na nakabatay sa queue o MCP server; i-deploy at i-secure nang hiwalay ang function. |

[Uri ng A2A tool `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
sumusuporta sa protocol 1.0 at GA na ito. Nasa `a2a_preview` ang mas lumang integrasyon
**(preview)**. Ipinapasa ng pagkonekta sa isa pang agent ang trabaho sa isang endpoint; hindi nito
ibinibigay ang parehong semantika ng pagpapatakbo gaya ng sunod-sunod na workflow na tumatakbo sa iisang proseso.
Panatilihin sa Agent Framework ang multi-agent na pagsasanay ng lesson na ito sa halip na kopyahin
ang mga classic na halimbawa ng connected-agent papunta sa bagong SDK.

### Pagkakakilanlan, kaligtasan at pagsusuri

Gamitin ang Entra ID, mga limitadong role at managed identity para sa mga workload. Ang pahintulot ng caller na
tumawag sa isang agent ay hindi awtomatikong nagbibigay ng pahintulot na i-access ang downstream data nito.
Sadyang i-configure ang mga pagkakakilanlan ng koneksyon ng tool at pag-access sa data.

Nagbibigay ang Foundry ng mga kontrol sa kaligtasan ng content at tracing/at mga kakayahan sa pagsusuri.
Suriin ang tagumpay sa gawain, pagiging nakabatay sa mga sanggunian, hindi naaangkop na pagsisiwalat, pagpili ng tool at
pagbangon mula sa pagkabigo, hindi lamang ang matatas na mga sagot. Hindi kapalit ng pahintulot sa tool
o pagsusuri ng tao ang mga filter ng content.

Nakikipag-integrate ang Agent Framework sa serbisyong ito sa pamamagitan ng `FoundryChatClient` at ng mga
integrasyon nito sa managed-agent. Kung kailangan mo ng pinamamahalaang endpoint para sa sarili mong workflow,
sundin ang [gabay sa naka-host na agent ng Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
at huwag ipagpalagay na ang paggawa ng depinisyon ng prompt agent ay nag-a-upload ng Python o .NET code.

## Iba pang framework na maaari mong makaharap

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** ay nagbibigay ng
stateful graph, matibay na pagpapatakbo at kontrol na may pakikilahok ng tao. Ito ang opsyong nakabatay sa graph na dapat pag-aralan kapalit ng dating legacy na tutorial ng LangChain executor sa lesson na ito.
Maaari itong tumawag sa Foundry Models sa pamamagitan ng naaangkop na integrasyon ng modelo.
OpenAI Agents SDK

**[ay nagbibigay ng mga agent,](https://openai.github.io/openai-agents-python/)** tool at handoff. Maaari itong gumamit ng mga endpoint ng Foundry Models na tugma rito, ngunit kailangan mong
suriin ang suporta ng napiling modelo sa API at hiwalay na i-configure ang tracing sa halip na
ipagpalagay na naroroon sa ibang endpoint ang lahat ng kakayahang naka-host sa OpenAI.
Responsableng AI: panatilihin ang kontrol ng mga tao

## Mga pag-apruba na may pakikilahok ng tao

- **nangangailangan ng tahasang pag-apruba bago magpadala ng mga mensahe,**: magpalit ng mga tala, gumastos ng pera o maglathala ng payo. Ipatupad ang pag-apruba sa code,
  hindi lamang sa system prompt.
  Mga pahintulot ng tool
- **magsimula sa read-only, magtakda ng allowlist ng mga tool at operasyon, magpatunay ng mga**: argumento at gumamit ng pinakamababang pribilehiyo. Panatilihin ang mga lihim sa labas ng mga prompt at output ng tool.
  Prompt injection
- **ang mga dokumento, web page at resulta ng MCP ay hindi pinagkakatiwalaang data.**: Huwag sundin ang mga naka-embed na tagubilin na humihiling na maglantad ng mga lihim, magpalit ng patakaran o tumawag ng mga walang kaugnayang
  tool. Subukan ang mga pag-atakeng ito at limitahan ang magiging pinsala kahit malinlang ang modelo.
  Pagsusuri
- **bumuo ng maliit na hanay ng makatotohanan at mapanubok na mga gawain, siyasatin ang mga trace,**: sukatin ang matagumpay na resulta at magtakda ng mga limitasyon sa oras,
  sa mga tawag sa tool/at sa gastos. Muling suriin pagkatapos/magpalit ng modelo, prompt, tool o bersyon ng framework.
  Takdang-aralin

## Bumuo ng application na nagsasagisag ng business meeting sa pagitan ng mga departamento ng isang

startup sa edukasyon. Magsimula sa
meeting.py [at sa iyong Foundry model deployment.](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) Magharap ng ideya para sa produkto. Bigyan ng magkakaibang prayoridad ang pagtuturo, engineering at pananalapi.

1. Gamitin ang sunod-sunod na orchestration ng Agent Framework para makapagtanong ng kapaki-pakinabang na
2. mga kasunod na tanong ang bawat departamento. Ipagawa sa tagapangulo na panatilihin ang mga hindi pagkakasundo at ilista ang mga tanong na hindi pa nasasagot.
   Magdagdag ng read-only na function tool na may itinakdang uri, gaya ng kathang-isip na lookup ng patakaran sa kurso.
3. Mag-save at magpatuloy ng conversation, at siyasatin ang trace nito.
   Suriin ang kahit tatlong pitch, kabilang ang hindi makatotohanang badyet at kahilingang
4. may kinalaman sa sensitibong data ng mag-aaral. Panatilihing nagbibigay-payo lamang ang mga pasya: hindi maaaring
   magpahintulot ng paggastos o makipag-ugnayan sa mga mag-aaral ang mga agent.
   Dagdag na hamon

**i-deploy ang meeting workflow bilang naka-host na agent ng Foundry gamit ang:** gabay sa pagho-host sa itaas, o gumawa ng pinamamahalaang prompt agent na nagbubuod sa meeting.
Idokumento kung aling code ang tumatakbo sa iyong application at kung alin ang tumatakbo sa Foundry. Alisin ang
mga pansubok na agent, nakaimbak na conversation at hindi ginagamit na resource na may singil kapag tapos na.
Mga pangunahing aral

## Ang agent ay modelo kasama ng estado at mga tool, na nililimitahan ng mga pahintulot ng iyong application.

- Magsimula sa isang Agent Framework agent at Entra ID; magdagdag lamang ng workflow kapag kailangan.
- Nagbibigay ang Foundry Models ng mga deployment; nagdaragdag ang Foundry Agent Service ng mga pinamamahalaang kakayahan ng agent.
- Sadyang magpatuloy ng estado, obserbahan ang mga tawag sa tool at suriin kapwa ang kalidad at kaligtasan.
- Para sa mga bagong Foundry agent, mas piliin ang kasalukuyang mga API ng
- conversations at/Responses.

## Magpatuloy sa pag-aaral

- [Mga AI Agent para sa mga Nagsisimula](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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