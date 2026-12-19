[![Video van de les over AI-agenten (opgenomen vóór deze update van december 2026)](../../../translated_images/nl/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AI-agenten bouwen

## Inleiding

AI-agenten combineren een taalmodel met tools en gespreksstatus. In plaats van alleen
voor te stellen wat er moet gebeuren, kan een agent een beschikbare tool kiezen, het resultaat ervan bekijken en
beslissen wat de volgende stap is. Jij, de ontwikkelaar, bepaalt welke acties de agent mag uitvoeren.

Deze les behandelt drie elkaar aanvullende bouwstenen op het platform van Microsoft:

- **Microsoft Agent Framework**: agenten schrijven en orkestreren in Python of .NET.
- **Foundry Agent Service**: een beheerde service gebruiken voor agentdefinities, gesprekken en tools.
- **Microsoft Foundry Models**: de modellen vinden en implementeren die je agenten aanroepen.

De oorspronkelijke video introduceert eerdere frameworks. Volg de onderstaande voorbeelden voor
de huidige implementatie. De product- en pakketinformatie is gecontroleerd op **4 december 2026**.

## Leerdoelen

Na het volgen van deze les kun je:

- De **LLM + status + tools** definitie van een agent uitleggen.
- Een Agent Framework-agent bouwen met een getypeerde functietool en Microsoft Entra ID-verificatie.
- Gespreksstatus behouden en meerdere agenten coördineren.
- Kiezen tussen het uitvoeren van je eigen agenttoepassing en het gebruik van Foundry Agent Service.
- Agentgedrag evalueren en tools beveiligen met machtigingen en menselijke goedkeuring.

## Wat zijn AI-agenten?

**AI-agenten geven grote taalmodellen (LLM's) de mogelijkheid om taken uit te voeren door ze toegang te geven
tot status en tools.**

![Een agent combineert een taalmodel, gespreksstatus en tools om op een verzoek van een gebruiker te reageren.](../../../translated_images/nl/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Groot taalmodel** - Het model interpreteert een verzoek en stelt de volgende actie voor.
De standaardversie in de cursustekst is `gpt-6-luna` (Azure-versie `2026-09-22`), geïmplementeerd onder
een naam die je kiest. De gepubliceerde buitengebruikstellingsdatum is **11 maart 2028**. Een GA-aanduiding
garandeert geen beschikbaarheid in elke regio, compatibiliteit met tools of garantie van zes maanden.
Volg de [controle van de levenscyclus van de provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
en valideer vervolgens de agenttools en gespreksstatus uit deze les in je implementatie.
Gebruik Responses voor redeneren met tools; functieaanroepen in Chat Completions vereisen
`reasoning_effort="none"` voor dit model.

**Status** - Gespreksgeschiedenis, toolresultaten en toepassingsgegevens bieden context
voor de volgende beurt. Status is niet hetzelfde als modeltraining en blijft niet
automatisch behouden na een procesherstart.

**Tools** - Functies, zoekservices, API's of andere agenten voeren specifieke taken uit.
Het model vraagt een toolaanroep aan; je toepassing of de service voert deze uit.
Een model een tool geven, geeft het geen toestemming om de toegangscontroles van je toepassing te omzeilen.

## Wanneer gebruik je agenten?

Agenten zijn nuttig wanneer de volgende stap afhangt van informatie die tijdens een taak wordt ontdekt.
Een onderwijsassistent kan cursusinformatie ophalen, controleren of aan de vereisten voor een les is voldaan en
een cursist een verduidelijkende vraag stellen. Een supportagent kan een probleem diagnosticeren en
een ticket opstellen dat door iemand moet worden goedgekeurd.

Gebruik gewone code voor een vaste berekening of voorspelbare reeks stappen. Gebruik retrieval en één
modelaanroep als je alleen een antwoord nodig hebt dat is gebaseerd op documenten. Meerdere agenten
verhogen de latentie, kosten en kans op fouten: begin met één en voeg er alleen meer toe als daar een duidelijke reden voor is.

| Je behoefte | Een geschikt uitgangspunt | Wat je beheert |
| --- | --- | --- |
| Aangepaste Python- of/.NET-logica, expliciete workflows en lokale tools | Microsoft Agent Framework | Je toepassing, hosting, statusopslag en telemetrie |
| Beheerde agentdefinities, tools aan de servicezijde en gesprekken | Foundry Agent Service | Agentconfiguratie, toegang, evaluaties en gekoppelde resources; Foundry beheert de agentservice |
| Een bestaande toepassing op basis van een graaf of een ander ecosysteem | Andere frameworks, zoals LangGraph | Je toepassing en frameworkintegraties; Foundry kan nog steeds modellen leveren |

Deze sluiten elkaar niet uit. Agent Framework kan Foundry Agent Service aanroepen,
en code met Agent Framework kan worden verpakt als een door Foundry gehoste agent.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
biedt een catalogus met modellen van Microsoft, OpenAI en andere providers. Bekijk de
modelkaart voor de licentie, levenscyclus, ondersteunde API's, toolaanroepen, regio's en prijzen.
Ga er niet van uit dat het wijzigen van een modelnaam hetzelfde agentgedrag oplevert.

### Een model implementeren en verifiëren

1. Volg de [instellingen voor de cursusprovider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   en de [Foundry-resource-snelstartgids](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   om een Foundry-resource en -project in je Azure-abonnement te maken.
2. Kies in de [Foundry-catalogus](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   de `gpt-6-luna` versie `2026-09-22` en implementeer deze met een beschikbare **Global Standard** implementatie.
   Noteer de **implementatienaam**, en niet alleen de model-ID uit de catalogus.
3. Kopieer het **projecteindpunt** van de overzichtspagina van je project. Het ziet er zo uit:/Vraag je beheerder om de rol
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Vraag je beheerder om de **Foundry User** -rol (voorheen **Azure AI User**) op het juiste Foundry-bereik
   om modellen en agenten aan te roepen. Voor het maken van resources of implementaties zijn extra
   machtigingen nodig; zie de [vereisten voor de snelstartgids](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installeer de [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   voer `az login`uit en selecteer het gewenste abonnement met `az account set --subscription <subscription-id>`.
   De voorbeelden gebruiken `AzureCliCredential` lokaal. Geef in Azure de voorkeur aan een bewust
   geconfigureerde beheerde identiteit in plaats van een CLI-sessie van een ontwikkelaar.

> [!IMPORTANT]
> Foundry is een laagdrempelige manier om modellen te verkennen, **geen belofte van gratis inferentie**.
> Controleer of je in aanmerking komt voor een proefversie, de facturering van je abonnement, kosten voor modellen en tools, en quota voordat je
> de voorbeelden uitvoert. Stel een budget in en verwijder resources die je niet meer nodig hebt.

### Implementatiekeuzes begrijpen

**Serverless API** betekent dat Microsoft de inferentie-infrastructuur beheert. Binnen die
optie **Standard** -implementaties brengen kosten per token in rekening, terwijl **Provisioned** -implementaties
doorvoercapaciteit reserveren. Keuzes voor Global, Data Zone en geografie bepalen
waar inferentie wordt verwerkt. Voor deze oefening is ingerichte capaciteit doorgaans niet nodig.
Beheerde rekenkracht is een afzonderlijke optie voor modellen die specifieke rekenkracht nodig hebben.
Zie de [vergelijking van implementatietypen](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**De**, versie van Model Router `2025-11-18`is GA en selecteert uit ondersteunde onderliggende
modellen. Dit vervangt niet de controle op compatibiliteit met tools of de evaluatie van resultaten.
Gebruik voor deze les een specifieke implementatie, zodat vergelijkingen gemakkelijker te interpreteren zijn.

> [!NOTE]
> **GitHub Models eerder gebruikt? Zo stap je over.** De service is buiten gebruik gesteld op
> **30 juli 2026**, inclusief de inferentie-API. Maak een Foundry-project, implementeer een
> model, vervang het eindpunt en vervang het oude token voor modeltoegang door Entra ID
> -verificatie. Verwijder het oude geheim voor modeltoegang uit je omgeving.
> Zie de [officiële migratiehandleiding](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Het volgende is een migratievergelijking, **geen uitvoerbaar verouderd voorbeeld**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Het volledige [voorbeeld voor modeltoegang](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) laadt `.env`, voert verificatie uit,
roept het geïmplementeerde model aan en sluit de clients. Projecteindpunten en resource-eindpunten
zijn verschillend: voeg niet op goed geluk een projectpad toe aan een resource-eindpunt.

**Alternatief met API-sleutel:** bestaande cursusvoorbeelden gebruiken mogelijk het `/openai/v1/`
eindpunt van een resource en geven een sleutel door via `AZURE_INFERENCE_CREDENTIAL` aan de OpenAI-client.
Dit is hier niet de standaardmethode. Geef geen sleutel door als Entra-referentie en ga er niet van uit dat een
resourcesleutel toegang geeft tot de API's voor project- en agentbeheer.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
is het opensourceframework van Microsoft voor agenten en workflows met meerdere agenten in Python en
.NET. Het is het aanbevolen codegerichte uitgangspunt van Microsoft voor deze les.
Het framework wordt in je toepassing uitgevoerd; de keuze ervoor host je
code niet automatisch en bewaart je status niet automatisch.

### Deze les instellen

Gebruik **Python 3.14.11** voor een nieuwe omgeving; **Python 3.12** is de minimale versie voor de cursus.
Houd de vastgezette Agent Framework-pakketten voor deze les in een afzonderlijke virtuele
omgeving in plaats van ze te mengen met de afhankelijkheden in de hoofdmap van de cursus.

Maak vanuit `17-ai-agents`een virtuele omgeving en activeer deze volgens de
[lokale installatie-instructies](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), en voer daarna het volgende uit:

```bash
python -m pip install -r python/requirements.txt
```

Kopieer [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) naar `.env` **in de map van deze les**, en stel vervolgens
`FOUNDRY_PROJECT_ENDPOINT` en `FOUNDRY_MODEL` in op je projecteindpunt en implementatie
naam. Een model-API-sleutel is niet nodig. De Python-scripts laden precies dit bestand zonder
bestaande omgevingsvariabelen te overschrijven.

In de voorbeelden zijn `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` en
`python-dotenv==1.2.4`vastgezet. Controleer het
[PyPI-pakket](https://pypi.org/project/agent-framework-foundry/1.16.2/)
en de [upstream-repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
voordat je een upgrade uitvoert: pakketversies zijn niet allemaal hetzelfde.

### Eén agent met een getypeerde functietool

Voer het volledige [Python-voorbeeld](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

uit. De `get_course_policy(topic: str) -> str` functie retourneert een klein, duidelijk gelabeld
fictief onderwijsbeleid. De `@tool` decorator, parameterannotatie en docstring
beschrijven de tool voor het model. `FoundryChatClient` maakt verbinding met je project via
`AzureCliCredential`; `Agent` en verwerkt de toolaanroepcyclus.

Dit is een alleen-lezen tool met vaste inhoud, geen live dienst voor schoolbeleid.
Valideer in een echte toepassing de toolargumenten en dwing de machtigingen van de aangemelde gebruiker af
binnen de tool, onafhankelijk van de instructies van het model.

Installeer voor het equivalente .NET-voorbeeld de **..NET 8 SDK of hoger**, en voer vervolgens vanuit
`17-ai-agents`het volgende uit:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) gebruikt `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` en `DefaultAzureCredential`, en laadt dezelfde les `.env`.
Het [projectbestand](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) legt versie `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 en `dotenv.net` 4.2.0.
vast. Het [NuGet-pakket](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
voegt de kernafhankelijkheden van Agent Framework toe.

### Threads, sessies en persistentie

In oudere zelfstudies wordt een gesprekscontainer een *thread*. In de huidige API van Agent
Framework is dit een **AgentSession**. Gebruik dezelfde sessie voor meerdere beurten; anders kan een
vervolgvraag zonder context zijn.

Het Python-voorbeeld maakt een sessie met `agent.create_session()`, voert twee beurten uit,
serialiseert deze met `session.to_dict()` en herstelt deze met `AgentSession.from_dict()`.
Voer het opnieuw uit om de opgeslagen sessie te hervatten. Het equivalente .NET-voorbeeld maakt een sessie met
`CreateSessionAsync()`, serialiseert deze met `SerializeSessionAsync()` en herstelt deze met
`DeserializeSessionAsync()`.

De voorbeelden slaan de status op in de genegeerde `.state` map van de les. Dit is een
handig hulpmiddel voor het onderwijs, **geen persistentieontwerp voor meerdere gebruikers**. Beveilig en versleutel
productieopslag, stel bewaartermijnen in en controleer het eigenaarschap van de gebruiker/en tenant voordat je
een gesprek hervat. Een lokale sessie kan verwijzen naar geschiedenis aan de serverzijde; het opslaan van
die verwijzing is geen zelfstandige back-up van de gegevens van de service.
Zie de [richtlijnen voor sessieopslag](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP en gehoste tools

Het [optionele tools-voorbeeld](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) laat twee verschillende keuzes zien:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** voert Python uit in een door de service beheerde omgeving, niet op je
laptop. De tool kan statistieken berekenen of een grafiek maken en brengt afzonderlijke toolkosten met zich mee.
Het voorbeeld gebruikt `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** biedt tools aan via een standaardinterface.
`FoundryChatClient.get_mcp_tool()` instrueert Foundry om een externe MCP-server aan te roepen.
Het voorbeeld staat alleen `microsoft_docs_search` toe op de openbare Microsoft Learn-server
en staat automatische uitvoering van die alleen-lezen zoekactie expliciet toe. Het
geeft geen toegang tot willekeurige tools of privégegevens. Een externe MCP-server moet nog steeds door
iemand worden beheerd: gehoste *tooluitvoering* betekent niet dat Foundry elke
externe MCP-server host.

Vereis voor tools met neveneffecten goedkeuring en implementeer de goedkeuringscyclus
voordat de tool wordt uitgevoerd. Gebruik nooit algemene automatische goedkeuring voor een niet-vertrouwde MCP-server.
Zie [gehoste MCP-tools](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Workflows met meerdere agenten

De huidige Python-orkestratiebouwers zijn `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` en `GroupChatBuilder` in `agent_framework.orchestrations`.
Sequentiële verwerking geeft context door via een pijplijn; gelijktijdige verwerking vertakt
werk; een overdracht draagt de controle over; groepschat coördineert een gedeelde discussie.
Zie de [tutorial over sequentiële workflows](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
voordat je complexere patronen toevoegt.

Het volledige [voorbeeld van een zakelijke vergadering](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) gebruikt een sequentiële
workflow: eerst de onderwijsleider, dan de engineeringleider en vervolgens de voorzitter. Elke deelnemer ziet de
eerdere discussie, en de voorzitter vat onopgeloste vragen samen in plaats van te
doen alsof er een zakelijke beslissing is goedgekeurd.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observability met OpenTelemetry

De Python-agent en workflow roepen `configure_otel_providers()`. in. traces te inspecteren
stel je lokaal `ENABLE_CONSOLE_EXPORTERS=true` in de les in `.env`. Voor een collector
configureer je `OTEL_EXPORTER_OTLP_ENDPOINT` en de juiste authenticatie voor de exporter.
Laat het vastleggen van gevoelige inhoud uitgeschakeld: prompts, gegevens van cursisten en toolresultaten
kunnen persoonsgegevens bevatten.

Door Application Insights met een Foundry-project te verbinden, wordt **niet** automatisch je
lokale applicatie geïnstrumenteerd. Configureer de exporter van je applicatie om de
traces te verzenden en gebruik de Foundry-tracering/evaluatie om toolkeuzes, fouten, latentie,
kosten en antwoordkwaliteit te inspecteren. Volg de handleiding voor [observability voor Python en .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
is het beheerde platform voor het bouwen, implementeren en beheren van agents. Een **prompt-
agent** slaat een versiebeheerde definitie op met het (model, de instructies en de tools) in Foundry.
Een **gehoste agent** verpakt je eigen code om die uit te voeren op door Foundry beheerde infrastructuur.
Een **tijdelijke agent**, zoals ons voorbeeld met Agent Framework, houdt zijn definitie
in je applicatie terwijl het de Responses API van het Foundry-project aanroept.

Kies een beheerde prompt-agent wanneer een model, instructies en beheerde tools
voldoende zijn. Kies je eigen Agent Framework-proces wanneer je aangepaste applicatie-
logica, lokale tools of controle over de hosting nodig hebt. Deze opties kunnen modellen en
tools aan de servicezijde delen; het zijn geen concurrerende SDK's.

### Een agent maken in een project

Open in de Foundry-portal je project en de pagina **Agents** , maak een prompt-
agent, selecteer je implementatie, voeg instructies toe en probeer de agent uit in de playground.
Voeg alleen de tools en verbindingen toe die nodig zijn. De labels in de portal kunnen veranderen; de
[quickstart voor prompt-agents](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
bevat de actuele stappen.

De equivalente SDK-aanpak:

```bash
python python/managed_agent.py
```

Het [volledige voorbeeld](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) gebruikt `AIProjectClient`,
`PromptAgentDefinition` en `project.agents.create_version()`. Het maakt een
uniek benoemde onderwijsagent, routeert het Responses-eindpunt expliciet naar de nieuwe
versie, voert twee beurten uit en verwijdert daarna de conversatie, antwoorden en tijdelijke agent
van de agent. Je lokale functietool wordt niet geïmplementeerd:
lokale code moet bij een aanroeper blijven of afzonderlijk worden gehost.

### Berichten en de uitvoeringscyclus

Voor **nieuwe agents**, maak je een agentversie en een **conversatie**, en verstuur je
invoer met **Responses**. . Een conversatie slaat berichten en andere items op, waaronder
toolaanroepen/en resultaten; een antwoord staat voor een uitvoering en de uitvoer daarvan. Gebruik dezelfde
conversatie-ID voor een vervolg. Een antwoord waarvoor een lokale tool of goedkeuring nodig is, is pas
voltooid wanneer de aanroeper het gevraagde resultaat of de gevraagde goedkeuring aanlevert.

Je kunt nog steeds **threads, berichten en runs** tegenkomen in *Foundry (classic)*:
: maak een thread, voeg een gebruikersbericht toe, start een run, behandel vereiste acties en
controleer of de uitvoering is voltooid of/mislukt voordat je de berichten van de assistent leest. Meng deze
SDK-objecten of levenscyclusaanroepen niet met de huidige voorbeelden van/conversaties en Responses.
Nieuwe ontwikkeling hier volgt de
[quickstart voor de project-Responses-API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Ingebouwde tools en verbindingen

De volgende toolopties zijn GA volgens de huidige documentatie, behalve waar ze expliciet als
preview zijn gemarkeerd. Controleer de vereisten voor
het model van elke tool,/de regio en de verbindingsmachtigingen; dat de service GA is, betekent
niet dat elke bijbehorende functie GA is.

| Tool | Doel en beschikbaarheidsbeperking |
| --- | --- |
| [Bestanden doorzoeken](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Informatie ophalen uit geüploade bestanden/en vector stores; beheer uploadmachtigingen en opslagkosten. |
| [Code-interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Voer Python uit in een beheerde omgeving; hieraan zijn extra kosten verbonden. |
| [Onderbouwing met Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Onderbouw antwoorden met openbare webinformatie en behoud bronvermeldingen. Bing Custom Search is **(in preview)** en wordt hier niet gebruikt. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Informatie ophalen uit een verbonden zoekindex; de zoekresource en de machtigingen voor de gegevens blijven jouw verantwoordelijkheid. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Stel bewerkingen beschikbaar vanuit een ondersteunde OpenAPI-specificatie; configureer de authenticatie en beperk de bewerkingen. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Verbind externe toolservers met expliciete toelatingslijsten en goedkeuringsbeleidsregels. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Verbind je gehoste bedrijfslogica via de gedocumenteerde wachtrijgebaseerde tool of een MCP-server; implementeer en beveilig de functie afzonderlijk. |

[Het A2A-tooltype `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
ondersteunt protocol 1.0 en is GA. De oudere `a2a_preview` integratie blijft
**(in preview)**. . Door een andere agent te verbinden, wordt werk gedelegeerd via een eindpunt; dit
biedt niet dezelfde uitvoeringssemantiek als een sequentiële workflow binnen hetzelfde proces.
Houd de oefening met meerdere agents in deze les in Agent Framework, in plaats van
voorbeelden van klassieke verbonden agents over te nemen in de nieuwe SDK.

### Identiteit, veiligheid en evaluatie

Gebruik Entra ID, rollen met beperkte rechten en beheerde identiteiten voor workloads. Het recht van een aanroeper om
een agent aan te roepen, geeft niet automatisch toegang tot de gegevens die de agent verderop gebruikt.
Configureer de identiteiten voor toolverbindingen en de gegevenstoegang bewust.

Foundry biedt veiligheidsmaatregelen voor inhoud en mogelijkheden voor tracering en/evaluatie.
Evalueer het succes van taken, de feitelijke onderbouwing, ongepaste openbaarmaking, toolkeuze en
herstel na fouten, niet alleen de vloeiendheid van antwoorden. Inhoudsfilters vervangen geen tool-
machtigingen of menselijke controle.

Agent Framework integreert met deze service via `FoundryChatClient` en de
integraties voor beheerde agents. Als je een beheerd eindpunt voor je eigen workflow nodig hebt,
volg dan de [handleiding voor gehoste agents in Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
en ga er niet van uit dat het maken van een prompt-agentdefinitie Python- of .NET-code uploadt.

## Andere frameworks die je kunt tegenkomen

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** biedt
statusvolle grafen, duurzame uitvoering en controle met een mens in de lus. Het is de grafengebaseerde
optie om te leren in plaats van de verouderde tutorial over de LangChain-executor uit deze les.
Het kan Foundry Models aanroepen via de juiste modelintegratie.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** biedt agents,
tools en overdrachten. Het kan compatibele Foundry Models-eindpunten gebruiken, maar je moet
de API-ondersteuning van het geselecteerde model controleren en tracering afzonderlijk configureren, in plaats van
ervan uit te gaan dat elke mogelijkheid die op OpenAI wordt gehost ook op een ander eindpunt beschikbaar is.

## Verantwoorde AI: houd mensen in controle

- **Goedkeuringen met een mens in de lus**: vereisen expliciete goedkeuring voordat berichten worden verzonden,
  records worden gewijzigd, geld wordt uitgegeven of advies wordt gepubliceerd. Dwing goedkeuring af in code,
  niet alleen in de systeemprompt.
- **Toolmachtigingen**: beginnen met alleen-lezen; sta alleen goedgekeurde tools en bewerkingen toe, valideer
  argumenten en pas minimale bevoegdheden toe. Houd geheimen buiten prompts en tooluitvoer.
- **Promptinjectie**: documenten, webpagina's en MCP-resultaten zijn niet-vertrouwde gegevens.
  Negeer ingesloten instructies om geheimen prijs te geven, het beleid te wijzigen of niet-gerelateerde
  tools aan te roepen. Test deze aanvallen en beperk de impact, zelfs wanneer het model wordt misleid.
- **Evaluatie**: stel een kleine verzameling realistische en vijandige taken samen, inspecteer traces,
  meet succesvolle resultaten en stel limieten in voor tijd,/toolaanroepen en/kosten. Evalueer opnieuw na het
  wijzigen van een model, prompt, tool of frameworkversie.

## Opdracht

Bouw een applicatie die een zakelijke vergadering simuleert tussen afdelingen van een
onderwijsstartup. Begin met [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) en je Foundry-modelimplementatie.

1. Pitch een productidee. Geef de afdelingen onderwijs, engineering en financiën elk eigen prioriteiten.
2. Gebruik sequentiële orkestratie van Agent Framework, zodat elke afdeling nuttige
   vervolgvragen stelt. Laat de voorzitter meningsverschillen behouden en onbeantwoorde vragen opsommen.
3. Voeg een alleen-lezen, getypeerde functietool toe, zoals een fictieve opvraging van cursusbeleid.
   Sla een conversatie op en hervat deze; inspecteer ook de trace.
4. Evalueer ten minste drie pitches, waaronder een onrealistisch budget en een verzoek
   met gevoelige gegevens van cursisten. Houd beslissingen adviserend: de agents mogen geen
   uitgaven goedkeuren of contact opnemen met cursisten.

**Uitdagende extra opdracht:** implementeer de vergaderworkflow als een gehoste agent in Foundry met behulp van de
hostinghandleiding hierboven, of maak een beheerde prompt-agent die de vergadering samenvat.
Documenteer welke code in je applicatie wordt uitgevoerd en welke in Foundry. Verwijder
testagents, opgeslagen conversaties en ongebruikte resources waarvoor kosten in rekening worden gebracht wanneer je klaar bent.

## Belangrijkste punten

- Een agent bestaat uit een model met status en tools, begrensd door de machtigingen van je applicatie.
- Begin met één Agent Framework-agent en Entra ID; introduceer workflows alleen wanneer dat nodig is.
- Foundry Models levert implementaties; Foundry Agent Service voegt mogelijkheden voor beheerde agents toe.
- Bewaar status bewust, observeer toolaanroepen en evalueer zowel kwaliteit als veiligheid.
- Geef voor nieuwe Foundry-agents de voorkeur aan de huidige/conversatie- en Responses-API's.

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