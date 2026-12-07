[![Videoles over AI-agents (opgenomen vóór deze update van december 2026)](../../../translated_images/nl/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AI-agents bouwen

## Inleiding

AI-agents combineren een taalmodel met tools en gespreksstatus. In plaats van alleen
voor te stellen wat je moet doen, kan een agent een beschikbare tool kiezen, het resultaat ervan bekijken en
beslissen wat de volgende stap is. Jij, de ontwikkelaar, bepaalt welke acties de agent mag uitvoeren.

In deze les komen drie complementaire bouwstenen op het platform van Microsoft aan bod:

- **Microsoft Agent Framework**: schrijf en orkestreer agents in Python of .NET.
- **Foundry Agent Service**: gebruik een beheerde service voor agentdefinities, gesprekken en tools.
- **Microsoft Foundry Models**: ontdek en implementeer de modellen die je agents aanroepen.

De oorspronkelijke video introduceert eerdere frameworks. Volg de onderstaande voorbeelden voor de
huidige implementatie. Product- en pakketgegevens zijn gecontroleerd op **4 december 2026**.

## Leerdoelen

Na deze les kun je:

- De definitie van een agent als **LLM + status + tools** uitleggen.
- Een Agent Framework-agent bouwen met een getypeerde functietool en Microsoft Entra ID-verificatie.
- Gespreksstatus behouden en meerdere agents coördineren.
- Kiezen tussen je eigen agenttoepassing uitvoeren en Foundry Agent Service gebruiken.
- Agentgedrag evalueren en tools beveiligen met machtigingen en goedkeuring door een mens.

## Wat zijn AI-agents?

**AI-agents stellen grote taalmodellen (LLM's) in staat taken uit te voeren door ze toegang
tot status en tools te geven.**

![Een agent combineert een taalmodel, gespreksstatus en tools om op het verzoek van een gebruiker te reageren.](../../../translated_images/nl/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Groot taalmodel** - Het model interpreteert een verzoek en stelt de volgende actie voor.
Voorbeelden in de Foundry-catalogus zijn `gpt-5-mini` (versie `2025-08-07`),
`gpt-5.4-mini` (versie `2026-03-17`) en `Llama-3.3-70B-Instruct`. Deze zijn
algemeen beschikbaar (GA) volgens de gecontroleerde
[tabel met de levenscyclus van modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA betekent niet dat ze in elke regio beschikbaar zijn of met elke tool compatibel zijn. In deze les
gebruiken we de standaardinstelling van de cursus, `gpt-5-mini`, geïmplementeerd onder een naam die je zelf kiest.

**Status** - Gespreksgeschiedenis, toolresultaten en toepassingsgegevens bieden context
voor de volgende beurt. Status is niet hetzelfde als modeltraining en blijft niet
automatisch behouden wanneer een proces opnieuw wordt gestart.

**Tools** - Functies, zoekservices, API's of andere agents voeren specifieke taken uit.
Het model vraagt om een toolaanroep; je toepassing of de service voert deze uit.
Als je een model een tool geeft, mag het daarmee de toegangscontroles van je toepassing niet omzeilen.

## Wanneer gebruik je agents?

Agents zijn handig wanneer de volgende stap afhangt van informatie die tijdens een taak wordt ontdekt.
Een onderwijsassistent kan richtlijnen voor een cursus ophalen, de voorwaarden voor een les controleren en
een cursist een verduidelijkende vraag stellen. Een ondersteuningsagent kan een probleem vaststellen en
een ticket opstellen dat een medewerker kan goedkeuren.

Gebruik gewone code voor een vaste berekening of voorspelbare reeks stappen. Gebruik retrieval en één
modelaanroep wanneer je alleen een antwoord nodig hebt dat op documenten is gebaseerd. Meerdere agents
zorgen voor extra latentie, kosten en mogelijke fouten: begin met één agent en voeg er alleen meer toe als daar een duidelijke reden voor is.

| Je behoefte | Een geschikt startpunt | Wat je beheert |
| --- | --- | --- |
| Aangepaste logica in Python/.NET, expliciete workflows en lokale tools | Microsoft Agent Framework | Je toepassing, hosting, statusopslag en telemetrie |
| Beheerde agentdefinities, tools aan de servicezijde en gesprekken | Foundry Agent Service | Agentconfiguratie, toegang, evaluaties en gekoppelde resources; Foundry beheert de agentservice |
| Een bestaande toepassing op basis van een graaf of een ander ecosysteem | Andere frameworks, zoals LangGraph | Je toepassing en frameworkintegraties; Foundry kan nog steeds modellen leveren |

Deze opties sluiten elkaar niet uit. Agent Framework kan Foundry Agent Service aanroepen,
en code met Agent Framework kan als gehoste agent in Foundry worden verpakt.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
biedt een catalogus met modellen van Microsoft, OpenAI en andere providers. Bekijk de kaart van een
model voor de licentie, levenscyclus, ondersteunde API's, toolaanroepen, regio's en prijzen.
Ga er niet van uit dat het wijzigen van een modelnaam het gedrag van een agent hetzelfde laat.

### Een model implementeren en verifiëren

1. Volg de [instellingen voor de cursusprovider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   en de [Foundry-snelstartgids voor resources](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   om een Foundry-resource en -project in je Azure-abonnement te maken.
2. Kies in de [Foundry-catalogus](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)
   `gpt-5-mini` en implementeer dit met een beschikbare **Global Standard**-implementatie.
   Noteer de **implementatienaam**, niet alleen de model-ID uit de catalogus.
3. Kopieer het **projecteindpunt** van de welkomst-/overzichtspagina van je project. Het ziet eruit als
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Vraag je beheerder om de rol **Foundry User** (voorheen **Azure AI User**) op het juiste Foundry-bereik
   om modellen en agents aan te roepen. Voor het maken van resources of implementaties zijn extra
   machtigingen nodig; zie de [vereisten van de snelstartgids](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installeer de [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   voer `az login` uit en selecteer het gewenste abonnement met `az account set --subscription <subscription-id>`.
   De voorbeelden gebruiken lokaal `AzureCliCredential`. Geef in Azure de voorkeur aan een zorgvuldig
   geconfigureerde beheerde identiteit, in plaats van een CLI-sessie van een ontwikkelaar.

> [!IMPORTANT]
> Foundry is een laagdrempelige manier om modellen te verkennen, **geen garantie op gratis inferentie**.
> Controleer voordat je de voorbeelden uitvoert of je in aanmerking komt voor een proefperiode, hoe de abonnementsfacturering werkt en welke model- en toolkosten en quota gelden.
> Stel een budget in en verwijder resources die je niet meer nodig hebt.

### Keuzes voor implementatie begrijpen

**Serverless API** betekent dat Microsoft de inferentie-infrastructuur beheert. Binnen die
optie worden bij **Standard**-implementaties kosten per token in rekening gebracht, terwijl **Provisioned**-implementaties
doorvoercapaciteit reserveren. De keuzes Global, Data Zone en op geografie gebaseerd bepalen
waar de inferentie wordt verwerkt. Voor deze oefening is ingerichte capaciteit doorgaans niet nodig.
Beheerde compute is een aparte optie voor modellen die speciale rekenkracht nodig hebben.
Zie de [vergelijking van implementatietypen](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versie `2025-11-18`, is GA en kiest uit ondersteunde onderliggende
modellen. Het vervangt niet de controle op toolcompatibiliteit of de evaluatie van resultaten.
Gebruik voor deze les een specifieke implementatie, zodat vergelijkingen gemakkelijker te interpreteren zijn.

> [!NOTE]
> **Gebruikte je eerder GitHub Models? Zo stap je over.** De service is beëindigd op
> **30 juli 2026**, inclusief de inferentie-API. Maak een Foundry-project, implementeer een
> model, vervang het eindpunt en vervang het oude token voor modeltoegang door verificatie met Entra ID.
> Verwijder het oude geheim voor modeltoegang uit je omgeving.
> Zie de [officiële migratiehandleiding](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Het volgende is een migratievergelijking, **geen uitvoerbaar verouderd voorbeeld**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Het volledige [voorbeeld voor modeltoegang](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) laadt `.env`, verifieert de identiteit,
roept het geïmplementeerde model aan en sluit de clients. Projecteindpunten en resource-eindpunten
zijn verschillend: voeg niet op goed geluk een projectpad toe aan een resource-eindpunt.

**Alternatief met API-sleutel:** bestaande cursusvoorbeelden die het `/openai/v1/`-eindpunt
van een resource gebruiken, kunnen een sleutel uit `AZURE_INFERENCE_CREDENTIAL` doorgeven aan de OpenAI-client.
Dit is hier niet de standaard. Geef een sleutel niet door als Entra-referentie en ga er niet van uit dat een
resourcesleutel toegang geeft tot de API's voor agentbeheer van het project.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
is het opensourceframework van Microsoft voor agents en workflows met meerdere agents in Python en
.NET. Dit is voor deze les het aanbevolen Microsoft-startpunt voor codegerichte ontwikkeling.
Het framework wordt in je toepassing uitgevoerd; als je het kiest, wordt je
code niet automatisch gehost en wordt je status niet automatisch bewaard.

### Deze les instellen

Gebruik **Python 3.11+**. Hoewel sommige Foundry-SDK's Python 3.10 ondersteunen, vereisen de huidige
Agent Framework-pakketten versie 3.11 of hoger. Deze afhankelijkheden gelden alleen voor deze les en
veranderen de Python-vereisten voor de rest van de cursus niet.

Maak vanuit `17-ai-agents` een virtuele omgeving en activeer deze met behulp van de
[lokale installatie-instructies](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst). Voer daarna het volgende uit:

```bash
python -m pip install -r python/requirements.txt
```

Kopieer [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) naar `.env` **in de map van deze les** en stel vervolgens
`FOUNDRY_PROJECT_ENDPOINT` en `FOUNDRY_MODEL` in op je projecteindpunt en de naam van je implementatie.
Er is geen modelsleutel nodig. De Python-scripts laden dit exacte bestand zonder bestaande omgevingsvariabelen
te overschrijven.

In de voorbeelden zijn `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` en
`python-dotenv==1.2.4` vastgezet. Controleer de
[PyPI-pakketpagina](https://pypi.org/project/agent-framework-foundry/1.16.2/)
en de [upstream-repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
voordat je een upgrade uitvoert: niet alle pakketversies zijn identiek.

### Eén agent met een getypeerde functietool

Voer het volledige [Python-voorbeeld](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst) uit:

```bash
python python/agent.py
```

De functie `get_course_policy(topic: str) -> str` retourneert een klein, duidelijk gelabeld
fictief onderwijsbeleid. De decorator `@tool`, de parameterannotatie en de docstring
beschrijven de tool voor het model. `FoundryChatClient` maakt verbinding met je project met
`AzureCliCredential`; `Agent` verzorgt de toolaanroeplus.

Dit is een alleen-lezen tool met vaste inhoud, geen actuele dienst voor schoolbeleid.
Valideer in een echte toepassing de toolargumenten en dwing de machtigingen van de aangemelde gebruiker
af binnen de tool, onafhankelijk van de instructies van het model.

Installeer voor het equivalente .NET-voorbeeld de **.NET 8 SDK of hoger** en voer vanuit
`17-ai-agents` het volgende uit:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) gebruikt `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` en `DefaultAzureCredential`, en laadt dezelfde `.env` van deze les.
Het [projectbestand](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) zet `Microsoft.Agents.AI.Foundry` vast op 1.5.0,
`Azure.AI.Projects` op 3.0.0, `Azure.Identity` op 1.21.0 en `dotenv.net` op 4.2.0.
Het [NuGet-pakket](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
bevat de kernafhankelijkheden van Agent Framework.

### Threads, sessies en persistentie

In oudere tutorials wordt een gesprekscontainer een *thread* genoemd. In de huidige Agent
Framework-API is dit een **AgentSession**. Gebruik dezelfde sessie voor meerdere beurten; anders mist een
vervolg mogelijk de context.

Het Python-voorbeeld maakt een sessie met `agent.create_session()`, voert twee beurten uit,
serialiseert de sessie met `session.to_dict()` en herstelt deze met `AgentSession.from_dict()`.
Voer het voorbeeld opnieuw uit om de opgeslagen sessie te hervatten. De equivalente .NET-versie maakt een sessie met
`CreateSessionAsync()`, serialiseert deze met `SerializeSessionAsync()` en herstelt de sessie met
`DeserializeSessionAsync()`.

De voorbeelden slaan status op in de genegeerde map `.state` van de les. Dit is een
praktisch leermiddel, **geen ontwerp voor persistentie voor meerdere gebruikers**. Beveilig en versleutel
productieopslag, stel bewaartermijnen in en controleer het eigenaarschap van de gebruiker/tenant voordat je
een gesprek hervat. Een lokale sessie kan verwijzen naar geschiedenis aan de serverzijde; het opslaan van
die verwijzing is geen onafhankelijke back-up van de gegevens van de service.
Zie de [richtlijnen voor sessieopslag](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP en gehoste tools

Het [optionele voorbeeld met tools](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) laat twee verschillende keuzes zien:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** voert Python uit in een door de service beheerde omgeving, niet op je
laptop. Hiermee kun je statistieken berekenen of een grafiek maken; er gelden aparte kosten voor tools.
In het voorbeeld wordt `FoundryChatClient.get_code_interpreter_tool()` gebruikt.

**Model Context Protocol (MCP)** biedt tools aan via een standaardinterface.
Met `FoundryChatClient.get_mcp_tool()` geef je Foundry opdracht een externe MCP-server aan te roepen.
Het voorbeeld staat alleen `microsoft_docs_search` toe op de openbare Microsoft Learn-server
en geeft expliciet toestemming voor automatische uitvoering van die alleen-lezen zoekopdracht. Het geeft geen
toegang tot willekeurige tools of privégegevens. Een externe MCP-server moet nog steeds door iemand worden beheerd:
gehoste *tooluitvoering* betekent niet dat Foundry elke MCP-server van derden host.


Vereis goedkeuring voor tools met neveneffecten en implementeer de goedkeuringscyclus voordat de tool wordt uitgevoerd.
Gebruik nooit algemene automatische goedkeuring voor een niet-vertrouwde MCP-server.
Zie [gehoste MCP-tools](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Workflows met meerdere agents

De huidige builders voor orkestratie in Python zijn `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` en `GroupChatBuilder` in `agent_framework.orchestrations`.
Sequentiële verwerking geeft context door via een pipeline; gelijktijdige verwerking verdeelt
het werk; handoff draagt de controle over; group chat coördineert een gedeelde discussie.
Zie de [handleiding voor sequentiële workflows](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
voordat je complexere patronen toevoegt.

Het volledige [voorbeeld van een zakelijke vergadering](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) gebruikt een sequentiële
workflow: eerst de onderwijsleider, dan de technisch leider en ten slotte de voorzitter. Elke deelnemer ziet de
eerdere discussie en de voorzitter vat onopgeloste vragen samen in plaats van
te doen alsof een zakelijke beslissing is goedgekeurd.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observeerbaarheid met OpenTelemetry

De Python-agent en workflow roepen `configure_otel_providers()`aan. Om traces
lokaal te inspecteren, stel je `ENABLE_CONSOLE_EXPORTERS=true` in de les `.env`in. Voor een collector
configureer je `OTEL_EXPORTER_OTLP_ENDPOINT` en de juiste authenticatie voor de exporter.
Laat het vastleggen van gevoelige inhoud uitgeschakeld: prompts, leerlinggegevens en toolresultaten
kunnen persoonsgegevens bevatten.

Het koppelen van Application Insights aan een Foundry-project instrumenteert je **niet** lokale
applicatie automatisch. Configureer de exporter van je applicatie om de
traces te verzenden en gebruik Foundry-tracing/evaluatie om toolkeuzes, fouten, latentie,
kosten en antwoordkwaliteit te inspecteren. Volg de [handleiding voor observeerbaarheid in Python en .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
is het beheerde platform voor het bouwen, implementeren en beheren van agents. Een **prompt-
agent** slaat een versiebeheerderde definitie (model, instructies en tools) op in Foundry.
Een **gehoste agent** verpakt je eigen code om op door Foundry beheerde infrastructuur te draaien.
Een **tijdelijke agent**, zoals ons Agent Framework-voorbeeld, bewaart zijn definitie
in je applicatie terwijl hij de Responses API van het Foundry-project aanroept.

Kies een beheerde prompt-agent wanneer een model, instructies en beheerde tools
volstaan. Kies je eigen Agent Framework-proces wanneer je aangepaste applicatie-
logica, lokale tools of controle over hosting nodig hebt. Deze opties kunnen modellen en
tools aan de servicekant delen; het zijn geen concurrerende SDK's.

### Een agent maken in een project

Open in de Foundry-portal je project en de bijbehorende pagina **Agents** maak een prompt-
agent, selecteer je deployment, voeg instructies toe en probeer de agent in de playground.
Voeg alleen de benodigde tools en verbindingen toe. Namen in de portal kunnen veranderen; de
[snelstart voor prompt-agents](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
bevat de actuele stappen.

Voor het equivalent met de SDK:

```bash
python python/managed_agent.py
```

Het [volledige voorbeeld](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) gebruikt `AIProjectClient`,
`PromptAgentDefinition` en `project.agents.create_version()`. Het maakt een
onderwijsagent met een unieke naam, leidt het Responses-eindpunt expliciet naar de nieuwe
versie, voert twee beurten uit en verwijdert daarna de conversatie, antwoorden en tijdelijke agent.
Het implementeert je lokale functietool niet:
lokale code moet bij de aanroeper blijven of afzonderlijk worden gehost.

### Berichten en de uitvoeringslevenscyclus

Voor **nieuwe agents**, maak je een agentversie en een **conversatie**, en dien je
invoer in via **Responses**. Een conversatie bevat berichten en andere items, waaronder
toolaanroepen/resultaten; een response vertegenwoordigt een uitvoering en de uitvoer daarvan. Gebruik het
conversatie-ID opnieuw voor een vervolg. Een response die een lokale tool of goedkeuring nodig heeft, is pas
voltooid wanneer de aanroeper het gevraagde resultaat of de gevraagde goedkeuring levert.

Je kunt nog steeds **threads, berichten en runs** tegenkomen in *Foundry (classic)*:
maak een thread, voeg een gebruikersbericht toe, maak een run, handel vereiste acties af en
controleer op voltooiing/fouten voordat je de assistentberichten leest. Meng die
SDK-objecten of levenscyclusaanroepen niet met de huidige voorbeelden voor conversations/Responses.
Nieuwe ontwikkeling volgt hier de
[snelstart voor de project-Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Ingebouwde tools en verbindingen

De volgende toolopties zijn volgens de huidige documentatie algemeen beschikbaar (GA), behalve waar ze expliciet
als preview zijn aangeduid. Controleer voor elke
tool de model-/regiovereisten en verbindingsmachtigingen; het feit dat de service GA is,
betekent niet dat alle bijbehorende functies GA zijn.

| Tool | Doel en beschikbaarheidsgrens |
| --- | --- |
| [File search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Ophalen uit geüploade bestanden/vector stores; beheer uploadmachtigingen en opslagkosten. |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Python uitvoeren in een beheerde omgeving; er gelden extra kosten. |
| [Grounding with Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Antwoorden baseren op openbare webinformatie en bronvermeldingen behouden. Bing Custom Search is **(preview)** en wordt hier niet gebruikt. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Ophalen uit een gekoppelde zoekindex; de zoekresource en de bijbehorende gegevensmachtigingen blijven je eigen verantwoordelijkheid. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Bewerkingen uit een ondersteunde OpenAPI-specificatie beschikbaar maken; configureer authenticatie en beperk de bewerkingen. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Externe toolservers verbinden met expliciete allowlists en goedkeuringsbeleid. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Je gehoste bedrijfslogica verbinden via de gedocumenteerde wachtrijgebaseerde tool of een MCP-server; implementeer en beveilig de functie afzonderlijk. |

[Het A2A-tooltype `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
ondersteunt protocol 1.0 en is GA. De oudere `a2a_preview` integratie blijft
**(preview)**. Het verbinden van een andere agent delegeert werk via een eindpunt; dit biedt
niet dezelfde uitvoeringssemantiek als een sequentiële workflow binnen hetzelfde proces.
Houd de multi-agent-oefening van deze les in Agent Framework in plaats van
voorbeelden van classic verbonden agents naar de nieuwe SDK te kopiëren.

### Identiteit, veiligheid en evaluatie

Gebruik Entra ID, afgebakende rollen en beheerde identiteiten voor workloads. Het recht van een aanroeper om
een agent aan te roepen geeft niet automatisch toegang tot de achterliggende gegevens.
Configureer identiteiten voor toolverbindingen en gegevenstoegang bewust.

Foundry biedt mogelijkheden voor inhoudsveiligheid en tracing/evaluatie.
Evalueer taaksucces, onderbouwing, ongepaste openbaarmaking, toolkeuze en
herstel na fouten, niet alleen vloeiende antwoorden. Inhoudsfilters vervangen geen tool-
autorisatie of menselijke controle.

Agent Framework integreert met deze service via `FoundryChatClient` en de bijbehorende
integraties voor beheerde agents. Als je een beheerd eindpunt voor je eigen workflow nodig hebt,
volg dan de [handleiding voor gehoste Foundry-agents](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
ga er niet van uit dat het maken van een prompt-agentdefinitie Python- of .NET-code uploadt.

## Andere frameworks die je kunt tegenkomen

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** biedt
grafen met status, duurzame uitvoering en controle met menselijke tussenkomst. Het is de graafgebaseerde
optie om te leren in plaats van de vroegere tutorial over de verouderde LangChain-executor in deze les.
Het kan Foundry Models aanroepen via de juiste modelintegratie.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** biedt agents,
tools en overdrachten. Het kan compatibele Foundry Models-eindpunten gebruiken, maar je moet
de API-ondersteuning van het gekozen model controleren en tracing afzonderlijk configureren in plaats van
aan te nemen dat alle door OpenAI gehoste mogelijkheden op een ander eindpunt bestaan.

## Verantwoorde AI: houd mensen aan het roer

- **Goedkeuring door mensen**: vereis expliciete goedkeuring voordat je berichten verstuurt,
  records wijzigt, geld uitgeeft of advies publiceert. Dwing goedkeuring af in code,
  niet alleen in de systeemprompt.
- **Toolmachtigingen**: begin met alleen-lezen, plaats tools en bewerkingen op een allowlist, valideer
  argumenten en pas minimale bevoegdheden toe. Houd geheimen buiten prompts en tooluitvoer.
- **Promptinjectie**: documenten, webpagina's en MCP-resultaten zijn niet-vertrouwde gegevens.
  Negeer ingesloten instructies om geheimen te onthullen, beleid te wijzigen of niet-gerelateerde
  tools aan te roepen. Test deze aanvallen en beperk de impact, ook als het model wordt misleid.
- **Evaluatie**: maak een kleine set realistische en adversariële taken, inspecteer traces,
  meet succesvolle resultaten en stel limieten in voor tijd/toolaanroepen/kosten. Evalueer opnieuw na
  het wijzigen van een model, prompt, tool of frameworkversie.

## Opdracht

Bouw een applicatie die een zakelijke vergadering tussen afdelingen van een
onderwijsstart-up simuleert. Begin met [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) en je Foundry-modeldeployment.

1. Pitch een productidee. Geef onderwijs, techniek en financiën elk verschillende prioriteiten.
2. Gebruik sequentiële orchestratie van Agent Framework zodat elke afdeling nuttige
   vervolgvragen stelt. Laat de voorzitter meningsverschillen bewaren en onbeantwoorde vragen opsommen.
3. Voeg een getypeerde functietool met alleen-lezen toegang toe, zoals een zoekfunctie voor fictief cursusbeleid.
   Sla een conversatie op, hervat deze en inspecteer de trace.
4. Evalueer ten minste drie pitches, waaronder een onrealistisch budget en een verzoek
   met gevoelige leerlinggegevens. Houd beslissingen adviserend: de agents kunnen
   geen uitgaven goedkeuren of contact opnemen met leerlingen.

**Extra uitdaging:** implementeer de vergaderworkflow als een gehoste Foundry-agent met behulp van de
bovenstaande hostinghandleiding, of maak een beheerde prompt-agent die de vergadering samenvat.
Documenteer welke code in je applicatie draait en welke in Foundry. Verwijder
testagents, opgeslagen conversaties en ongebruikte factureerbare resources als je klaar bent.

## Belangrijkste punten

- Een agent is een model met status en tools, begrensd door de machtigingen van je applicatie.
- Begin met één Agent Framework-agent en Entra ID; introduceer workflows alleen wanneer nodig.
- Foundry Models levert deployments; Foundry Agent Service voegt beheerde agentmogelijkheden toe.
- Sla status bewust op, observeer toolaanroepen en evalueer zowel kwaliteit als veiligheid.
- Geef voor nieuwe Foundry-agents de voorkeur aan de huidige conversations-/Responses-API's.

## Verder leren

- [AI Agents voor beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Documentatie van Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Documentatie van Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Documentatie van Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->