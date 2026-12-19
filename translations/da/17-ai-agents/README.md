[![Video af lektionen om AI-agenter (optaget før denne opdatering fra december 2026)](../../../translated_images/da/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Opbygning af AI-agenter

## Introduktion

AI-agenter kombinerer en sprogmodel med værktøjer og samtaletilstand. I stedet for blot at
foreslå, hvad man skal gøre, kan en agent vælge et tilgængeligt værktøj, undersøge resultatet og
beslutte, hvad den skal gøre derefter. Du som udvikler bestemmer, hvilke handlinger den må udføre.

Denne lektion gennemgår tre komplementære byggesten på Microsofts platform:

- **Microsoft Agent Framework**: til at skrive og orkestrere agenter i Python eller .NET.
- **Foundry Agent Service**: til at bruge en administreret tjeneste til agentdefinitioner, samtaler og værktøjer.
- **Microsoft Foundry Models**: til at finde og udrulle de modeller, som dine agenter kalder.

Den oprindelige video introducerer tidligere frameworks. Følg eksemplerne nedenfor for
den aktuelle implementering. Produkt- og pakkeoplysningerne blev kontrolleret den **4. december 2026**.

## Læringsmål

Når du har gennemført denne lektion, kan du:

- Forklare **LLM + tilstand + værktøjer** -definitionen på en agent.
- Bygge en Agent Framework-agent med et typet funktionsværktøj og Microsoft Entra ID-godkendelse.
- Bevare samtaletilstand og koordinere flere agenter.
- Vælge mellem at køre din egen agentapplikation og at bruge Foundry Agent Service.
- Evaluere agentadfærd og beskytte værktøjer med tilladelser og menneskelig godkendelse.

## Hvad er AI-agenter?

**AI-agenter gør det muligt for store sprogmodeller (LLM'er) at udføre opgaver ved at give dem adgang
til tilstand og værktøjer.**

![En agent kombinerer en sprogmodel, samtaletilstand og værktøjer for at handle på en brugers anmodning.](../../../translated_images/da/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Stor sprogmodel** - Modellen fortolker en anmodning og foreslår den næste handling.
Standardvalget i kursusteksten er `gpt-6-luna` (Azure-versionen `2026-09-22`), udrullet under
et navn, du selv vælger. Den offentliggjorte udfasningsdato er **11. marts 2028**. En GA-betegnelse
fastslår ikke adgang i alle regioner, kompatibilitet med værktøjer eller en garanti på seks måneder.
Følg [gennemgangen af udbyderens livscyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
og valider derefter lektionens agentværktøjer og samtaletilstand i din udrulning.
Brug Responses til ræsonnering med værktøjer; funktionskald i Chat Completions kræver
`reasoning_effort="none"` for denne model.

**Tilstand** - Samtalens historik, værktøjsresultater og applikationsdata giver kontekst
til næste tur. Tilstand er ikke det samme som modeltræning, og den
bevares ikke automatisk, når en proces genstartes.

**Værktøjer** - Funktioner, søgetjenester, API'er eller andre agenter udfører bestemte opgaver.
Modellen anmoder om et værktøjskald; din applikation eller tjenesten udfører det.
At give en model et værktøj giver den ikke tilladelse til at omgå din applikations adgangskontroller.

## Hvornår skal man bruge agenter?

Agenter er nyttige, når det næste trin afhænger af oplysninger, der opdages under en opgave.
En uddannelsesassistent kan hente vejledning til kurser, kontrollere forudsætninger for lektioner og
stille en elev et opklarende spørgsmål. En supportagent kan diagnosticere et problem og udarbejde
en supportsag, som en person kan godkende.

Brug almindelig kode til en fast beregning eller en forudsigelig sekvens. Brug informationssøgning og et
enkelt modelkald, hvis du blot har brug for et svar baseret på dokumenter. Flere agenter
øger latenstid, omkostninger og risikoen for fejl: Begynd med én, og tilføj kun flere, hvis der er en klar grund.

| Dit behov | Et passende udgangspunkt | Det, du driver |
| --- | --- | --- |
| Brugerdefineret Python/.NET-logik, eksplicitte arbejdsgange og lokale værktøjer | Microsoft Agent Framework | Din applikation, hosting, lagring af tilstand og telemetri |
| Administrerede agentdefinitioner, værktøjer på tjenestesiden og samtaler | Foundry Agent Service | Agentkonfiguration, adgang, evalueringer og tilsluttede ressourcer; Foundry driver agenttjenesten |
| En eksisterende grafbaseret applikation eller et andet økosystem | Andre frameworks, såsom LangGraph | Din applikation og framework-integrationer; Foundry kan stadig levere modeller |

Disse udelukker ikke hinanden. Agent Framework kan kalde Foundry Agent Service,
og Agent Framework-kode kan pakkes som en agent, der hostes af Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
tilbyder et katalog over modeller fra Microsoft, OpenAI og andre udbydere. Undersøg et
modelspecifikationskort for licens, livscyklus, understøttede API'er, værktøjskald, regioner og priser.
Gå ikke ud fra, at en ændring af modelnavnet bevarer agentens adfærd.

### Udrul en model, og godkend dig

1. Følg [kursusvejledningen til konfiguration af udbyderen](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   og [hurtigstartvejledningen til Foundry-ressourcen](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   for at oprette en Foundry-ressource og et projekt i dit Azure-abonnement.
2. I [Foundry-kataloget](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   skal du vælge `gpt-6-luna` versionen `2026-09-22` og udrulle den med en tilgængelig **Global Standard** -udrulning.
   Notér **udrulningsnavnet**, og ikke kun model-id'et fra kataloget.
3. Kopiér **projektets endpoint** fra projektets velkomst-/oversigtsside. Det ser sådan ud:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Bed din administrator om **Foundry User** -rollen (tidligere kaldet **Azure AI User**) på det relevante Foundry-omfang
   for at kalde modeller og agenter. Oprettelse af ressourcer eller udrulninger kræver yderligere
   tilladelser; se [forudsætningerne i hurtigstartvejledningen](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installér [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   kør `az login`, og vælg det ønskede abonnement med `az account set --subscription <subscription-id>`.
   Eksemplerne bruger `AzureCliCredential` lokalt. I Azure bør du foretrække en bevidst
   konfigureret administreret identitet frem for en udviklers CLI-session.

> [!IMPORTANT]
> Foundry gør det nemt at udforske modeller, **men garanterer ikke gratis inferens**.
> Kontrollér, om du er berettiget til prøveperioden, abonnementsfakturering, model- og værktøjsomkostninger samt kvoter, før du
> kører eksemplerne. Sæt et budget, og fjern ressourcer, du ikke længere har brug for.

### Forstå valgmulighederne for udrulning

**Serverless API** betyder, at Microsoft driver inferensinfrastrukturen. Inden for denne
mulighed **Standard** faktureres pr. token, mens **Provisioned** -udrulninger
reserverer gennemløbskapacitet. Valg af Global, Data Zone eller geografisk placering påvirker,
hvor inferensen behandles. Provisioned-kapacitet er normalt unødvendig til denne øvelse.
Administreret beregning er en separat mulighed for modeller, der kræver dedikerede beregningsressourcer.
Se [sammenligningen af udrulningstyper](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, -versionen `2025-11-18`er GA og vælger blandt understøttede underliggende
modeller. Den erstatter ikke kontrol af værktøjskompatibilitet eller evaluering af resultater.
Brug en specifik udrulning til denne lektion, så sammenligninger er lettere at fortolke.

> [!NOTE]
> **Brugte du GitHub Models før? Sådan skifter du.** Tjenesten blev udfaset den
> **30. juli 2026**, sammen med dens inferens-API. Opret et Foundry-projekt, udrul en
> model, erstat endpointet, og erstat det gamle token til modeladgang med Entra ID-
> godkendelse. Fjern den gamle hemmelighed til modeladgang fra dit miljø.
> Se [den officielle overflytningsvejledning](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Følgende er en sammenligning af overflytning, **ikke et eksekverbart eksempel på den gamle løsning**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Det komplette [eksempel på modeladgang](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) indlæser `.env`, godkender
kalder den udrullede model og lukker sine klienter. Projektendpoints og ressource-
endpoints er forskellige: Tilføj ikke en projektsti til et ressource-endpoint ved at gætte.

**Alternativ med API-nøgle:** eksisterende kursuseksempler, der bruger et ressource- `/openai/v1/`
endpoint, kan sende en nøgle fra `AZURE_INFERENCE_CREDENTIAL` til OpenAI-klienten.
Dette er ikke standardmetoden her. Send ikke en nøgle som Entra-legitimationsoplysninger, og gå ikke ud fra, at en
ressourcenøgle giver adgang til projektets API'er til agentadministration.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
er Microsofts open source-framework til agenter og arbejdsgange med flere agenter i Python og
.NET. Det er det anbefalede Microsoft-udgangspunkt for kodebaseret udvikling i denne lektion.
Frameworket kører i din applikation; når du vælger det, bliver din
kode ikke automatisk hostet, og din tilstand bevares heller ikke.

### Konfigurer denne lektion

Brug **Python 3.14.11** til et nyt miljø; **Python 3.12** er minimumsversionen for kurset.
Hold denne lektions fastlåste Agent Framework-pakker i et separat virtuelt
miljø i stedet for at blande dem med rodmappens kursusafhængigheder.

Fra `17-ai-agents`skal du oprette og aktivere et virtuelt miljø ved hjælp af
[vejledningen til lokal konfiguration](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), og derefter køre:

```bash
python -m pip install -r python/requirements.txt
```

Kopiér [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) til `.env` **i denne lektionsmappe**, og angiv derefter
`FOUNDRY_PROJECT_ENDPOINT` og `FOUNDRY_MODEL` til dit projekts endpoint og udrulnings-
navn. Der kræves ingen API-nøgle til modellen. Python-scripts indlæser netop denne fil uden
at tilsidesætte eksisterende miljøvariabler.

Eksemplerne fastlåser versionerne af `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` og
`python-dotenv==1.2.4`. Kontrollér
[PyPI-pakken](https://pypi.org/project/agent-framework-foundry/1.16.2/)
og [det oprindelige repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
før opgradering: Pakkeversionerne er ikke alle identiske.

### En enkelt agent med et typet funktionsværktøj

Kør det komplette [Python-eksempel](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funktionen `get_course_policy(topic: str) -> str` returnerer en lille, tydeligt mærket
fiktiv uddannelsespolitik. Dekoratoren, `@tool` parameterannotationen og docstringen
beskriver værktøjet for modellen. `FoundryChatClient` opretter forbindelse til dit projekt med
`AzureCliCredential`; `Agent` håndterer løkken for værktøjskald.

Dette er et skrivebeskyttet værktøj med fast indhold, ikke en tjeneste med gældende skolepolitikker.
I en rigtig applikation skal du validere værktøjsargumenter og håndhæve den indloggede brugers
tilladelser i selve værktøjet, uafhængigt af modellens instruktioner.

For det tilsvarende .NET-eksempel skal du installere **..NET 8 SDK eller nyere**, og derefter køre følgende fra
`17-ai-agents`:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) bruger `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` og `DefaultAzureCredential`, og indlæser den samme lektions- `.env`.
projektfil [projektfil](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fastlåser `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 og `dotenv.net` 4.2.0.
NuGet-pakken [medfører](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
de centrale Agent Framework-afhængigheder.

### Tråde, sessioner og persistens

Ældre vejledninger kalder en samtalebeholder for en *tråd*. I den aktuelle Agent
Framework-API er den en **AgentSession**. Genbrug en session på tværs af ture; ellers kan en
opfølgning mangle kontekst.

Python-eksemplet opretter en session med `agent.create_session()`, gennemfører to ture,
serialiserer den med `session.to_dict()` og gendanner den med `AgentSession.from_dict()`.
Kør det igen for at genoptage den gemte session. Den tilsvarende .NET-implementering opretter en session med
`CreateSessionAsync()`, serialiserer den med `SerializeSessionAsync()` og gendanner den med
`DeserializeSessionAsync()`.

Eksemplerne gemmer tilstand i lektionens ignorerede `.state` mappe. Dette er en
praktisk løsning til undervisning, **ikke et design til persistens for flere brugere**. Beskyt og krypter
produktionslagring, fastsæt grænser for opbevaring, og kontrollér brugerens/lejerforhold, før du
genoptager en samtale. En lokal session kan henvise til historik på serversiden; at gemme
denne reference er ikke en uafhængig sikkerhedskopi af tjenestens data.
Se [vejledningen til lagring af sessioner](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP og hostede værktøjer

Det [valgfrie værktøjseksempel](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstrerer to forskellige muligheder:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** kører Python i et tjenesteadministreret miljø, ikke på din
bærbare computer. Det kan beregne statistik eller oprette et diagram, og der opkræves særskilt betaling for værktøjet.
Eksemplet bruger `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** giver adgang til værktøjer via en standardiseret grænseflade.
`FoundryChatClient.get_mcp_tool()` beder Foundry om at kalde en ekstern MCP-server.
Eksemplet tillader kun `microsoft_docs_search` på den offentlige Microsoft Learn-server
og tillader udtrykkeligt automatisk udførelse af denne skrivebeskyttede søgning. Det
giver ikke adgang til vilkårlige værktøjer eller private data. En ekstern MCP-server skal stadig
drives af nogen: Hostet *værktøjskørsel* betyder ikke, at Foundry hoster alle
tredjeparts-MCP-servere.

For værktøjer med sideeffekter skal godkendelse kræves, og godkendelsesforløbet skal implementeres
før udførelse. Brug aldrig generel automatisk godkendelse for en MCP-server, du ikke har tillid til.
Se [hostede MCP-værktøjer](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Arbejdsgange med flere agenter

De aktuelle Python-buildere til orkestrering er `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` og `GroupChatBuilder` i `agent_framework.orchestrations`.
Sekventiel behandling fører konteksten videre gennem en pipeline; samtidig behandling fordeler sig
arbejde; overdragelse overfører kontrollen; gruppechat koordinerer en fælles diskussion.
Se [vejledningen i sekventielle arbejdsgange](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
før du tilføjer mere komplekse mønstre.

Det komplette [eksempel på et forretningsmøde](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) bruger en sekventiel
arbejdsgang: undervisningsansvarlig, teknisk ansvarlig og derefter mødeleder. Hver deltager kan se den
tidligere diskussion, og mødelederen opsummerer uafklarede spørgsmål i stedet for at
lade som om, en forretningsbeslutning er blevet godkendt.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observerbarhed med OpenTelemetry

Python-agenten og arbejdsgangen kalder `configure_otel_providers()`. Hvis du vil undersøge spor
lokalt skal du angive `ENABLE_CONSOLE_EXPORTERS=true` i lektionen `.env`. Hvis du bruger en collector,
skal du konfigurere `OTEL_EXPORTER_OTLP_ENDPOINT` og den relevante eksportørs godkendelse.
Lad indsamling af følsomt indhold være deaktiveret: prompts, elevdata og værktøjsresultater
kan indeholde personlige oplysninger.

Når du forbinder Application Insights med et Foundry-projekt, **ikke** instrumenteres din
lokale applikation automatisk. Konfigurer applikationens eksportør til at sende dens
spor, og brug Foundry-sporings/evaluering til at undersøge værktøjsvalg, fejl, latenstid,
omkostninger og svarenes kvalitet. Følg vejledningen til observerbarhed for [Python og .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
er den administrerede platform til at bygge, udrulle og drive agenter. En **prompt
agent** gemmer en versionsstyret definition af (model, instruktioner og værktøjer) i Foundry.
En **hostet agent** pakker din egen kode, så den kan køre på infrastruktur, der administreres af Foundry.
En **kortlivet agent**, såsom vores Agent Framework-eksempel, beholder sin definition
i din applikation, mens den kalder Foundry-projektets Responses API.

Vælg en administreret promptagent, når en model, instruktioner og administrerede værktøjer er
tilstrækkeligt. Vælg din egen Agent Framework-proces, når du har brug for tilpasset applikations
logik, lokale værktøjer eller kontrol over hosting. Disse løsninger kan dele modeller og
værktøjer på tjenestesiden; de er ikke konkurrerende SDK'er.

### Opret en agent i et projekt

Åbn dit projekt i Foundry-portalen, og gå til dets **Agents** side. Opret en prompt
agent, vælg din udrulning, tilføj instruktioner, og afprøv den i legepladsen.
Tilføj kun de værktøjer og forbindelser, den har brug for. Portalens betegnelser kan ændre sig;
[hurtigstarten til promptagenter](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
indeholder de aktuelle trin.

Sådan gør du tilsvarende med SDK'et:

```bash
python python/managed_agent.py
```

Det [komplette eksempel](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) bruger `AIProjectClient`,
`PromptAgentDefinition` og `project.agents.create_version()`. Det opretter en
undervisningsagent med et entydigt navn, dirigerer udtrykkeligt dens Responses-endpoint til den nye
version, kører to ture og sletter bagefter dens samtale, svar og midlertidige agent.
Den udruller ikke dit lokale funktionsværktøj:
lokal kode skal forblive hos en kaldende applikation eller hostes separat.

### Meddelelser og udførelsens livscyklus

For **nye agenter**, skal du oprette en agentversion, oprette en **samtale**, og indsende
input ved hjælp af **Responses**. En samtale gemmer meddelelser og andre elementer, herunder
værktøjskald/og resultater; et svar repræsenterer en udførelse og dens output. Genbrug
samtale-id'et til en opfølgning. Et svar, der kræver et lokalt værktøj eller en godkendelse, er ikke
færdigt, før den kaldende applikation leverer det ønskede resultat eller den ønskede godkendelse.

Du kan stadig støde på **tråde, meddelelser og kørsler** i *Foundry (classic)*:
Opret en tråd, tilføj en brugermeddelelse, opret en kørsel, håndter påkrævede handlinger, og
undersøg, om kørslen er fuldført/eller mislykkedes, før du læser assistentens meddelelser. Bland ikke disse
SDK-objekter eller kald til livscyklussen sammen med de aktuelle eksempler på/samtaler og Responses.
Ny udvikling her følger
[hurtigstarten til projektets Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Indbyggede værktøjer og forbindelser

Følgende værktøjsløsninger er GA i den aktuelle dokumentation, medmindre de udtrykkeligt er
markeret som forhåndsversion. Kontrollér hvert
værktøjs krav til model/og region samt tilladelser til forbindelser; at tjenesten er GA
betyder ikke, at alle tilknyttede funktioner er GA.

| Værktøj | Formål og tilgængelighedsbegrænsninger |
| --- | --- |
| [Filsøgning](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Hent oplysninger fra uploadede filer/og vektorlager; administrer uploadtilladelser og lageromkostninger. |
| [Kodefortolker](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Kør Python i et administreret miljø; der påløber ekstra gebyrer. |
| [Forankring med Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Forankr svar i offentligt tilgængelige oplysninger fra internettet, og bevar kildehenvisninger. Bing Custom Search er en **(forhåndsversion)** og bruges ikke her. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Hent oplysninger fra et tilsluttet søgeindeks; du er stadig ansvarlig for søgeressourcen og dens datatilladelser. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Gør handlinger fra en understøttet OpenAPI-specifikation tilgængelige; konfigurer godkendelse, og begræns handlingerne. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Opret forbindelse til eksterne værktøjsservere med udtrykkelige tilladelseslister og godkendelsespolitikker. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Opret forbindelse til din hostede forretningslogik via det dokumenterede købaserede værktøj eller en MCP-server; udrul og sikr funktionen separat. |

[A2A-værktøjstypen `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
understøtter protokol 1.0 og er GA. Den ældre `a2a_preview` integration er fortsat
**(en forhåndsversion)**. Når en anden agent tilsluttes, uddelegeres arbejdet via et endpoint; dette
giver ikke samme udførelsessemantik som en sekventiel arbejdsgang i samme proces.
Behold denne lektions øvelse med flere agenter i Agent Framework i stedet for at kopiere
eksempler på tilsluttede agenter fra classic over i det nye SDK.

### Identitet, sikkerhed og evaluering

Brug Entra ID, roller med begrænsede rettigheder og administrerede identiteter til arbejdsbelastninger. En kaldende applikations ret til at
aktivere en agent giver ikke automatisk tilladelse til at få adgang til agentens underliggende data.
Konfigurer identiteter til værktøjsforbindelser og dataadgang med omtanke.

Foundry leverer kontroller for indholdssikkerhed og sporings-/funktioner til evaluering.
Evaluer, om opgaven lykkes, forankring, uhensigtsmæssig videregivelse, værktøjsvalg og
fejlhåndtering – ikke kun velformulerede svar. Indholdsfiltre erstatter ikke godkendelse af
værktøjer eller menneskelig gennemgang.

Agent Framework integreres med denne tjeneste via `FoundryChatClient` og dets
integrationer med administrerede agenter. Hvis du har brug for et administreret endpoint til din egen arbejdsgang,
skal du følge [vejledningen til hostede agenter i Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
og ikke gå ud fra, at oprettelse af en promptagentdefinition uploader Python- eller .NET-kode.

## Andre frameworks, du kan støde på

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** tilbyder
tilstandsbaserede grafer, robust udførelse og kontrol med menneskelig indblanding. Det er den grafbaserede
mulighed, du kan lære i stedet for denne lektions tidligere vejledning om den forældede LangChain-executor.
Det kan kalde Foundry Models via den relevante modelintegration.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** tilbyder agenter,
værktøjer og overdragelser. Det kan bruge kompatible Foundry Models-endpoints, men du skal
kontrollere den valgte models API-understøttelse og konfigurere sporing separat i stedet for
at gå ud fra, at alle funktioner, der hostes af OpenAI, findes på et andet endpoint.

## Ansvarlig AI: Lad mennesker bevare kontrollen

- **Godkendelser med menneskelig indblanding**: kræver udtrykkelig godkendelse, før der sendes meddelelser,
  ændres poster, bruges penge eller offentliggøres rådgivning. Håndhæv godkendelse i koden,
  ikke kun i systemprompten.
- **Værktøjstilladelser**: skal starte skrivebeskyttet; brug tilladelseslister til værktøjer og handlinger, og valider
  argumenter, og anvend princippet om mindste privilegium. Opbevar hemmeligheder uden for prompts og værktøjsoutput.
- **Promptinjektion**: Dokumenter, websider og MCP-resultater er data, man ikke kan stole på.
  Ignorer indlejrede instruktioner om at afsløre hemmeligheder, ændre politik eller kalde uvedkommende
  værktøjer. Afprøv disse angreb, og begræns deres konsekvenser, selv hvis modellen bliver narret.
- **Evaluering**: Opbyg et lille sæt realistiske opgaver og opgaver med fjendtlige input, undersøg spor,
  mål vellykkede resultater, og sæt grænser for tid,/værktøjskald og/omkostninger. Evaluer igen efter
  ændring af en model, prompt, et værktøj eller en framework-version.

## Opgave

Byg en applikation, der simulerer et forretningsmøde mellem afdelinger i en
uddannelsesstartup. Start med [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) og din Foundry-modeludrulning.

1. Præsenter en produktidé. Giv undervisning, teknik og økonomi forskellige prioriteter.
2. Brug sekventiel orkestrering i Agent Framework, så hver afdeling stiller relevante
   opfølgende spørgsmål. Lad mødelederen bevare uenigheder og opliste ubesvarede spørgsmål.
3. Tilføj et skrivebeskyttet, typet funktionsværktøj, f.eks. et opslag i en fiktiv kursuspolitik.
   Gem og genoptag en samtale, og undersøg dens spor.
4. Evaluer mindst tre oplæg, herunder et med et urealistisk budget og en anmodning
   om følsomme elevdata. Beslutninger skal kun være vejledende: Agenterne må ikke
   godkende udgifter eller kontakte elever.

**Ekstra udfordring:** Udrul arbejdsgangen for mødet som en hostet agent i Foundry ved hjælp af
hostingvejledningen ovenfor, eller opret en administreret promptagent, der opsummerer mødet.
Dokumentér, hvilken kode der kører i din applikation, og hvilken der kører i Foundry. Fjern
testagenter, gemte samtaler og ubrugte betalingspligtige ressourcer, når du er færdig.

## Vigtigste pointer

- En agent er en model med tilstand og værktøjer, begrænset af applikationens tilladelser.
- Start med én agent i Agent Framework og Entra ID; indfør kun arbejdsgange efter behov.
- Foundry Models leverer udrulninger; Foundry Agent Service tilføjer administrerede agentfunktioner.
- Bevar tilstand med omtanke, observer værktøjskald, og evaluer både kvalitet og sikkerhed.
- Foretræk de aktuelle/samtale- og Responses-API'er til nye Foundry-agenter.

## Fortsæt med at lære

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentation til Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentation til Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Dokumentation til Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->