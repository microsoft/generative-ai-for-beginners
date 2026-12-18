[![Videolektion om AI-agenter (inspelad före den här uppdateringen i december 2026)](../../../translated_images/sv/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Bygga AI-agenter

## Introduktion

AI-agenter kombinerar en språkmodell med verktyg och konversationstillstånd. I stället för att bara
föreslå vad man ska göra kan en agent välja ett tillgängligt verktyg, granska resultatet och
bestämma vad den ska göra härnäst. Du som utvecklare bestämmer vilka åtgärder den får utföra.

Den här lektionen tar upp tre kompletterande byggstenar på Microsofts plattform:

- **Microsoft Agent Framework**: skriv och orkestrera agenter i Python eller .NET.
- **Foundry Agent Service**: använd en hanterad tjänst för agentdefinitioner, konversationer och verktyg.
- **Microsoft Foundry Models**: hitta och distribuera modeller som dina agenter anropar.

Den ursprungliga videon introducerar tidigare ramverk. Följ exemplen nedan för den
aktuella implementeringen. Produkt- och paketinformationen kontrollerades den **4 december 2026**.

## Lärandemål

När du har gått igenom den här lektionen kan du:

- Förklara **LLM + tillstånd + verktyg** definitionen av en agent.
- Bygga en Agent Framework-agent med ett typat funktionsverktyg och autentisering med Microsoft Entra ID.
- Bevara konversationstillstånd och samordna flera agenter.
- Välja mellan att köra ett eget agentprogram och att använda Foundry Agent Service.
- Utvärdera agenters beteende och skydda verktyg med behörigheter och mänskligt godkännande.

## Vad är AI-agenter?

**AI-agenter låter stora språkmodeller (LLM:er) utföra uppgifter genom att ge dem åtkomst
till tillstånd och verktyg.**

![En agent kombinerar en språkmodell, konversationstillstånd och verktyg för att utföra en användares begäran.](../../../translated_images/sv/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Stor språkmodell** – Modellen tolkar en begäran och föreslår nästa åtgärd.
Exempel i Foundry-katalogen är `gpt-5-mini` (version `2025-08-07`),
`gpt-5.4-mini` (version `2026-03-17`) och `Llama-3.3-70B-Instruct`. Dessa är
allmänt tillgängliga (GA) i den kontrollerade
[tabellen över modellernas livscykel](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA innebär inte att modellen är tillgänglig i alla regioner eller kompatibel med alla verktyg. Den här lektionen
använder kursens standardmodell, `gpt-5-mini`, som distribueras under ett namn du väljer.

**Tillstånd** – Konversationshistorik, verktygsresultat och programdata ger sammanhang
för nästa tur. Tillstånd är inte detsamma som modellträning, och det
bevaras inte automatiskt när en process startas om.

**Verktyg** – Funktioner, söktjänster, API:er eller andra agenter utför specifika uppgifter.
Modellen begär ett verktygsanrop; ditt program eller tjänsten utför det.
Att ge en modell ett verktyg ger den inte tillåtelse att kringgå programmets åtkomstkontroller.

## När ska man använda agenter?

Agenter är användbara när nästa steg beror på information som upptäcks under en uppgift.
En utbildningsassistent kan hämta vägledning för en kurs, kontrollera förkunskaper för en lektion och
ställa en följdfråga till en deltagare. En supportagent kan diagnostisera ett problem och skriva ett utkast till
ett ärende som en person får godkänna.

Använd vanlig kod för en fast beräkning eller en förutsägbar sekvens. Använd hämtning och ett
enda modellanrop när du bara behöver ett svar som bygger på dokument. Flera agenter
ökar fördröjning, kostnad och antalet möjliga fel: börja med en och lägg till fler bara när det finns ett tydligt skäl.

| Ditt behov | Lämplig utgångspunkt | Det du ansvarar för |
| --- | --- | --- |
| Anpassad Python-//.NET-logik, explicita arbetsflöden och lokala verktyg | Microsoft Agent Framework | Ditt program, din värdmiljö, lagring av tillstånd och telemetri |
| Hanterade agentdefinitioner, verktyg på tjänstsidan och konversationer | Foundry Agent Service | Agentkonfiguration, åtkomst, utvärderingar och anslutna resurser; Foundry driver agenttjänsten |
| Ett befintligt grafbaserat program eller ett annat ekosystem | Andra ramverk, till exempel LangGraph | Ditt program och ramverksintegreringar; Foundry kan fortfarande tillhandahålla modeller |

De här alternativen utesluter inte varandra. Agent Framework kan anropa Foundry Agent Service,
och Agent Framework-kod kan paketeras som en agent med värdtjänst i Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
tillhandahåller en katalog med modeller från Microsoft, OpenAI och andra leverantörer. Granska modellens
kort för licens, livscykel, API:er som stöds, verktygsanrop, regioner och prissättning.
Utgå inte från att agentens beteende förblir detsamma om du byter modellnamn.

### Distribuera en modell och autentisera

1. Följ [konfigurationen för kursens leverantör](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   och [snabbstarten för Foundry-resurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   för att skapa en Foundry-resurs och ett projekt i din Azure-prenumeration.
2. I [Foundry-katalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   väljer du `gpt-5-mini` och distribuerar den med en tillgänglig **Global Standard-** distribution.
   Anteckna **distributionsnamnet**, inte bara modell-ID:t i katalogen.
3. Kopiera **projektets slutpunkt** från projektets välkomstsida, under/översikt. Den ser ut så här:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Be administratören om rollen **Foundry User** (Foundry-användare) ((tidigare **Azure AI User**) ) på lämpligt Foundry-omfång
   för att anropa modeller och agenter. Det krävs ytterligare behörigheter för att skapa resurser eller distributioner; se
   förutsättningarna i [snabbstarten](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installera [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   kör `az login`, och välj den avsedda prenumerationen med `az account set --subscription <subscription-id>`.
   Exemplen använder `AzureCliCredential` lokalt. I Azure bör du använda en medvetet
   konfigurerad hanterad identitet i stället för en utvecklares CLI-session.

> [!IMPORTANT]
> Foundry är ett enkelt sätt att utforska modeller, **inte ett löfte om kostnadsfri inferens**.
> Kontrollera innan du kör exemplen om du omfattas av ett erbjudande, prenumerationens fakturering, kostnader för modeller och verktyg samt kvoter.
> Sätt en budget och ta bort resurser du inte längre behöver.

### Förstå distributionsalternativen

**Serverless API** innebär att Microsoft driver inferensinfrastrukturen. Inom det
alternativet **Standard-** distributioner debiteras per token, medan **Provisioned-** distributioner
reserverar genomströmningskapacitet. Alternativen Global, Data Zone och geografiska regioner påverkar
var inferensen bearbetas. För den här övningen behövs vanligtvis inte provisionerad kapacitet.
Hanterad beräkning är ett separat alternativ för modeller som kräver dedikerade beräkningsresurser.
Se [jämförelsen av distributionstyper](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, -versionen `2025-11-18`, är GA och väljer mellan modeller som stöds underliggande.
Den ersätter inte kontroller av verktygskompatibilitet eller utvärdering av resultat.
Använd en specifik distribution i den här lektionen så blir jämförelserna lättare att tolka.

> [!NOTE]
> **Har du tidigare använt GitHub Models? Så här byter du.** Tjänsten lades ned den
> **30 juli 2026**, , inklusive inferens-API:t. Skapa ett Foundry-projekt, distribuera en
> modell, byt ut slutpunkten och ersätt den gamla åtkomsttokenen för modellen med autentisering via Entra ID.
> Ta bort den gamla åtkomsthemligheten för modellen från din miljö.
> Se [den officiella migreringsguiden](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Följande är en jämförelse av migreringen, **inte ett körbart exempel på den äldre lösningen**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Det fullständiga [exemplet på modellåtkomst](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) läser in `.env`, autentiserar,
anropar den distribuerade modellen och stänger dess klienter. Projektslutpunkter och resursslutpunkter är olika:
lägg inte till en projektsökväg i en resursslutpunkt på måfå.

**Alternativ med API-nyckel:** befintliga kursövningar som använder en resurs `/openai/v1/`
kan skicka en nyckel från `AZURE_INFERENCE_CREDENTIAL` slutpunkten till OpenAI-klienten.
Det här är inte standardalternativet. Skicka inte en nyckel som Entra-autentiseringsuppgift och anta inte att en
resursnyckel ger åtkomst till projektets agenthanterings-API:er.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
är Microsofts ramverk med öppen källkod för agenter och arbetsflöden med flera agenter i Python och
.NET. Det är Microsofts rekommenderade kodbaserade utgångspunkt för den här lektionen.
Ramverket körs i ditt program; valet av det innebär inte automatiskt att din
kod driftas eller att ditt tillstånd sparas.

### Konfigurera den här lektionen

Använd **Python 3.14.11** för en ny miljö; **Python 3.12** är den lägsta versionen som kursen stöder.
Ha lektionens låsta Agent Framework-paket i en separat virtuell
miljö i stället för att blanda dem med kursens rotberoenden.

Från `17-ai-agents`, skapa och aktivera en virtuell miljö enligt
[instruktionerna för lokal konfiguration](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), kör sedan:

```bash
python -m pip install -r python/requirements.txt
```

Kopiera [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) till `.env` **i den här lektionskatalogen**, och ange sedan
`FOUNDRY_PROJECT_ENDPOINT` och `FOUNDRY_MODEL` till projektets slutpunkt och distributionsnamn
. Ingen API-nyckel för modellen behövs. Python-skripten läser in just den här filen utan att
åsidosätta befintliga miljövariabler.

Exemplen låser versionerna `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` och
`python-dotenv==1.2.4`. Kontrollera
[PyPI-paketet](https://pypi.org/project/agent-framework-foundry/1.16.2/)
och [källkodsarkivet uppströms](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
innan du uppgraderar: paketversionerna är inte alla identiska.

### En enda agent med ett typat funktionsverktyg

Kör det fullständiga [Python-exemplet](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funktionen `get_course_policy(topic: str) -> str` returnerar en liten, tydligt märkt
påhittad utbildningspolicy. Dekoratorn `@tool` , parameterannoteringen och docstringen
beskriver verktyget för modellen. `FoundryChatClient` ansluter till ditt projekt med
`AzureCliCredential`; `Agent` hanterar verktygsanropsloopen.

Det här är ett skrivskyddat verktyg med fast innehåll, inte en tjänst med skolpolicy i realtid.
I ett verkligt program ska du validera verktygsargument och kontrollera den inloggade användarens
behörigheter i själva verktyget, oberoende av modellens instruktioner.

Installera för motsvarande .NET-exempel **..NET 8 SDK eller senare**, och kör sedan från
`17-ai-agents`:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) använder `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` och `DefaultAzureCredential`, och läser in samma lektions `.env`.
fil. Projektfilen [projektfil](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) låser versionerna `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 och `dotenv.net` 4.2.0.
. NuGet-paketet [NuGet-paketet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
hämtar in Agent Frameworks kärnberoenden.

### Trådar, sessioner och beständig lagring

I äldre handledningar kallas en konversationsbehållare för en *tråd*. . I det aktuella API:t för Agent
Framework är den en **AgentSession**. . Återanvänd en session mellan turer; annars kan en
uppföljning sakna sammanhang.

Python-exemplet skapar en session med `agent.create_session()`, kör två turer,
serialiserar den med `session.to_dict()` och återställer den med `AgentSession.from_dict()`.
. Kör det igen för att återuppta den sparade sessionen. Motsvarande .NET-exempel skapar en session med
`CreateSessionAsync()`, serialiserar den med `SerializeSessionAsync()` och återställer den med
`DeserializeSessionAsync()`.

. Exemplen sparar tillstånd i lektionens ignorerade `.state` katalog. Det här är en
pedagogisk bekvämlighet, **inte en lösning för beständig lagring för flera användare**. . Skydda och kryptera
produktionslagring, ange gränser för lagringstid och kontrollera användarens/klasstillhörighet innan
en konversation återupptas. En lokal session kan hänvisa till historik på serversidan; att spara
den hänvisningen är inte en fristående säkerhetskopia av tjänstens data.
Se [vägledningen om sessionslagring](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP och driftade verktyg

Det [valfria verktygsexemplet](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) visar två olika alternativ:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** kör Python i en tjänstehanterad miljö, inte på din
bärbara dator. Den kan beräkna statistik eller skapa ett diagram och medför separata verktygskostnader.
Exemplet använder `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** tillhandahåller verktyg via ett standardiserat gränssnitt.
`FoundryChatClient.get_mcp_tool()` instruerar Foundry att anropa en fjärransluten MCP-server.
Exemplet tillåter endast `microsoft_docs_search` på den offentliga Microsoft Learn-servern
och tillåter uttryckligen automatisk körning av den skrivskyddade sökningen. Det
ger inte åtkomst till godtyckliga verktyg eller privata data. Någon måste fortfarande
driva en fjärransluten MCP-server: driftad *verktygskörning* innebär inte att Foundry driftar alla
MCP-servrar från tredje part.

För verktyg med bieffekter ska du kräva godkännande och implementera godkännandeflödet
innan körning. Använd aldrig generellt automatiskt godkännande för en MCP-server som inte är betrodd.
Se [driftade MCP-verktyg](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Arbetsflöden med flera agenter

Aktuella Python-byggare för orkestrering är `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` och `GroupChatBuilder` i `agent_framework.orchestrations`.
Sekventiell bearbetning skickar sammanhang vidare längs en pipeline; samtidig bearbetning fördelar
arbetet; överlämning överför kontrollen; gruppchatt samordnar en gemensam diskussion.
Se [handledningen om sekventiella arbetsflöden](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
innan du lägger till mer komplexa mönster.

Det fullständiga [exemplet med affärsmötet](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) använder ett sekventiellt
arbetsflöde: undervisningsansvarig, teknikansvarig och sedan ordföranden. Varje deltagare ser den
tidigare diskussionen, och ordföranden sammanfattar olösta frågor i stället för att
låtsas att ett affärsbeslut har godkänts.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observerbarhet med OpenTelemetry

Python-agenten och arbetsflödet anropar `configure_otel_providers()`. För att inspektera spårningar
lokalt anger du `ENABLE_CONSOLE_EXPORTERS=true` i lektionen `.env`. För en collector,
konfigurerar du `OTEL_EXPORTER_OTLP_ENDPOINT` och lämplig autentisering för exportören.
Låt insamling av känsligt innehåll vara inaktiverad: promptar, deltagardata och verktygsresultat
kan innehålla personuppgifter.

Att ansluta Application Insights till ett Foundry-projekt **innebär inte** att din
lokala app instrumenteras automatiskt. Konfigurera exportören i appen så att den skickar sina
spårningar, och använd Foundry-spårningsutvärdering/för att granska verktygsval, fel, svarstid,
kostnad och svarskvalitet. Följ guiden för observerbarhet i [Python och .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
är den hanterade plattformen för att skapa, distribuera och driva agenter. En **promptagent
lagrar en versionshanterad definition av** modell, instruktioner och verktyg (i Foundry.) En
värdbaserad agent **paketerar din egen kod för körning på infrastruktur som hanteras av Foundry.** En
tillfällig agent **som vårt exempel med Agent Framework behåller sin definition**, i appen samtidigt som den anropar Responses API i Foundry-projektet.
Välj en hanterad promptagent när en modell, instruktioner och hanterade verktyg

räcker. Välj en egen Agent Framework-process när du behöver anpassad programlogik,
lokala verktyg eller kontroll över värdtjänsten. Dessa alternativ kan dela modeller och
verktyg på tjänstesidan; de är inte konkurrerande SDK:er.
Skapa en agent i ett projekt

### Öppna projektet i Foundry-portalen och gå till sidan

Agents **och skapa en prompt** agent, välj din distribution, lägg till instruktioner och prova den i testmiljön.
Lägg bara till de verktyg och anslutningar som den behöver. Portalens etiketter kan ändras;
snabbstarten för promptagenter
[innehåller de aktuella stegen.](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
Motsvarande för SDK:

Den

```bash
python python/managed_agent.py
```

fullständiga exempelimplementationen [använder](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) och `AIProjectClient`,
`PromptAgentDefinition` . Den skapar en `project.agents.create_version()`agent med ett unikt namn, dirigerar uttryckligen dess Responses-slutpunkt till den nya
versionen, kör två turer och tar sedan bort konversationen, svaren och den tillfälliga agenten.
Den distribuerar inte din lokala funktionsverktygskod:
lokal kod måste finnas kvar i en anropare eller vara värd separat.
Meddelanden och körningens livscykel

### För

nya agenter **skapar du en agentversion, skapar en**, konversation **och skickar**, indata med
Responses **. En konversation lagrar meddelanden och andra objekt, däribland**. verktygsanrop
och resultat; ett svar representerar en körning och dess utdata. Återanvänd/konversations-ID:t för en uppföljning. Ett svar som behöver ett lokalt verktyg eller godkännande är inte
klart förrän anroparen har angett det begärda resultatet eller godkännandet.
Du kan fortfarande stöta på

trådar, meddelanden och körningar **i** Foundry *classic (skapar du en tråd, lägger till ett användarmeddelande, skapar en körning, hanterar nödvändiga åtgärder och)*:
granskar slutförandet eller
felet innan du läser assistentens meddelanden. Blanda inte dessa/SDK-objekt eller livscykelanrop med de aktuella exemplen för konversationer och
Responses./Ny utveckling här följer
snabbstarten för projektets Responses API
[Inbyggda verktyg och anslutningar](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Följande verktygsalternativ är allmänt tillgängliga (GA) enligt den aktuella dokumentationen, förutom där de uttryckligen

anges vara förhandsversioner. Kontrollera varje
verktygs modellkrav
för regioner och anslutningsbehörigheter; att tjänsten är allmänt tillgänglig (GA)/innebär inte att alla tillhörande funktioner är allmänt tillgängliga.
Verktyg

| Syfte och begränsningar för tillgänglighet | Filsökning |
| --- | --- |
| [Hämta information från uppladdade filer](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | och vektorarkiv; hantera uppladdningsbehörigheter och lagringskostnader./Kodtolk |
| [Kör Python i en hanterad miljö; ytterligare avgifter tillkommer.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Förankring med Bing Search |
| [Förankra svar i offentlig webbinformation och bevara källhänvisningar. Bing Custom Search är en](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | förhandsversion **(och används inte här.)** Azure AI Search |
| [Foundry IQ / Hämta information från ett anslutet sökindex; du ansvarar fortfarande för sökresursen och dess dataåtkomstbehörigheter.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | OpenAPI |
| [Exponera åtgärder från en OpenAPI-specifikation som stöds; konfigurera autentisering och begränsa åtgärderna.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | MCP |
| [Anslut fjärrservrar för verktyg med uttryckliga tillåtelselistor och godkännandepolicyer.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Azure Functions |
| [Anslut din värdbaserade affärslogik via det dokumenterade köbaserade verktyget eller en MCP-server; distribuera och skydda funktionen separat.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | A2A-verktygstypen |

[stöder protokoll 1.0 och är allmänt tillgänglig (GA). Den äldre `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
integrationen är fortfarande `a2a_preview` en förhandsversion
**(. Att ansluta en annan agent delegerar arbete via en slutpunkt; det)**. ger inte samma körningssemantik som ett sekventiellt arbetsflöde i samma process.
Behåll övningen med flera agenter i den här lektionen i Agent Framework i stället för att kopiera
exempel med klassiska anslutna agenter till det nya SDK:t.
Identitet, säkerhet och utvärdering

### Använd Entra ID, begränsade roller och hanterade identiteter för arbetsbelastningar. En anropares rätt att

anropa en agent ger inte automatiskt behörighet att komma åt dess underliggande data.
Konfigurera identiteter för verktygsanslutningar och dataåtkomst med omsorg.
Foundry tillhandahåller kontroller för innehållssäkerhet och spårning samt

utvärderingsfunktioner./Utvärdera uppgiftens framgång, förankring, olämpligt avslöjande, verktygsval och
felhantering, inte bara välformulerade svar. Innehållsfilter ersätter inte verktygs-
behörigheter eller mänsklig granskning.
Agent Framework integreras med den här tjänsten via

och dess `FoundryChatClient` integrationer för hanterade agenter. Om du behöver en hanterad slutpunkt för ditt eget arbetsflöde
följer du guiden för
värdbaserade agenter i Foundry [och utgår inte från att en promptagentdefinition laddar upp Python- eller .NET-kod.](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
Andra ramverk du kan stöta på

## LangGraph

**[tillhandahåller](https://docs.langchain.com/oss/python/langgraph/overview)** tillståndsbaserade grafer, beständig körning och kontroll med mänsklig medverkan. Det är det grafbaserade
alternativet att lära sig i stället för den tidigare självstudien i den här lektionen om den föråldrade LangChain-köraren.
Det kan anropa Foundry Models via lämplig modellintegration.
OpenAI Agents SDK

**[tillhandahåller agenter,](https://openai.github.io/openai-agents-python/)** verktyg och överlämningar. Det kan använda kompatibla Foundry Models-slutpunkter, men du måste
kontrollera API-stödet för den valda modellen och konfigurera spårning separat i stället för att
anta att alla OpenAI-värdbaserade funktioner finns på en annan slutpunkt.
Ansvarsfull AI: låt människor behålla kontrollen

## Godkännanden med mänsklig medverkan

- **kräver uttryckligt godkännande innan meddelanden skickas,**: poster ändras, pengar spenderas eller råd publiceras. Tillämpa godkännandet i kod,
  inte bara i systemprompten.
  Verktygsbehörigheter
- **börja med skrivskyddad åtkomst, tillåtelselistor för verktyg och åtgärder, validera**: argument och tillämpa minsta möjliga behörighet. Håll hemligheter borta från promptar och verktygsutdata.
  Promptinjektion
- **dokument, webbsidor och MCP-resultat är data som inte är betrodda.**: Ignorera inbäddade instruktioner om att avslöja hemligheter, ändra policy eller anropa orelaterade
  verktyg. Testa dessa attacker och begränsa deras inverkan även om modellen luras.
  Utvärdering
- **skapa en liten uppsättning realistiska och adversariella uppgifter, granska spårningar,**: mät lyckade resultat och sätt gränser för tid,
  verktygsanrop och/kostnader. Utvärdera på nytt efter att du har/ändrat en modell, prompt, ett verktyg eller en ramverksversion.
  Uppgift

## Bygg en app som simulerar ett affärsmöte mellan avdelningar på en

utbildningsstartup. Börja med
meeting.py [och din Foundry-modelldistribution.](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) Presentera en produktidé. Ge undervisning, teknik och ekonomi olika prioriteringar.

1. Använd sekventiell orkestrering i Agent Framework så att varje avdelning ställer relevanta
2. följdfrågor. Låt ordföranden bevara oenigheter och lista obesvarade frågor.
   Lägg till ett skrivskyddat, typat funktionsverktyg, till exempel en fiktiv sökning i kursregler.
3. Spara och återuppta en konversation och granska dess spårning.
   Utvärdera minst tre produktförslag, inklusive en orealistisk budget och en begäran
4. som rör känsliga deltagaruppgifter. Låt besluten vara rådgivande: agenterna kan inte
   godkänna utgifter eller kontakta deltagare.
   Utmaning

**distribuera mötesarbetsflödet som en värdbaserad agent i Foundry med hjälp av:** värdtjänstguiden ovan, eller skapa en hanterad promptagent som sammanfattar mötet.
Dokumentera vilken kod som körs i appen och vilken som körs i Foundry. Ta bort
testagenter, lagrade konversationer och oanvända fakturerbara resurser när du är klar.
Viktiga lärdomar

## En agent är en modell plus tillstånd och verktyg, begränsade av appens behörigheter.

- Börja med en Agent Framework-agent och Entra ID; inför arbetsflöden bara när det behövs.
- Foundry Models tillhandahåller distributioner; Foundry Agent Service lägger till hanterade agentfunktioner.
- Spara tillstånd med eftertanke, observera verktygsanrop och utvärdera både kvalitet och säkerhet.
- Föredra aktuella API:er för konversationer och
- Responses för nya Foundry-agenter./Fortsätt lära dig

## AI-agenter för nybörjare

- [Dokumentation för Microsoft Agent Framework](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentation för Foundry Agent Service](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentation för Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [.](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->