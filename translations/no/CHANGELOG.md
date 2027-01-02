# Endringslogg

Alle viktige endringer i læreplanen Generative AI for Beginners dokumenteres i denne filen.

Formatet er basert på [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Siden dette er et
læreprogram snarere enn en programvarepakke med versjoner, er oppføringene gruppert etter dato.

## [2026-12-04] — Oppdatering av leksjon 17 om agentutvikling

### Endret

- Gjorde Microsoft Agent Framework til det primære rammeverket i leksjon 17, og erstattet eldre
  opplæringsmateriell om executor og forskningsprosjekter med Foundry Models, administrerte agentlivssykluser,
  verktøytillatelser, observerbarhet og en arbeidsflyt for oppstartsbedrifter innen utdanning.
- La til eksempler som er låst til Python 3.11+ og en tilsvarende .NET-løsning som bruker Entra ID, typede verktøy
  og vedvarende økter; oppdaterte felles oppsettveiledning og alternativ bildetekst.
- Markerte genererte oversettelser og bildemetadata for regenerering av arbeidsflyten;
  oversatte filer forblir uendret.

## [2026-11-03] — Migrering bort fra det avviklede Azure AI Inference SDK

### Endret

- Beta- `azure-ai-inference` (Python-) / `@azure-rest/ai-inference` (JS-) SDK-et ble
  [avviklet 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Eksemplene på Microsoft Foundry Models i leksjon 04, 06, 07, 08, 11 og 21 (`githubmodels-*` og
  `js-githubmodels`) bruker nå det stabile `openai` SDK-et mot Foundry- `/openai/v1/` endepunktet:
  `client.responses.create()` for `gpt-5-mini`, og `client.chat.completions.create()` for
  Llama- `temperature` demoene og Llama-modellene i leksjon 21. JS-eksemplet på verktøykall i leksjon 11 bruker nå
  Responses API- `function_call` / `function_call_output` elementer.
- `AZURE_INFERENCE_ENDPOINT` er nå basis-URL-en for Foundry-ressursen
  (`https://<resource-name>.services.ai.azure.com`, uten `/models` suffiks); eksemplene legger til `/openai/v1/`.
- Fjernet `azure-ai-inference` fra `requirements.txt`, `pyproject.toml`, og utviklingscontainerens
  miljø, og `@azure-rest/ai-inference` / `@azure/core-auth` fra rot- og
  `js-githubmodels` `package.json` filene. Hevet Python- `openai` minimumsversjonen til `>=1.66.0` (Responses API).

## [2026-07-16] — Innholdsvalidering + bildefiler for leksjon 09

### Endret

- **Leksjon 10 (KI-apper med lavkode):** oppdaterte to utdaterte `docs.microsoft.com/powerapps/...` Dataverse-
  lenker til de nåværende, `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (verifiserte aktive).
- **Leksjon 17 (KI-agenter):** moderniserte et utdatert modelekssempel (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) og et plassholdernavn for distribusjon i Agent Framework-eksemplet
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Roten `README.md`:** la til den manglende `?WT.mc_id=academic-105485-koreyst` sporings-ID-en i
  *Microsoft for Startups-* lenken.
- **Bildefilene for leksjon 09** ble generert på nytt med `gpt-image` modellen: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, og
  `images/startup.png` (før-bildet i redigeringseksemplet og/etter-bildet ble laget med et ekte
  `client.images.edit` kall med en generert maske).

### Validert

- Gjennomgikk README-filene for leksjon 01, 03, 05, 12, 14 og 16 – alle har oppdatert (Microsoft Foundry-navngivning og lenker
  ; ingen endringer var nødvendige.)Kjørte en fullstendig Markdown-validering av alle 41 Markdown-filer i repositoriet
- oversettelser unntatt (for å finne) foreldede dokumentasjonsbaner,
  Microsoft-lokaliteter, utdaterte produkt- `/en-us/` og modellnavn, manglende sporings-/ID-er og ødelagte relative lenker
  til bilder. Bare det ene/sporings-ID-avviket for *Microsoft for Startups* kunne utbedres; alle andre varsler ble bekreftet som falske positiver
  automatisk genererte oversettelseslenker, (utkommenterte plassholdere og strukturelle URL-er fra tredjeparter
  — Leksjon 09 `/en/` Bildeapplikasjoner).

## [2026-07-15] Omskriving for GPT Image-modeller (Endret) Skrev om leksjon 09 «Bygge applikasjoner for bildegenerering

### med utgangspunkt i den nåværende

- **modellfamilien"** som standard **`gpt-image`**
  også generelt tilgjengelig (, og erstattet **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` det eldre innholdet om DALL·E 2)og 3. Viktige rettelser:
  Modeller returnerer bildet som/base64
  - `gpt-image` , ikke som en URL. Oppdaterte alle eksempler til å bruke **i stedet for å laste ned en (`b64_json`)**, med
    `base64.b64decode(...)` Oppdaterte bilde-API-versjonen til `url` Erstattet den oppdiktede delen om «temperatur» `requests`.
  - bildemodeller tar ikke imot `2025-04-01-preview`.
  - og det (DALL·E-2-spesifikke innholdet om bilde- `temperature`) variasjoner
    med en del om **bilderedigering** maskering **inpainting** (./Oppdaterte) , begge
  - oppgavenotatbøkene `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`og .NET-
    notatboken. (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)Fjernet `.dib` de utdaterte

### og

- eksemplene `python/aoai-app-variation.py` er bare for DALL·E 2 og støttes ikke av `python/oai-app-variation.py` Slettet fire foreldreløse bildefiler knyttet til den fjernede delen om temperatursammenligning
  (`images.create_variation` Fjernet den unødvendige `gpt-image`).
- avhengigheten fra leksjonens Python-eksempler og requirements.
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Validert `requests` Kjørte

### fra start til slutt mot en distribuert

- modell og bekreftet at base64- `aoai-app.py` dekodings- `gpt-image-1.5` og lagringsflyten oppretter en PNG. Det ble bekreftet at notatbøkene er gyldig JSON.
  — Oppdatering av standardmodell + veiledning om resonneringsmodeller/Endret

## [2026-07-14] Standard chatmodell

### i kjørbare eksempler på tvers av læreplanen,

- **dokumentasjon og konfigurasjon. Endringen skyldtes modellens livssyklusstatus: I Microsoft Foundry `gpt-4o-mini` → `gpt-5-mini`** avvikles 2026-10-01
  og hele
  `gpt-4o-mini` (familien) avvikles 2026-10-14 `gpt-4.1` er (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`under utfasing) mens **GPT-5-familien**, er generelt tilgjengelig **avvikles 2027-02-06
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) . Oppdatert:** (anbefalt distribusjon og)distribusjonskommandoer
  - `.env.copy`, `00-course-setup/03-providers.md` (, og README-filene for leksjon 04, 06, 07 og 15. `az cognitiveservices`
    Python-eksempler i leksjon 06)og skriptene i leksjon 08.
  - TypeScript- (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) og JavaScript-eksempler i leksjon 06, 07 og 11, og
  - .NET-notatbøkene for / leksjon 06 og 07. `.dib` Oppgavenotatbøker i leksjon 04, 06, 07 og 11
    kodeceller
  - , pluss (eksempler i docstringer.)Veiledning om parametere for resonneringsmodeller `shared/python/api_utils.py`
    den nye
- **er en (resonnerings-).** `gpt-5-mini` modell: den *støtter ikke* , og bruker **chat completions**
  Responses API `temperature`/`top_p`i stedet for `max_completion_tokens` (. Følgelig:) /
  `max_output_tokens` (Fjernet) fra eksemplene som nå bruker `max_tokens`, README-filen for RAG i leksjon 15
  - La til et `temperature`/`top_p`/`max_tokens` Resonneringsmodeller bruker ikke `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`merknad i leksjon 06, som forklarer at).
  - resonneringsmodeller styres med **"promptutvikling + resonneringskontroller `temperature`"** i stedet for
    samplingparametere, mens **fortsatt er gyldige for modeller uten resonnering** GPT-4.x, Mistral, Llama, Phi, åpne modeller
    brukes ikke i veiledningen om finjustering `temperature`/`top_p` leksjon 18
    (GPT-5 støtter bare).
- **`gpt-5-mini` forsterkningsbasert finjustering (RFT).** ; gjennomgangen av veiledet finjustering i leksjon 18
  SFT (beholder), som støtter SFT (DPO.) Temperaturdemoer bruker en Llama-modell
  `gpt-4.1-mini`For å undervise i/hvilke resonneringsmodeller
- **avviser.** , brukes en `temperature` (modell via Foundry Models-endepunktet. La til en ny
  variabel for å); notatbøkene i leksjon 04 og `Llama-3.3-70B-Instruct` eksemplet
  `AZURE_INFERENCE_CHAT_MODEL` leser den `.env.copy`med reserveverdien/06 `githubmodels` og beholder sine
  demoer. `06` `js-githubmodels` JS- (.NET-eksempler oppdatert for GPT-5 `Llama-3.3-70B-Instruct`) Fjernet
  `temperature`/`top_p`/`max_tokens` fra GPT-5-
- **eksemplene / TypeScript,.** .NET – noe som også øker `temperature`/`top_p`/`max_tokens` slik at resonneringsutdata ikke avkortes
  . (`06` `recipe-app` Eksemplet `06` `.dib` bruker nå Llama, slik at temperaturdemoen beholdes. Leksjon `MaxOutputTokenCount`
  forklarer at)+ en Llama-modell er måten å `06` `js-githubmodels` demonstrere
  på i .NET. `.dib` Beholdt `Azure.AI.Inference` på plass der de fortsatt er korrekte:
  referanser til tokenkoding, `Temperature` tilgjengelighetslister for modellkatalogen og talemodeller i leksjon 02
- Eksemplene i leksjon 20 om `gpt-4o-mini` / `gpt-5-mini` Mistral `tiktoken` og i leksjon 21 om
  Meta (`gpt-4o-transcribe`).
- beholder (fordi de bruker) Mistral- (og Llama-modeller, som støtter disse parameterne.) — Oppdatering av innholdsmodernisering `temperature`/`max_tokens` En omfattende oppdatering for å holde læreplanen oppdatert for 2026: moderne API-er, gjeldende produktnavn og
  modellnavn, oppdatert veiledning for leverandører og nye verktøy for utvikleropplevelsen./Lagt til

## [2026-07-06] Microsoft Agent Framework-

del i leksjon
om enkeltstående chat-agenter,

### verktøy,

- **funksjonskall, Azure OpenAI-** og Microsoft Foundry- `17-ai-agents` konfigurasjon og orkestrering av fleragentarbeidsflyter
  Foundry Local/dokumentert som en frakoblet (lokal leverandør) ved siden av Ollama
  i (`SequentialBuilder` / `ConcurrentBuilder`).
- **og leksjon** Arbeidsflyter for kontinuerlig integrasjon / — Ruff + Black (håndheves på den vedlikeholdte) modulen, anbefales for resten av læreplanen
  `00-course-setup/03-providers.md` , en veiledende ESLint-kjøring og en pytest-jobb. `19-slm`.
- **— CodeQL-analyse**:
  - `.github/workflows/code-quality.yml` Python + JavaScript (TypeScript `shared/`
    og)avhengighetsgjennomgang ved pull-forespørsler.
  - `.github/workflows/security.yml` Testpakke (under/— 41 pytest-tester som dekker den delte hjelpemodulen.) Azure OpenAI → Responses API-migreringsferdighet
    under
- **ble brukt til å veilede API-migreringen.** Endret `tests/` Chat Completions API → Responses API
- **i alle Python- og TypeScript-chat-eksemplene** , inkludert leksjon 04, 06, 07, 11,
  `.github/skills/azure-openai-to-responses/` 15 og 18, samt de tilhørende README-filene.

### — Innholdsmodernisering

- **Lagt til** oppdatering av
  (`client.responses.create(...)` → `response.output_text`)Chat Completions API → Responses API
  i alle Python- og TypeScript-chat-eksemplene
- **GitHub Models → Microsoft Foundry Models** gjennom brødtekst, lenker og eksempler. GitHub Models
  avvikles ved utgangen av juli 2026; eksemplene peker nå til modellkatalogen til Microsoft Foundry og bruker
  de `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` miljøvariablene.
- **`.env.copy`, `AGENTS.md`, og leverandørdokumentasjonen** oppdatert for å gjenspeile at Azure OpenAI nå er en del av Microsoft Foundry, og standard API-versjon er oppgradert til
  en del av Microsoft Foundry, og standard API-versjon er oppgradert til `2024-10-21`.
- **TypeScript-eksemplene** (leksjon 06, 07, 08, 11) er migrert bort fra det utdaterte `@azure/openai`
  betaversjons-SDK-et til `openai` pakken (chatapper bruker Responses API; søkeappen bruker
  embeddings-klienten).
- **..NET-notatbøker** (`dotnet/*.dib`) standardisert på `Azure.AI.OpenAI` **2.1.0**: leksjon 06 og 07
  bruker `ChatClient` API-et, leksjon 08 bruker `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), og
  leksjon 09 bruker `ImageClient` (`GenerateImage`) med `gpt-image-1`, som erstatter det eldre
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` fra `1.0.0-beta.9`.
- **Modernisering av produktnavn**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (leksjon 14, 16, 17) og «Bing» → **Microsoft Copilot** (leksjon 12), der disse viste til de
  gjeldende produktene.
- **DevContainer** (`.devcontainer/`) leveres nå med Pylance, Black, Ruff, ESLint, Prettier og Copilot
  utvidelser, aktiverer formatering ved lagring og installerer `ruff`, `black`, `mypy`, og `pytest` slik at CI
  kontrollene kan gjenskapes lokalt.
- **Bildegenerering** (leksjon 09) anbefaler `gpt-image-1` for Azure (Azure-katalogen fjernet
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** oppdatert for å gjenspeile fullført arbeid (API-migrering, CI,
  DevContainer, tester) og oppdaterte fakta (oversettelser produseres automatisk av
  Azure Co-op Translator; Assistants API er erstattet av Responses API).

### Rettet

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` returnerer nå en
  tom streng for inndata som bare består av mellomrom, i stedet for å utløse feilen «for kort» (i tråd med
  `None` tilfellet). Oppdaget og dekket av den nye testpakken.
- **Bildeeksemplene i leksjon 09** — rettet faktiske feil: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  og en variabel som skygget for `openai` modulen.
- **RAG-notatboken i leksjon 15** — reparerte klientoppsettet, erstattet den fjernede `DataFrame.append`
  med `pd.concat`, og moderniserte bruken av det eldre SDK-et.
- Utdaterte / utgåtte modellnavn (`gpt-3.5-turbo`, `gpt-35-turbo`) erstattet med `gpt-4o-mini`
  i aktive eksempler; historiske resultater fra finjustering i leksjon 18 ble bevart og kommentert
  i stedet for å bli skrevet om.

### Utdaterte / Merknader

- **Microsoft Foundry Models-eksempler** som bruker `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK-et (`client.complete()`) — eksemplene og `githubmodels-*` og `js-githubmodels` eksemplene og leksjon 19, 20,
  og 21 — bruker fortsatt Model Inference API, som ikke **støtter** Responses API. Disse er
  bevisst beholdt på dette SDK-et.
- `AzureOpenAI()` beholdes med hensikt der det fortsatt passer (embeddings og bildegenerering),
  siden disse arbeidsflytene ikke er en del av migreringen til Responses API.
- `text-embedding-ada-002` referanser beholdes der en forhåndsberegnet embedding-indeks er avhengig av dem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->