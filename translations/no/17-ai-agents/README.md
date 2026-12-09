[![Video om leksjonen om AI-agenter (spilt inn før denne oppdateringen i desember 2026)](../../../translated_images/no/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Bygging av AI-agenter

## Innledning

AI-agenter kombinerer en språkmodell med verktøy og samtaletilstand. I stedet for bare å
foreslå hva som bør gjøres, kan en agent velge et tilgjengelig verktøy, undersøke resultatet og
avgjøre hva den skal gjøre videre. Du som utvikler bestemmer hvilke handlinger den kan utføre.

Denne leksjonen dekker tre komplementære byggeklosser på Microsoft-plattformen:

- **Microsoft Agent Framework**: skriv og orkestrer agenter i Python eller .NET.
- **Foundry Agent Service**: bruk en administrert tjeneste for agentdefinisjoner, samtaler og verktøy.
- **Microsoft Foundry Models**: finn og distribuer modellene agentene dine bruker.

Den opprinnelige videoen introduserer tidligere rammeverk. Følg eksemplene nedenfor for
den gjeldende implementasjonen. Produkt- og pakkeinformasjonen ble kontrollert **4. desember 2026**.

## Læringsmål

Etter denne leksjonen skal du kunne:

- Forklare **LLM + tilstand + verktøy** som definisjon av en agent.
- Bygge en Agent Framework-agent med et typet funksjonsverktøy og Microsoft Entra ID-autentisering.
- Bevare samtaletilstand og koordinere flere agenter.
- Velge mellom å kjøre ditt eget agentprogram og å bruke Foundry Agent Service.
- Evaluere agentatferd og beskytte verktøy med tillatelser og godkjenning fra mennesker.

## Hva er AI-agenter?

**AI-agenter gjør det mulig for store språkmodeller (LLM-er) å utføre oppgaver ved å gi dem tilgang
til tilstand og verktøy.**

![En agent kombinerer en språkmodell, samtaletilstand og verktøy for å utføre handlinger ut fra en brukers forespørsel.](../../../translated_images/no/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Stor språkmodell** – Modellen tolker en forespørsel og foreslår neste handling.
Eksempler i Foundry-katalogen inkluderer `gpt-5-mini` (versjon `2025-08-07`),
`gpt-5.4-mini` (versjon `2026-03-17`) og `Llama-3.3-70B-Instruct`. Disse er
generelt tilgjengelige (GA) i den kontrollerte
[tabellen over modellens livssyklus](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA betyr ikke at modellen er tilgjengelig i alle regioner eller kompatibel med alle verktøy. Denne leksjonen
bruker standardmodellen for kurset, `gpt-5-mini`, distribuert med et navn du velger.

**Tilstand** – Samtaleloggen, resultatene fra verktøy og programdata gir kontekst
for neste tur. Tilstand er ikke det samme som modelltrening, og den
overlever ikke automatisk en omstart av prosessen.

**Verktøy** – Funksjoner, søketjenester, API-er eller andre agenter utfører bestemte oppgaver.
Modellen ber om et verktøykall; programmet eller tjenesten din utfører det.
Når en modell får et verktøy, får den ikke tillatelse til å omgå tilgangskontrollene i programmet ditt.

## Når bør du bruke agenter?

Agenter er nyttige når neste trinn avhenger av informasjon som blir funnet underveis i en oppgave.
En læringsassistent kan hente veiledning for et kurs, sjekke forkunnskaper for en leksjon og
stille den lærende et oppklarende spørsmål. En kundestøtteagent kan diagnostisere et problem og utarbeide
en sak som en person kan godkjenne.

Bruk vanlig kode til en fast beregning eller en forutsigbar sekvens. Bruk søk og ett
enkelt modellkall når du bare trenger et svar basert på dokumenter. Flere agenter
øker forsinkelse, kostnader og mulige feilkilder: start med én, og legg bare til flere når det er en tydelig grunn.

| Behovet ditt | Et godt utgangspunkt | Det du drifter |
| --- | --- | --- |
| Tilpasset Python//.NET-logikk, eksplisitte arbeidsflyter og lokale verktøy | Microsoft Agent Framework | Programmet, vertsmiljøet, tilstandslagringen og telemetrien din |
| Administrerte agentdefinisjoner, verktøy på tjenestesiden og samtaler | Foundry Agent Service | Agentkonfigurasjon, tilgang, evalueringer og tilkoblede ressurser; Foundry drifter agenttjenesten |
| Et eksisterende grafbasert program eller et annet økosystem | Andre rammeverk, for eksempel LangGraph | Programmet og rammeverksintegrasjonene dine; Foundry kan fortsatt levere modeller |

Disse alternativene utelukker ikke hverandre. Agent Framework kan kalle Foundry Agent Service,
og Agent Framework-kode kan pakkes som en agent som driftes i Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
tilbyr en katalog med modeller fra Microsoft, OpenAI og andre leverandører. Undersøk
modellens side for lisens, livssyklus, støttede API-er, verktøykall, regioner og priser.
Ikke anta at agentatferden forblir den samme hvis du bytter modellnavn.

### Distribuer en modell og autentiser

1. Følg [oppsettet for kursleverandøren](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   og [hurtigstartveiledningen for Foundry-ressurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   for å opprette en Foundry-ressurs og et prosjekt i Azure-abonnementet ditt.
2. I [Foundry-katalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   velger du `gpt-5-mini` og distribuerer den med en tilgjengelig **Global Standard** distribusjon.
   Noter deg **distribusjonsnavnet**, og ikke bare modell-ID-en fra katalogen.
3. Kopier **prosjektendepunktet** fra velkomstsiden for prosjektet. Det ser slik ut:/fra prosjektets oversiktsside. Det ser slik ut:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Be administratoren din om rollen **Foundry User** rollen (tidligere kalt **Azure AI User**) på riktig Foundry-omfang
   for å kalle modeller og agenter. Oppretting av ressurser eller distribusjoner krever ytterligere
   tillatelser; se [forutsetningene i hurtigstartveiledningen](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installer [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   kjør `az login`, og velg det riktige abonnementet med `az account set --subscription <subscription-id>`.
   Eksemplene bruker `AzureCliCredential` lokalt. I Azure bør du heller bruke en bevisst
   konfigurert administrert identitet enn en utviklers CLI-økt.

> [!IMPORTANT]
> Foundry gjør det enkelt å utforske modeller, **men garanterer ikke gratis inferens**.
> Kontroller kvalifisering for prøveversjon, fakturering av abonnementet, kostnader for modeller og verktøy samt kvoter før
> du kjører eksemplene. Sett et budsjett, og fjern ressurser du ikke lenger trenger.

### Forstå distribusjonsalternativene

**Serverless API** betyr at Microsoft drifter infrastrukturen for inferens. Innenfor dette
alternativet **Standard** distribusjoner faktureres per token, mens **Provisioned** distribusjoner
reserverer kapasitet for gjennomstrømming. Globale valg, Data Zone-valg og geografibaserte valg påvirker
hvor inferensen behandles. Provisioned-kapasitet er vanligvis unødvendig for denne øvelsen.
Administrert databehandling er et eget alternativ for modeller som trenger dedikert databehandlingskapasitet.
Se [sammenligningen av distribusjonstyper](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versjon `2025-11-18`, er GA og velger mellom støttede underliggende
modeller. Den erstatter ikke kontroll av verktøykompatibilitet eller evaluering av resultater.
Bruk en bestemt distribusjon i denne leksjonen, så blir det enklere å tolke sammenligninger.

> [!NOTE]
> **Brukte du GitHub Models tidligere? Slik bytter du.** Tjenesten ble avviklet
> **30. juli 2026**, inkludert inferens-API-et. Opprett et Foundry-prosjekt, distribuer en
> modell, bytt endepunkt og erstatt det gamle tilgangstokenet for modellen med Entra ID-autentisering.
> Fjern den gamle tilgangshemmeligheten for modellen fra miljøet ditt.
> Se [den offisielle migreringsveiledningen](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Det følgende er en sammenligning av migreringsmåter, **ikke et kjørbart eksempel på den gamle løsningen**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Det fullstendige [eksempelet på modelltilgang](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) laster `.env`, autentiserer,
kaller den distribuerte modellen og lukker klientene. Prosjektendepunkter og ressursendepunkter
er forskjellige: Ikke legg til en prosjektbane på et ressursendepunkt på måfå.

**Alternativ med API-nøkkel:** eksisterende kurseksempler som bruker ressursens `/openai/v1/`
endepunkt, kan sende en nøkkel fra `AZURE_INFERENCE_CREDENTIAL` til OpenAI-klienten.
Dette er ikke standardvalget her. Ikke bruk en nøkkel som Entra-legitimasjon, og ikke anta at en
ressursnøkkel gir tilgang til prosjektets API-er for agentadministrasjon.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
er Microsofts rammeverk med åpen kildekode for agenter og arbeidsflyter med flere agenter i Python og
.NET. Det er Microsofts anbefalte kodebaserte utgangspunkt for denne leksjonen.
Rammeverket kjører i programmet ditt; valg av rammeverk betyr ikke automatisk at
koden driftes eller at tilstanden lagres.

### Sett opp denne leksjonen

Bruk **Python 3.11+**. Selv om noen Foundry-SDK-er støtter Python 3.10,
krever de gjeldende Agent Framework-pakkene versjon 3.11 eller nyere. Disse avhengighetene
gjelder bare denne leksjonen og endrer ikke Python-kravene for resten av kurset.

Fra `17-ai-agents`, opprett og aktiver et virtuelt miljø ved hjelp av
[instruksjonene for lokalt oppsett](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), og kjør deretter:

```bash
python -m pip install -r python/requirements.txt
```

Kopier [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) til `.env` **i denne leksjonsmappen**, og angi deretter
`FOUNDRY_PROJECT_ENDPOINT` og `FOUNDRY_MODEL` til prosjektendepunktet og distribusjonsnavnet
ditt. Du trenger ingen API-nøkkel for modellen. Python-skriptene leser akkurat denne filen uten
å overskrive eksisterende miljøvariabler.

Eksemplene låser versjonene for `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` og
`python-dotenv==1.2.4`. Sjekk
[PyPI-pakken](https://pypi.org/project/agent-framework-foundry/1.16.2/)
og [det tilhørende oppstrømslageret](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
før du oppgraderer: Pakkeversjonene er ikke alle like.

### Én agent med et typet funksjonsverktøy

Kjør det fullstendige [Python-eksempelet](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funksjonen `get_course_policy(topic: str) -> str` returnerer en kort, tydelig merket
fiktiv retningslinje for opplæring. Dekoratoren, `@tool` parameterannotasjonen og dokumentasjonsstrengen
beskriver verktøyet for modellen. `FoundryChatClient` kobler til prosjektet ditt ved hjelp av
`AzureCliCredential`; `Agent` håndterer løkken for verktøykall.

Dette er et skrivebeskyttet verktøy med fast innhold, ikke en tjeneste for gjeldende skoleregler.
I et virkelig program må du validere argumentene til verktøyet og håndheve tillatelsene til den
innloggede brukeren i selve verktøyet, uavhengig av instruksjonene fra modellen.

For det tilsvarende .NET-eksempelet installerer du **.NET 8 SDK eller nyere**, og kjører deretter fra
`17-ai-agents`:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) bruker `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` og `DefaultAzureCredential`, og laster inn den samme leksjonen `.env`.
Prosjektfilen [prosjektfilen](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) låser versjonen til `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 og `dotenv.net` 4.2.0.
NuGet-pakken [NuGet-pakken](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
tar med avhengighetene til Agent Framework-kjernen.

### Tråder, økter og varig lagring

I eldre opplæringsmateriell kalles en samtalebeholder en *tråd*. I det gjeldende Agent Framework-API-et
er den en **AgentSession**. Gjenbruk en økt på tvers av turer; ellers kan
oppfølgingsspørsmål mangle kontekst.

Python-eksempelet oppretter en økt med `agent.create_session()`, kjører to turer,
serialiserer den med `session.to_dict()` og gjenoppretter den med `AgentSession.from_dict()`.
Kjør programmet igjen for å fortsette den lagrede økten. Det tilsvarende .NET-eksempelet oppretter en økt med
`CreateSessionAsync()`, serialiserer den med `SerializeSessionAsync()` og gjenoppretter den med
`DeserializeSessionAsync()`.

Eksemplene lagrer tilstanden i leksjonens ignorerte `.state` mappe. Dette er en
pedagogisk forenkling, **ikke en løsning for varig lagring for flere brukere**. Beskytt og krypter
produksjonslagringen, angi grenser for oppbevaring, og kontroller eierskapet til brukerens/leietaker før du
gjenopptar en samtale. En lokal økt kan vise til historikk på tjenestesiden; å lagre
denne referansen er ikke en uavhengig sikkerhetskopi av tjenestedataene.
Se [veiledningen for lagring av økter](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP og driftede verktøy

Det [valgfrie verktøyeksempelet](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) viser to ulike alternativer:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** kjører Python i et miljø som driftes av tjenesten, ikke på
den bærbare datamaskinen din. Det kan beregne statistikk eller lage et diagram, og medfører egne verktøykostnader.
Eksempelet bruker `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** gjør verktøy tilgjengelige gjennom et standardgrensesnitt.
`FoundryChatClient.get_mcp_tool()` ber Foundry om å kalle en ekstern MCP-server.
Eksempelet tillater bare `microsoft_docs_search` på den offentlige Microsoft Learn-serveren
og tillater uttrykkelig automatisk kjøring av dette skrivebeskyttede søket. Det
gir ikke tilgang til vilkårlige verktøy eller private data. En ekstern MCP-server må fortsatt
driftes av noen: Driftet *verktøykjøring* betyr ikke at Foundry drifter alle
MCP-servere fra tredjeparter.

Krev godkjenning for verktøy med bivirkninger, og implementer godkjenningsflyten
før kjøring. Ikke bruk generell automatisk godkjenning for en MCP-server du ikke stoler på.
Se [driftede MCP-verktøy](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Arbeidsflyter med flere agenter

De gjeldende byggerne for orkestrering i Python er `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` og `GroupChatBuilder` i `agent_framework.orchestrations`.
Sekvensiell behandling fører konteksten videre gjennom en arbeidsflyt; parallell behandling fordeler arbeidet
utover flere oppgaver; overlevering overfører kontrollen; gruppechat koordinerer en felles diskusjon.
Se [veiledningen for sekvensielle arbeidsflyter](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
før du legger til mer komplekse mønstre.

Det komplette [eksempelet på et forretningsmøte](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) bruker en sekvensiell
arbeidsflyt: faglig leder, teknisk leder og deretter møteleder. Hver deltaker ser den
tidligere diskusjonen, og møtelederen oppsummerer ubesvarte spørsmål i stedet for å
late som om en forretningsbeslutning er godkjent.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observerbarhet med OpenTelemetry

Python-agenten og arbeidsflyten kaller `configure_otel_providers()`. Hvis du vil undersøke spor
lokalt, angir du `ENABLE_CONSOLE_EXPORTERS=true` i leksjonens `.env`. For en samler
konfigurerer du `OTEL_EXPORTER_OTLP_ENDPOINT` og riktig autentisering for eksportøren.
La innsamling av sensitivt innhold være deaktivert: ledetekster, elevdata og verktøyresultater
kan inneholde personopplysninger.

Tilkobling av Application Insights til et Foundry-prosjekt instrumenterer **ikke** det
lokale programmet automatisk. Konfigurer eksportøren i programmet til å sende sporene
det genererer, og bruk Foundry-sporing/evaluering til å undersøke verktøyvalg, feil, ventetid,
kostnader og svarkvalitet. Følg [veiledningen for observerbarhet i Python og .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
er den administrerte plattformen for å bygge, distribuere og drifte agenter. En **prompt-
agent** lagrer en versjonsstyrt definisjon (modell, instruksjoner og verktøy) i Foundry.
En **vertsbasert agent** pakker din egen kode for kjøring på infrastruktur som administreres av Foundry.
En **flyktig agent**, slik som Agent Framework-eksempelet vårt, beholder definisjonen
i programmet ditt samtidig som den kaller Responses API-et for Foundry-prosjektet.

Velg en administrert prompt-agent når en modell, instruksjoner og administrerte verktøy er
tilstrekkelig. Velg din egen Agent Framework-prosess når du trenger tilpasset programlogikk,
lokale verktøy eller kontroll over driften. Disse alternativene kan bruke de samme modellene og
verktøyene på tjenestesiden; de er ikke konkurrerende SDK-er.

### Opprett en agent i et prosjekt

Åpne prosjektet ditt og **Agents**-siden i Foundry-portalen, opprett en prompt-
agent, velg distribusjonen din, legg til instruksjoner og prøv den i lekeplassen.
Legg bare til verktøyene og tilkoblingene den trenger. Etikettene i portalen kan endres; den
[hurtigstartveiledningen for prompt-agenter](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
inneholder de gjeldende trinnene.

Tilsvarende SDK-kode:

```bash
python python/managed_agent.py
```

Det [komplette eksempelet](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) bruker `AIProjectClient`,
`PromptAgentDefinition` og `project.agents.create_version()`. Det oppretter en
unikt navngitt undervisningsagent, ruter eksplisitt Responses-endepunktet til den nye
versjonen, kjører to runder og sletter samtalen, svarene og den midlertidige agenten
etterpå. Det distribuerer ikke det lokale funksjonsverktøyet ditt:
lokal kode må forbli hos en kallende part eller være driftet separat.

### Meldinger og livssyklusen for kjøring

For **nye agenter** oppretter du en agentversjon, oppretter en **samtale** og sender inn
inndata med **Responses**. En samtale lagrer meldinger og andre elementer, inkludert
verktøykall/-resultater; et svar representerer en kjøring og resultatet av den. Bruk samme
samtale-ID for oppfølging. Et svar som trenger et lokalt verktøy eller godkjenning, er ikke
fullført før den kallende parten oppgir det etterspurte resultatet eller godkjenningen.

Du kan fortsatt støte på **tråder, meldinger og kjøringer** i *Foundry (classic)*:
opprett en tråd, legg til en brukermelding, opprett en kjøring, håndter nødvendige handlinger og
kontroller om den er fullført eller mislyktes før du leser assistentmeldingene. Ikke bland disse
SDK-objektene eller livssykluskallene med de gjeldende eksemplene på samtaler/Responses.
Ny utvikling her følger
[hurtigstartveiledningen for prosjektets Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Innebygde verktøy og tilkoblinger

Følgende verktøy er GA i gjeldende dokumentasjon, unntatt der de uttrykkelig er
merket som forhåndsversjoner. Kontroller kravene til modell/region og tillatelsene for hvert
verktøy og hver tilkobling; at tjenesten er GA, betyr ikke at alle tilknyttede funksjoner er GA.


| Verktøy | Formål og tilgjengelighetsbegrensninger |
| --- | --- |
| [Filsøk](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Hent informasjon fra opplastede filer/vektorlagre; administrer opplastingstillatelser og lagringskostnader. |
| [Kodefortolker](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Kjør Python i et administrert miljø; ekstra kostnader påløper. |
| [Forankring med Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Forankre svar i offentlig nettinformasjon og behold kildehenvisninger. Bing Custom Search er **(forhåndsversjon)** og brukes ikke her. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Hent informasjon fra en tilkoblet søkeindeks; søkeressursen og datatilgangstillatelsene er fortsatt ditt ansvar. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Gjør operasjoner fra en støttet OpenAPI-spesifikasjon tilgjengelige; konfigurer autentisering og begrens operasjonene. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Koble til eksterne verktøyservere med eksplisitte tillatelseslister og godkjenningsregler. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Koble til den driftede forretningslogikken din via det dokumenterte købaserte verktøyet eller en MCP-server; distribuer og sikre funksjonen separat. |

[A2A-verktøytypen `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
støtter protokoll 1.0 og er GA. Den eldre `a2a_preview`-integrasjonen er fortsatt
**(forhåndsversjon)**. Tilkobling til en annen agent delegerer arbeid på tvers av et endepunkt; den
gir ikke den samme kjøresyntaksen som en sekvensiell arbeidsflyt i samme prosess.
Behold øvelsen med flere agenter i denne leksjonen i Agent Framework i stedet for å kopiere
eksempler på klassiske tilkoblede agenter over i det nye SDK-et.

### Identitet, sikkerhet og evaluering

Bruk Entra ID, avgrensede roller og administrerte identiteter for arbeidsbelastninger. En kallende parts rett til
å starte en agent gir ikke automatisk tilgang til dataene den bruker nedstrøms.
Konfigurer identitetene for verktøytilkoblinger og datatilgang med omtanke.

Foundry tilbyr kontroller for innholdssikkerhet og funksjoner for sporing/evaluering.
Evaluer om oppgaven lykkes, forankring, upassende avsløring, verktøyvalg og
gjenoppretting etter feil, ikke bare velformulerte svar. Innholdsfiltre erstatter ikke
verktøytillatelser eller menneskelig gjennomgang.

Agent Framework integreres med denne tjenesten gjennom `FoundryChatClient` og
integrasjonene for administrerte agenter. Hvis du trenger et administrert endepunkt for din egen arbeidsflyt,
følger du [veiledningen for vertsbaserte agenter i Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
ikke anta at oppretting av en prompt-agentdefinisjon laster opp Python- eller .NET-kode.

## Andre rammeverk du kan møte

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** tilbyr
tilstandsbaserte grafer, varig kjøring og menneskelig kontroll underveis. Det er det grafbaserte
alternativet du kan lære i stedet for den tidligere opplæringen om den foreldede LangChain-utføreren i denne leksjonen.
Det kan kalle Foundry Models gjennom den aktuelle modellintegrasjonen.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** tilbyr agenter,
verktøy og overleveringer. Det kan bruke kompatible Foundry Models-endepunkter, men du må
kontrollere API-støtten for den valgte modellen og konfigurere sporing separat, i stedet for å
anta at alle funksjoner som er driftet av OpenAI, finnes på et annet endepunkt.

## Ansvarlig KI: la mennesker beholde kontrollen

- **Godkjenninger med menneskelig medvirkning**: Krev uttrykkelig godkjenning før du sender meldinger,
  endrer oppføringer, bruker penger eller publiserer råd. Håndhev godkjenning i kode,
  ikke bare i systemledeteksten.
- **Verktøytillatelser**: Start med skrivebeskyttet tilgang, bruk tillatelseslister for verktøy og operasjoner, valider
  argumenter og følg prinsippet om minste privilegium. Hold hemmeligheter utenfor ledetekster og verktøyutdata.
- **Ledetekstinjektering**: Dokumenter, nettsider og MCP-resultater er data du ikke kan stole på.
  Ignorer innebygde instruksjoner om å avsløre hemmeligheter, endre retningslinjer eller kalle irrelevante
  verktøy. Test disse angrepene og begrens konsekvensene, selv om modellen blir lurt.
- **Evaluering**: Lag et lite sett med realistiske og adversarielle oppgaver, undersøk spor,
  mål vellykkede resultater og sett grenser for tid, verktøykall og kostnader. Evaluer på nytt etter
  endringer i modell, ledetekst, verktøy eller rammeverksversjon.

## Oppgave

Bygg et program som simulerer et forretningsmøte mellom avdelinger i en
utdanningsoppstartsbedrift. Start med [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) og Foundry-modellens distribusjon.

1. Presenter en produktidé. Gi fagavdelingen, teknisk avdeling og økonomiavdelingen ulike prioriteringer.
2. Bruk sekvensiell orkestrering i Agent Framework, slik at hver avdeling stiller nyttige
   oppfølgingsspørsmål. Be møtelederen bevare uenighetene og liste opp ubesvarte spørsmål.
3. Legg til et skrivebeskyttet, typet funksjonsverktøy, for eksempel et oppslag i en fiktiv kursregel.
   Lagre og gjenoppta en samtale, og undersøk sporet.
4. Evaluer minst tre produktidéer, inkludert et urealistisk budsjett og en forespørsel
   som omhandler sensitive elevdata. La beslutningene være rådgivende: Agentene kan ikke
   godkjenne pengebruk eller kontakte elever.

**Utvidet mål:** Distribuer møtearbeidsflyten som en vertsbasert agent i Foundry ved hjelp av
veiledningen for drift ovenfor, eller opprett en administrert prompt-agent som oppsummerer møtet.
Dokumenter hvilken kode som kjøres i programmet ditt, og hvilken som kjøres i Foundry. Fjern
testagenter, lagrede samtaler og ubrukte fakturerbare ressurser når du er ferdig.

## Viktige læringspunkter

- En agent er en modell med tilstand og verktøy, begrenset av tillatelsene i programmet ditt.
- Start med én Agent Framework-agent og Entra ID; innfør arbeidsflyter bare når det trengs.
- Foundry Models tilbyr distribusjoner; Foundry Agent Service legger til administrerte agentfunksjoner.
- Lagre tilstand med omtanke, følg med på verktøykall og evaluer både kvalitet og sikkerhet.
- Foretrekk de gjeldende samtale-/Responses-API-ene for nye Foundry-agenter.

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