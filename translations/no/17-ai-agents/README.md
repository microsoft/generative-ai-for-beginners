[![Video om leksjonen AI-agenter (spilt inn før denne oppdateringen fra desember 2026)](../../../translated_images/no/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Bygge AI-agenter

## Innledning

AI-agenter kombinerer en språkmodell med verktøy og samtaletilstand. I stedet for bare å
foreslå hva som bør gjøres, kan en agent velge et tilgjengelig verktøy, undersøke resultatet og
bestemme hva den skal gjøre videre. Du som utvikler bestemmer hvilke handlinger den kan utføre.

Denne leksjonen dekker tre komplementære byggeklosser på Microsofts plattform:

- **Microsoft Agent Framework**: skriv og orkestrer agenter i Python eller .NET.
- **Foundry Agent Service**: bruk en administrert tjeneste for agentdefinisjoner, samtaler og verktøy.
- **Microsoft Foundry Models**: finn og distribuer modellene agentene dine kaller.

Den opprinnelige videoen introduserer eldre rammeverk. Følg eksemplene nedenfor for
den gjeldende implementasjonen. Produkt- og pakkeinformasjon ble kontrollert **4. desember 2026**.

## Læringsmål

Etter denne leksjonen skal du kunne:

- Forklare **LLM + tilstand + verktøy** definisjonen av en agent.
- Bygge en Agent Framework-agent med et typet funksjonsverktøy og Microsoft Entra ID-autentisering.
- Bevare samtaletilstand og koordinere flere agenter.
- Velge mellom å kjøre ditt eget agentprogram og å bruke Foundry Agent Service.
- Evaluere agentatferd og beskytte verktøy med tillatelser og menneskelig godkjenning.

## Hva er AI-agenter?

**AI-agenter gjør det mulig for store språkmodeller (LLM-er) å utføre oppgaver ved å gi dem tilgang
til tilstand og verktøy.**

![En agent kombinerer en språkmodell, samtaletilstand og verktøy for å utføre handlinger basert på en brukers forespørsel.](../../../translated_images/no/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Stor språkmodell** – Modellen tolker en forespørsel og foreslår neste handling.
Standardvalget i kursmaterialet er `gpt-6-luna` (Azure-versjon `2026-09-22`), distribuert under
et navn du velger. Den publiserte avviklingsdatoen er **11. mars 2028**. En GA-merking fastslår
ikke tilgang i alle regioner, kompatibilitet med verktøy eller en garanti på seks måneder.
Følg [gjennomgangen av leverandørens livssyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
og valider deretter leksjonens agentverktøy og samtaletilstand i distribusjonen din.
Bruk Responses til resonnering med verktøy; funksjonskall i Chat Completions krever
`reasoning_effort="none"` for denne modellen.

**Tilstand** – Samtaleloggen, verktøyresultater og programdata gir kontekst
for neste tur. Tilstand er ikke det samme som modelltrening, og den
bevares ikke automatisk når en prosess startes på nytt.

**Verktøy** – Funksjoner, søketjenester, API-er eller andre agenter utfører bestemte oppgaver.
Modellen ber om et verktøykall; programmet eller tjenesten din utfører det.
Å gi en modell et verktøy gir den ikke tillatelse til å omgå programmets tilgangskontroller.

## Når bør du bruke agenter?

Agenter er nyttige når neste trinn avhenger av informasjon som oppdages under en oppgave.
En utdanningsassistent kan hente veiledning for et kurs, kontrollere forkunnskaper for en leksjon og
stille en elev et oppklarende spørsmål. En kundestøtteagent kan diagnostisere et problem og utarbeide
en sak som en person kan godkjenne.

Bruk vanlig kode til en fast beregning eller en forutsigbar sekvens. Bruk søk og ett
modellkall når du bare trenger et svar basert på dokumenter. Flere agenter
øker forsinkelse, kostnader og risiko for feil: start med én, og legg bare til flere når det er en tydelig grunn.

| Behovet ditt | Et godt utgangspunkt | Det du drifter |
| --- | --- | --- |
| Egendefinert Python/.NET-logikk, eksplisitte arbeidsflyter og lokale verktøy | Microsoft Agent Framework | Programmet ditt, drift, tilstandslagring og telemetri |
| Administrerte agentdefinisjoner, verktøy på tjenestesiden og samtaler | Foundry Agent Service | Agentkonfigurasjon, tilgang, evalueringer og tilkoblede ressurser; Foundry drifter agenttjenesten |
| Et eksisterende grafbasert program eller et annet økosystem | Andre rammeverk, for eksempel LangGraph | Programmet ditt og rammeverksintegrasjonene; Foundry kan fortsatt levere modeller |

Disse alternativene utelukker ikke hverandre. Agent Framework kan kalle Foundry Agent Service,
og Agent Framework-kode kan pakkes som en agent som driftes i Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
tilbyr en katalog med modeller fra Microsoft, OpenAI og andre leverandører. Se gjennom
modellkortet for lisens, livssyklus, støttede API-er, verktøykall, regioner og priser.
Ikke anta at det å bytte modellnavn bevarer agentens atferd.

### Distribuer en modell og autentiser

1. Følg [oppsettet for kursleverandøren](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   og [hurtigstarten for Foundry-ressurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   for å opprette en Foundry-ressurs og et prosjekt i Azure-abonnementet ditt.
2. I [Foundry-katalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   velger du `gpt-6-luna` versjon `2026-09-22` og distribuerer den med en tilgjengelig **Global Standard** distribusjon.
   Noter deg **distribusjonsnavnet**, ikke bare modell-ID-en fra katalogen.
3. Kopier **prosjektslutpunktet** fra prosjektets velkomstside,/oversiktssiden. Det ser slik ut:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Be administratoren om **Foundry User-** rollen (tidligere **Azure AI User**) på riktig Foundry-omfang
   for å kalle modeller og agenter. Oppretting av ressurser eller distribusjoner krever ytterligere
   tillatelser; se [forutsetningene for hurtigstarten](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installer [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   kjør `az login`, og velg det tiltenkte abonnementet med `az account set --subscription <subscription-id>`.
   Eksemplene bruker `AzureCliCredential` lokalt. I Azure bør du heller bruke en bevisst
   konfigurert administrert identitet enn en utviklers CLI-økt.

> [!IMPORTANT]
> Foundry er en enkel måte å utforske modeller på, **ikke et løfte om gratis inferens**.
> Kontroller kvalifisering for prøveversjoner, abonnementsfakturering, kostnader for modeller og verktøy samt kvoter før
> du kjører eksemplene. Sett et budsjett og fjern ressurser du ikke lenger trenger.

### Forstå distribusjonsalternativene

**Serverless API** betyr at Microsoft drifter inferensinfrastrukturen. Innenfor dette
alternativet **Standard** distribusjoner faktureres per token, mens **Provisioned** distribusjoner
reserverer gjennomstrømmingskapasitet. Valg av Global, Data Zone og geografisk område påvirker
hvor inferensen behandles. Provisioned-kapasitet er vanligvis unødvendig for denne øvelsen.
Administrert databehandling er et separat alternativ for modeller som trenger dedikert datakraft.
Se [sammenligningen av distribusjonstyper](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versjon `2025-11-18`, er GA og velger blant støttede underliggende
modeller. Den erstatter ikke kontroll av verktøykompatibilitet eller evaluering av resultater.
Bruk en bestemt distribusjon i denne leksjonen, slik at det blir enklere å tolke sammenligninger.

> [!NOTE]
> **Brukte du GitHub Models tidligere? Slik bytter du.** Tjenesten ble avviklet
> **30. juli 2026**, inkludert inferens-API-et. Opprett et Foundry-prosjekt, distribuer en
> modell, bytt ut endepunktet og erstatt det gamle modelltilgangstokenet med Entra ID-
> autentisering. Fjern den gamle modelltilgangshemmeligheten fra miljøet ditt.
> Se [den offisielle migreringsveiledningen](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Følgende er en migreringssammenligning, **ikke et kjørbart eldre eksempel**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Det fullstendige [eksempelet på modelltilgang](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) laster `.env`, autentiserer,
kaller den distribuerte modellen og lukker klientene. Prosjektslutpunkter og ressursslutpunkter
er forskjellige: Ikke gjett deg fram ved å legge til en prosjektbane i et ressurssluttpunkt.

**Alternativ med API-nøkkel:** eksisterende kursprøver som bruker en ressursens `/openai/v1/`
endepunkt kan sende en nøkkel fra `AZURE_INFERENCE_CREDENTIAL` til OpenAI-klienten.
Dette er ikke standardvalget her. Ikke send en nøkkel som en Entra-legitimasjon, eller anta at en
ressursnøkkel gir tilgang til prosjektets API-er for agentadministrasjon.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
er Microsofts åpen kildekode-rammeverk for agenter og arbeidsflyter med flere agenter i Python og
.NET. Det er det anbefalte Microsoft-utgangspunktet med kode først for denne leksjonen.
Rammeverket kjører i programmet ditt; valg av det betyr ikke automatisk at koden din driftes
eller at tilstanden din lagres.

### Sett opp denne leksjonen

Bruk **Python 3.14.11** for et nytt miljø; **Python 3.12** er minimumskravet i kurset.
Hold de låste Agent Framework-pakkene for denne leksjonen i et eget virtuelt
miljø, i stedet for å blande dem med avhengighetene i rotmappen for kurset.

Fra `17-ai-agents`, opprett og aktiver et virtuelt miljø ved hjelp av
[instruksjonene for lokalt oppsett](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), og kjør deretter:

```bash
python -m pip install -r python/requirements.txt
```

Kopier [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) til `.env` **i leksjonsmappen**, og angi deretter
`FOUNDRY_PROJECT_ENDPOINT` og `FOUNDRY_MODEL` til prosjektets endepunkt og distribusjonsnavn
. Ingen API-nøkkel for modellen er nødvendig. Python-skriptene laster akkurat denne filen uten
å overstyre eksisterende miljøvariabler.

Eksemplene låser `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` og
`python-dotenv==1.2.4`. Kontroller
[PyPI-pakken](https://pypi.org/project/agent-framework-foundry/1.16.2/)
og [oppstrømslageret](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
før du oppgraderer: pakkeversjonene er ikke alle identiske.

### Én agent med et typet funksjonsverktøy

Kjør det fullstendige [Python-eksempelet](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funksjonen `get_course_policy(topic: str) -> str` returnerer en liten, tydelig merket
fiktiv utdanningspolicy. Dekoratoren `@tool` , parameterannotasjonen og dokumentasjonsstrengen
beskriver verktøyet for modellen. `FoundryChatClient` kobler til prosjektet ditt ved hjelp av
`AzureCliCredential`; `Agent` håndterer løkken for verktøykall.

Dette er et skrivebeskyttet verktøy med fast innhold, ikke en aktiv tjeneste for skolepolicyer.
I et ekte program må du validere argumentene til verktøyet og håndheve den påloggede brukerens
tillatelser i selve verktøyet, uavhengig av modellens instruksjoner.

For det tilsvarende .NET-eksempelet installerer du **.NET 8 SDK eller nyere**, og kjører deretter
`17-ai-agents`:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) bruker `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` og `DefaultAzureCredential`, og laster inn den samme leksjonen `.env`.
Prosjektfilen [låser](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) versjonene `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 og `dotenv.net` 4.2.0.
NuGet-pakken [NuGet-pakken](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
tar med de grunnleggende avhengighetene for Agent Framework.

### Tråder, økter og lagring

I eldre veiledninger kalles en samtalebeholder en *tråd*. I det gjeldende Agent
Framework-API-et er den en **AgentSession**. Gjenbruk en økt på tvers av turer; ellers kan
oppfølgingsspørsmål mangle kontekst.

Python-eksempelet oppretter en økt med `agent.create_session()`, kjører to turer,
serialiserer den med `session.to_dict()` og gjenoppretter den med `AgentSession.from_dict()`.
Kjør det på nytt for å fortsette den lagrede økten. Det tilsvarende .NET-eksempelet oppretter en økt med
`CreateSessionAsync()`, serialiserer den med `SerializeSessionAsync()` og gjenoppretter den med
`DeserializeSessionAsync()`.

Eksemplene lagrer tilstand i leksjonens ignorerte `.state` mappe. Dette er en
praktisk løsning for undervisning, **ikke et lagringsdesign for flere brukere**. Beskytt og krypter
produksjonslagringen, sett grenser for oppbevaring, og kontroller eierskapet til brukerens/leietaker før du
fortsetter en samtale. En lokal økt kan vise til historikk på serversiden; å lagre
denne referansen er ikke en uavhengig sikkerhetskopi av tjenestens data.
Se [veiledningen for lagring av økter](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP og vertsdriftede verktøy

Det [valgfrie verktøyeksempelet](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) viser to ulike alternativer:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** kjører Python i et miljø som driftes av tjenesten, ikke på
den bærbare PC-en din. Verktøyet kan beregne statistikk eller lage et diagram, og har separate verktøykostnader.
Eksempelet bruker `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** gjør verktøy tilgjengelige gjennom et standardgrensesnitt.
`FoundryChatClient.get_mcp_tool()` ber Foundry om å kalle en ekstern MCP-server.
Eksempelet tillater bare `microsoft_docs_search` på den offentlige Microsoft Learn-serveren
og tillater uttrykkelig automatisk kjøring av dette skrivebeskyttede søket. Det
gir ikke tilgang til vilkårlige verktøy eller private data. En ekstern MCP-server må fortsatt
driftes av noen: vertsdriftet *verktøykjøring* betyr ikke at Foundry drifter alle
tredjeparts MCP-servere.

For verktøy med sideeffekter må du kreve godkjenning og implementere godkjenningsrunden
før kjøring. Bruk aldri generell automatisk godkjenning for en MCP-server du ikke stoler på.
Se [vertsdriftede MCP-verktøy](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Arbeidsflyter med flere agenter

De gjeldende Python-byggerne for orkestrering er `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` og `GroupChatBuilder` i `agent_framework.orchestrations`.
Sekvensiell behandling sender kontekst videre gjennom en pipeline; samtidig behandling fordeler
av arbeid; overlevering overfører kontrollen; gruppechat koordinerer en felles diskusjon.
Se [veiledningen for sekvensielle arbeidsflyter](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
før du legger til mer komplekse mønstre.

Det fullstendige [eksempelet på et forretningsmøte](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) bruker en sekvensiell
arbeidsflyt: undervisningsansvarlig, teknisk ansvarlig og deretter møteleder. Hver deltaker ser
den tidligere diskusjonen, og møtelederen oppsummerer ubesvarte spørsmål i stedet for å
late som om en forretningsbeslutning er godkjent.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry-observabilitet

Python-agenten og arbeidsflyten kaller `configure_otel_providers()`. Hvis du vil undersøke spor
lokalt, angir du `ENABLE_CONSOLE_EXPORTERS=true` i leksjonen `.env`. For en collector,
konfigurer `OTEL_EXPORTER_OTLP_ENDPOINT` og den aktuelle eksportørens autentisering.
La innsamling av sensitivt innhold være deaktivert: ledetekster, elevdata og verktøyresultater
kan inneholde personopplysninger.

Å koble Application Insights til et Foundry-prosjekt **ikke** instrumenterer din
lokale applikasjon automatisk. Konfigurer applikasjonens eksportør til å sende
sporene sine, og bruk Foundry-sporing/evaluering til å undersøke verktøyvalg, feil, ventetid,
kostnader og svarkvalitet. Følg [veiledningen for observabilitet i Python og .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
er den administrerte plattformen for å bygge, distribuere og drifte agenter. En **prompt
agent** lagrer en versjonert definisjon av (modell, instruksjoner og verktøy) i Foundry.
En **vertet agent** pakker din egen kode for kjøring på infrastruktur som administreres av Foundry.
En **flyktig agent**, som eksempelet vårt med Agent Framework, beholder definisjonen sin
i applikasjonen din mens den kaller Responses-API-et for Foundry-prosjektet.

Velg en administrert promptagent når en modell, instruksjoner og administrerte verktøy er
tilstrekkelig. Velg din egen Agent Framework-prosess når du trenger tilpasset applikasjons
logikk, lokale verktøy eller kontroll over vertsmiljøet. Disse alternativene kan dele modeller og
verktøy på tjenestesiden; de er ikke konkurrerende SDK-er.

### Opprett en agent i et prosjekt

Åpne prosjektet ditt i Foundry-portalen, og gå til siden **Agenter** opprett en prompt
agent, velg distribusjonen din, legg til instruksjoner og prøv den i lekeplassen.
Legg bare til verktøyene og tilkoblingene den trenger. Portaletiketter kan endres;
[hurtigstartveiledningen for promptagenter](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
inneholder de gjeldende trinnene.

Tilsvarende med SDK-et:

```bash
python python/managed_agent.py
```

Det [fullstendige eksempelet](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) bruker `AIProjectClient`,
`PromptAgentDefinition` og `project.agents.create_version()`. Det oppretter en
undervisningsagent med et unikt navn, ruter uttrykkelig Responses-endepunktet til den nye
versjonen, kjører to turer og sletter samtalen, svarene og den midlertidige agenten
etterpå. Det distribuerer ikke den lokale funksjonsverktøyet ditt:
lokal kode må forbli hos en kallende komponent eller vertes separat.

### Meldinger og kjøringslivssyklusen

For **nye agenter**, oppretter du en agentversjon, oppretter en **samtale**, og sender inn
inndata med **Responses**. En samtale lagrer meldinger og andre elementer, inkludert
verktøykall/resultater; et svar representerer en kjøring og resultatet av den. Gjenbruk
samtale-ID-en for en oppfølging. Et svar som krever et lokalt verktøy eller godkjenning, er ikke
fullført før den kallende komponenten har oppgitt det forespurte resultatet eller godkjenningen.

Du kan fortsatt støte på **tråder, meldinger og kjøringer** i *Foundry (classic)*:
oppretter du en tråd, legger til en brukermelding, oppretter en kjøring, håndterer påkrevde handlinger og
kontrollerer fullføringen/og eventuelle feil før du leser assistentmeldingene. Ikke bland disse
SDK-objektene eller livssykluskallene med de gjeldende eksemplene på/samtaler og Responses.
Ny utvikling her følger
[hurtigstartveiledningen for Responses-API-et i prosjektet](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Innebygde verktøy og tilkoblinger

Følgende verktøyalternativer er GA i den gjeldende dokumentasjonen, unntatt der de uttrykkelig er
merket som forhåndsversjon. Kontroller hvert
verktøys krav til modell og/region samt tilkoblingstillatelser; at tjenesten er GA
betyr ikke at alle tilhørende funksjoner er GA.

| Verktøy | Formål og tilgjengelighetsbegrensninger |
| --- | --- |
| [Filsøk](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Hent informasjon fra opplastede filer/og vektorlagre; administrer opplastingstillatelser og lagringskostnader. |
| [Kodefortolker](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Kjør Python i et administrert miljø; ekstra kostnader påløper. |
| [Forankring med Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Forankre svar i offentlig nettinformasjon og behold kildehenvisningene. Bing Custom Search er **(en forhåndsversjon)** og brukes ikke her. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Hent informasjon fra en tilkoblet søkeindeks; du er fortsatt ansvarlig for søke-ressursen og datatilgangstillatelsene. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Eksponer operasjoner fra en støttet OpenAPI-spesifikasjon; konfigurer autentisering og begrens operasjonene. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Koble til eksterne verktøyservere med uttrykkelige tillatelseslister og godkjenningsregler. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Koble til den driftede forretningslogikken din via det dokumenterte købaserte verktøyet eller en MCP-server; distribuer og sikre funksjonen separat. |

[Verktøytypen A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
støtter protokoll 1.0 og er GA. Den eldre `a2a_preview` integrasjonen er fortsatt
**(en forhåndsversjon)**. Når du kobler til en annen agent, delegeres arbeid på tvers av et endepunkt; dette
gir ikke samme kjøringssemantikk som en sekvensiell arbeidsflyt i samme prosess.
Bruk Agent Framework til fleragentøvelsen i denne leksjonen i stedet for å kopiere
eksempler med klassiske tilkoblede agenter til det nye SDK-et.

### Identitet, sikkerhet og evaluering

Bruk Entra ID, avgrensede roller og administrerte identiteter for arbeidsbelastninger. At en kallende komponent har rett til å
kalle en agent, gir ikke automatisk tilgang til dataene den bruker nedstrøms.
Konfigurer identitetene for verktøytilkoblinger og datatilgang med omtanke.

Foundry tilbyr innholdssikkerhetskontroller og sporing/samt evalueringsfunksjoner.
Evaluer oppgavesuksess, forankring, upassende avsløring, verktøyvalg og
gjenoppretting etter feil, ikke bare velformulerte svar. Innholdsfiltre erstatter ikke
verktøytillatelser eller menneskelig gjennomgang.

Agent Framework integreres med denne tjenesten via `FoundryChatClient` og integrasjonene for
administrerte agenter. Hvis du trenger et administrert endepunkt for din egen arbeidsflyt,
følger du [veiledningen for Foundry-vertede agenter](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
og antar ikke at oppretting av en promptagentdefinisjon laster opp Python- eller .NET-kode.

## Andre rammeverk du kan møte

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** tilbyr
tilstandsstyrte grafer, varig kjøring og menneskelig kontroll underveis. Det er det grafbaserte
alternativet du kan lære i stedet for den tidligere veiledningen i denne leksjonen om den utdaterte LangChain-kjøreren.
Det kan kalle Foundry Models gjennom den aktuelle modellintegrasjonen.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** tilbyr agenter,
verktøy og overleveringer. Det kan bruke kompatible Foundry Models-endepunkter, men du må
kontrollere API-støtten for den valgte modellen og konfigurere sporing separat, i stedet for å
anta at alle funksjoner som finnes hos OpenAI, også finnes på et annet endepunkt.

## Ansvarlig KI: behold menneskelig kontroll

- **Godkjenning med menneskelig kontroll**: krever uttrykkelig godkjenning før meldinger sendes,
  oppføringer endres, penger brukes eller råd publiseres. Håndhev godkjenningen i kode,
  ikke bare i systemprompten.
- **Verktøytillatelser**: begynn med skrivebeskyttet tilgang, bruk tillatelseslister for verktøy og operasjoner, valider
  argumenter og bruk minste privilegium. Hold hemmeligheter utenfor ledetekster og verktøyresultater.
- **Promptinjeksjon**: dokumenter, nettsider og MCP-resultater er data du ikke kan stole på.
  Ignorer innebygde instruksjoner om å avsløre hemmeligheter, endre retningslinjer eller kalle uvedkommende
  verktøy. Test disse angrepene og begrens skadeomfanget selv om modellen lar seg lure.
- **Evaluering**: bygg et lite sett med realistiske oppgaver og angrepsoppgaver, undersøk sporene,
  mål vellykkede resultater og sett grenser for tid,/verktøykall og/kostnader. Evaluer på nytt etter
  at du har endret en modell, ledetekst, et verktøy eller en rammeverksversjon.

## Oppgave

Bygg en applikasjon som simulerer et forretningsmøte mellom avdelinger i en
utdanningsoppstartsbedrift. Begynn med [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) og Foundry-modellens distribusjon.

1. Presenter en produktidé. Gi undervisning, teknikk og økonomi ulike prioriteringer.
2. Bruk sekvensiell orkestrering i Agent Framework, slik at hver avdeling stiller nyttige
   oppfølgingsspørsmål. Be møtelederen bevare uenighetene og føre opp ubesvarte spørsmål.
3. Legg til et skrivebeskyttet, typet funksjonsverktøy, for eksempel et oppslag i en fiktiv kurspolicy.
   Lagre og gjenoppta en samtale, og undersøk sporet.
4. Evaluer minst tre forslag, inkludert et urealistisk budsjett og en forespørsel
   som omhandler sensitive elevdata. La beslutningene være rådgivende: agentene kan ikke
   godkjenne pengebruk eller kontakte elever.

**Utfordring:** distribuer møtearbeidsflyten som en Foundry-vertet agent ved hjelp av
vertsveiledningen ovenfor, eller opprett en administrert promptagent som oppsummerer møtet.
Dokumenter hvilken kode som kjører i applikasjonen din, og hvilken som kjører i Foundry. Fjern
testagenter, lagrede samtaler og ubrukte ressurser som faktureres når du er ferdig.

## Viktig å huske

- En agent er en modell pluss tilstand og verktøy, begrenset av tillatelsene til applikasjonen din.
- Begynn med én Agent Framework-agent og Entra ID; innfør arbeidsflyter bare når det trengs.
- Foundry Models leverer distribusjoner; Foundry Agent Service legger til administrerte agentfunksjoner.
- Lagre tilstand med omtanke, observer verktøykall og evaluer både kvalitet og sikkerhet.
- Foretrekk gjeldende API-er for/samtaler og Responses for nye Foundry-agenter.

## Fortsett læringen

- [KI-agenter for nybegynnere](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentasjon for Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentasjon for Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Dokumentasjon for Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->