[![Lektionsvideo om AI-agenter (inspelad före uppdateringen i december 2026)](../../../translated_images/sv/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Bygga AI-agenter

## Introduktion

AI-agenter kombinerar en språkmodell med verktyg och konversationstillstånd. I stället för att bara
föreslå vad som ska göras kan en agent välja ett tillgängligt verktyg, granska resultatet och
avgöra vad som ska göras härnäst. Du som utvecklare bestämmer vilka åtgärder den får vidta.

Den här lektionen behandlar tre kompletterande byggstenar på Microsofts plattform:

- **Microsoft Agent Framework**: skriv och orkestrera agenter i Python eller .NET.
- **Foundry Agent Service**: använd en hanterad tjänst för agentdefinitioner, konversationer och verktyg.
- **Microsoft Foundry Models**: hitta och distribuera modellerna som dina agenter anropar.

Originalvideon introducerar tidigare ramverk. Följ exemplen nedan för den
aktuella implementationen. Produkt- och paketinformationen kontrollerades den **4 december 2026**.

## Lärandemål

Efter den här lektionen kommer du att kunna:

- Förklara **LLM + tillstånd + verktyg** som definition av en agent.
- Bygga en Agent Framework-agent med ett typat funktionsverktyg och Microsoft Entra ID-autentisering.
- Bevara konversationstillstånd och samordna flera agenter.
- Välja mellan att köra en egen agentapplikation och att använda Foundry Agent Service.
- Utvärdera agenters beteende och skydda verktyg med behörigheter och mänskligt godkännande.

## Vad är AI-agenter?

**AI-agenter låter stora språkmodeller (LLM:er) utföra uppgifter genom att ge dem tillgång
till tillstånd och verktyg.**

![En agent kombinerar en språkmodell, konversationstillstånd och verktyg för att hantera en användares begäran.](../../../translated_images/sv/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Stor språkmodell** - Modellen tolkar en begäran och föreslår nästa åtgärd.
Exempel i Foundry-katalogen är `gpt-5-mini` (version `2025-08-07`),
`gpt-5.4-mini` (version `2026-03-17`) och `Llama-3.3-70B-Instruct`. Dessa är
allmänt tillgängliga (GA) enligt den kontrollerade
[tabellen över modellernas livscykler](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA innebär inte att modellen är tillgänglig i alla regioner eller kompatibel med alla verktyg. I den här lektionen
används kursens standardmodell, `gpt-5-mini`, distribuerad under ett namn som du väljer.

**Tillstånd** - Konversationshistorik, verktygsresultat och applikationsdata ger kontext
för nästa tur. Tillstånd är inte samma sak som modellträning och överlever inte
automatiskt en omstart av processen.

**Verktyg** - Funktioner, söktjänster, API:er eller andra agenter utför specifika uppgifter.
Modellen begär ett verktygsanrop; din applikation eller tjänsten utför det.
Att ge en modell ett verktyg ger den inte rätt att kringgå applikationens åtkomstkontroller.

## När agenter bör användas

Agenter är användbara när nästa steg beror på information som upptäcks under en uppgift.
En utbildningsassistent kan hämta kursvägledning, kontrollera förkunskapskrav för lektioner och
ställa en förtydligande fråga till en deltagare. En supportagent kan diagnostisera ett problem och skapa
ett utkast till ett ärende som en person får godkänna.

Använd vanlig kod för en fast beräkning eller en förutsägbar sekvens. Använd informationshämtning och ett
enda modellanrop när du bara behöver ett svar baserat på dokument. Flera agenter
ökar latens, kostnader och antalet möjliga fel: börja med en och lägg bara till fler när det finns ett tydligt skäl.

| Ditt behov | En lämplig utgångspunkt | Det du ansvarar för |
| --- | --- | --- |
| Egen Python/.NET-logik, explicita arbetsflöden och lokala verktyg | Microsoft Agent Framework | Din applikation, drift, tillståndslagring och telemetri |
| Hanterade agentdefinitioner, verktyg på tjänstesidan och konversationer | Foundry Agent Service | Agentkonfiguration, åtkomst, utvärderingar och anslutna resurser; Foundry driver agenttjänsten |
| En befintlig grafbaserad applikation eller ett annat ekosystem | Andra ramverk, till exempel LangGraph | Din applikation och ramverksintegrationer; Foundry kan fortfarande tillhandahålla modeller |

Dessa alternativ utesluter inte varandra. Agent Framework kan anropa Foundry Agent Service,
och Agent Framework-kod kan paketeras som en agent som driftas i Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
tillhandahåller en katalog med modeller från Microsoft, OpenAI och andra leverantörer. Granska en
modells modellkort för information om licens, livscykel, API-stöd, verktygsanrop, regioner och priser.
Utgå inte från att agentens beteende förblir detsamma när du byter modellnamn.

### Distribuera en modell och autentisera

1. Följ [kursens leverantörsinställningar](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   och [snabbstarten för Foundry-resurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   för att skapa en Foundry-resurs och ett projekt i din Azure-prenumeration.
2. I [Foundry-katalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   väljer du `gpt-5-mini` och distribuerar den med en tillgänglig **Global Standard** -distribution.
   Anteckna **distributionsnamnet**, inte bara modellens katalog-ID.
3. Kopiera **projektets slutpunkt** från projektets välkomst/översiktssida. Den ser ut så här:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Be administratören om rollen **Foundry User** rollen (tidigare **Azure AI User**) på lämplig Foundry-omfattning
   för att anropa modeller och agenter. Att skapa resurser eller distributioner kräver ytterligare
   behörigheter; se [förutsättningarna för snabbstarten](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installera [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   kör `az login`, och välj önskad prenumeration med `az account set --subscription <subscription-id>`.
   Exemplen använder `AzureCliCredential` lokalt. I Azure bör du i stället använda en avsiktligt
   konfigurerad hanterad identitet än en utvecklares CLI-session.

> [!IMPORTANT]
> Foundry gör det enkelt att utforska modeller, **men lovar inte kostnadsfri inferens**.
> Kontrollera om du är berättigad till en provperiod, prenumerationsfakturering, modell- och verktygsavgifter samt kvoter innan
> du kör exemplen. Sätt en budget och ta bort resurser du inte längre behöver.

### Förstå distributionsalternativen

**Serverless API** innebär att Microsoft driver inferensinfrastrukturen. Inom det
alternativet debiteras **Standard** -distributioner per token, medan **Provisioned** -distributioner
reserverar genomströmningskapacitet. Alternativen Global, Data Zone och geografibaserade alternativ påverkar
var inferensen bearbetas. Reserverad kapacitet behövs vanligtvis inte för den här övningen.
Managed compute är ett separat alternativ för modeller som behöver dedikerade beräkningsresurser.
Se [jämförelsen av distributionstyper](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, version `2025-11-18`, är GA och väljer bland underliggande modeller som stöds.
Den ersätter inte kontroll av verktygskompatibilitet eller utvärdering av resultat.
Använd en specifik distribution för den här lektionen så att jämförelser blir lättare att tolka.

> [!NOTE]
> **Har du tidigare använt GitHub Models? Så här byter du.** Tjänsten avvecklades den
> **30 juli 2026**, inklusive dess inferens-API. Skapa ett Foundry-projekt, distribuera en
> modell, byt ut slutpunkten och ersätt den gamla modellåtkomsttoken med Entra ID-
> autentisering. Ta bort den gamla hemligheten för modellåtkomst från din miljö.
> Se [den officiella migreringsguiden](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Följande är en migreringsjämförelse, **inte ett körbart äldre exempel**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Det fullständiga [exemplet på modellåtkomst](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) läser in `.env`, autentiserar,
anropar den distribuerade modellen och stänger sina klienter. Projektslutpunkter och resursslutpunkter
är olika: lägg inte till en projektsökväg till en resursslutpunkt på måfå.

**Alternativ med API-nyckel:** befintliga kursexempel som använder en resurs `/openai/v1/`
-slutpunkt kan skicka en nyckel från `AZURE_INFERENCE_CREDENTIAL` till OpenAI-klienten.
Detta är inte standardalternativet här. Skicka inte en nyckel som en Entra-autentiseringsuppgift och anta inte att en
resursnyckel ger åtkomst till projektets API:er för agenthantering.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
är Microsofts ramverk med öppen källkod för agenter och arbetsflöden med flera agenter i Python och
.NET. Det är Microsofts rekommenderade kodbaserade utgångspunkt för den här lektionen.
Ramverket körs i din applikation; att välja det innebär inte att din
kod automatiskt driftas eller att ditt tillstånd sparas permanent.

### Förbered lektionen

Använd **Python 3.11+**. Även om vissa Foundry-SDK:er stöder Python 3.10 kräver de aktuella
Agent Framework-paketen version 3.11 eller senare. Dessa lektionsspecifika beroenden
ändrar inte Python-kraven för resten av kursen.

Från `17-ai-agents`, skapa och aktivera en virtuell miljö enligt
[de lokala installationsanvisningarna](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), och kör sedan:

```bash
python -m pip install -r python/requirements.txt
```

Kopiera [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) till `.env` **i den här lektionens katalog**, och ange sedan
`FOUNDRY_PROJECT_ENDPOINT` och `FOUNDRY_MODEL` som projektets slutpunkt och distributionens
namn. Ingen modell-API-nyckel behövs. Python-skripten läser in just den här filen utan att
skriva över befintliga miljövariabler.

Exemplen låser versionerna av `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` och
`python-dotenv==1.2.4`. Kontrollera
[PyPI-paketet](https://pypi.org/project/agent-framework-foundry/1.16.2/)
och [uppströmsrepositoriet](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
före uppgradering: paketversionerna är inte alla identiska.

### En enskild agent med ett typat funktionsverktyg

Kör det fullständiga [Python-exemplet](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funktionen `get_course_policy(topic: str) -> str` returnerar en kort och tydligt märkt
fiktiv utbildningspolicy. Dekoratorn `@tool` , parameterannoteringen och dokumentationssträngen
beskriver verktyget för modellen. `FoundryChatClient` ansluter till ditt projekt med hjälp av
`AzureCliCredential`; `Agent` hanterar loopen för verktygsanrop.

Det här är ett skrivskyddat verktyg med fast innehåll, inte en aktiv tjänst för skolpolicyer.
I en verklig applikation ska du validera verktygsargument och upprätthålla den inloggade användarens
behörigheter inuti verktyget, oberoende av modellens instruktioner.

För motsvarande .NET-exempel, installera **.NET 8 SDK eller senare**, och kör sedan från
`17-ai-agents`:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) använder `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` och `DefaultAzureCredential`, och läser in samma lektionsfil `.env`.
I [projektfilen](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) är versionerna låsta för `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 och `dotenv.net` 4.2.0.
Paketet [NuGet-paketet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
tar med de centrala Agent Framework-beroendena.

### Trådar, sessioner och beständig lagring

Äldre handledningar kallar en konversationsbehållare för en *tråd*. I det aktuella Agent
Framework-API:et är den en **AgentSession**. Återanvänd en session mellan turer, annars kan en
uppföljning sakna kontext.

Python-exemplet skapar en session med `agent.create_session()`, kör två turer,
serialiserar den med `session.to_dict()` och återställer den med `AgentSession.from_dict()`.
Kör det igen för att återuppta den sparade sessionen. Motsvarande .NET-exempel skapar en session med
`CreateSessionAsync()`, serialiserar den med `SerializeSessionAsync()` och återställer den med
`DeserializeSessionAsync()`.

Exemplen sparar tillstånd i lektionens ignorerade `.state` katalog. Detta är en
förenkling för undervisning, **inte en lösning för beständig lagring för flera användare**. Skydda och kryptera
produktionslagring, ange lagringstider och kontrollera användarens/klientorganisationens ägarskap innan
en konversation återupptas. En lokal session kan referera till historik på serversidan; att spara
den referensen är inte en fristående säkerhetskopia av tjänstens data.
Se [vägledningen för sessionslagring](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP och driftade verktyg

Exemplet [med valfria verktyg](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) visar två olika alternativ:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Kodtolk** kör Python i en tjänstehanterad miljö, inte på din
bärbara dator. Den kan beräkna statistik eller skapa ett diagram och har separata verktygsavgifter.
Exemplet använder `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** exponerar verktyg via ett standardiserat gränssnitt.
`FoundryChatClient.get_mcp_tool()` anger att Foundry ska anropa en fjärransluten MCP-server.
Exemplet tillåter endast `microsoft_docs_search` på den offentliga Microsoft Learn-servern
och tillåter uttryckligen automatisk körning av den skrivskyddade sökningen. Det ger inte
åtkomst till godtyckliga verktyg eller privata data. En fjärransluten MCP-server behöver fortfarande
drivas av någon: driftad *verktygskörning* betyder inte att Foundry driftar varje
MCP-server från tredje part.

För verktyg med sidoeffekter ska du kräva godkännande och implementera hela godkännandeflödet
före körning. Använd aldrig generellt automatiskt godkännande för en MCP-server som inte är betrodd.
Se [driftade MCP-verktyg](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Arbetsflöden med flera agenter

De aktuella Python-byggarna för orkestrering är `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` och `GroupChatBuilder` i `agent_framework.orchestrations`.
Sekventiell bearbetning skickar kontext genom en pipeline; samtidig bearbetning fördelar
arbete; överlämning överför kontrollen; gruppchatt samordnar en gemensam diskussion.
Se [självstudien om sekventiella arbetsflöden](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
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
Låt insamling av känsligt innehåll vara inaktiverad: prompter, deltagardata och verktygsresultat
kan innehålla personuppgifter.

Att ansluta Application Insights till ett Foundry-projekt **innebär inte att** din
lokala applikation automatiskt instrumenteras. Konfigurera applikationens exportör så att den skickar sina
spårningar och använd Foundry-spårning/och utvärdering för att granska verktygsval, fel, svarstid,
kostnad och svarskvalitet. Följ guiden för observerbarhet i [Python och .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
är den hanterade plattformen för att bygga, distribuera och driva agenter. En **promptbaserad
agent** lagrar en versionshanterad definition (av modell, instruktioner och verktyg) i Foundry.
En **agent som körs i Foundry** paketerar din egen kod för körning på infrastruktur som hanteras av Foundry.
En **tillfällig agent**, som vårt exempel med Agent Framework behåller sin definition
i applikationen medan den anropar Foundry-projektets Responses-API.

Välj en hanterad promptagent när en modell, instruktioner och hanterade verktyg
räcker. Välj en egen Agent Framework-process när du behöver anpassad applikationslogik,
lokala verktyg eller kontroll över värdtjänsten. Dessa vägar kan dela modeller och
verktyg på tjänstesidan; de är inte konkurrerande SDK:er.

### Skapa en agent i ett projekt

Öppna projektet i Foundry-portalen och gå till dess sida för **agenter** , skapa en prompt
agent, välj din distribution, lägg till instruktioner och prova den på lekplatsen.
Lägg bara till de verktyg och anslutningar den behöver. Namnen i portalen kan ändras. Den
[snabbstartsguide för promptagenter](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
innehåller de aktuella stegen.

Motsvarande SDK-exempel:

```bash
python python/managed_agent.py
```

Det [fullständiga exemplet](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) använder `AIProjectClient`,
`PromptAgentDefinition` och `project.agents.create_version()`. Det skapar en
unikt namngiven utbildningsagent, dirigerar uttryckligen dess Responses-slutpunkt till den nya
versionen, kör två turer och tar sedan bort konversationen, svaren och den tillfälliga agenten
. Det distribuerar inte din lokala funktionsverktygskod:
lokal kod måste finnas kvar i en anropande komponent eller vara separat värdbaserad.

### Meddelanden och körningens livscykel

För **nya agenter**, skapar du en agentversion, skapar en **konversation**, och skickar
indata med **Responses**. . En konversation lagrar meddelanden och andra objekt, inklusive
verktygsanrop/och resultat. Ett svar representerar en körning och dess utdata. Återanvänd
konversations-ID:t för en uppföljning. Ett svar som kräver ett lokalt verktyg eller godkännande är inte
klart förrän anroparen har skickat det begärda resultatet eller godkännandet.

Du kan fortfarande stöta på **trådar, meddelanden och körningar** i *Foundry (classic)*:
: skapa en tråd, lägg till ett användarmeddelande, skapa en körning, hantera begärda åtgärder och
granska om körningen slutförts eller/misslyckats innan du läser assistentens meddelanden. Blanda inte dessa
SDK-objekt eller livscykelanrop med de aktuella exemplen på/konversationer och Responses.
Ny utveckling här följer
[snabbstartsguiden för projektets Responses-API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Inbyggda verktyg och anslutningar

Följande verktygsvägar är GA enligt den aktuella dokumentationen, om inget uttryckligen
anges som förhandsversion. Kontrollera varje
verktygs krav på modell och/region samt behörigheter för anslutningar. Att tjänsten är GA
innebär inte att alla tillhörande funktioner är GA.

| Verktyg | Syfte och tillgänglighetsbegränsningar |
| --- | --- |
| [Filsökning](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Hämta information från uppladdade filer/och vektorlager; hantera uppladdningsbehörigheter och lagringskostnader. |
| [Kodtolk](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Kör Python i en hanterad miljö; ytterligare avgifter tillkommer. |
| [Förankring med Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Förankra svar i offentlig webbinformation och bevara källhänvisningar. Bing Custom Search är **(en förhandsversion)** och används inte här. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Hämta information från ett anslutet sökindex. Du ansvarar fortfarande för sökresursen och dess dataåtkomstbehörigheter. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Gör åtgärder från en OpenAPI-specifikation som stöds tillgängliga; konfigurera autentisering och begränsa åtgärderna. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Anslut fjärrservrar för verktyg med uttryckliga tillåtelselistor och godkännanderegler. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Anslut din värdbaserade affärslogik via det dokumenterade köbaserade verktyget eller en MCP-server; distribuera och säkra funktionen separat. |

[Verktygstypen A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
stöder protokoll 1.0 och är GA. Den äldre `a2a_preview` integreringen är fortfarande
**(en förhandsversion)**. Att ansluta en annan agent delegerar arbete via en slutpunkt; det
ger inte samma körningssemantik som ett sekventiellt arbetsflöde i processen.
Behåll den här lektionens övning med flera agenter i Agent Framework i stället för att kopiera
exempel med anslutna agenter från classic till det nya SDK:t.

### Identitet, säkerhet och utvärdering

Använd Entra ID, avgränsade roller och hanterade identiteter för arbetsbelastningar. En anropares rätt att
anropa en agent ger inte automatiskt behörighet att komma åt dess underliggande data.
Konfigurera identiteter för verktygsanslutningar och dataåtkomst med omsorg.

Foundry tillhandahåller kontroller för innehållssäkerhet och spårning/samt utvärderingsfunktioner.
Utvärdera om uppgiften lyckas, förankring, olämpligt utlämnande, verktygsval och
återhämtning efter fel, inte bara välformulerade svar. Innehållsfilter ersätter inte verktygsbehörigheter
eller mänsklig granskning.

Agent Framework integreras med den här tjänsten via `FoundryChatClient` och dess
integreringar för hanterade agenter. Om du behöver en hanterad slutpunkt för ditt eget arbetsflöde
följer du [guiden för värdbaserade agenter i Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
. Utgå inte från att en promptagentdefinition laddar upp Python- eller .NET-kod.

## Andra ramverk du kan stöta på

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** erbjuder
tillståndsbaserade grafer, beständig körning och kontroll med en människa i loopen. Det är det grafbaserade
alternativet att lära sig i stället för lektionens tidigare självstudie om den äldre LangChain-exekveraren.
Det kan anropa Foundry Models via lämplig modellintegrering.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** erbjuder agenter,
verktyg och överlämningar. Det kan använda kompatibla Foundry Models-slutpunkter, men du måste
kontrollera den valda modellens API-stöd och konfigurera spårning separat i stället för att
utgå från att alla funktioner i OpenAI:s värdtjänst finns på en annan slutpunkt.

## Ansvarsfull AI: låt människor behålla kontrollen

- **Godkännanden med människa i loopen**: kräver uttryckligt godkännande innan meddelanden skickas,
  poster ändras, pengar spenderas eller råd publiceras. Kräv godkännande i koden,
  inte bara i systemprompten.
- **Verktygsbehörigheter**: börja med skrivskyddad åtkomst, tillåt endast angivna verktyg och åtgärder, validera
  argument och tillämpa principen om minsta privilegium. Håll hemligheter borta från prompter och verktygsutdata.
- **Promptinjektion**: dokument, webbsidor och MCP-resultat är data som inte är betrodda.
  Ignorera inbäddade instruktioner om att avslöja hemligheter, ändra policy eller anropa orelaterade
  verktyg. Testa dessa attacker och begränsa följderna även om modellen luras.
- **Utvärdering**: skapa en liten uppsättning realistiska och adversariella uppgifter, granska spårningar,
  mät lyckade resultat och sätt gränser för tid/och verktygsanrop/samt kostnader. Utvärdera på nytt efter att du
  har ändrat modell, prompt, verktyg eller ramverksversion.

## Uppgift

Bygg en applikation som simulerar ett affärsmöte mellan avdelningar på en
utbildningsstartup. Börja med [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) och din Foundry-modelldistribution.

1. Presentera en produktidé. Ge utbildning, teknik och ekonomi olika prioriteringar.
2. Använd sekventiell orkestrering i Agent Framework så att varje avdelning ställer relevanta
   uppföljningsfrågor. Låt mötesordföranden bevara meningsskiljaktigheterna och lista obesvarade frågor.
3. Lägg till ett typat, skrivskyddat funktionsverktyg, till exempel en fiktiv uppslagning i en kurspolicy.
   Spara och återuppta en konversation och granska dess spårning.
4. Utvärdera minst tre förslag, inklusive en orealistisk budget och en begäran
   som gäller känsliga deltagaruppgifter. Låt besluten vara rådgivande: agenterna får inte
   godkänna utgifter eller kontakta deltagare.

**Utmaning:** distribuera mötesarbetsflödet som en värdbaserad Foundry-agent med hjälp av
värdguiden ovan, eller skapa en hanterad promptagent som sammanfattar mötet.
Dokumentera vilken kod som körs i applikationen och vilken som körs i Foundry. Ta bort
testagenter, lagrade konversationer och oanvända resurser som debiteras när du är klar.

## Viktiga lärdomar

- En agent består av en modell, tillstånd och verktyg, begränsade av applikationens behörigheter.
- Börja med en agent i Agent Framework och Entra ID. Lägg bara till arbetsflöden när det behövs.
- Foundry Models tillhandahåller distributioner; Foundry Agent Service lägger till hanterade agentfunktioner.
- Spara tillstånd med avsikt, observera verktygsanrop och utvärdera både kvalitet och säkerhet.
- Föredra aktuella API:er för konversationer/och Responses för nya Foundry-agenter.

## Fortsätt lära dig

- [AI-agenter för nybörjare](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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