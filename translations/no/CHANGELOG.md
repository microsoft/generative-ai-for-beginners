# Endringslogg

Alle vesentlige endringer i læreplanen Generative AI for Beginners er dokumentert i denne filen.

Formatet er basert på [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Fordi dette er en
læreplan og ikke en versjonert programvarepakke, er oppføringene gruppert etter dato.

## [2026-12-04] — Oppdatering av agentutvikling i leksjon 17

### Endret

- Gjorde Microsoft Agent Framework til hovedrammeverket i leksjon 17 og erstattet eldre
  veiledninger om eksekutører og forskningsprosjekter med Foundry Models, administrerte
  agentlivssykluser, verktøytillatelser, observerbarhet og en arbeidsflyt for en oppstartsbedrift innen utdanning.
- La til Python 3.11+-eksempler med låste avhengigheter og en .NET-ekvivalent som bruker Entra ID, typede verktøy
  og vedvarende økter; oppdaterte felles konfigurasjonsveiledning og alternativ bildetekst.
- Merket genererte oversettelser og bildemetadata for ny generering via arbeidsflyten;
  oversatte filer er uendret.

## [2026-11-03] — Migrering bort fra den utgåtte Azure AI Inference SDK-en

### Endret

- Betaversjonen av `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK-en ble
  [avviklet 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Microsoft Foundry Models-eksemplene i leksjon 04, 06, 07, 08, 11 og 21 (`githubmodels-*` og
  `js-githubmodels`) bruker nå den stabile `openai` SDK-en mot Foundry `/openai/v1/` endepunktet:
  `client.responses.create()` for `gpt-5-mini`, og `client.chat.completions.create()` for
  Llama `temperature` demoene og Llama-modellene i leksjon 21. JS-eksemplet for verktøykall i leksjon 11 bruker nå
  Responses API `function_call` / `function_call_output` elementer.
- `AZURE_INFERENCE_ENDPOINT` er nå basis-URL-en for Foundry-ressursen
  (`https://<resource-name>.services.ai.azure.com`, uten `/models` suffiks); eksemplene legger til `/openai/v1/`.
- Fjernet `azure-ai-inference` fra `requirements.txt`, `pyproject.toml`, og utviklingscontainerens
  miljø, samt `@azure-rest/ai-inference` / `@azure/core-auth` fra rotens og
  `js-githubmodels` `package.json` filene. Hevet Python `openai` minimumsversjonen til `>=1.66.0` (Responses API).

## [2026-07-16] — Innholdsvalidering og bildefiler i leksjon 09

### Endret

- **Leksjon 10 (lavkodebaserte KI-apper):** oppdaterte to utgåtte `docs.microsoft.com/powerapps/...` Dataverse
  lenker til gjeldende `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (bekreftet tilgjengelig).
- **Leksjon 17 (KI-agenter):** moderniserte et utdatert modelleksempel (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) og et plassholdernavn for distribusjon i Agent Framework-eksemplet
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Rotens `README.md`:** la til manglende `?WT.mc_id=academic-105485-koreyst` sporings-ID i
  *Microsoft for Startups* lenken.
- **Bildefiler i leksjon 09** generert på nytt med `gpt-image` modellen: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, og
  `images/startup.png` (redigeringseksemplets før/etter-par ble laget via et reelt
  `client.images.edit` kall med en generert maske).

### Validert

- Gjennomgikk README-filene for leksjon 01, 03, 05, 12, 14 og 16 – alle er oppdaterte (riktig Microsoft Foundry
  navngivning og riktige lenker); ingen endringer nødvendige.
- Kjørte full Markdown-validering på alle 41 Markdown-filer i repositoriet (oversettelser unntatt) for å finne
  utgåtte dokumentasjonsstier, `/en-us/` Microsoft-lokaliteter, utdaterte produkt/modellnavn, manglende sporings
  ID-er og ødelagte relative lenker/bilder. Bare den ene manglende *Microsoft for Startups* sporings-ID-en krevde
  tiltak; alle andre funn ble bekreftet som falske positiver (automatisk genererte oversettelseslenker,
  utkommenterte plassholdere og tredjeparters `/en/` strukturelle URL-er).

## [2026-07-15] — Leksjon 09 (Bildeapplikasjoner) Omskrevet for GPT Image-modeller

### Endret

- **Skrev om leksjon 09 "Bygge applikasjoner for bildegenerering"** med utgangspunkt i den gjeldende **`gpt-image`**
  modellfamilien (standard **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` også generelt tilgjengelige), og erstattet det
  eldre DALL·E 2/3-innholdet. Viktige rettelser:
  - `gpt-image` modeller returnerer bildet som **base64 (`b64_json`)**, ikke som en URL. Oppdaterte alle eksempler til
    `base64.b64decode(...)` i stedet for å laste ned en `url` med `requests`.
  - Oppgraderte bilde-API-versjonen til `2025-04-01-preview`.
  - Erstattet den oppdiktede delen om "temperature" (bildemodeller tar ikke `temperature`) og innholdet om
    DALL·E-2-eksklusive bilde **variasjoner** med en **bilderedigerings** (maske/inpainting) del.
  - Oppdaterte `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, begge
    oppgavenotatbøkene (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), og .NET `.dib` notatboken.

### Fjernet

- Slettet de foreldede `python/aoai-app-variation.py` og `python/oai-app-variation.py` eksemplene
  (`images.create_variation` er kun for DALL·E 2 og støttes ikke av `gpt-image`).
- Slettet fire ubrukte bildefiler knyttet til den fjernede delen om temperatursammenligning
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Fjernet den unødvendige `requests` avhengigheten fra leksjonens Python-eksempler og kravfil.

### Validert

- Kjørte `aoai-app.py` fra ende til ende mot en distribuert `gpt-image-1.5` modell og bekreftet at base64
  dekodings/lagringsflyten produserer en PNG. Notatbøkene ble bekreftet som gyldig JSON.

## [2026-07-14] — Oppdatering av standardmodell og veiledning om resonneringsmodeller

### Endret

- **Standard chatmodell `gpt-4o-mini` → `gpt-5-mini`** i læreplanens kjørbare eksempler,
  dokumentasjon og konfigurasjon. Endringen skyldtes modellenes livssyklusstatus: I Microsoft Foundry
  `gpt-4o-mini` (avvikles 2026-10-01) og hele `gpt-4.1` familien (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, avvikles 2026-10-14) er **under utfasing**, mens **GPT-5-familien
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) er generelt tilgjengelig** (avvikles 2027-02-06). Oppdatert:
  - `.env.copy`, `00-course-setup/03-providers.md` (anbefalt distribusjon og `az cognitiveservices`
    distribusjonskommandoer), og README-filene for leksjon 04, 06, 07 og 15.
  - Python-eksempler i leksjon 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) og skript i leksjon 08.
  - TypeScript / JavaScript-eksempler i leksjon 06, 07 og 11, og `.dib` .NET-notatbøkene for
    leksjon 06 og 07.
  - Oppgavenotatbøker i leksjon 04, 06, 07 og 11 (kodeceller), samt `shared/python/api_utils.py`
    docstring-eksempler.
- **Parameterveiledning for resonneringsmodeller (ny).** `gpt-5-mini` er en *resonnerings* modell: den støtter **ikke**
  parameteren `temperature`/`top_p`, og bruker `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) i stedet for `max_tokens`. Derfor:
  - Fjernet `temperature`/`top_p`/`max_tokens` fra eksempler som nå bruker `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`som standard, RAG-README for leksjon 15).
  - La til en **"Resonneringsmodeller bruker ikke `temperature`"** merknad i leksjon 06 som forklarer at
    resonneringsmodeller styres med **promptutforming og resonneringskontroller** i stedet for
    samplingsparametere, mens `temperature`/`top_p` fortsatt er gyldige for modeller som ikke er resonneringsmodeller
    (GPT-4.x, Mistral, Llama, Phi, åpne modeller).
- **`gpt-5-mini` brukes ikke i veiledningen for finjustering (leksjon 18).** GPT-5 støtter bare
  finjustering med forsterkningslæring (RFT); gjennomgangen av veiledet finjustering i leksjon 18 (SFT) beholder
  `gpt-4.1-mini`, som støtter SFT/DPO.
- **Temperaturdemoer bruker en Llama-modell.** For å fortsette å undervise i `temperature` (som resonneringsmodeller
  avviser), brukes en `Llama-3.3-70B-Instruct` modell via Foundry Models-endepunktet. La til en ny
  `AZURE_INFERENCE_CHAT_MODEL` variabel i `.env.copy`;/06 `githubmodels` notatbøkene i leksjon 04 og
  det `06` `js-githubmodels` eksemplet leser den (med tilbakefall til `Llama-3.3-70B-Instruct`) og beholder sine
  `temperature`/`top_p`/`max_tokens` demoer.
- **JS / .NET-eksempler oppdatert for GPT-5.** Fjernet `temperature`/`top_p`/`max_tokens` fra GPT-5
  eksemplene (`06` `recipe-app` TypeScript, `06` `.dib` .NET – som også øker `MaxOutputTokenCount`
  slik at resonneringsutdata ikke avkortes). `06` `js-githubmodels` eksemplet bruker nå Llama for å beholde sin
  temperaturdemo. `.dib` påpeker at `Azure.AI.Inference` + en Llama-modell er måten å
  demonstrere `Temperature` i .NET på.
- Lot `gpt-4o-mini` / `gpt-5-mini` stå der de fortsatt er riktige: `tiktoken` tokenkodings
  referanser, tilgjengelighetslister i modellkatalogen og talemodeller i leksjon 02 (`gpt-4o-transcribe`).
- Eksemplene i leksjon 20 (Mistral) og 21 (Meta) beholder `temperature`/`max_tokens` fordi de er rettet mot
  Mistral/Llama-modeller, som støtter disse parameterne.

## [2026-07-06] — Modernisering av innholdet

En bred oppdatering for å holde læreplanen korrekt for 2026: moderne API-er, gjeldende produktnavn og
modellnavn, oppdatert leverandørveiledning og nye verktøy for utviklere.

### Lagt til

- **Microsoft Agent Framework** del i leksjon `17-ai-agents` som dekker enkeltstående chatagenter,
  verktøy/funksjonskall, Azure OpenAI (Microsoft Foundry) konfigurasjon og
  arbeidsflytorkestrering med flere agenter (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** dokumentert som en frakoblet / lokal leverandør (sammen med Ollama) i
  `00-course-setup/03-providers.md` og leksjon `19-slm`.
- **Arbeidsflyter for kontinuerlig integrasjon**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (håndheves for den vedlikeholdte `shared/`
    modulen, veiledende i resten av læreplanen), en veiledende ESLint-kontroll og en pytest-jobb.
  - `.github/workflows/security.yml` — CodeQL-analyse (Python + JavaScript/TypeScript) og
    gjennomgang av avhengigheter i pull-forespørsler.
- **Testpakke** under `tests/` — 41 pytest-tester som dekker den felles verktøymodulen.
- **Ferdighet for migrering fra Azure OpenAI til Responses API** under
  `.github/skills/azure-openai-to-responses/` brukt som veiledning for API-migreringen.

### Endret

- **Chat Completions API → Responses API** i alle Python- og TypeScript-chateksempler
  (`client.responses.create(...)` → `response.output_text`), inkludert leksjon 04, 06, 07, 11,
  15 og 18, samt deres README-filer.
- **GitHub Models → Microsoft Foundry Models** i løpende tekst, lenker og eksempler. GitHub Models
  avvikles ved utgangen av juli 2026; eksemplene peker nå til modellkatalogen for Microsoft Foundry og bruker
  de `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` miljøvariablene.
- **`.env.copy`, `AGENTS.md`, og leverandørdokumentasjonen** oppdatert for å gjenspeile at Azure OpenAI nå er en del
  av Microsoft Foundry, og standard API-versjon er oppdatert til `2024-10-21`.
- **TypeScript-eksempler** (leksjonene 06, 07, 08, 11) migrert bort fra den utdaterte `@azure/openai`
  beta-SDK-en til `openai` pakken (chatappene bruker Responses API; søkeappen bruker
  klienten for embeddings).
- **..NET-notatbøker** (`dotnet/*.dib`) standardisert på `Azure.AI.OpenAI` **2.1.0**: leksjonene 06 og 07
  bruker `ChatClient` API-et, leksjon 08 bruker `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), og
  leksjon 09 bruker `ImageClient` (`GenerateImage`) med `gpt-image-1`, og erstatter den eldre
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` fra `1.0.0-beta.9`.
- **Modernisering av produktnavn**: "Azure AI Studio» / «Azure AI Foundry» → **Microsoft Foundry**
  (leksjonene 14, 16, 17) og «Bing» → **Microsoft Copilot** (leksjon 12), der disse viste til
  de nåværende produktene.
- **DevContainer** (`.devcontainer/`) leveres nå med Pylance, Black, Ruff, ESLint, Prettier og Copilot
  utvidelser, aktiverer formatering ved lagring og installerer `ruff`, `black`, `mypy`, og `pytest` slik at CI-
  kontrollene kan gjenskapes lokalt.
- **Bildegenerering** (leksjon 09) anbefaler `gpt-image-1` for Azure (Azure-katalogen fjernet
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** oppdatert for å gjenspeile fullført arbeid (API-migrering, CI,
  DevContainer, tester) og oppdatert informasjon (oversettelser produseres automatisk av
  Azure Co-op Translator; Assistants API er erstattet av Responses API).

### Rettet

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` returnerer nå en
  tom streng for inndata som bare består av blanktegn, i stedet for å utløse en «for kort»-feil (i samsvar med
  `None` tilfellet). Funnet og dekket av den nye testpakken.
- **Bildeeksemplene i leksjon 09** — rettet faktiske feil: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  og en variabel som overskygget `openai` modulen.
- **RAG-notatboken i leksjon 15** — reparerte klientoppsettet, erstattet den fjernede `DataFrame.append`
  med `pd.concat`og moderniserte bruken av den eldre SDK-en.
- Avviklede / utgåtte modellnavn (`gpt-3.5-turbo`, `gpt-35-turbo`) erstattet med `gpt-4o-mini`
  i aktive eksempler; historiske resultater fra finjustering i leksjon 18 ble bevart og merket
  i stedet for å bli skrevet om.

### Utdaterte / merknader

- **Eksempler med Microsoft Foundry Models** som bruker `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK-en (`client.complete()`) — eksemplene med `githubmodels-*` og `js-githubmodels` samt leksjonene 19 og 20,
  og 21 — bruker fortsatt Model Inference API, som ikke **støtter** Responses API. Disse er
  bevisst beholdt på den SDK-en.
- `AzureOpenAI()` beholdes med hensikt der det fortsatt er hensiktsmessig (embeddings og bildegenerering),
  siden disse arbeidsflytene ikke inngår i migreringen til Responses API.
- `text-embedding-ada-002` referanser beholdes når en forhåndsberegnet embedding-indeks er avhengig av dem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->