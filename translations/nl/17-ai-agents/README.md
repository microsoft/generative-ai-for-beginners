[![Video van de les over AI-agents (opgenomen vóór deze update van december 2026)](../../../translated_images/nl/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AI-agents bouwen

## Inleiding

AI-agents combineren een taalmodel met tools en gespreksstatus. In plaats van alleen
voor te stellen wat er moet gebeuren, kan een agent een beschikbare tool kiezen, het resultaat ervan bekijken en
beslissen wat de volgende stap is. Jij, de ontwikkelaar, bepaalt welke acties de agent mag uitvoeren.

Deze les behandelt drie elkaar aanvullende bouwstenen op het platform van Microsoft:

- **Microsoft Agent Framework**: agents schrijven en orkestreren in Python of .NET.
- **Foundry Agent Service**: een beheerde service gebruiken voor agentdefinities, gesprekken en tools.
- **Microsoft Foundry Models**: de modellen ontdekken en implementeren die je agents aanroepen.

De oorspronkelijke video introduceert eerdere frameworks. Volg de onderstaande voorbeelden voor de
huidige implementatie. Product- en pakketinformatie is gecontroleerd op **4 december 2026**.

## Leerdoelen

Na deze les kun je:

- De **LLM + status + tools** definitie van een agent uitleggen.
- Een Agent Framework-agent bouwen met een getypeerde functietool en Microsoft Entra ID-verificatie.
- De gespreksstatus behouden en meerdere agents coördineren.
- Kiezen tussen het uitvoeren van je eigen agenttoepassing en het gebruik van Foundry Agent Service.
- Het gedrag van agents evalueren en tools beveiligen met machtigingen en menselijke goedkeuring.

## Wat zijn AI-agents?

**AI-agents stellen grote taalmodellen (LLM's) in staat taken uit te voeren door ze toegang te geven
tot status en tools.**

![Een agent combineert een taalmodel, gespreksstatus en tools om een verzoek van een gebruiker uit te voeren.](../../../translated_images/nl/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Groot taalmodel** - Het model interpreteert een verzoek en stelt de volgende actie voor.
Voorbeelden in de Foundry-catalogus zijn `gpt-5-mini` (versie `2025-08-07`),
`gpt-5.4-mini` (versie `2026-03-17`) en `Llama-3.3-70B-Instruct`. Deze zijn
algemeen beschikbaar (GA) in de gecontroleerde
[tabel met de levenscyclus van modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA betekent niet dat het model in elke regio beschikbaar is of met elke tool compatibel is. In deze les
wordt de standaardinstelling van de cursus gebruikt, `gpt-5-mini`, geïmplementeerd onder een naam die je zelf kiest.

**Status** - Gespreksgeschiedenis, toolresultaten en toepassingsgegevens geven context
voor de volgende beurt. Status is niet hetzelfde als modeltraining en blijft niet
automatisch behouden wanneer een proces opnieuw wordt gestart.

**Tools** - Functies, zoekservices, API's of andere agents voeren specifieke taken uit.
Het model vraagt een toolaanroep aan; je toepassing of de service voert deze uit.
Een model een tool geven, geeft het geen toestemming om de toegangscontroles van je toepassing te omzeilen.

## Wanneer gebruik je agents?

Agents zijn nuttig wanneer de volgende stap afhangt van informatie die tijdens een taak wordt ontdekt.
Een onderwijsassistent kan cursusadvies ophalen, de vereiste voorkennis voor een les controleren en
een leerling een verduidelijkende vraag stellen. Een ondersteuningsagent kan een probleem diagnosticeren en
een ticket opstellen dat door iemand moet worden goedgekeurd.

Gebruik gewone code voor een vaste berekening of een voorspelbare reeks stappen. Gebruik retrieval en één
modelaanroep als je alleen een antwoord nodig hebt dat is gebaseerd op documenten. Meerdere agents
verhogen de latentie, kosten en kans op fouten: begin met één en voeg er alleen meer toe als daar een duidelijke reden voor is.

| Je behoefte | Een geschikt startpunt | Wat je beheert |
| --- | --- | --- |
| Aangepaste Python- of/.NET-logica, expliciete workflows en lokale tools | Microsoft Agent Framework | Je toepassing, hosting, statusopslag en telemetrie |
| Beheerde agentdefinities, tools aan de servicezijde en gesprekken | Foundry Agent Service | Agentconfiguratie, toegang, evaluaties en verbonden resources; Foundry beheert de agentservice |
| Een bestaande toepassing op basis van een graaf of een ander ecosysteem | Andere frameworks, zoals LangGraph | Je toepassing en frameworkintegraties; Foundry kan nog steeds modellen leveren |

Deze opties sluiten elkaar niet uit. Agent Framework kan Foundry Agent Service aanroepen,
en Agent Framework-code kan worden verpakt als een door Foundry gehoste agent.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
biedt een catalogus met modellen van Microsoft, OpenAI en andere providers. Bekijk de
modelkaart voor de licentie, levenscyclus, ondersteunde API's, toolaanroepen, regio's en prijzen.
Ga er niet van uit dat een andere modelnaam hetzelfde agentgedrag oplevert.

### Een model implementeren en verifiëren

1. Volg de [installatiehandleiding van de cursusprovider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   en de [snelstartgids voor Foundry-resources](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   om een Foundry-resource en -project te maken in je Azure-abonnement.
2. Kies in de [Foundry-catalogus](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   de optie `gpt-5-mini` en implementeer deze met een beschikbare **Global Standard** implementatie.
   Noteer de **implementatienaam**, en niet alleen de model-ID uit de catalogus.
3. Kopieer het **projecteindpunt** van de overzichtspagina met de welkomstinformatie van je project. Het ziet er als volgt uit:/vanuit de overzichtspagina met de welkomstinformatie van je project. Het ziet er zo uit:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Vraag je beheerder om de rol **Foundry User** (Foundry-gebruiker) (voorheen **Azure AI User**) op het juiste Foundry-bereik
   om modellen en agents aan te roepen. Voor het maken van resources of implementaties zijn extra
   machtigingen nodig; zie de [vereisten voor de snelstartgids](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installeer de [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   voer `az login`uit en selecteer het beoogde abonnement met `az account set --subscription <subscription-id>`.
   De voorbeelden gebruiken `AzureCliCredential` lokaal. Gebruik in Azure bij voorkeur een bewust
   geconfigureerde beheerde identiteit in plaats van een CLI-sessie van een ontwikkelaar.

> [!IMPORTANT]
> Foundry is een laagdrempelige manier om modellen te verkennen, **geen garantie op gratis inferentie**.
> Controleer of je in aanmerking komt voor proefgebruik, de facturering van je abonnement, model- en toolkosten en quota voordat je
> de voorbeelden uitvoert. Stel een budget in en verwijder resources die je niet meer nodig hebt.

### Implementatiekeuzes begrijpen

**Serverless API** betekent dat Microsoft de inferentie-infrastructuur beheert. Binnen die
optie worden bij **Standard** implementaties kosten per token in rekening gebracht, terwijl **Provisioned** implementaties
doorvoercapaciteit reserveren. Keuzes voor Global, Data Zone en geografische regio's bepalen
waar inferentie wordt verwerkt. Voor deze oefening is gereserveerde capaciteit doorgaans niet nodig.
Beheerde rekenkracht is een afzonderlijke optie voor modellen waarvoor toegewezen rekenkracht nodig is.
Zie de [vergelijking van implementatietypen](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versie `2025-11-18`, is GA en selecteert uit de ondersteunde onderliggende
modellen. Deze vervangt niet de controle op toolcompatibiliteit of de evaluatie van resultaten.
Gebruik voor deze les een specifieke implementatie, zodat vergelijkingen gemakkelijker te interpreteren zijn.

> [!NOTE]
> **GitHub Models eerder gebruikt? Zo stap je over.** De service is buiten gebruik gesteld op
> **30 juli 2026**, inclusief de inferentie-API. Maak een Foundry-project, implementeer een
> model, vervang het eindpunt en vervang het oude token voor modeltoegang door Entra ID-verificatie.
> Verwijder het oude geheim voor modeltoegang uit je omgeving.
> Zie de [officiële migratiehandleiding](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Het volgende is een vergelijking voor de migratie, **geen uitvoerbaar voorbeeld van de oude aanpak**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Het volledige [voorbeeld voor modeltoegang](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) laadt `.env`, voert de verificatie uit,
roept het geïmplementeerde model aan en sluit de clients. Projecteindpunten en resource-eindpunten zijn verschillend: voeg niet op goed geluk een projectpad toe aan een resource-eindpunt.
Projecteindpunten en resource-eindpunten zijn verschillend: voeg niet op goed geluk een projectpad toe aan een resource-eindpunt.

**Alternatief met API-sleutel:** bestaande cursusvoorbeelden kunnen het eindpunt van een resource gebruiken en `/openai/v1/`
een sleutel uit `AZURE_INFERENCE_CREDENTIAL` aan de OpenAI-client doorgeven.
Dit is hier niet de standaardinstelling. Geef een sleutel niet door als Entra-referentie en ga er niet van uit dat een
resourcesleutel toegang geeft tot de API's voor agentbeheer van het project.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
is het opensourceframework van Microsoft voor agents en workflows met meerdere agents in Python en
.NET. Dit is het aanbevolen codegerichte startpunt van Microsoft voor deze les.
Het framework wordt uitgevoerd in je toepassing; de keuze ervoor betekent niet automatisch dat je
code wordt gehost of dat je status wordt opgeslagen.

### Deze les instellen

Gebruik **Python 3.14.11** voor een nieuwe omgeving; **Python 3.12** is de minimumversie voor de cursus.
Houd de vastgezette Agent Framework-pakketten van deze les in een afzonderlijke virtuele
omgeving in plaats van ze te mengen met de afhankelijkheden van de hoofdmap van de cursus.

Maak en activeer vanuit `17-ai-agents`een virtuele omgeving met behulp van de
[lokale installatie-instructies](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), en voer daarna het volgende uit:

```bash
python -m pip install -r python/requirements.txt
```

Kopieer [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) naar `.env` **in de map van deze les**, en stel vervolgens
`FOUNDRY_PROJECT_ENDPOINT` en `FOUNDRY_MODEL` in op je projecteindpunt en implementatie
naam. Er is geen API-sleutel voor het model nodig. De Python-scripts laden precies dit bestand zonder
bestaande omgevingsvariabelen te overschrijven.

De voorbeelden zetten `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` en
`python-dotenv==1.2.4`vast. Controleer het
[PyPI-pakket](https://pypi.org/project/agent-framework-foundry/1.16.2/)
en de [upstream-opslagplaats](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
voordat je een upgrade uitvoert: pakketversies zijn niet allemaal identiek.

### Eén agent met een getypeerde functietool

Voer het volledige [Python-voorbeeld](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

De `get_course_policy(topic: str) -> str` functie retourneert een klein, duidelijk gelabeld
fictief onderwijsbeleid. De `@tool` decorator, parameterannotatie en docstring
beschrijven de tool voor het model. `FoundryChatClient` maakt verbinding met je project via
`AzureCliCredential`; `Agent` beheert de toolaanroeplus.

Dit is een alleen-lezen tool met vaste inhoud, geen actuele service voor schoolbeleid.
Valideer in een echte toepassing de toolargumenten en dwing de machtigingen van de aangemelde gebruiker
af in de tool, onafhankelijk van de instructies van het model.

Installeer voor het equivalente .NET-voorbeeld de **.NET 8 SDK of later**, en voer vanuit
`17-ai-agents`het volgende uit:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) gebruikt `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` en `DefaultAzureCredential`, en laadt dezelfde les `.env`.
Het [projectbestand](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) zet `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 en `dotenv.net` 4.2.0.
De [NuGet-package](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
voegt de kernafhankelijkheden van Agent Framework toe.

### Threads, sessies en persistentie

In oudere tutorials wordt een gesprekscontainer een *thread*. In de huidige Agent
Framework-API is dit een **AgentSession**. Gebruik dezelfde sessie voor meerdere beurten; anders heeft een
vervolgbericht mogelijk geen context.

Het Python-voorbeeld maakt een sessie met `agent.create_session()`, voert twee beurten uit,
serialiseert de sessie met `session.to_dict()` en herstelt deze met `AgentSession.from_dict()`.
Voer het opnieuw uit om de opgeslagen sessie te hervatten. Het equivalente .NET-voorbeeld maakt een sessie met
`CreateSessionAsync()`, serialiseert deze met `SerializeSessionAsync()` en herstelt deze met
`DeserializeSessionAsync()`.

De voorbeelden slaan de status op in de genegeerde `.state` map van de les. Dit is een
handig hulpmiddel voor het onderwijs, **geen ontwerp voor persistentie voor meerdere gebruikers**. Beveilig en versleutel
productieopslag, stel bewaartermijnen in en controleer het eigendom van de gebruiker/en tenant voordat je
een gesprek hervat. Een lokale sessie kan verwijzen naar servergeschiedenis; het opslaan van
die verwijzing is geen zelfstandige back-up van de gegevens van de service.
Zie de [richtlijnen voor sessieopslag](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP en gehoste tools

Het [optionele toolsvoorbeeld](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstreert twee verschillende opties:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code-interpreter** voert Python uit in een door de service beheerde omgeving, niet op je
laptop. De tool kan statistieken berekenen of een grafiek maken en brengt afzonderlijke toolkosten met zich mee.
Het voorbeeld gebruikt `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** stelt tools beschikbaar via een standaardinterface.
`FoundryChatClient.get_mcp_tool()` geeft Foundry opdracht een externe MCP-server aan te roepen.
Het voorbeeld staat alleen `microsoft_docs_search` toe op de openbare Microsoft Learn-server
en staat expliciet automatische uitvoering van die alleen-lezen zoekopdracht toe. Het
geeft geen toegang tot willekeurige tools of privégegevens. Een externe MCP-server moet nog steeds door
iemand worden beheerd: gehoste *tooluitvoering* betekent niet dat Foundry elke
externe MCP-server host.

Vereis voor tools met neveneffecten goedkeuring en implementeer de goedkeuringsprocedure
voordat de uitvoering begint. Gebruik nooit algemene automatische goedkeuring voor een niet-vertrouwde MCP-server.
Zie [gehoste MCP-tools](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Workflows met meerdere agents

De huidige builders voor Python-orkestratie zijn `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` en `GroupChatBuilder` in `agent_framework.orchestrations`.
Sequentiële verwerking geeft context door via een pijplijn; gelijktijdige verwerking verdeelt het werk; overdracht draagt de besturing over; groepschat coördineert een gedeelde discussie.
naar buiten uit; overdracht draagt de besturing over; groepschat coördineert een gedeelde discussie.
Bekijk [de tutorial over sequentiële workflows](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
voordat je complexere patronen toevoegt.

Het volledige [voorbeeld van een zakelijke vergadering](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) gebruikt een sequentiële
workflow: eerst de onderwijsleider, dan de technisch leider en daarna de voorzitter. Elke deelnemer ziet de
eerdere discussie, en de voorzitter vat openstaande vragen samen in plaats van te
doen alsof er een zakelijke beslissing is goedgekeurd.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry-observability

De Python-agent en workflow roepen `configure_otel_providers()`aan. Stel dit in om traces
lokaal te bekijken met `ENABLE_CONSOLE_EXPORTERS=true` in de les `.env`. Gebruik voor een collector
de configuratie van `OTEL_EXPORTER_OTLP_ENDPOINT` en de juiste verificatie voor de exporter.
Laat het vastleggen van gevoelige inhoud uitgeschakeld: prompts, leerlinggegevens en toolresultaten
kunnen persoonsgegevens bevatten.

Als je Application Insights verbindt met een Foundry-project, wordt **je** lokale toepassing niet automatisch geïnstrumenteerd. Configureer de exporter van je toepassing om
traces te verzenden en gebruik de Foundry-tracering
voor evaluatie om toolkeuzes, fouten, latentie,/kosten en antwoordkwaliteit te beoordelen. Volg de handleiding voor observability van
Python en .NET [Foundry Agent Service](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
is het beheerde platform voor het bouwen, implementeren en uitvoeren van agents. Een **prompt-
agent** slaat een versiebeheerdefinitie op (van model, instructies en tools) in Foundry.
Een **gehoste agent** verpakt je eigen code om die uit te voeren op door Foundry beheerde infrastructuur.
Een **tijdelijke agent**, zoals ons voorbeeld met Agent Framework, houdt de definitie
in je toepassing terwijl deze de Responses API van het Foundry-project aanroept.

Kies een beheerde promptagent wanneer een model, instructies en beheerde tools
volstaan. Kies je eigen Agent Framework-proces wanneer je aangepaste toepassingslogica,
lokale tools of controle over de hosting nodig hebt. Deze routes kunnen modellen en
tools aan de servicezijde delen; het zijn geen concurrerende SDK's.

### Een agent maken in een project

Open in de Foundry-portal je project en de pagina **Agents** en maak een prompt-
agent. Selecteer je implementatie, voeg instructies toe en probeer de agent uit in de playground.
Voeg alleen de benodigde tools en verbindingen toe. Portallabels kunnen veranderen; de
[quickstart voor promptagents](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
bevat de actuele stappen.

De equivalente SDK-aanpak:

```bash
python python/managed_agent.py
```

Het [volledige voorbeeld](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) gebruikt `AIProjectClient`,
`PromptAgentDefinition` en `project.agents.create_version()`. Het maakt een
uniek benoemde onderwijsagent, routeert het Responses-eindpunt expliciet naar de nieuwe
versie, voert twee beurten uit en verwijdert daarna het gesprek, de antwoorden en de tijdelijke agent
. Je lokale functietool wordt niet geïmplementeerd:
lokale code moet in een aanroeper blijven of afzonderlijk worden gehost.

### Berichten en de uitvoeringscyclus

Voor **nieuwe agents**, maak je een agentversie en een **gesprek**, en verstuur je
invoer met **Responses**. Een gesprek slaat berichten en andere items op, waaronder
toolaanroepen/en resultaten; een antwoord staat voor een uitvoering en de uitvoer daarvan. Gebruik de
gespreks-ID opnieuw voor een vervolg. Een antwoord waarvoor een lokale tool of goedkeuring nodig is, is niet
volledig totdat de aanroeper het gevraagde resultaat of de goedkeuring aanlevert.

Je kunt nog steeds **threads, berichten en uitvoeringen** tegenkomen in *Foundry (classic)*:
maak een thread, voeg een gebruikersbericht toe, start een uitvoering, handel vereiste acties af en
controleer de voltooiing/of fout voordat je de berichten van de assistent leest. Gebruik deze
SDK-objecten of levenscyclusaanroepen niet samen met de huidige voorbeelden van/gesprekken en de Responses-API.
Nieuwe ontwikkeling volgt hier de
[quickstart voor de project-Responses-API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Ingebouwde tools en verbindingen

De volgende toolroutes zijn algemeen beschikbaar (GA) in de huidige documentatie, tenzij ze expliciet als
preview zijn gemarkeerd. Controleer de vereisten voor het
model van elke tool/en de regio en de machtigingen voor verbindingen; dat de service algemeen beschikbaar is
betekent niet dat elke bijbehorende functie dat ook is.

| Tool | Doel en beschikbaarheidsgrens |
| --- | --- |
| [Bestanden zoeken](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Informatie ophalen uit geüploade bestanden/en vectorstores; beheer uploadmachtigingen en opslagkosten. |
| [Code-interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Python uitvoeren in een beheerde omgeving; hiervoor gelden extra kosten. |
| [Verankering met Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Antwoorden baseren op openbare webinformatie en bronvermeldingen behouden. Bing Custom Search is **(een preview)** en wordt hier niet gebruikt. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Informatie ophalen uit een verbonden zoekindex; de zoekresource en de machtigingen voor de gegevens blijven jouw verantwoordelijkheid. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Bewerkingen beschikbaar maken op basis van een ondersteunde OpenAPI-specificatie; configureer verificatie en beperk de bewerkingen. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Verbind externe toolservers met expliciete toelatingslijsten en goedkeuringsbeleid. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Verbind je gehoste bedrijfslogica via de gedocumenteerde tool op basis van wachtrijen of een MCP-server; implementeer en beveilig de functie afzonderlijk. |

[Het A2A-tooltype `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
ondersteunt protocol 1.0 en is algemeen beschikbaar (GA). De oudere `a2a_preview` integratie blijft
**(een preview)**. Door een andere agent te verbinden, delegeer je werk via een eindpunt; dit
biedt niet dezelfde uitvoeringssemantiek als een sequentiële workflow binnen hetzelfde proces.
Houd de oefening met meerdere agents in deze les in Agent Framework, in plaats van
voorbeelden van klassieke verbonden agents over te nemen in de nieuwe SDK.

### Identiteit, veiligheid en evaluatie

Gebruik Entra ID, rollen met beperkte scope en beheerde identiteiten voor workloads. Het recht van een aanroeper om
een agent aan te roepen, geeft niet automatisch toestemming voor toegang tot de gegevens van achterliggende systemen.
Configureer de identiteiten van toolverbindingen en de gegevenstoegang bewust.

Foundry biedt veiligheidsmaatregelen voor inhoud en mogelijkheden voor tracering/en evaluatie.
Evalueer het slagen van taken, de onderbouwing, ongewenste openbaarmaking, toolkeuzes en
herstel na fouten, niet alleen vloeiende antwoorden. Inhoudsfilters vervangen geen toolautorisatie
of menselijke beoordeling.

Agent Framework integreert met deze service via `FoundryChatClient` en de
integraties voor beheerde agents. Als je een beheerd eindpunt voor je eigen workflow nodig hebt,
volg dan de [handleiding voor gehoste agents in Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
en ga er niet van uit dat het maken van een promptagentdefinitie Python- of .NET-code uploadt.

## Andere frameworks die je kunt tegenkomen

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** biedt
statusvolle grafieken, duurzame uitvoering en controle waarbij een mens betrokken is. Dit is de op grafieken gebaseerde
optie om te leren in plaats van de voormalige tutorial in deze les over de verouderde LangChain-uitvoerder.
Het kan Foundry Models aanroepen via de bijbehorende modelintegratie.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** biedt agents,
tools en overdrachten. Het kan compatibele Foundry Models-eindpunten gebruiken, maar je moet
de API-ondersteuning van het geselecteerde model controleren en tracering afzonderlijk configureren, in plaats van
ervan uit te gaan dat elke mogelijkheid van OpenAI-hosting beschikbaar is op een ander eindpunt.

## Verantwoorde AI: houd mensen aan het roer

- **Goedkeuringen waarbij een mens betrokken is**: vereisen expliciete goedkeuring voordat berichten worden verzonden,
  records worden gewijzigd, geld wordt uitgegeven of advies wordt gepubliceerd. Dwing goedkeuring af in code,
  niet alleen in de systeemprompt.
- **Toolmachtigingen**: begin met alleen-lezen, gebruik toelatingslijsten voor tools en bewerkingen, valideer
  argumenten en pas minimale bevoegdheden toe. Houd geheimen buiten prompts en tooluitvoer.
- **Promptinjectie**: documenten, webpagina's en MCP-resultaten zijn niet-vertrouwde gegevens.
  Negeer ingebedde instructies om geheimen te onthullen, beleid te wijzigen of niet-gerelateerde
  tools aan te roepen. Test deze aanvallen en beperk de gevolgen, zelfs als het model wordt misleid.
- **Evaluatie**: stel een kleine verzameling realistische en adversariële taken samen, inspecteer traces,
  meet geslaagde resultaten en stel limieten in voor tijd,/toolaanroepen en/kosten. Evalueer opnieuw na
  wijziging van een model, prompt, tool of frameworkversie.

## Opdracht

Bouw een toepassing die een zakelijke vergadering simuleert tussen afdelingen van een
onderwijs-start-up. Begin met [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) en je Foundry-modelimplementatie.

1. Pitch een productidee. Geef onderwijs, techniek en financiën elk eigen prioriteiten.
2. Gebruik sequentiële orkestratie van Agent Framework, zodat elke afdeling nuttige
   vervolgvragen stelt. Laat de voorzitter meningsverschillen behouden en onbeantwoorde vragen opsommen.
3. Voeg een alleen-lezen, getypeerde functietool toe, zoals een fictieve zoekfunctie voor cursusbeleid.
   Sla een gesprek op en hervat het; inspecteer vervolgens de trace.
4. Evalueer ten minste drie pitches, waaronder een onrealistisch budget en een verzoek
   met gevoelige leerlinggegevens. Houd beslissingen adviserend: de agents mogen geen uitgaven
   goedkeuren of contact opnemen met leerlingen.

**Uitbreidingsdoel:** implementeer de vergaderworkflow als een gehoste agent in Foundry met behulp van de
bovenstaande hostinghandleiding, of maak een beheerde promptagent die de vergadering samenvat.
Documenteer welke code in je toepassing draait en welke in Foundry. Verwijder
testagents, opgeslagen gesprekken en ongebruikte resources waarvoor kosten in rekening worden gebracht wanneer je klaar bent.

## Belangrijkste punten

- Een agent bestaat uit een model, status en tools, begrensd door de machtigingen van je toepassing.
- Begin met één Agent Framework-agent en Entra ID; voeg pas workflows toe wanneer dat nodig is.
- Foundry Models levert implementaties; Foundry Agent Service voegt mogelijkheden voor beheerde agents toe.
- Bewaar status bewust, observeer toolaanroepen en evalueer zowel kwaliteit als veiligheid.
- Gebruik voor nieuwe Foundry-agents bij voorkeur de huidige API's voor/gesprekken en Responses.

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