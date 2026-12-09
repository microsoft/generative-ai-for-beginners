[![Video om lektionen om AI-agenter (optaget før denne opdatering fra december 2026)](../../../translated_images/da/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Opbygning af AI-agenter

## Introduktion

AI-agenter kombinerer en sprogmodel med værktøjer og samtaletilstand. I stedet for kun at
foreslå, hvad der skal gøres, kan en agent vælge et tilgængeligt værktøj, undersøge resultatet og
beslutte, hvad den skal gøre som det næste. Du som udvikler bestemmer, hvilke handlinger den må udføre.

Denne lektion gennemgår tre komplementære byggesten på Microsofts platform:

- **Microsoft Agent Framework**: skriv og orkestrér agenter i Python eller .NET.
- **Foundry Agent Service**: brug en administreret tjeneste til agentdefinitioner, samtaler og værktøjer.
- **Microsoft Foundry Models**: find og udrul de modeller, dine agenter kalder.

Den oprindelige video introducerer tidligere frameworks. Følg eksemplerne nedenfor for den
aktuelle implementering. Produkt- og pakkeoplysninger blev kontrolleret den **4. december 2026**.

## Læringsmål

Når du har gennemført denne lektion, kan du:

- Forklare **LLM + tilstand + værktøjer** -definitionen af en agent.
- Bygge en Agent Framework-agent med et typet funktionsværktøj og Microsoft Entra ID-godkendelse.
- Bevare samtaletilstand og koordinere flere agenter.
- Vælge mellem at køre din egen agentapplikation og at bruge Foundry Agent Service.
- Evaluere agenters adfærd og beskytte værktøjer med tilladelser og menneskelig godkendelse.

## Hvad er AI-agenter?

**AI-agenter gør det muligt for store sprogmodeller (LLM'er) at udføre opgaver ved at give dem adgang
til tilstand og værktøjer.**

![En agent kombinerer en sprogmodel, samtaletilstand og værktøjer for at handle på en brugers anmodning.](../../../translated_images/da/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Stor sprogmodel** - Modellen fortolker en anmodning og foreslår den næste handling.
Eksempler i Foundry-kataloget omfatter `gpt-5-mini` (version `2025-08-07`),
`gpt-5.4-mini` (version `2026-03-17`) og `Llama-3.3-70B-Instruct`. Disse er
generelt tilgængelige (GA) i den kontrollerede
[tabel over modellens livscyklus](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA betyder ikke, at modellen er tilgængelig i alle områder eller kompatibel med alle værktøjer. Denne lektion
bruger kursets standardmodel, `gpt-5-mini`, udrullet under et navn, du selv vælger.

**Tilstand** - Samtalehistorik, værktøjsresultater og applikationsdata giver kontekst
til næste tur. Tilstand er ikke det samme som modeltræning, og den
overlever ikke automatisk en procesgenstart.

**Værktøjer** - Funktioner, søgetjenester, API'er eller andre agenter udfører specifikke opgaver.
Modellen anmoder om et værktøjskald; din applikation eller tjenesten udfører det.
At give en model et værktøj giver den ikke tilladelse til at omgå din applikations adgangskontroller.

## Hvornår skal man bruge agenter?

Agenter er nyttige, når det næste trin afhænger af oplysninger, der findes undervejs i en opgave.
En undervisningsassistent kan hente kursusvejledning, kontrollere forudsætninger for en lektion og
stille en elev et opklarende spørgsmål. En supportagent kan diagnosticere et problem og udarbejde
en supportsag, som en person kan godkende.

Brug almindelig kode til en fast beregning eller en forudsigelig sekvens. Brug hentning og et
enkelt modelkald, når du kun har brug for et svar baseret på dokumenter. Flere agenter
øger latenstid, omkostninger og risikoen for fejl: Start med én, og tilføj kun flere, hvis der er en klar grund.

| Dit behov | Et godt sted at starte | Det, du driver |
| --- | --- | --- |
| Tilpasset Python-//.NET-logik, eksplicitte arbejdsgange og lokale værktøjer | Microsoft Agent Framework | Din applikation, hosting, tilstandslagring og telemetri |
| Administrerede agentdefinitioner, værktøjer på tjenestesiden og samtaler | Foundry Agent Service | Agentkonfiguration, adgang, evalueringer og tilsluttede ressourcer; Foundry driver agenttjenesten |
| En eksisterende grafbaseret applikation eller et andet økosystem | Andre frameworks, f.eks. LangGraph | Din applikation og framework-integrationer; Foundry kan stadig levere modeller |

Disse muligheder udelukker ikke hinanden. Agent Framework kan kalde Foundry Agent Service,
og Agent Framework-kode kan pakkes som en agent, der hostes i Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
indeholder et katalog over modeller fra Microsoft, OpenAI og andre udbydere. Undersøg modellens
kort for at se licens, livscyklus, understøttede API'er, værktøjskald, områder og priser.
Gå ikke ud fra, at ændring af et modelnavn bevarer agentens adfærd.

### Udrul en model, og godkend dig

1. Følg [kursets vejledning til udbyderopsætning](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   og [hurtigstartvejledningen til Foundry-ressourcer](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   for at oprette en Foundry-ressource og et projekt i dit Azure-abonnement.
2. I [Foundry-kataloget](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   skal du vælge `gpt-5-mini` og udrulle den med en tilgængelig **Global Standard** -udrulning.
   Notér **udrulningsnavnet**, og ikke kun katalogets model-id.
3. Kopiér **projektets endpoint** fra projektets velkomst-/oversigtsside. Det ser sådan ud:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Bed din administrator om rollen **Foundry User** rollen (tidligere kaldet **Azure AI User**) på det relevante Foundry-omfang
   for at kalde modeller og agenter. Oprettelse af ressourcer eller udrulninger kræver yderligere
   tilladelser; se [forudsætningerne i hurtigstartvejledningen](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installér [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   kør `az login`, og vælg det ønskede abonnement med `az account set --subscription <subscription-id>`.
   Eksemplerne bruger `AzureCliCredential` lokalt. I Azure bør du foretrække en bevidst
   konfigureret administreret identitet frem for en udviklers CLI-session.

> [!IMPORTANT]
> Foundry gør det nemt at udforske modeller, **men garanterer ikke gratis inferens**.
> Kontrollér, om du er berettiget til prøveadgang, samt abonnementsfakturering, model- og værktøjsomkostninger og kvoter, før du
> kører eksemplerne. Sæt et budget, og fjern ressourcer, du ikke længere har brug for.

### Forstå valgmulighederne for udrulning

**Serverless API** betyder, at Microsoft driver inferensinfrastrukturen. Inden for denne
mulighed **Standard** -udrulninger faktureres pr. token, mens **Provisioned** -udrulninger
reserverer gennemløbskapacitet. Globale valg, Data Zone-valg og geografibaserede valg påvirker,
hvor inferensen behandles. Provisioneret kapacitet er som regel ikke nødvendig til denne øvelse.
Administreret beregning er en separat mulighed for modeller, der kræver dedikeret beregningskapacitet.
Se [sammenligning af udrulningstyper](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, version `2025-11-18`, er GA og vælger mellem understøttede underliggende
modeller. Den erstatter ikke behovet for at kontrollere værktøjskompatibilitet eller evaluere resultater.
Brug en specifik udrulning til denne lektion, så sammenligningerne er lettere at fortolke.

> [!NOTE]
> **Brugt GitHub Models før? Sådan skifter du.** Tjenesten blev udfaset den
> **30. juli 2026**, inklusive dens inferens-API. Opret et Foundry-projekt, udrul en
> model, udskift endpointet, og erstat det gamle modeladgangstoken med Entra ID-godkendelse.
> Fjern den gamle hemmelighed til modeladgang fra dit miljø.
> Se [den officielle migreringsvejledning](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Følgende er en sammenligning af migrering, **ikke et eksekverbart eksempel på den gamle løsning**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Det fuldstændige [eksempel på modeladgang](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) indlæser `.env`, godkender,
kalder den udrullede model og lukker dens klienter. Projektendpoints og ressourceendpoints
er forskellige: Tilføj ikke en projektsti til et ressourceendpoint ved at gætte dig frem.

**Alternativ med API-nøgle:** eksisterende kursuseksempler, der bruger en ressources `/openai/v1/`
endpoint, kan sende en nøgle fra `AZURE_INFERENCE_CREDENTIAL` til OpenAI-klienten.
Dette er ikke standarden her. Send ikke en nøgle som Entra-legitimationsoplysning, og gå ikke ud fra, at en
ressourcenøgle giver adgang til projektets API'er til agentadministration.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
er Microsofts open source-framework til agenter og arbejdsgange med flere agenter i Python og
.NET. Det er det anbefalede Microsoft-udgangspunkt med kode først til denne lektion.
Frameworket kører i din applikation; valget af det hoster ikke automatisk din
kode eller gør din tilstand vedvarende.

### Konfigurer denne lektion

Brug **Python 3.11+**. Selvom nogle Foundry SDK'er understøtter Python 3.10, kræver de aktuelle
Agent Framework-pakker version 3.11 eller nyere. Disse afhængigheder gælder kun denne lektion og
ændrer ikke Python-kravene for resten af kurset.

Fra `17-ai-agents`, opret og aktivér et virtuelt miljø ved hjælp af
[de lokale installationsinstruktioner](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), og kør derefter:

```bash
python -m pip install -r python/requirements.txt
```

Kopiér [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) til `.env` **i denne lektionsmappe**, og angiv derefter
`FOUNDRY_PROJECT_ENDPOINT` og `FOUNDRY_MODEL` til dit projekts endpoint og udrulningsnavn
Navn. Der kræves ingen model-API-nøgle. Python-scripts indlæser netop denne fil uden
at tilsidesætte eksisterende miljøvariabler.

Eksemplerne fastlåser versionerne af `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` og
`python-dotenv==1.2.4`. Kontrollér
[PyPI-pakken](https://pypi.org/project/agent-framework-foundry/1.16.2/)
og [det oprindelige repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
før du opgraderer: Pakkeversionerne er ikke alle identiske.

### En enkelt agent med et typet funktionsværktøj

Kør det fuldstændige [Python-eksempel](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funktionen `get_course_policy(topic: str) -> str` returnerer en lille, tydeligt mærket
fiktiv undervisningspolitik. Dekoratoren, `@tool` parameterannotationen og docstringen
beskriver værktøjet for modellen. `FoundryChatClient` opretter forbindelse til dit projekt med
`AzureCliCredential`; `Agent` håndterer værktøjskaldsforløbet.

Dette er et skrivebeskyttet værktøj med fast indhold, ikke en tjeneste med aktuelle skolepolitikker.
I en rigtig applikation skal du validere værktøjsargumenter og håndhæve den indloggede brugers
tilladelser i selve værktøjet, uafhængigt af modellens instruktioner.

Til det tilsvarende .NET-eksempel skal du installere **.NET 8 SDK eller nyere**, og derefter køre følgende fra
`17-ai-agents`:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) bruger `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` og `DefaultAzureCredential`, og indlæser den samme lektion `.env`.
Projektfilen [projektfilen](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fastlåser version `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 og `dotenv.net` 4.2.0.
NuGet-pakken [NuGet-pakken](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
medfører de centrale Agent Framework-afhængigheder.

### Tråde, sessioner og lagring

I ældre vejledninger kaldes en samtalebeholder en *tråd*. I den aktuelle Agent
Framework-API er den en **AgentSession**. Genbrug en session på tværs af ture; ellers kan
et opfølgende spørgsmål mangle kontekst.

Python-eksemplet opretter en session med `agent.create_session()`, kører to ture,
serialiserer den med `session.to_dict()` og gendanner den med `AgentSession.from_dict()`.
Kør det igen for at genoptage den gemte session. Den tilsvarende .NET-kode opretter en session med
`CreateSessionAsync()`, serialiserer den med `SerializeSessionAsync()` og gendanner den med
`DeserializeSessionAsync()`.

Eksemplerne gemmer tilstand i lektionens ignorerede `.state` mappe. Dette er en
praktisk løsning til undervisning, **ikke et design til lagring for flere brugere**. Beskyt og krypter
produktionslagring, angiv opbevaringsgrænser, og kontrollér brugerens/tilhørsforhold til lejeren, før du
genoptager en samtale. En lokal session kan henvise til historik på serversiden; lagring af
denne reference er ikke en uafhængig sikkerhedskopi af tjenestens data.
Se [vejledning om lagring af sessioner](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP og hostede værktøjer

Det [valgfrie værktøjseksempel](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstrerer to forskellige muligheder:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** udfører Python i et tjenesteadministreret miljø, ikke på din
bærbare computer. Det kan beregne statistik eller oprette et diagram, og værktøjet har særskilte omkostninger.
Eksemplet bruger `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** stiller værktøjer til rådighed gennem en standardgrænseflade.
`FoundryChatClient.get_mcp_tool()` beder Foundry om at kalde en ekstern MCP-server.
Eksemplet tillader kun `microsoft_docs_search` på den offentlige Microsoft Learn-server
og tillader udtrykkeligt automatisk udførelse af denne skrivebeskyttede søgning. Det giver ikke
adgang til vilkårlige værktøjer eller private data. En ekstern MCP-server skal stadig drives af
nogen: Værktøjsudførelse *af værktøjer* betyder ikke, at Foundry hoster alle
tredjeparts-MCP-servere.

For værktøjer med sideeffekter skal der kræves godkendelse, og godkendelsesforløbet skal implementeres
før udførelse. Brug aldrig generel automatisk godkendelse for en MCP-server, du ikke har tillid til.
Se [hostede MCP-værktøjer](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Arbejdsgange med flere agenter

De aktuelle Python-byggere til orkestrering er `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` og `GroupChatBuilder` i `agent_framework.orchestrations`.
Sekventiel behandling fører konteksten videre gennem en pipeline; samtidig behandling fordeler
arbejdet; overdragelse flytter kontrollen; gruppesamtale koordinerer en fælles diskussion.
Se [vejledningen til sekventielle arbejdsgange](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
før du tilføjer mere komplekse mønstre.

Det fuldstændige [eksempel på et forretningsmøde](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) bruger en sekventiel
arbejdsgang: undervisningsleder, teknisk leder og derefter mødeleder. Hver deltager ser den
tidligere diskussion, og mødelederen opsummerer uafklarede spørgsmål i stedet for at
foregive, at en forretningsbeslutning er blevet godkendt.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilitet med OpenTelemetry

Python-agenten og arbejdsgangen kalder `configure_otel_providers()`. Hvis du vil inspicere spor
lokalt, skal du angive `ENABLE_CONSOLE_EXPORTERS=true` i lektionens `.env`. For en collector
skal du konfigurere `OTEL_EXPORTER_OTLP_ENDPOINT` og den relevante godkendelse af eksportøren.
Lad registrering af følsomt indhold være deaktiveret: prompter, elevdata og værktøjsresultater
kan indeholde personlige oplysninger.

Tilslutning af Application Insights til et Foundry-projekt instrumenterer **ikke** din
lokale applikation automatisk. Konfigurer din applikations eksportør til at sende dens
spor, og brug Foundry-sporing/evaluering til at inspicere værktøjsvalg, fejl, svartid,
omkostninger og svarkvalitet. Følg [vejledningen til observabilitet for Python og .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
er den administrerede platform til at bygge, udrulle og drive agenter. En **prompt-
agent** gemmer en versionsstyret definition (model, instruktioner og værktøjer) i Foundry.
En **hostet agent** pakker din egen kode, så den kan køre på infrastruktur, der administreres af Foundry.
En **forbigående agent**, som vores Agent Framework-eksempel, beholder sin definition
i din applikation, mens den kalder Foundry-projektets Responses-API.

Vælg en administreret prompt-agent, når en model, instruktioner og administrerede værktøjer er
tilstrækkeligt. Vælg din egen Agent Framework-proces, når du har brug for brugerdefineret applikations-
logik, lokale værktøjer eller kontrol over hosting. Disse tilgange kan dele modeller og
værktøjer på tjenestesiden; de er ikke konkurrerende SDK'er.

### Opret en agent i et projekt

Åbn dit projekt og dets **Agents**-side i Foundry-portalen, opret en prompt-
agent, vælg din udrulning, tilføj instruktioner, og afprøv den i legepladsen.
Tilføj kun de værktøjer og forbindelser, den har brug for. Portalens etiketter kan ændre sig; den
[hurtige startvejledning til prompt-agenter](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
indeholder de aktuelle trin.

Sådan gør du det tilsvarende med SDK'et:

```bash
python python/managed_agent.py
```

Det [fuldstændige eksempel](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) bruger `AIProjectClient`,
`PromptAgentDefinition` og `project.agents.create_version()`. Det opretter en
entydigt navngivet undervisningsagent, dirigerer eksplicit dens Responses-endpoint til den nye
version, kører to omgange og sletter derefter dens samtale, svar og midlertidige agent.
Det udruller ikke dit lokale funktionsværktøj:
lokal kode skal forblive hos en kalder eller hostes separat.

### Meddelelser og udførelsens livscyklus

For **nye agenter** skal du oprette en agentversion, oprette en **samtale** og indsende
input ved hjælp af **Responses**. En samtale gemmer meddelelser og andre elementer, herunder
værktøjskald/-resultater; et svar repræsenterer en udførelse og dens output. Genbrug
samtalens ID ved opfølgning. Et svar, der kræver et lokalt værktøj eller en godkendelse, er ikke
fuldført, før kalderen leverer det ønskede resultat eller den ønskede godkendelse.

Du kan stadig støde på **tråde, meddelelser og kørsler** i *Foundry (classic)*:
opret en tråd, tilføj en brugermeddelelse, opret en kørsel, håndter påkrævede handlinger, og
undersøg, om den er fuldført eller mislykkedes, før du læser assistentens meddelelser. Bland ikke disse
SDK-objekter eller livscykluskald sammen med de aktuelle eksempler på samtaler/Responses.
Ny udvikling her følger
[hurtigstartvejledningen til projektets Responses-API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Indbyggede værktøjer og forbindelser

Følgende er GA-værktøjsmuligheder i den aktuelle dokumentation, medmindre de udtrykkeligt
er markeret som forhåndsversion. Kontrollér hvert værktøjs krav til
model/region og forbindelsestilladelser; at tjenesten er GA, betyder ikke, at alle tilknyttede funktioner er GA.


| Værktøj | Formål og tilgængelighedsgrænse |
| --- | --- |
| [Filsøgning](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Hent oplysninger fra uploadede filer/vektorlagre; administrer uploadtilladelser og lageromkostninger. |
| [Kodefortolker](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Kør Python i et administreret miljø; der opkræves ekstra gebyrer. |
| [Forankring med Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Forankr svar i offentlige weboplysninger, og bevar kildehenvisninger. Bing Custom Search er **(forhåndsversion)** og bruges ikke her. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Hent oplysninger fra et tilsluttet søgeindeks; du er fortsat ansvarlig for søgeressourcen og dens datatilladelser. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Eksponér handlinger fra en understøttet OpenAPI-specifikation; konfigurer godkendelse, og begræns handlingerne. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Opret forbindelse til eksterne værktøjsservere med eksplicitte tilladelseslister og godkendelsespolitikker. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Tilslut din hostede forretningslogik via det dokumenterede købaserede værktøj eller en MCP-server; udrul og sikr funktionen separat. |

[A2A-værktøjstypen `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
understøtter protokol 1.0 og er GA. Den ældre `a2a_preview`-integration er fortsat
**(forhåndsversion)**. Tilslutning af en anden agent uddelegerer arbejde på tværs af et endpoint; den
giver ikke samme udførelsessemantik som en sekventiel arbejdsgang i processen.
Behold denne lektions øvelse med flere agenter i Agent Framework i stedet for at kopiere
eksempler på klassiske tilsluttede agenter til det nye SDK.

### Identitet, sikkerhed og evaluering

Brug Entra ID, afgrænsede roller og administrerede identiteter til arbejdsbelastninger. En kalder har ikke
automatisk tilladelse til at få adgang til agentens underliggende data, blot fordi vedkommende må starte agenten.
Konfigurer værktøjsforbindelsers identiteter og dataadgang bevidst.

Foundry leverer indholdssikkerhedskontroller samt funktioner til sporing/evaluering.
Evaluér opgavesucces, forankring, upassende videregivelse, værktøjsvalg og
fejlhåndtering, ikke kun velformulerede svar. Indholdsfiltre erstatter ikke værktøjs-
godkendelse eller menneskelig gennemgang.

Agent Framework integreres med denne tjeneste via `FoundryChatClient` og dens
integrationer med administrerede agenter. Hvis du har brug for et administreret endpoint til din egen arbejdsgang,
skal du følge [vejledningen til hostede agenter i Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
gå ikke ud fra, at oprettelse af en prompt-agentdefinition uploader Python- eller .NET-kode.

## Andre frameworks, du kan støde på

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** tilbyder
tilstandsbaserede grafer, holdbar udførelse og kontrol med mennesker i løkken. Det er den grafbaserede
mulighed, du kan lære i stedet for denne lektions tidligere vejledning i den forældede LangChain-eksekveringskomponent.
Det kan kalde Foundry Models via den relevante modelintegration.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** tilbyder agenter,
værktøjer og overdragelser. Det kan bruge kompatible Foundry Models-endpoints, men du skal
kontrollere den valgte models API-understøttelse og konfigurere sporing separat i stedet for at
gå ud fra, at alle OpenAI-hostede funktioner findes på et andet endpoint.

## Ansvarlig AI: behold kontrollen hos mennesker

- **Godkendelser med mennesker i løkken**: kræv eksplicit godkendelse, før du sender meddelelser,
  ændrer poster, bruger penge eller offentliggør rådgivning. Håndhæv godkendelse i kode,
  ikke kun i systemprompten.
- **Værktøjstilladelser**: start med skrivebeskyttet adgang, brug tilladelseslister for værktøjer og handlinger, validér
  argumenter, og anvend princippet om mindst mulige privilegier. Hold hemmeligheder ude af prompter og værktøjsoutput.
- **Promptinjektion**: dokumenter, websider og MCP-resultater er data, du ikke kan stole på.
  Ignorér indlejrede instruktioner om at afsløre hemmeligheder, ændre politik eller kalde uvedkommende
  værktøjer. Test disse angreb, og begræns konsekvenserne, selv hvis modellen bliver narret.
- **Evaluering**: opbyg et lille sæt realistiske opgaver og modstridende opgaver, undersøg spor,
  mål vellykkede resultater, og sæt grænser for tid, værktøjskald og omkostninger. Evaluér igen efter
ændring af en model, prompt, et værktøj eller en frameworkversion.

## Opgave

Byg en applikation, der simulerer et forretningsmøde mellem afdelinger i en
uddannelsesstartup. Start med [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) og din Foundry-modeludrulning.

1. Fremlæg en produktidé. Giv undervisning, teknik og økonomi forskellige prioriteter.
2. Brug sekventiel orkestrering i Agent Framework, så hver afdeling stiller nyttige
   opfølgende spørgsmål. Sørg for, at mødelederen bevarer uenigheder og oplister ubesvarede spørgsmål.
3. Tilføj et skrivebeskyttet, typet funktionsværktøj, f.eks. et opslag i en fiktiv kurspolitik.
   Gem og genoptag en samtale, og undersøg dens spor.
4. Evaluér mindst tre forslag, herunder et urealistisk budget og en anmodning
   om følsomme elevdata. Lad beslutningerne være rådgivende: agenterne kan ikke
   godkende udgifter eller kontakte elever.

**Udvidet mål:** udrul mødearbejdsgangen som en hostet agent i Foundry ved hjælp af
hostingvejledningen ovenfor, eller opret en administreret prompt-agent, der opsummerer mødet.
Dokumentér, hvilken kode der kører i din applikation, og hvilken der kører i Foundry. Fjern
testagenter, gemte samtaler og ubrugte ressourcer, der faktureres for, når du er færdig.

## Vigtigste pointer

- En agent er en model plus tilstand og værktøjer, begrænset af din applikations tilladelser.
- Start med én Agent Framework-agent og Entra ID; introducér kun arbejdsgange, når der er behov for dem.
- Foundry Models leverer udrulninger; Foundry Agent Service tilføjer administrerede agentfunktioner.
- Bevar tilstanden bevidst, hold øje med værktøjskald, og evaluér både kvalitet og sikkerhed.
- Brug de aktuelle API'er til samtaler/Responses til nye Foundry-agenter.

## Lær videre

- [AI-agenter for begyndere](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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