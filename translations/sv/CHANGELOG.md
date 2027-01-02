# Ändringslogg

Alla anmärkningsvärda ändringar i kursplanen Generativ AI för nybörjare dokumenteras i den här filen.

Formatet baseras på [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Eftersom detta är en
utbildningskursplan snarare än ett versionshanterat programvarupaket grupperas posterna efter datum.

## [2026-12-04] — Uppdatering av lektionsmaterialet om agentutveckling, lektion 17

### Ändrat

- Microsoft Agent Framework är nu det primära ramverket i lektion 17 och ersätter äldre
  handlednings- och forskningsprojekttutorials med Foundry Models, hantering av agenters
  livscykler, verktygsbehörigheter, observerbarhet och ett arbetsflöde för utbildningsstartups.
- La till låsta Python 3.11+-exempel och en motsvarighet i .NET med Entra ID, typade verktyg
  och beständiga sessioner; uppdaterade gemensamma installationsanvisningar och alternativtext för bilder.
- Markerade genererade översättningar och bildmetadata för återskapande av arbetsflödet;
  översatta filer förblir oförändrade.

## [2026-11-03] — Migrering bort från det utfasade Azure AI Inference SDK

### Ändrat

- Beta-SDK:t `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) drogs tillbaka
  [den 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Exemplen med Microsoft Foundry Models i lektionerna 04, 06, 07, 08, 11 och 21 (`githubmodels-*` och
  `js-githubmodels`) använder nu det stabila `openai` SDK:t mot Foundry- `/openai/v1/` slutpunkten:
  `client.responses.create()` för `gpt-5-mini`, och `client.chat.completions.create()` för
  Llama- `temperature` demonstrationerna och Llama-modellerna i lektion 21. JS-exemplet på verktygsanrop i lektion 11 använder nu
  Responses API- `function_call` / `function_call_output` objekt.
- `AZURE_INFERENCE_ENDPOINT` är nu bas-URL:en för Foundry-resursen
  (`https://<resource-name>.services.ai.azure.com`, utan `/models` suffix); exempel lägger till `/openai/v1/`.
- Tog bort `azure-ai-inference` från `requirements.txt`, `pyproject.toml`, och utvecklingscontainerns
  miljö, samt `@azure-rest/ai-inference` / `@azure/core-auth` från rotens och
  `js-githubmodels` `package.json` filerna. Höjde Python- `openai` minimiversionen till `>=1.66.0` (Responses API).

## [2026-07-16] — Innehållsvalidering + bildresurser för lektion 09

### Ändrat

- **Lektion 10 (AI-appar med lite kod):** uppdaterade två inaktuella `docs.microsoft.com/powerapps/...` Dataverse-
  länkar till de aktuella `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (verifierade länkarna).
- **Lektion 17 (AI-agenter):** moderniserade ett daterat modeleexempel (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) och ett platshållarnamn för distribution i Agent Framework-exemplet
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Roten `README.md`:** lade till det saknade `?WT.mc_id=academic-105485-koreyst` spårnings-ID:t i
  *Microsoft for Startups-* länken.
- **Bildresurserna för lektion 09** skapades på nytt med `gpt-image` modellen: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, och
  `images/startup.png` (före- och efterbilden för redigeringsexemplet skapades genom ett verkligt/anrop
  `client.images.edit` med en genererad mask).

### Validerat

- Granskade README-filerna för lektionerna 01, 03, 05, 12, 14 och 16 – samtliga är aktuella (med korrekt Microsoft Foundry-
  namngivning och länkar); inga ändringar behövdes.
- Körde en fullständig Markdown-validering av alla 41 Markdown-filer i repot (översättningar undantagna) avseende
  inaktuella dokumentationssökvägar, `/en-us/` Microsoft-lokaler, inaktuella produkt-/och modellnamn, saknade spårnings-
  ID:n och trasiga relativa länkar till/bilder. Endast det enda *Microsoft for Startups-* spårnings-ID-glappet krävde åtgärd;
  alla andra flaggor bekräftades vara falska positiva (automatiskt genererade översättningslänkar,
  utkommenterade platshållare och strukturella URL:er från tredje part `/en/` strukturella URL:er).

## [2026-07-15] — Lektion 09 (bildapplikationer) omskrivning för GPT Image-modeller

### Ändrat

- **Skrev om lektion 09 ”Bygga bildgenereringsapplikationer”"** med utgångspunkt i den aktuella **`gpt-image`**
  modelfamiljen (standard **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` också allmänt tillgänglig), och ersatte
  det äldre innehållet om DALL·E 2/3. Viktiga korrigeringar:
  - `gpt-image` modeller returnerar bilden som **base64 (`b64_json`)**, Uppdaterade alla exempel så att de använder
    `base64.b64decode(...)` i stället för att ladda ned en `url` med `requests`.
  - Uppdaterade bild-API-versionen till `2025-04-01-preview`.
  - Ersatte det påhittade avsnittet om ”temperature” (bildmodeller använder inte `temperature`) och
    innehållet om bild- **variationer** som bara gäller DALL·E 2 med ett avsnitt om **bildredigering** (mask/inpainting) .
  - Uppdaterade `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, båda
    övningsanteckningsböckerna (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)och .NET- `.dib` anteckningsboken.

### Borttaget

- Tog bort de föråldrade `python/aoai-app-variation.py` och `python/oai-app-variation.py` exemplen
  (`images.create_variation` gäller bara DALL·E 2 och stöds inte av `gpt-image`).
- Tog bort fyra överblivna bildresurser kopplade till det borttagna avsnittet om temperaturjämförelse
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Tog bort det onödiga `requests` beroendet från lektionens Python-exempel och kravfil.

### Validerat

- Körde `aoai-app.py` från början till slut mot en distribuerad `gpt-image-1.5` modell och bekräftade att base64-avkodnings-
  och sparflödet/skapar en PNG. Bekräftade att anteckningsböckerna är giltig JSON.

## [2026-07-14] — Uppdatering av standardmodell + vägledning om resonemangsmodeller

### Ändrat

- **Standardchattmodell `gpt-4o-mini` → `gpt-5-mini`** i körbara exempel i hela kursplanen,
  dokumentation och konfiguration. Detta berodde på modellernas livscykelstatus: i Microsoft Foundry
  `gpt-4o-mini` (tas ur bruk 2026-10-01) och hela `gpt-4.1` familjen (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, tas ur bruk 2026-10-14) är **under avveckling**, medan **GPT-5-familjen
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) är allmänt tillgänglig** (tas ur bruk 2027-02-06). Uppdaterat:
  - `.env.copy`, `00-course-setup/03-providers.md` (rekommenderad distribution och `az cognitiveservices`
    distributionskommandon), samt README-filerna för lektionerna 04, 06, 07 och 15.
  - Python-exemplen i lektion 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) och skripten i lektion 08.
  - TypeScript- / JavaScript-exempel i lektionerna 06, 07 och 11, samt `.dib` .NET-anteckningsböckerna för
    lektionerna 06 och 07.
  - Övningsanteckningsböcker i lektionerna 04, 06, 07 och 11 (kodceller), plus `shared/python/api_utils.py`
    exempel i docstrings.
- **Vägledning om parametrar för resonemangsmodeller (ny).** `gpt-5-mini` är en *resonemangs-* modell: den stöder inte **inte**
  stöd för `temperature`/`top_p`, och använder `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) i stället för `max_tokens`. Följaktligen:
  - Tog bort `temperature`/`top_p`/`max_tokens` från exempel som nu som standard använder `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README-filen för RAG i lektion 15).
  - La till en **"Resonemangsmodeller använder inte `temperature`"** anteckning i lektion 06 som förklarar att
    resonemangsmodeller styrs med **promptteknik + resonemangskontroller** snarare än
    samplingsinställningar, medan `temperature`/`top_p` fortfarande fungerar för modeller utan resonemang
    (GPT-4.x, Mistral, Llama, Phi, öppna modeller).
- **`gpt-5-mini` används inte i handledningen om finjustering (lektion 18).** GPT-5 stöder endast
  förstärkningsfinjustering (RFT); genomgången av övervakad finjustering i lektion 18 (SFT) behåller
  `gpt-4.1-mini`, som stöder SFT/DPO.
- **Temperaturdemonstrationer använder en Llama-modell.** För att fortsätta undervisa om `temperature` (vilka resonemangsmodeller
  avvisar)används en `Llama-3.3-70B-Instruct` modell via Foundry Models-slutpunkten. Lade till en ny
  `AZURE_INFERENCE_CHAT_MODEL` variabel till `.env.copy`; anteckningsböckerna i lektion 04 och/06 `githubmodels` exemplet
  i `06` `js-githubmodels` läser in den (med reservvärdet `Llama-3.3-70B-Instruct`) och behåller sina
  `temperature`/`top_p`/`max_tokens` demonstrationer.
- **JS- / .NET-exempel uppdaterade för GPT-5.** Tog bort `temperature`/`top_p`/`max_tokens` från GPT-5-
  exemplen (`06` `recipe-app` TypeScript- `06` `.dib` .NET-exempel – vilket också höjer `MaxOutputTokenCount`
  så att resonemangsutdata inte trunkeras). `06` `js-githubmodels` Exemplet
  demonstrationen om temperature. Anteckningen `.dib` anger att `Azure.AI.Inference` + en Llama-modell är sättet att
  demonstrera `Temperature` i .NET.
- Behöll `gpt-4o-mini` / `gpt-5-mini` där de fortfarande är korrekta: `tiktoken` referenser till tokenkodning
  , listor över tillgänglighet i modellkatalogen och talmodeller i lektion 02 (`gpt-4o-transcribe`).
- Exemplen med (Mistral) och (Meta) i lektion 21 behåller `temperature`/`max_tokens` eftersom de gäller
  Mistral-/och Llama-modeller, som stöder dessa parametrar.

## [2026-07-06] — Uppdatering av innehållsmodernisering

En omfattande uppdatering för att hålla kursplanen aktuell för 2026: moderna API:er, aktuella produktnamn och
modellnamn, uppdaterad vägledning för leverantörer och nya verktyg för utvecklarupplevelsen.

### Tillagt

- **Microsoft Agent Framework-** avsnitt i lektion `17-ai-agents` som behandlar chattagenter med en enda agent,
  verktyg,/funktionsanrop, Azure OpenAI- (konfiguration för Microsoft Foundry) och orkestrering av arbetsflöden med flera agenter
  orkestrering av arbetsflöden (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** dokumenterades som en offline- / leverantör på enheten (vid sidan av Ollama) i
  `00-course-setup/03-providers.md` och lektion `19-slm`.
- **Arbetsflöden för kontinuerlig integrering**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (tillämpas på den underhållna `shared/`
    modulen och används som rekommendation i resten av kursplanen), en ESLint-körning som rekommendation och ett pytest-jobb.
  - `.github/workflows/security.yml` — CodeQL-analys (Python + JavaScript/TypeScript) och
    granskning av beroenden vid pull requests.
- **Testsvit** med `tests/` — 41 pytest-tester som täcker den gemensamma verktygsmodulen.
- **Migreringsfärdighet för Azure OpenAI → Responses API** i
  `.github/skills/azure-openai-to-responses/` användes för att vägleda API-migreringen.

### Ändrat

- **Chat Completions API → Responses API** i alla Python- och TypeScript-chattexempel
  (`client.responses.create(...)` → `response.output_text`), inklusive lektionerna 04, 06, 07, 11,
  15 och 18, samt deras README-filer.
- **GitHub Models → Microsoft Foundry Models** i löptext, länkar och exempel. GitHub Models
  pensioneras i slutet av juli 2026; exemplen pekar nu på Microsoft Foundry-modellkatalogen och använder
  de `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` miljövariablerna.
- **`.env.copy`, `AGENTS.md`, och dokumentationen för leverantörer** uppdaterades för att återspegla att Azure OpenAI nu är en del
  av Microsoft Foundry, och standardversionen av API:t höjdes till `2024-10-21`.
- **TypeScript-exempel** (lektionerna 06, 07, 08, 11) migrerades bort från det föråldrade `@azure/openai`
  betaversionen av SDK:t till `openai` paketet (chattappar använder Responses API; sökappen använder
  klienten för inbäddningar).
- **..NET-anteckningsböcker** (`dotnet/*.dib`) standardiserades på `Azure.AI.OpenAI` **2.1.0**: lektionerna 06 och 07
  använder `ChatClient` API:t, lektion 08 använder `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), och
  lektion 09 använder `ImageClient` (`GenerateImage`) med `gpt-image-1`, vilket ersätter det äldre
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` från `1.0.0-beta.9`.
- **Modernisering av produktnamn**: "Azure AI Studio” / ”Azure AI Foundry” → **Microsoft Foundry**
  (lektionerna 14, 16, 17) och ”Bing” → **Microsoft Copilot** (lektion 12), där dessa syftade på de
  aktuella produkterna.
- **DevContainer** (`.devcontainer/`) levereras nu med Pylance, Black, Ruff, ESLint, Prettier och Copilot
  tillägg, aktiverar format-on-save och installerar `ruff`, `black`, `mypy`, och `pytest` så att CI
  kontrollerna kan återskapas lokalt.
- **Bildgenerering** (lektion 09) rekommenderar `gpt-image-1` för Azure (Azure-katalogen tog bort
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** uppdaterades för att återspegla slutfört arbete (API-migrering, CI,
  DevContainer, tester) och aktuella fakta (översättningar produceras automatiskt av
  Azure Co-op Translator; Assistants API har ersatts av Responses API).

### Åtgärdade fel

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` returnerar nu en
  tom sträng för indata som bara innehåller blanksteg i stället för att ge ett ”för kort”-fel (i enlighet med
  `None` fallet). Hittades och täcktes av den nya testsviten.
- **bildexemplen i lektion 09** — korrigerade verkliga buggar: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  och en variabel som skuggade `openai` modulen.
- **RAG-anteckningsboken i lektion 15** — klientkonfigurationen reparerades, det borttagna `DataFrame.append`
  ersattes med `pd.concat`, och användningen av det äldre SDK:t moderniserades.
- Föråldrade / utgångna modellnamn (`gpt-3.5-turbo`, `gpt-35-turbo`) ersattes med `gpt-4o-mini`
  i aktiva exempel; historiska resultat från finjustering i lektion 18 bevarades och kommenterades
  i stället för att skrivas om.

### Utfasade / anteckningar

- **exempel för Microsoft Foundry Models** som använder `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK:t (`client.complete()`) — `githubmodels-*` och `js-githubmodels` exemplen och lektionerna 19, 20,
  och 21 — använder fortfarande Model Inference API, som inte **har** stöd för Responses API. Dessa
  lämnas avsiktligt kvar på det SDK:t.
- `AzureOpenAI()` behålls avsiktligt där det fortfarande är lämpligt (inbäddningar och bildgenerering),
  eftersom dessa arbetsflöden inte ingår i migreringen till Responses API.
- `text-embedding-ada-002` referenser behålls där ett förberäknat inbäddningsindex är beroende av dem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->