# Ändringslogg

Alla viktiga ändringar i läroplanen Generative AI for Beginners dokumenteras i den här filen.

Formatet bygger på [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Eftersom detta är en
läroplan för lärande snarare än ett versionshanterat programvarupaket grupperas posterna efter datum.

## [2026-12-04] — Uppdatering av lektion 17 om agentutveckling

### Ändrat

- Microsoft Agent Framework blev det primära ramverket i lektion 17 och ersatte de äldre
  handledningarna om executor och forskningsprojekt med Foundry Models, hanterade agentlivscykler,
  verktygsbehörigheter, observerbarhet och ett arbetsflöde för en utbildningsstartup.
- Lade till låsta Python 3.11+-exempel och en motsvarande .NET-version med Entra ID, typade verktyg
  och beständiga sessioner; uppdaterade gemensamma installationsanvisningar och alternativtext för bilder.
- Markerade genererade översättningar och bildmetadata för återskapande via arbetsflödet;
  översatta filer förblir oförändrade.

## [2026-11-03] — Migrering bort från det avvecklade Azure AI Inference SDK

### Ändrat

- Beta-SDK:t `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) avvecklades
  [den 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Exemplen med Microsoft Foundry Models i lektionerna 04, 06, 07, 08, 11 och 21 (`githubmodels-*` och
  `js-githubmodels`) använder nu det stabila `openai` SDK:t mot Foundry- `/openai/v1/` slutpunkten:
  `client.responses.create()` för `gpt-5-mini`, och `client.chat.completions.create()` för
  Llama `temperature` demonstrationerna och Llama-modellerna i lektion 21. JS-exemplet med verktygsanrop i lektion 11 använder nu
  Responses API `function_call` / `function_call_output` objekt.
- `AZURE_INFERENCE_ENDPOINT` är nu bas-URL:en för Foundry-resursen
  (`https://<resource-name>.services.ai.azure.com`, utan `/models` suffix); exemplen lägger till `/openai/v1/`.
- Tog bort `azure-ai-inference` från `requirements.txt`, `pyproject.toml`och utvecklingscontainerns
  miljö, samt `@azure-rest/ai-inference` / `@azure/core-auth` från rotens
  `js-githubmodels` `package.json` filer. Höjde Python- `openai` minimiversionen till `>=1.66.0` (Responses API).

## [2026-07-16] — Innehållsvalidering och bildmaterial för lektion 09

### Ändrat

- **Lektion 10 (AI-appar med låg kodnivå):** uppdaterade två inaktuella `docs.microsoft.com/powerapps/...` Dataverse
  länkar till aktuella `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (verifierade och fungerande).
- **Lektion 17 (AI-agenter):** moderniserade ett daterat modellexempel (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) och ett platshållarnamn för distribution i Agent Framework-exemplet
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Roten `README.md`:** lade till det saknade `?WT.mc_id=academic-105485-koreyst` spårnings-ID:t i
  *Microsoft for Startups* länken.
- **Bildmaterialet för lektion 09** genererades på nytt med `gpt-image` modellen: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, och
  `images/startup.png` (före-/och efterbilderna i redigeringsexemplet skapades med ett verkligt
  `client.images.edit` anrop med en genererad mask).

### Validerat

- Granskade README-filerna för lektionerna 01, 03, 05, 12, 14 och 16 — alla är aktuella (med korrekta Microsoft Foundry-
  namn och länkar); inga ändringar behövdes.
- Körde en fullständig Markdown-validering av alla 41 Markdown-filer i repot (översättningar undantagna) för att hitta
  föråldrade dokumentsökvägar, `/en-us/` Microsoft-lokaler, inaktuella produkt-/och modellnamn, saknade spårnings-
  ID:n samt trasiga relativa länkar/till bilder. Endast den enda luckan i *spårnings-ID:t för Microsoft for Startups* krävde åtgärd; alla andra flaggor bekräftades vara falska positiva
  träffar (på autogenererade översättningslänkar,
  utkommenterade platshållare och strukturella webbadresser från tredje part `/en/` .).

## [2026-07-15] — Lektion 09 (Bildapplikationer) Omskrivning för GPT Image Models

### Ändrat

- **Skrev om lektion 09 ”Bygga applikationer för bildgenerering"** med utgångspunkt i den aktuella **`gpt-image`**
  modelfamiljen (som standard **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` och även allmänt tillgängliga); ersatte det
  äldre innehållet om DALL·E 2/och 3. Viktiga korrigeringar:
  - `gpt-image` modellerna returnerar bilden som **base64 (`b64_json`)**, Uppdaterade alla exempel så att de använder
    `base64.b64decode(...)` i stället för att ladda ned en `url` med `requests`.
  - Uppdaterade bild-API-versionen till `2025-04-01-preview`.
  - Ersatte det påhittade avsnittet om ”temperature” (bildmodeller har inte parametern `temperature`) och
    bildavsnittet om variationer som bara gällde **DALL·E-2** med ett avsnitt om **bildredigering** (maskering/inpainting) .
  - Uppdaterade `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, båda
    övningsanteckningsböckerna (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)samt .NET- `.dib` anteckningsboken.

### Tog bort

- Tog bort de föråldrade `python/aoai-app-variation.py` och `python/oai-app-variation.py` exemplen
  (`images.create_variation` gäller bara DALL·E-2 och stöds inte av `gpt-image`).
- Tog bort fyra överblivna bildresurser som hörde till det borttagna avsnittet om temperaturjämförelser
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Tog bort det onödiga `requests` beroendet från lektionens Python-exempel och kravfil.

### Validerat

- Körde `aoai-app.py` hela flödet mot en distribuerad `gpt-image-1.5` modell och bekräftade att base64-avkodnings-
  och sparflödet/skapar en PNG-fil. Anteckningsböckerna bekräftades vara giltig JSON.

## [2026-07-14] — Uppdatering av standardmodell och vägledning om resonemangsmodeller

### Ändrat

- **Standardmodell för chatt `gpt-4o-mini` → `gpt-5-mini`** i körbara exempel i hela läroplanen,
  dokumentation och konfiguration. Ändringen motiverades av modellernas livscykelstatus: i Microsoft Foundry
  `gpt-4o-mini` (tas ur bruk 2026-10-01) och hela `gpt-4.1` familjen (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`tas ur bruk 2026-10-14) och är **under avveckling**, medan **GPT-5-familjen
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) är allmänt tillgänglig** (tas ur bruk 2027-02-06). Uppdaterade:
  - `.env.copy`, `00-course-setup/03-providers.md` (rekommenderad distribution och `az cognitiveservices`
    distributionskommandon)samt README-filerna för lektionerna 04, 06, 07 och 15.
  - Python-exempel i lektion 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) och skript i lektion 08.
  - TypeScript- / och JavaScript-exempel i lektionerna 06, 07 och 11 samt `.dib` .NET-anteckningsböckerna för
    lektionerna 06 och 07.
  - Övningsanteckningsböcker i lektionerna 04, 06, 07 och 11 (kodceller)samt `shared/python/api_utils.py`
    exempel i dokumentationssträngar.
- **Vägledning om parametrar för resonemangsmodeller (ny).** `gpt-5-mini` är en *resonerande* modell: den **stöder inte**
  och använder `temperature`/`top_p`, utan `max_completion_tokens` (Chat Completions) /
  `max_output_tokens` (Responses API) i stället för `max_tokens`. Följaktligen:
  - Tog bort `temperature`/`top_p`/`max_tokens` från exempel som nu använder `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`samt README-filen för RAG i lektion 15).
  - Lade till en **"Resonemangsmodeller använder inte `temperature`"** notering i lektion 06 som förklarar att
    resonemangsmodeller styrs med **promptutformning och resonemangskontroller** i stället för
    samplingparametrar, medan `temperature`/`top_p` fortfarande fungerar med modeller som inte är resonemangsmodeller
    (GPT-4.x, Mistral, Llama, Phi och öppna modeller).
- **`gpt-5-mini` används inte i handledningen om finjustering (lektion 18).** GPT-5 stöder endast
  förstärkningsbaserad finjustering (RFT); genomgången av övervakad finjustering i lektion 18 (SFT) behåller
  `gpt-4.1-mini`, som stöder SFT/och DPO.
- **Temperaturdemonstrationer använder en Llama-modell.** För att fortsätta lära ut `temperature` (vilka resonemangsmodeller
  avvisar)används en `Llama-3.3-70B-Instruct` modell via Foundry Models-slutpunkten. Lade till en ny
  `AZURE_INFERENCE_CHAT_MODEL` variabel i `.env.copy`; anteckningsböckerna i lektion 04 och/06 `githubmodels` exemplen
  läser in `06` `js-githubmodels` den (med reservvärdet `Llama-3.3-70B-Instruct`) och behåller sina
  `temperature`/`top_p`/`max_tokens` demonstrationer.
- **JS- / .NET-exempel uppdaterade för GPT-5.** Tog bort `temperature`/`top_p`/`max_tokens` från GPT-5-
  exemplen (`06` `recipe-app` TypeScript- och `06` `.dib` .NET – vilket även höjer `MaxOutputTokenCount`
  så att resonemangsutdata inte trunkeras). `06` `js-githubmodels` Exemplet
  använder nu Llama för att behålla sin `.dib` temperaturdemonstration. I `Azure.AI.Inference` anteckningarna står det att
  är sättet att demonstrera `Temperature` i .NET.
- Lämnade kvar `gpt-4o-mini` / `gpt-5-mini` där de fortfarande är korrekta: `tiktoken` referenser till tokenkodning
  listor över tillgängliga modeller i modellkatalogen och talmodellerna i lektion 02 (`gpt-4o-transcribe`).
- Exemplen med (Mistral) och (Meta) i lektion 20 och 21 behåller `temperature`/`max_tokens` eftersom de använder
  Mistral-/och Llama-modeller, som stöder dessa parametrar.

## [2026-07-06] — Uppdatering av innehåll och modernisering

En omfattande uppdatering för att hålla läroplanen relevant för 2026: moderna API:er, aktuella produkt- och
modellnamn, uppdaterad vägledning om leverantörer och nya verktyg för utvecklarupplevelsen.

### Tillagt

- **Microsoft Agent Framework-** avsnitt i lektion `17-ai-agents` om enskilda chattagenter,
  verktyg,/funktionsanrop, Azure OpenAI- (och Microsoft Foundry-) konfiguration samt orkestrering av arbetsflöden med flera agenter
  Foundry Local (`SequentialBuilder` / `ConcurrentBuilder`).
- **dokumenterades som en offlinebaserad** leverantör på enheten / vid sidan av Ollama (i) och lektion
  `00-course-setup/03-providers.md` . `19-slm`.
- **Arbetsflöden för kontinuerlig integrering**:
  - `.github/workflows/code-quality.yml` — Ruff och Black (tillämpas på den underhållna `shared/`
    modulen och rekommenderas för resten av läroplanen), med en rekommenderad ESLint-körning och ett pytest-jobb.
  - `.github/workflows/security.yml` — CodeQL-analys (Python och JavaScript/TypeScript) samt
    beroendegranskning av pull-begäranden.
- **Testsvit** under `tests/` — 41 pytest-tester som täcker den gemensamma verktygsmodulen.
- **Migreringsfärdighet för Azure OpenAI → Responses API** under
  `.github/skills/azure-openai-to-responses/` användes som vägledning för API-migreringen.

### Ändrat

- **Chat Completions API → Responses API** i alla Python- och TypeScript-exempel för chatt
  (`client.responses.create(...)` → `response.output_text`), inklusive lektionerna 04, 06, 07, 11,
  15 och 18 samt deras README-filer.
- **GitHub Models → Microsoft Foundry Models** i löptext, länkar och exempel. GitHub Models
  avvecklas i slutet av juli 2026; exemplen hänvisar nu till Microsoft Foundry-modellkatalogen och använder
  de `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` miljövariablerna.
- **`.env.copy`, `AGENTS.md`, och dokumentationen för leverantören** uppdaterades för att återspegla att Azure OpenAI nu är en del
  av Microsoft Foundry, och standardversionen för API:et höjdes till `2024-10-21`.
- **TypeScript-exemplen** (lektionerna 06, 07, 08, 11) har migrerats bort från det föråldrade `@azure/openai`
  beta-SDK:t till `openai` paketet (chattappar använder Responses API; sökappen använder
  klienten för embeddings).
- **..NET-notebooks** (`dotnet/*.dib`) standardiserades till `Azure.AI.OpenAI` **2.1.0**: lektionerna 06 och 07
  använder `ChatClient` API:et `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), och
  lektion 09 använder `ImageClient` (`GenerateImage`) med `gpt-image-1`, vilket ersätter den äldre
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` från `1.0.0-beta.9`.
- **Modernisering av produktnamn**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lektionerna 14, 16, 17) och ”Bing” → **Microsoft Copilot** (lektion 12), där dessa syftade på de
  aktuella produkterna.
- **DevContainer** (`.devcontainer/`) levereras nu med Pylance, Black, Ruff, ESLint, Prettier och Copilot
  tillägg, aktiverar formatering vid sparande och installerar `ruff`, `black`, `mypy`, och `pytest` så att CI-
  kontrollerna kan köras lokalt.
- **Bildgenerering** (lektion 09) rekommenderar `gpt-image-1` för Azure (Azure-katalogen tog bort
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** uppdaterades för att återspegla slutfört arbete (API-migrering, CI,
  DevContainer, tester) och aktuell information (översättningar produceras automatiskt av
  Azure Co-op Translator; Assistants API har ersatts av Responses API).

### Åtgärdat

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` returnerar nu en
  tom sträng för indata som enbart består av blanktecken i stället för att utlösa ett fel om att indata är ”för kort” (i linje med
  `None` fallet). Hittades och täcks av den nya testsviten.
- **Bildexemplen i lektion 09** — verkliga buggar har korrigerats: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  och en variabel som skuggade `openai` modulen.
- **RAG-anteckningsboken i lektion 15** — klientkonfigurationen reparerades, det borttagna `DataFrame.append`
  ersattes med `pd.concat`, och den äldre SDK-användningen moderniserades.
- Föråldrade / avvecklade modellnamn (`gpt-3.5-turbo`, `gpt-35-turbo`) ersattes med `gpt-4o-mini`
  i aktiva exempel; historiska resultat från finjustering i lektion 18 bevarades och försågs med kommentarer
  i stället för att skrivas om.

### Föråldrade / Anmärkningar

- **Microsoft Foundry Models-exempel** som använder `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK:t (`client.complete()`) — `githubmodels-*` och `js-githubmodels` exemplen och lektionerna 19, 20,
  och 21 — använder fortfarande Model Inference API, som inte **stöder** Responses API. Dessa har
  avsiktligt lämnats kvar på det SDK:t.
- `AzureOpenAI()` behålls avsiktligt där det fortfarande är lämpligt (inbäddningar och bildgenerering),
  eftersom dessa arbetsflöden inte ingår i migreringen till Responses API.
- `text-embedding-ada-002` referenser behålls där ett förberäknat embedding-index är beroende av dem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->