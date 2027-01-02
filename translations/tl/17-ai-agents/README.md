[![Video ng aralin tungkol sa mga AI agent (naitala bago ang update na ito noong Disyembre 2026)](../../../translated_images/tl/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Pagbuo ng mga AI agent

## Panimula

Pinagsasama ng mga AI agent ang isang language model, mga tool at state ng pag-uusap. Sa halip na
magmungkahi lamang ng gagawin, maaaring pumili ang agent ng available na tool, suriin ang resulta nito at
magpasya kung ano ang susunod na gagawin. Ikaw, bilang developer, ang magpapasya kung anong mga aksyon ang maaari nitong gawin.

Saklaw ng araling ito ang tatlong magkakatugmang bahagi ng platform ng Microsoft:

- **Microsoft Agent Framework**: magsulat at mag-orkestra ng mga agent sa Python o .NET.
- **Foundry Agent Service**: gumamit ng managed service para sa mga depinisyon ng agent, pag-uusap at tool.
- **Microsoft Foundry Models**: tuklasin at i-deploy ang mga model na tinatawag ng iyong mga agent.

Ipinakikilala ng orihinal na video ang mga naunang framework. Sundin ang mga halimbawa sa ibaba para sa
kasalukuyang implementasyon. Sinuri ang impormasyon tungkol sa produkto at package noong **4 Disyembre 2026**.

## Mga layunin sa pagkatuto

Pagkatapos ng araling ito, magagawa mong:

- Ipaliwanag ang **LLM + state + tools** bilang depinisyon ng isang agent.
- Bumuo ng Agent Framework agent na may function tool na may tinukoy na uri at Microsoft Entra ID authentication.
- Panatilihin ang state ng pag-uusap at pag-ugnayin ang ilang agent.
- Pumili sa pagitan ng pagpapatakbo ng sarili mong agent application at paggamit ng Foundry Agent Service.
- Suriin ang asal ng agent at protektahan ang mga tool gamit ang mga pahintulot at pag-apruba ng tao.

## Ano ang mga AI agent?

**Binibigyang-daan ng mga AI agent ang mga large language model (LLM) na magsagawa ng mga gawain sa pamamagitan ng pagbibigay sa mga ito ng access
sa state at mga tool.**

![Pinagsasama ng isang agent ang language model, state ng pag-uusap at mga tool upang tumugon sa kahilingan ng user.](../../../translated_images/tl/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Large language model** - Binibigyang-kahulugan ng model ang isang kahilingan at nagmumungkahi ng susunod na aksyon.
Ang default sa teksto ng kurso ay `gpt-6-luna` (bersyon ng Azure `2026-09-22`), na naka-deploy sa ilalim ng
pangalang pipiliin mo. Ang inanunsyong petsa ng pagreretiro nito ay **11 Marso 2028**. Hindi ginagarantiya ng label na GA ang
access sa bawat rehiyon, pagiging tugma sa mga tool, o isang anim na buwang garantiya.
Sundin ang [pagsusuri ng lifecycle ng provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
at pagkatapos ay tiyaking gumagana ang mga agent tool at state ng pag-uusap sa araling ito sa iyong deployment.
Gamitin ang Responses para sa pangangatwiran gamit ang mga tool; ang mga function call ng Chat Completions ay nangangailangan ng
`reasoning_effort="none"` para sa model na ito.

**State** - Nagbibigay ng konteksto ang kasaysayan ng pag-uusap, mga resulta ng tool at data ng application
para sa susunod na turn. Hindi katulad ng pagsasanay sa model ang state, at hindi ito
awtomatikong nananatili pagkatapos i-restart ang proseso.

**Mga tool** - Nagsasagawa ng mga partikular na gawain ang mga function, search service, API o iba pang agent.
Humihiling ang model ng pagtawag sa tool; isinasagawa ito ng iyong application o ng serbisyo.
Ang pagbibigay ng tool sa isang model ay hindi nagbibigay rito ng pahintulot na lampasan ang mga access control ng iyong application.

## Kailan gagamit ng mga agent

Kapaki-pakinabang ang mga agent kapag nakadepende ang susunod na hakbang sa impormasyong natuklasan habang ginagawa ang isang gawain.
Maaaring kumuha ng gabay sa kurso ang isang education assistant, suriin ang mga prerequisite ng aralin at
magtanong ng paglilinaw sa isang mag-aaral. Maaaring magsuri ng problema ang isang support agent at gumawa ng draft ng
ticket para aprubahan ng isang tao.

Gumamit ng ordinaryong code para sa isang nakatakdang pagkalkula o mahuhulaang pagkakasunod-sunod. Gumamit ng retrieval at
isang tawag sa model kapag sagot na nakabatay sa mga dokumento lamang ang kailangan mo. Ang maraming agent ay
nagdaragdag ng latency, gastos at mga posibleng pagkabigo: magsimula sa isa at magdagdag lamang kung may malinaw na dahilan.

| Ang iyong pangangailangan | Angkop na panimulang opsyon | Ang pinapatakbo mo |
| --- | --- | --- |
| Custom na Python/lohiya ng .NET, mga tahasang workflow at lokal na tool | Microsoft Agent Framework | Ang iyong application, hosting, imbakan ng state at telemetry |
| Mga managed na depinisyon ng agent, service-side na tool at pag-uusap | Foundry Agent Service | Konpigurasyon ng agent, access, mga pagsusuri at konektadong resource; Foundry ang nagpapatakbo ng agent service |
| Isang umiiral na graph-based na application o ibang ecosystem | Iba pang framework, gaya ng LangGraph | Ang iyong application at mga integrasyon ng framework; maaari pa ring magbigay ng mga model ang Foundry |

Hindi kailangang isa lamang sa mga ito ang piliin. Maaaring tawagin ng Agent Framework ang Foundry Agent Service,
at maaaring i-package ang Agent Framework code bilang Foundry hosted agent.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
ay nagbibigay ng katalogo ng mga model mula sa Microsoft, OpenAI at iba pang provider. Suriin ang
card ng isang model para sa lisensya, lifecycle, mga sinusuportahang API, pagtawag sa tool, mga rehiyon at presyo nito.
Huwag ipagpalagay na mananatiling pareho ang asal ng agent kapag binago ang pangalan ng model.

### Mag-deploy ng model at mag-authenticate

1. Sundin ang [setup ng provider ng kurso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   at ang [quickstart ng Foundry resource](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   upang gumawa ng Foundry resource at proyekto sa iyong Azure subscription.
2. Sa [katalogo ng Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   piliin ang `gpt-6-luna` bersyon `2026-09-22` at i-deploy ito gamit ang available na **Global Standard** deployment.
   Itala ang **pangalan ng deployment**, hindi lamang ang model ID sa katalogo.
3. Kopyahin ang **project endpoint** mula sa welcome/overview page ng iyong proyekto. Ganito ang hitsura nito:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Hilingin sa iyong administrator ang **Foundry User** na role (dating **Azure AI User**) sa naaangkop na saklaw ng Foundry
   upang tumawag ng mga model at agent. Nangangailangan ng karagdagang
   pahintulot ang paggawa ng mga resource o deployment; tingnan ang [mga prerequisite ng quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. I-install ang [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   patakbuhin ang `az login`, at piliin ang nilalayong subscription gamit ang `az account set --subscription <subscription-id>`.
   Ginagamit ng mga halimbawa ang `AzureCliCredential` nang lokal. Sa Azure, mas piliin ang isang sinadyang
   i-configure na managed identity sa halip na CLI session ng developer.

> [!IMPORTANT]
> Madaling gamitin ang Foundry upang galugarin ang mga model, **ngunit hindi ito pangako ng libreng inference**.
> Suriin ang pagiging kwalipikado sa trial, pagsingil sa subscription, mga singil sa model at tool, at mga quota bago
> patakbuhin ang mga halimbawa. Magtakda ng badyet at alisin ang mga resource na hindi mo na kailangan.

### Unawain ang mga pagpipilian sa deployment

**Serverless API** ay nangangahulugang Microsoft ang nagpapatakbo ng imprastraktura para sa inference. Sa loob ng
opsyong iyon, ang mga **Standard** deployment ay sinisingil kada token, samantalang ang mga **Provisioned** deployment ay
naglalaan ng kapasidad ng throughput. Nakaaapekto ang Global, Data Zone at mga pagpipiliang batay sa heograpiya sa
kung saan pinoproseso ang inference. Karaniwang hindi kailangan ang provisioned capacity para sa pagsasanay na ito.
Ang managed compute ay hiwalay na opsyon para sa mga model na nangangailangan ng dedicated compute.
Tingnan ang [paghahambing ng mga uri ng deployment](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, bersyon `2025-11-18`, ay GA at pumipili mula sa mga sinusuportahang pinagbabatayang
model. Hindi ito kapalit ng pagsusuri sa pagiging tugma ng mga tool o sa mga resulta.
Gumamit ng partikular na deployment para sa araling ito upang mas madaling bigyang-kahulugan ang mga paghahambing.

> [!NOTE]
> **Dati bang gumamit ng GitHub Models? Narito kung paano lumipat.** Nagretiro ang serbisyo noong
> **30 Hulyo 2026**, kasama ang inference API nito. Gumawa ng Foundry project, mag-deploy ng
> model, palitan ang endpoint at palitan ang lumang model-access token ng Entra ID
> authentication. Alisin ang lumang model-access secret sa iyong environment.
> Tingnan ang [opisyal na gabay sa paglipat](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Ang sumusunod ay paghahambing para sa paglipat, **hindi isang lumang halimbawang maaaring patakbuhin**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Ang kumpletong [halimbawa ng pag-access sa model](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) ay naglo-load ng `.env`, nag-a-authenticate,
tumatawag sa naka-deploy na model at nagsasara ng mga client nito. Magkaiba ang mga project endpoint at
resource endpoint: huwag magdagdag ng project path sa resource endpoint sa pamamagitan ng paghula.

**Alternatibong API key:** maaaring magpasa ang mga umiiral na sample ng kurso na gumagamit ng `/openai/v1/`
endpoint ng isang resource ng key mula sa `AZURE_INFERENCE_CREDENTIAL` patungo sa OpenAI client.
Hindi ito ang default dito. Huwag magpasa ng key bilang Entra credential o ipagpalagay na ang isang
resource key ay nagbibigay ng access sa mga API para sa pamamahala ng project agent.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
ay open-source framework ng Microsoft para sa mga agent at multi-agent workflow sa Python at
.NET. Ito ang inirerekomendang code-first na panimulang opsyon ng Microsoft para sa araling ito.
Tumatakbo ang framework sa iyong application; ang pagpili rito ay hindi awtomatikong nagho-host ng iyong
code o nagpapanatili ng iyong state.

### I-set up ang araling ito

Gamitin ang **Python 3.14.11** para sa bagong environment; **Python 3.12** ang minimum para sa kurso.
Panatilihin ang mga nakapirming bersyon ng Agent Framework package para sa araling ito sa hiwalay na virtual
environment sa halip na ihalo ang mga ito sa mga dependency sa root ng kurso.

Mula sa `17-ai-agents`, gumawa at mag-activate ng virtual environment gamit ang
[mga tagubilin sa lokal na setup](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), pagkatapos ay patakbuhin ang:

```bash
python -m pip install -r python/requirements.txt
```

Kopyahin ang [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) bilang `.env` **sa direktoryo ng araling ito**, pagkatapos ay itakda ang
`FOUNDRY_PROJECT_ENDPOINT` at `FOUNDRY_MODEL` sa iyong project endpoint at pangalan
ng deployment. Hindi kailangan ng model API key. Nilo-load ng mga Python script ang eksaktong file na ito nang hindi
ino-override ang mga umiiral na environment variable.

Nakapirmi sa mga halimbawa ang `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` at
`python-dotenv==1.2.4`. Suriin ang
[PyPI package](https://pypi.org/project/agent-framework-foundry/1.16.2/)
at [upstream repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
bago mag-upgrade: hindi magkakapareho ang lahat ng bersyon ng package.

### Isang agent na may function tool na may tinukoy na uri

Patakbuhin ang kumpletong [halimbawa sa Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Ang `get_course_policy(topic: str) -> str` na function ay nagbabalik ng maikli at malinaw na nilagyang label na
kathang-isip na patakaran sa edukasyon. Ang `@tool` na decorator, parameter annotation at docstring
ay naglalarawan sa tool para sa model. `FoundryChatClient` ay kumokonekta sa iyong proyekto gamit ang
`AzureCliCredential`; `Agent` ay nangangasiwa sa loop ng pagtawag sa tool.

Isa itong read-only na tool na may nakapirming nilalaman, hindi isang live na serbisyo ng patakaran ng paaralan.
Sa isang tunay na application, i-validate ang mga argument ng tool at ipatupad ang mga pahintulot
ng naka-sign in na user sa loob ng tool, nang hiwalay sa mga tagubilin ng model.

Para sa katumbas na halimbawa sa .NET, i-install ang **.NET 8 SDK o mas bagong bersyon**, pagkatapos, mula sa
`17-ai-agents`, patakbuhin ang:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) ay gumagamit ng `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` at `DefaultAzureCredential`, at nilo-load ang parehong `.env`.
ng aralin. Ang [project file](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) ay nagtatakda ng mga bersyon ng `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 at `dotenv.net` 4.2.0.
Ang [NuGet package](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
ay nagdadala ng mga pangunahing dependency ng Agent Framework.

### Mga thread, session at pagpapanatili ng state

Tinatawag ng mga lumang tutorial ang isang lalagyan ng pag-uusap na *thread*. Sa kasalukuyang Agent
Framework API, ito ay isang **AgentSession**. Gamitin muli ang isang session sa bawat turn; kung hindi, maaaring walang konteksto ang
isang follow-up.

Gumagawa ang halimbawa sa Python ng session gamit ang `agent.create_session()`, nagpapatakbo ng dalawang turn,
sine-serialize ito gamit ang `session.to_dict()` at ibinabalik ito gamit ang `AgentSession.from_dict()`.
Patakbuhin itong muli upang ipagpatuloy ang naka-save na session. Gumagawa ang katumbas sa .NET ng session gamit ang
`CreateSessionAsync()`, sine-serialize ito gamit ang `SerializeSessionAsync()` at ibinabalik ito gamit ang
`DeserializeSessionAsync()`.

Sine-save ng mga halimbawa ang state sa direktoryong `.state` ng aralin na hindi sinusubaybayan. Isa itong
kaginhawahan para sa pagtuturo, **hindi disenyo ng imbakan para sa maraming user**. Protektahan at i-encrypt ang
production storage, magtakda ng mga limitasyon sa pagpapanatili, at suriin ang pagmamay-ari ng user/tenant bago
ipagpatuloy ang isang pag-uusap. Maaaring tumukoy ang lokal na session sa server-side na kasaysayan; ang pag-save
sa reference na iyon ay hindi isang hiwalay na backup ng data ng serbisyo.
Tingnan ang [gabay sa pag-iimbak ng session](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP at mga hosted na tool

Ang [halimbawa ng mga opsyonal na tool](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) ay nagpapakita ng dalawang magkaibang opsyon:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** ay nagpapatakbo ng Python sa environment na pinamamahalaan ng serbisyo, hindi sa iyong
laptop. Maaari itong magkalkula ng mga estadistika o gumawa ng chart, at may hiwalay itong mga singil sa tool.
Ginagamit ng halimbawa ang `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** ay naglalantad ng mga tool sa pamamagitan ng isang karaniwang interface.
`FoundryChatClient.get_mcp_tool()` ay nag-uutos sa Foundry na tumawag sa remote na MCP server.
Ang pinapayagan lamang ng halimbawa ay `microsoft_docs_search` sa pampublikong Microsoft Learn server
at tahasan nitong pinapayagan ang awtomatikong pagsasagawa ng read-only na paghahanap na iyon. Hindi ito
nagbibigay ng access sa anumang tool o pribadong data. Kailangan pa rin ng remote na MCP server
ng magpapatakbo nito: ang hosted na *pagsasagawa ng tool* ay hindi nangangahulugang hino-host ng Foundry ang bawat
MCP server ng third party.

Para sa mga tool na may side effect, mangailangan ng pag-apruba at ipatupad ang buong proseso ng pag-apruba
bago isagawa ang tool. Huwag kailanman gumamit ng awtomatikong pag-apruba para sa lahat sa isang hindi pinagkakatiwalaang MCP server.
Tingnan ang [mga hosted na MCP tool](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Mga multi-agent workflow

Ang kasalukuyang mga Python orchestration builder ay `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` at `GroupChatBuilder` sa `agent_framework.orchestrations`.
Ang sequential processing ay nagpapasa ng konteksto sa isang pipeline; ang concurrent processing ay naghahati
nagtatapos ang trabaho; inililipat ng handoff ang kontrol; pinag-uugnay ng group chat ang isang pinagsasaluhang talakayan.
Tingnan ang [tutorial sa sunod-sunod na workflow](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
bago magdagdag ng mas masalimuot na mga pattern.

Ang kumpletong [halimbawa ng business meeting](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ay gumagamit ng sunod-sunod na
workflow: teaching lead, engineering lead, at pagkatapos ay chair. Nakikita ng bawat kalahok ang
naunang talakayan, at ibinubuod ng chair ang mga tanong na hindi pa nalulutas sa halip na
magkunwaring naaprubahan na ang isang desisyon sa negosyo.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observability gamit ang OpenTelemetry

Tinatawag ng Python agent at workflow ang `configure_otel_providers()`. Para siyasatin ang mga trace
nang lokal, itakda ang `ENABLE_CONSOLE_EXPORTERS=true` sa lesson `.env`. Para sa collector,
i-configure ang `OTEL_EXPORTER_OTLP_ENDPOINT` at ang naaangkop na pagpapatotoo ng exporter.
Huwag paganahin ang pagkuha ng sensitibong nilalaman: maaaring maglaman ng personal na impormasyon ang mga prompt, datos ng mag-aaral, at resulta ng tool.
Huwag paganahin ang pagkuha ng sensitibong nilalaman: maaaring maglaman ng personal na impormasyon ang mga prompt, datos ng mag-aaral, at resulta ng tool.

Ang pagkonekta ng Application Insights sa isang Foundry project ay **hindi** awtomatikong nag-i-instrument ng iyong
lokal na application. I-configure ang exporter ng iyong application para ipadala ang mga
trace nito, at gamitin ang Foundry tracing/evaluation para siyasatin ang mga pagpili ng tool, pagkabigo, latency,
gastos, at kalidad ng sagot. Sundin ang gabay sa observability para sa [Python at .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
ay ang pinamamahalaang platform para bumuo, mag-deploy, at magpatakbo ng mga agent. Ang isang **prompt
agent** ay nag-iimbak ng may bersyong depinisyon ng (modelo, mga tagubilin, at tool) sa Foundry.
Ang isang **naka-host na agent** ay nagbabalot ng sarili mong code para tumakbo sa imprastrakturang pinamamahalaan ng Foundry.
Ang isang **pansamantalang agent**, gaya ng halimbawa namin sa Agent Framework, ay nagtatago ng depinisyon nito
sa iyong application habang tinatawag ang Responses API ng Foundry project.

Pumili ng pinamamahalaang prompt agent kapag sapat na ang modelo, mga tagubilin, at pinamamahalaang tool.
Pumili ng sarili mong proseso ng Agent Framework kapag kailangan mo ng pasadyang lohika ng application, mga lokal na tool, o kontrol sa pagho-host.
Maaaring gumamit ang mga paraang ito ng iisang modelo at mga tool sa panig ng serbisyo; hindi sila magkatunggaling SDK.
Maaaring gumamit ang mga paraang ito ng iisang modelo at mga tool sa panig ng serbisyo; hindi sila magkatunggaling SDK.

### Gumawa ng agent sa isang project

Sa Foundry portal, buksan ang iyong project at ang pahina nitong **Agents** pahina, gumawa ng prompt
agent, piliin ang iyong deployment, magdagdag ng mga tagubilin, at subukan ito sa playground.
Idagdag lamang ang mga tool at koneksiyong kailangan nito. Maaaring magbago ang mga label sa portal; nasa
[gabay sa mabilisang pagsisimula para sa prompt agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
ang kasalukuyang mga hakbang.

Para sa katumbas na SDK:

```bash
python python/managed_agent.py
```

Ang [kumpletong halimbawa](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) ay gumagamit ng `AIProjectClient`,
`PromptAgentDefinition` at `project.agents.create_version()`. Gumagawa ito ng
natatanging pinangalanang teaching agent, tahasang niruruta ang Responses endpoint nito sa bagong
bersyon, nagpapatakbo ng dalawang turn, at pagkatapos ay binubura ang usapan, mga response, at pansamantalang agent nito.
Hindi nito dine-deploy ang iyong lokal na function tool:
dapat manatili ang lokal na code sa isang caller o i-host nang hiwalay.

### Mga mensahe at lifecycle ng pagpapatupad

Para sa **mga bagong agent**, gumawa ng bersyon ng agent, gumawa ng **usapan**, at magsumite ng
input gamit ang **Responses**. Nag-iimbak ang usapan ng mga mensahe at iba pang item, kabilang ang mga
tawag sa tool/at resulta ng mga ito; kinakatawan ng response ang isang pagpapatupad at output nito. Muling gamitin ang
ID ng usapan para sa kasunod na palitan ng mensahe. Hindi pa
kumpleto ang response na nangangailangan ng lokal na tool o pag-apruba hangga't hindi ibinibigay ng caller ang hiniling na resulta o pag-apruba.

Maaari mo pa ring makita ang mga **thread, mensahe, at run** sa *klasikong (Foundry)*:
gumawa ng thread, magdagdag ng mensahe ng user, gumawa ng run, pangasiwaan ang mga kinakailangang aksyon, at
siyasatin ang pagkumpleto o/pagkabigo bago basahin ang mga mensahe ng assistant. Huwag paghaluin ang mga
object ng SDK o tawag sa lifecycle na iyon sa mga kasalukuyang halimbawa ng/conversations at Responses.
Ang bagong pagbuo rito ay sumusunod sa
[gabay sa mabilisang pagsisimula ng project Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Mga built-in na tool at koneksyon

Ang mga sumusunod ay GA na mga landas ng tool sa kasalukuyang dokumentasyon, maliban kung tahasang
minarkahang preview. Suriin ang mga kinakailangan ng
modelo ng bawat tool/at mga pahintulot sa koneksyon; hindi nangangahulugang GA ang lahat ng kaugnay na feature dahil GA
ang serbisyo.

| Tool | Layunin at limitasyon ng availability |
| --- | --- |
| [Paghahanap ng file](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Kumuha mula sa mga na-upload na file/vector store; pamahalaan ang mga pahintulot sa pag-upload at mga gastos sa storage. |
| [Tagapagpatupad ng code](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Magpatakbo ng Python sa pinamamahalaang kapaligiran; may dagdag na singil. |
| [Pag-ground gamit ang Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | I-ground ang mga sagot sa pampublikong impormasyon sa web at panatilihin ang mga citation. Ang Bing Custom Search ay **(preview)** at hindi ito ginagamit dito. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Kumuha mula sa nakakonektang search index; responsibilidad mo pa rin ang search resource at mga pahintulot sa datos nito. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Ipakita ang mga operasyon mula sa sinusuportahang OpenAPI specification; i-configure ang pagpapatotoo at limitahan ang mga operasyon. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Kumonekta sa mga remote tool server gamit ang tahasang mga allowlist at patakaran sa pag-apruba. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Ikonekta ang naka-host mong lohika ng negosyo sa pamamagitan ng dokumentadong queue-based na tool o MCP server; i-deploy at protektahan ang function nang hiwalay. |

[Uri ng A2A tool `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
sumusuporta sa protocol 1.0 at GA ito. Ang mas lumang `a2a_preview` integrasyon ay
**(preview)**. Ang pagkonekta sa ibang agent ay nagtatalaga ng trabaho sa isang endpoint; hindi ito
nagbibigay ng kaparehong semantika ng pagpapatupad gaya ng in-process na sunod-sunod na workflow.
Panatilihin sa Agent Framework ang multi-agent na pagsasanay sa lesson na ito sa halip na kopyahin ang
mga halimbawa ng classic connected-agent papunta sa bagong SDK.

### Pagkakakilanlan, kaligtasan, at pagsusuri

Gamitin ang Entra ID, mga limitadong tungkulin, at managed identity para sa mga workload. Ang karapatan ng caller na
tumawag sa isang agent ay hindi awtomatikong nagbibigay ng pahintulot na i-access ang datos nito sa mga downstream system.
Sadyang i-configure ang mga pagkakakilanlan ng koneksyon ng tool at pag-access sa datos.

Nagbibigay ang Foundry ng mga kontrol sa kaligtasan ng nilalaman at mga kakayahan sa/pagsusuri ng tracing.
Suriin ang tagumpay ng gawain, pagiging nakabatay sa mga sanggunian, hindi naaangkop na pagsisiwalat, pagpili ng tool, at pagbangon mula sa pagkabigo, hindi lamang ang matatas na mga sagot. Hindi kapalit ng pahintulot sa tool
o pagsusuri ng tao ang mga filter ng nilalaman.
o pagsusuri ng tao ang mga filter ng nilalaman.

Nakikipag-integrate ang Agent Framework sa serbisyong ito sa pamamagitan ng `FoundryChatClient` at mga
integrasyon nito para sa managed agent. Kung kailangan mo ng pinamamahalaang endpoint para sa sarili mong workflow,
sundin ang [gabay sa naka-host na agent ng Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
huwag ipagpalagay na ina-upload ng paggawa ng depinisyon ng prompt agent ang Python o .NET code.

## Iba pang framework na maaari mong makaharap

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** ay nagbibigay ng
mga stateful graph, matibay na pagpapatupad, at kontrol na may pakikilahok ng tao. Ito ang graph-based na
opsiyong dapat pag-aralan sa halip ng dating legacy LangChain executor tutorial ng lesson na ito.
Maaari itong tumawag sa Foundry Models sa pamamagitan ng naaangkop na model integration.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** ay nagbibigay ng mga agent,
tool, at handoff. Maaari itong gumamit ng mga endpoint ng Foundry Models na tugma rito, ngunit kailangan mong
suriin ang suporta ng API para sa napiling modelo at hiwalay na i-configure ang tracing sa halip na
ipagpalagay na nasa ibang endpoint ang bawat kakayahang naka-host sa OpenAI.

## Responsableng AI: panatilihing may kontrol ang mga tao

- **Mga pag-apruba na may pakikilahok ng tao**: nangangailangan ng tahasang pag-apruba bago magpadala ng mga mensahe,
  magpalit ng mga tala, gumastos ng pera, o maglathala ng payo. Ipatupad ang pag-apruba sa code,
  hindi lamang sa system prompt.
- **Mga pahintulot sa tool**: magsimula sa read-only, magtakda ng allowlist para sa mga tool at operasyon, at patunayan ang
  mga argumento at ipatupad ang pinakamababang kinakailangang pribilehiyo. Huwag ilagay ang mga lihim sa mga prompt at output ng tool.
- **Prompt injection**: hindi mapagkakatiwalaang datos ang mga dokumento, web page, at resulta ng MCP.
  Huwag sundin ang mga naka-embed na tagubilin na magbunyag ng mga lihim, magpalit ng patakaran, o tumawag sa mga hindi kaugnay na
  tool. Subukan ang mga pag-atakeng ito at limitahan ang epekto kahit malinlang ang modelo.
- **Pagsusuri**: bumuo ng maliit na hanay ng makatotohanan at mapanlabang gawain, siyasatin ang mga trace,
  sukatin ang mga matagumpay na resulta at magtakda ng mga limitasyon sa oras,/tawag sa tool,/at gastos. Magsagawa muli ng pagsusuri pagkatapos
  magpalit ng modelo, prompt, tool, o bersyon ng framework.

## Takdang-aralin

Bumuo ng application na nagsasagaya ng business meeting sa pagitan ng mga departamento ng isang
startup sa edukasyon. Magsimula sa [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) at sa iyong Foundry model deployment.

1. Magmungkahi ng ideya para sa produkto. Bigyan ng magkakaibang prayoridad ang teaching, engineering, at finance.
2. Gamitin ang sunod-sunod na orchestration ng Agent Framework para makapagtanong ng mahahalagang
   karagdagang tanong ang bawat departamento. Ipagawa sa chair na panatilihin ang mga hindi pagkakasundo at ilista ang mga tanong na hindi pa nasasagot.
3. Magdagdag ng read-only na typed function tool, gaya ng lookup para sa kathang-isip na patakaran ng kurso.
   Mag-save at magpatuloy ng usapan, at siyasatin ang trace nito.
4. Suriin ang hindi bababa sa tatlong pitch, kabilang ang hindi makatotohanang badyet at kahilingang
   may kinalaman sa sensitibong datos ng mag-aaral. Panatilihing nagbibigay-payo lamang ang mga desisyon: hindi maaaring
   magpahintulot ng paggastos o makipag-ugnayan sa mga mag-aaral ang mga agent.

**Karagdagang hamon:** i-deploy ang workflow ng meeting bilang naka-host na agent ng Foundry gamit ang
gabay sa pagho-host sa itaas, o gumawa ng pinamamahalaang prompt agent na nagbubuod ng meeting.
Idokumento kung aling code ang tumatakbo sa iyong application at kung alin ang tumatakbo sa Foundry. Alisin ang
mga pansubok na agent, nakaimbak na usapan, at hindi ginagamit na mapagkukunang may bayad kapag tapos na.

## Mahahalagang punto

- Ang agent ay modelo kasama ang state at mga tool, na nililimitahan ng mga pahintulot ng iyong application.
- Magsimula sa isang Agent Framework agent at Entra ID; magdagdag lamang ng mga workflow kapag kailangan.
- Nagbibigay ang Foundry Models ng mga deployment; nagdaragdag ang Foundry Agent Service ng mga pinamamahalaang kakayahan para sa agent.
- Sadyang panatilihin ang state, obserbahan ang mga tawag sa tool, at suriin kapwa ang kalidad at kaligtasan.
- Mas piliin ang kasalukuyang mga API ng/conversations at Responses para sa mga bagong Foundry agent.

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