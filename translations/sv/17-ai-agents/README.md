[![Videolektion om AI-agenter (inspelad före den här uppdateringen i december 2026)](../../../translated_images/sv/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Skapa AI-agenter

## Introduktion

AI-agenter kombinerar en språkmodell med verktyg och konversationstillstånd. I stället för att bara
föreslå vad man ska göra kan en agent välja ett tillgängligt verktyg, granska resultatet och
bestämma vad den ska göra härnäst. Du som utvecklare bestämmer vilka åtgärder den får utföra.

Den här lektionen tar upp tre kompletterande byggstenar på Microsofts plattform:

- **Microsoft Agent Framework**: skriv och orkestrera agenter i Python eller .NET.
- **Foundry Agent Service**: använd en hanterad tjänst för agentdefinitioner, konversationer och verktyg.
- **Microsoft Foundry Models**: hitta och distribuera modellerna som dina agenter anropar.

Den ursprungliga videon presenterar tidigare ramverk. Följ exemplen nedan för den
aktuella implementeringen. Produkt- och paketinformationen kontrollerades den **4 december 2026**.

## Lärandemål

Efter den här lektionen kan du:

- Förklara **LLM + tillstånd + verktyg** -definitionen av en agent.
- Skapa en Agent Framework-agent med ett typat funktionsverktyg och autentisering med Microsoft Entra ID.
- Bevara konversationstillstånd och samordna flera agenter.
- Välja mellan att köra ett eget agentprogram och att använda Foundry Agent Service.
- Utvärdera agentbeteende och skydda verktyg med behörigheter och mänskligt godkännande.

## Vad är AI-agenter?

**AI-agenter gör det möjligt för stora språkmodeller (LLM:er) att utföra uppgifter genom att ge dem åtkomst
till tillstånd och verktyg.**

![En agent kombinerar en språkmodell, konversationstillstånd och verktyg för att agera på en användares begäran.](../../../translated_images/sv/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Stor språkmodell** - Modellen tolkar en begäran och föreslår nästa åtgärd.
Standardvärdet i kursmaterialet är `gpt-6-luna` (Azure-versionen `2026-09-22`), som distribueras under
Dess publicerade utfasningsdatum är **11 mars 2028**. En GA-etikett
fastställer inte åtkomst i alla regioner, kompatibilitet med verktyg eller en garanti på sex månader.
Följ [granskningen av leverantörens livscykel](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
och validera sedan agentverktygen och konversationstillståndet i den här lektionen med din distribution.
Använd Responses för resonemang med verktyg; funktionsanrop i Chat Completions kräver
`reasoning_effort="none"` för den här modellen.

**Tillstånd** - Konversationshistorik, verktygsresultat och programdata ger sammanhang
för nästa tur. Tillstånd är inte detsamma som modellträning, och det
överlever inte automatiskt en omstart av processen.

**Verktyg** - Funktioner, söktjänster, API:er eller andra agenter utför specifika uppgifter.
Modellen begär ett verktygsanrop; programmet eller tjänsten kör det.
Att ge en modell ett verktyg ger den inte behörighet att kringgå programmets åtkomstkontroller.

## När ska man använda agenter?

Agenter är användbara när nästa steg beror på information som upptäcks under en uppgift.
En utbildningsassistent kan hämta kursvägledning, kontrollera förkunskapskrav för en lektion och
ställa en följdfråga till en elev. En supportagent kan diagnostisera ett problem och utforma
ett ärende som en person får godkänna.

Använd vanlig kod för en fast beräkning eller en förutsägbar sekvens. Använd hämtning och ett
enda modellanrop när du bara behöver ett svar som grundas på dokument. Flera agenter
ökar fördröjning, kostnad och antal felkällor: börja med en och lägg bara till fler när det finns ett tydligt skäl.

| Ditt behov | Lämplig utgångspunkt | Det du ansvarar för |
| --- | --- | --- |
| Anpassad Python-//.NET-logik, explicita arbetsflöden och lokala verktyg | Microsoft Agent Framework | Ditt program, värdmiljö, lagring av tillstånd och telemetri |
| Hanterade agentdefinitioner, verktyg på tjänstesidan och konversationer | Foundry Agent Service | Agentkonfiguration, åtkomst, utvärderingar och anslutna resurser; Foundry driver agenttjänsten |
| Ett befintligt grafbaserat program eller ett annat ekosystem | Andra ramverk, till exempel LangGraph | Ditt program och ramverksintegreringar; Foundry kan fortfarande tillhandahålla modeller |

De här alternativen utesluter inte varandra. Agent Framework kan anropa Foundry Agent Service,
och Agent Framework-kod kan paketeras som en agent som hanteras i Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
tillhandahåller en katalog med modeller från Microsoft, OpenAI och andra leverantörer. Granska modellens
modellkort för licens, livscykel, API:er som stöds, verktygsanrop, regioner och prissättning.
Utgå inte från att agentens beteende förblir detsamma när du byter modellnamn.

### Distribuera en modell och autentisera

1. Följ [kursens konfiguration av leverantören](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   och [snabbstarten för Foundry-resurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   för att skapa en Foundry-resurs och ett projekt i din Azure-prenumeration.
2. I [Foundry-katalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   väljer du `gpt-6-luna` version `2026-09-22` och distribuerar den med en tillgänglig **Global Standard** distribution.
   Anteckna **distributionsnamnet**, och inte bara modell-ID:t från katalogen.
3. Kopiera **projektets slutpunkt** från projektets välkomstsida/Översikt. Den ser ut så här:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Be administratören om rollen **Foundry User** (användare) (tidigare **Azure AI User**) på lämplig Foundry-omfattning
   för att anropa modeller och agenter. Det krävs ytterligare behörigheter för att skapa resurser eller
   distributioner; se [förutsättningarna i snabbstarten](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installera [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   och kör `az login`, och välj den avsedda prenumerationen med `az account set --subscription <subscription-id>`.
   Exemplen använder `AzureCliCredential` lokalt. I Azure bör du i stället använda en medvetet
   konfigurerad hanterad identitet, inte en utvecklares CLI-session.

> [!IMPORTANT]
> Foundry är ett enkelt sätt att utforska modeller, **inte ett löfte om kostnadsfri inferens**.
> Kontrollera behörighet till provperioden, prenumerationsfakturering, kostnader för modeller och verktyg samt kvoter innan
> du kör exemplen. Sätt en budget och ta bort resurser som du inte längre behöver.

### Förstå distributionsalternativen

**Serverless API** innebär att Microsoft hanterar inferensinfrastrukturen. Inom det här
alternativet **Standard** debiteras per token, medan **Provisioned** distributioner
reserverar kapacitet för dataflöde. Alternativen Global, Data Zone och geografiska alternativ påverkar
var inferensen bearbetas. Reserverad kapacitet behövs vanligtvis inte för den här övningen.
Hanterad beräkning är ett separat alternativ för modeller som behöver dedikerade beräkningsresurser.
Se [jämförelsen av distributionstyper](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, -versionen `2025-11-18`, är allmänt tillgänglig och väljer bland modeller som stöds
. Den ersätter inte kontroll av verktygskompatibilitet eller utvärdering av resultat.
Använd en specifik distribution för den här lektionen så blir jämförelserna lättare att tolka.

> [!NOTE]
> **Använt GitHub Models tidigare? Så här byter du.** Tjänsten avvecklades den
> **30 juli 2026**, , inklusive dess inferens-API. Skapa ett Foundry-projekt, distribuera en
> modell, byt ut slutpunkten och ersätt den gamla token för modellåtkomst med autentisering med Entra ID.
> Ta bort den gamla hemligheten för modellåtkomst från miljön.
> Se [den officiella migreringsguiden](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Följande är en migreringsjämförelse, **inte ett körbart äldre exempel**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Det fullständiga [exemplet på modellåtkomst](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) läser in `.env`, autentiserar,
anropar den distribuerade modellen och stänger klienterna. Projektens slutpunkter och resursers
slutpunkter är olika: lägg inte till en projektsökväg i en resursslutpunkt på måfå.

**Alternativ med API-nyckel:** befintliga kursprov som använder en resursslutpunkt `/openai/v1/`
kan skicka en nyckel från `AZURE_INFERENCE_CREDENTIAL` till OpenAI-klienten.
Det här är inte standardalternativet. Skicka inte en nyckel som en Entra-autentiseringsuppgift och utgå inte från att en
resursnyckel ger åtkomst till projektets API:er för agenthantering.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
är Microsofts ramverk med öppen källkod för agenter och arbetsflöden med flera agenter i Python och
.NET. Det är Microsofts rekommenderade kodbaserade utgångspunkt för den här lektionen.
Ramverket körs i ditt program; valet av det innebär inte automatiskt att din
kod hanteras som värd eller att tillståndet sparas.

### Konfigurera den här lektionen

Använd **Python 3.14.11** för en ny miljö; **Python 3.12** är minimikravet för kursen.
Håll lektionens låsta Agent Framework-paket i en separat virtuell
miljö i stället för att blanda dem med rotkursens beroenden.

Skapa och aktivera en virtuell miljö från `17-ai-agents`, med hjälp av
[instruktionerna för lokal konfiguration](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), och kör sedan:

```bash
python -m pip install -r python/requirements.txt
```

Kopiera [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) till `.env` **i den här lektionskatalogen**, och ange sedan
`FOUNDRY_PROJECT_ENDPOINT` och `FOUNDRY_MODEL` till projektets slutpunkt och distributionsnamn
. Ingen API-nyckel för modellen behövs. Python-skripten läser in exakt den här filen utan
att åsidosätta befintliga miljövariabler.

Exemplen låser versionerna för `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` och
`python-dotenv==1.2.4`. Kontrollera
[PyPI-paketet](https://pypi.org/project/agent-framework-foundry/1.16.2/)
och [det uppströms liggande kodförrådet](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
innan du uppgraderar: paketversionerna är inte alla identiska.

### En enda agent med ett typat funktionsverktyg

Kör det fullständiga [Python-exemplet](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funktionen `get_course_policy(topic: str) -> str` returnerar en liten, tydligt märkt
fiktiv utbildningspolicy. Dekoratorn `@tool` , typannoteringen för parametern och docstringen
beskriver verktyget för modellen. `FoundryChatClient` ansluter till projektet med hjälp av
`AzureCliCredential`; `Agent` hanterar verktygsanropsloopen.

Det här är ett skrivskyddat verktyg med fast innehåll, inte en tjänst för aktuella skolpolicyer.
I ett verkligt program ska du validera verktygsargument och upprätthålla den inloggade användarens
behörigheter i verktyget, oberoende av modellens instruktioner.

För motsvarande .NET-exempel installerar du **.NET 8 SDK eller senare**, och kör sedan följande från
`17-ai-agents`:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) använder `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` och `DefaultAzureCredential`, och läser in samma lektions `.env`.
Projektfilen [-filen](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) låser versionen för `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 och `dotenv.net` 4.2.0.
NuGet- [paketet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
hämtar de centrala Agent Framework-beroendena.

### Trådar, sessioner och beständig lagring

I äldre handledningar kallas en konversationsbehållare för en *tråd*. I det aktuella Agent
Framework-API:t är den en **AgentSession**. Återanvänd en session mellan turer; annars kan en
uppföljning sakna kontext.

Python-exemplet skapar en session med `agent.create_session()`, kör två turer,
serialiserar den med `session.to_dict()` och återställer den med `AgentSession.from_dict()`.
Kör det igen för att återuppta den sparade sessionen. Motsvarande .NET-exempel skapar en session med
`CreateSessionAsync()`, serialiserar den med `SerializeSessionAsync()` och återställer den med
`DeserializeSessionAsync()`.

Exemplen sparar tillstånd i lektionens ignorerade `.state` katalog. Det här är en
praktisk lösning i undervisningssyfte, **inte en lösning för beständig lagring med flera användare**. Skydda och kryptera
produktionslagringen, ange lagringsgränser och kontrollera användarens/ägarskap av klientorganisationen innan
du återupptar en konversation. En lokal session kan hänvisa till historik på serversidan; att spara
den hänvisningen är inte en fristående säkerhetskopia av tjänstens data.
Se [vägledningen om sessionslagring](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP och hanterade verktyg

Det [valfria verktygsexemplet](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) visar två olika alternativ:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Kodtolken** kör Python i en tjänstehanterad miljö, inte på din
bärbara dator. Den kan beräkna statistik eller skapa ett diagram och medför separata verktygskostnader.
Exemplet använder `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** exponerar verktyg via ett standardgränssnitt.
`FoundryChatClient.get_mcp_tool()` anger åt Foundry att anropa en fjärransluten MCP-server.
Exemplet tillåter endast `microsoft_docs_search` på den offentliga Microsoft Learn-servern
och tillåter uttryckligen automatisk körning av den skrivskyddade sökningen. Det
ger inte åtkomst till godtyckliga verktyg eller privata data. En fjärransluten MCP-server behöver fortfarande
någon som driver den: hanterad *verktygskörning* innebär inte att Foundry hanterar alla
MCP-servrar från tredje part.

Kräv godkännande för verktyg med sidoeffekter och implementera godkännandeflödet
innan körning. Använd aldrig generell automatisk godkänning för en MCP-server som inte är betrodd.
Se [hanterade MCP-verktyg](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Arbetsflöden med flera agenter

Aktuella Python-orkestreringsbyggare är `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` och `GroupChatBuilder` i `agent_framework.orchestrations`.
Sekventiell bearbetning för vidare kontexten genom en pipeline; samtidig bearbetning fördelar den
arbete; överlämning överför kontrollen; gruppchatt samordnar en gemensam diskussion.
Se den [självstudiekursen om sekventiella arbetsflöden](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
innan du lägger till mer komplexa mönster.

Det fullständiga [exemplet med ett affärsmöte](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) använder ett sekventiellt
arbetsflöde: utbildningsansvarig, teknikansvarig och sedan mötesordförande. Varje deltagare ser den
tidigare diskussionen, och mötesordföranden sammanfattar obesvarade frågor i stället för att
låtsas att ett affärsbeslut har godkänts.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observerbarhet med OpenTelemetry

Python-agenten och arbetsflödet anropar `configure_otel_providers()`. Om du vill granska spårningar
lokalt anger du `ENABLE_CONSOLE_EXPORTERS=true` i lektionen `.env`. För en insamlare
konfigurerar du `OTEL_EXPORTER_OTLP_ENDPOINT` och lämplig autentisering för exportören.
Låt insamling av känsligt innehåll vara inaktiverad: prompter, elevdata och verktygsresultat
kan innehålla personuppgifter.

Att ansluta Application Insights till ett Foundry-projekt **innebär inte att** din lokala applikation
instrumenteras automatiskt. Konfigurera applikationens exportör så att den skickar sina
spårningar och använd Foundry-spårnings/utvärdering för att granska verktygsval, fel, svarstid,
kostnad och svarskvalitet. Följ guiden för observerbarhet i [Python och .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
är den hanterade plattformen för att bygga, distribuera och driva agenter. En **prompt
agent** lagrar en versionshanterad definition med (modell, instruktioner och verktyg) i Foundry.
En **värdbaserad agent** paketerar din egen kod för körning på infrastruktur som hanteras av Foundry.
En **efemär agent**, såsom vårt exempel med Agent Framework, behåller sin definition
i din applikation samtidigt som den anropar Foundry-projektets Responses-API.

Välj en hanterad promptagent när en modell, instruktioner och hanterade verktyg
räcker. Välj din egen Agent Framework-process när du behöver anpassad applikations
logik, lokala verktyg eller kontroll över värdmiljön. Dessa alternativ kan dela modeller och
verktyg på tjänstesidan; de är inte konkurrerande SDK:er.

### Skapa en agent i ett projekt

Öppna projektet i Foundry-portalen och gå till dess **Agents** sida, skapa en prompt
agent, välj din distribution, lägg till instruktioner och prova den på lekplatsen.
Lägg bara till de verktyg och anslutningar som behövs. Etiketterna i portalen kan ändras;
[snabbstartsguiden för promptagenter](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
innehåller aktuella steg.

Motsvarande SDK-exempel:

```bash
python python/managed_agent.py
```

Det [fullständiga exemplet](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) använder `AIProjectClient`,
`PromptAgentDefinition` och `project.agents.create_version()`. Det skapar en
agent för undervisning med ett unikt namn, dirigerar uttryckligen dess Responses-slutpunkt till den nya
versionen, kör två turer och tar sedan bort konversationen, svaren och den tillfälliga agenten.
Det distribuerar inte din lokala funktionsverktygskod:
lokal kod måste finnas kvar i en anropare eller vara separat värdbaserad.

### Meddelanden och körningens livscykel

För **nya agenter**, skapar du en agentversion, skapar en **konversation**, och skickar
indata med **Responses**. En konversation lagrar meddelanden och andra objekt, inklusive
verktygsanrop/och resultat; ett svar motsvarar en körning och dess utdata. Återanvänd
konversations-ID:t vid uppföljning. Ett svar som behöver ett lokalt verktyg eller godkännande är inte
klart förrän anroparen tillhandahåller det begärda resultatet eller godkännandet.

Du kan fortfarande stöta på **trådar, meddelanden och körningar** i *Foundry (classic)*:
skapar du en tråd, lägger till ett användarmeddelande, skapar en körning, hanterar nödvändiga åtgärder och
granskar om körningen slutförts/eller misslyckats innan du läser assistentens meddelanden. Blanda inte ihop dessa
SDK-objekt eller livscykelanrop med de aktuella exemplen på/konversationer och Responses.
Ny utveckling här följer
[snabbstartsguiden för projektets Responses-API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Inbyggda verktyg och anslutningar

Följande är GA-verktygsalternativ enligt den aktuella dokumentationen, utom där de uttryckligen
anges vara förhandsversioner. Kontrollera varje
verktygs krav på modell/och region samt behörigheter för anslutningar; att tjänsten är GA
innebär inte att alla tillhörande funktioner är GA.

| Verktyg | Syfte och tillgänglighetsbegränsningar |
| --- | --- |
| [Filsökning](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Hämta information från uppladdade filer/i vektorlagringar; hantera behörigheter för uppladdning och lagringskostnader. |
| [Kodtolk](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Kör Python i en hanterad miljö; ytterligare avgifter tillkommer. |
| [Förankring med Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Förankra svar i offentlig webbinformation och bevara källhänvisningar. Bing Custom Search är en **(förhandsversion)** och används inte här. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Hämta information från ett anslutet sökindex; du ansvarar fortfarande för sökresursen och dess databaserade behörigheter. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Exponera åtgärder från en OpenAPI-specifikation som stöds; konfigurera autentisering och begränsa åtgärderna. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Anslut fjärrservrar för verktyg med uttryckliga tillåtelselistor och godkännandepolicyer. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Anslut din värdbaserade affärslogik via det dokumenterade köbaserade verktyget eller en MCP-server; distribuera och skydda funktionen separat. |

[Verktygstypen A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
stöder protokoll 1.0 och är GA. Den äldre `a2a_preview` integreringen är fortfarande
**(en förhandsversion)**. Att ansluta en annan agent delegerar arbete via en slutpunkt; det
ger inte samma körningssemantik som ett sekventiellt arbetsflöde i samma process.
Behåll den här lektionens övning med flera agenter i Agent Framework i stället för att kopiera
exempel med klassiska anslutna agenter till det nya SDK:t.

### Identitet, säkerhet och utvärdering

Använd Entra ID, begränsade roller och hanterade identiteter för arbetsbelastningar. En anropares rätt att
anropa en agent ger inte automatiskt behörighet att komma åt dess underliggande data.
Konfigurera identiteter för verktygsanslutningar och dataåtkomst medvetet.

Foundry tillhandahåller säkerhetskontroller för innehåll och spårning/samt utvärderingsfunktioner.
Utvärdera hur väl uppgiften slutförs, förankring, olämpligt utlämnande, verktygsval och
återhämtning efter fel, inte bara välformulerade svar. Innehållsfilter ersätter inte behörighetskontroll för verktyg
eller mänsklig granskning.

Agent Framework integreras med den här tjänsten via `FoundryChatClient` och dess
integreringar för hanterade agenter. Om du behöver en hanterad slutpunkt för ditt eget arbetsflöde
följer du [guiden för värdbaserade agenter i Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
och utgår inte från att en definition av en promptagent laddar upp Python- eller .NET-kod.

## Andra ramverk du kan stöta på

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** erbjuder
tillståndsbaserade grafer, beständig körning och kontroll med människa i loopen. Det är det grafbaserade
alternativet att lära sig i stället för lektionens tidigare självstudiekurs om den äldre LangChain-exekveraren.
Det kan anropa Foundry Models via lämplig modellintegrering.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** erbjuder agenter,
verktyg och överlämningar. Det kan använda kompatibla Foundry Models-slutpunkter, men du måste
kontrollera API-stödet för den valda modellen och konfigurera spårning separat i stället för att
anta att alla funktioner som finns på OpenAI-värdtjänster också finns på en annan slutpunkt.

## Ansvarsfull AI: låt människor behålla kontrollen

- **Godkännanden med människa i loopen**: kräver uttryckligt godkännande innan meddelanden skickas,
  poster ändras, pengar spenderas eller råd publiceras. Genomdriv godkännande i koden,
  inte bara i systemprompten.
- **Verktygsbehörigheter**: börja med skrivskyddad åtkomst, tillåt endast angivna verktyg och åtgärder, validera
  argument och tillämpa minsta möjliga behörighet. Håll hemligheter borta från prompter och verktygsutdata.
- **Promptinjektion**: dokument, webbsidor och MCP-resultat är ej betrodda data.
  Ignorera inbäddade instruktioner om att avslöja hemligheter, ändra policy eller anropa orelaterade
  verktyg. Testa sådana attacker och begränsa konsekvenserna även om modellen luras.
- **Utvärdering**: skapa en liten uppsättning realistiska uppgifter och motstridiga testuppgifter, granska spårningar,
  mät lyckade resultat och sätt gränser för tid,/verktygsanrop och/kostnader. Utvärdera på nytt efter att du
  har ändrat en modell, prompt, ett verktyg eller en ramverksversion.

## Uppgift

Bygg en applikation som simulerar ett affärsmöte mellan avdelningar på ett
utbildningsstartupföretag. Börja med [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) och din Foundry-modelldistribution.

1. Presentera en produktidé. Ge utbildning, teknik och ekonomi olika prioriteringar.
2. Använd sekventiell orkestrering i Agent Framework så att varje avdelning ställer relevanta
   följdfrågor. Låt mötesordföranden bevara meningsskiljaktigheter och lista obesvarade frågor.
3. Lägg till ett skrivskyddat, typat funktionsverktyg, till exempel en fiktiv sökning i en kurspolicy.
   Spara och återuppta en konversation och granska dess spårning.
4. Utvärdera minst tre förslag, inklusive en orealistisk budget och en begäran
   som rör känsliga elevuppgifter. Låt besluten vara rådgivande: agenterna får inte
   godkänna utgifter eller kontakta elever.

**Utmaning:** distribuera mötesarbetsflödet som en värdbaserad agent i Foundry med hjälp av
värdguiden ovan, eller skapa en hanterad promptagent som sammanfattar mötet.
Dokumentera vilken kod som körs i din applikation och vilken som körs i Foundry. Ta bort
testagenter, lagrade konversationer och oanvända resurser som debiteras när du är klar.

## Viktiga slutsatser

- En agent är en modell med tillstånd och verktyg, begränsad av applikationens behörigheter.
- Börja med en Agent Framework-agent och Entra ID; lägg bara till arbetsflöden när det behövs.
- Foundry Models tillhandahåller distributioner; Foundry Agent Service lägger till hanterade agentfunktioner.
- Spara tillstånd medvetet, observera verktygsanrop och utvärdera både kvalitet och säkerhet.
- Föredra de aktuella API:erna för/konversationer och Responses för nya Foundry-agenter.

## Fortsätt lära dig

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentation för Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentation för Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Dokumentation för Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->