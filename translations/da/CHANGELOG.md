# Ændringslog

Alle bemærkelsesværdige ændringer i pensum for Generative AI for Beginners dokumenteres i denne fil.

Formatet er baseret på [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Da dette er et
læringspensum snarere end en versionsstyret softwarepakke, grupperes posterne efter dato.

## [2026-12-04] — Opdatering af udvikling af agenter i lektion 17

### Ændret

- Gjorde Microsoft Agent Framework til det primære framework i lektion 17 og erstattede de forældede
  vejledninger om executor og forskningsprojekter med Foundry Models, administrerede agenters
  livscyklusser, værktøjstilladelser, observerbarhed og en arbejdsgang for en uddannelsesstartup.
- Tilføjede fastlåste Python 3.11+-eksempler og et tilsvarende .NET-eksempel med Entra ID, typede værktøjer
  og gemte sessioner; opdaterede fælles installationsvejledning og alternativ tekst til billeder.
- Markerede genererede oversættelser og billedmetadata til gendannelse via arbejdsgangen;
  oversatte filer forbliver uændrede.

## [2026-11-03] — Migrering væk fra det udfasede Azure AI Inference SDK

### Ændret

- Beta- `azure-ai-inference` (Python-) / `@azure-rest/ai-inference` (JS-) SDK'et blev
  [udfaset den 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Eksemplerne med Microsoft Foundry Models i lektion 04, 06, 07, 08, 11 og 21 (`githubmodels-*` og
  `js-githubmodels`) bruger nu det stabile `openai` SDK mod Foundry- `/openai/v1/` slutpunktet:
  `client.responses.create()` til `gpt-5-mini`, og `client.chat.completions.create()` til
  Llama- `temperature` demoerne og lektion 21's Llama-modeller. JS-eksemplet på værktøjskald i lektion 11 bruger nu
  Responses API- `function_call` / `function_call_output` elementer.
- `AZURE_INFERENCE_ENDPOINT` er nu basis-URL'en for Foundry-ressourcen
  (`https://<resource-name>.services.ai.azure.com`, uden `/models` suffiks); eksemplerne tilføjer `/openai/v1/`.
- Fjernede `azure-ai-inference` fra `requirements.txt`, `pyproject.toml`, og udviklingscontainerens
  miljø samt `@azure-rest/ai-inference` / `@azure/core-auth` fra rodens
  `js-githubmodels` `package.json` filer. Hævede minimumsversionen for Python `openai` til `>=1.66.0` (Responses API).

## [2026-07-16] — Indholdsvalidering + billedaktiver til lektion 09

### Ændret

- **Lektion 10 (AI-apps med lidt eller ingen kode):** opdaterede to forældede `docs.microsoft.com/powerapps/...` Dataverse-
  links til de aktuelle `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (bekræftede, fungerende).
- **Lektion 17 (AI-agenter):** moderniserede et forældet modeleeksempel (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) og et pladsholdernavn på en udrulning i Agent Framework-eksemplet
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Rodmappen `README.md`:** tilføjede det manglende `?WT.mc_id=academic-105485-koreyst` sporings-id til
  *Microsoft for Startups-* linket.
- **Billedaktiver til lektion 09** blev genereret igen med `gpt-image` modellen: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, og
  `images/startup.png` (redigeringseksemplets før-/og efterbillede blev fremstillet via et faktisk
  `client.images.edit` kald med en genereret maske).

### Valideret

- Gennemgik README-filerne for lektion 01, 03, 05, 12, 14 og 16 — alle er opdaterede med (korrekt Microsoft Foundry-
  navngivning og links); ingen ændringer nødvendige.
- Kørte en fuld Markdown-validering af alle 41 Markdown-filer i repoet (oversættelser undtaget) for at finde
  forældede dokumentationsstier, `/en-us/` Microsoft-lokaliteter, forældede produkt-/og modelnavne, manglende sporings-
  id'er og ødelagte relative links til/billeder. Kun det ene *Microsoft for Startups-* sporings-id-problem kunne
  afhjælpes; alle andre markeringer blev bekræftet som falske positiver (automatisk genererede oversættelseslinks,
  kommenterede pladsholdere og strukturelle `/en/` URL'er fra tredjeparter).

## [2026-07-15] — Lektion 09 (Billedapplikationer) Omskrivning til GPT Image-modeller

### Ændret

- **Omskrev lektion 09, "Opbygning af applikationer til billedgenerering"** med udgangspunkt i den aktuelle **`gpt-image`**
  modelfamilie (standard **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` også generelt tilgængelig), og erstattede det
  forældede DALL·E 2-/og 3-indhold. Vigtige rettelser:
  - `gpt-image` modeller returnerer billedet som **base64 (`b64_json`)**, ikke som en URL. Opdaterede alle eksempler, så de bruger
    `base64.b64decode(...)` i stedet for at downloade en `url` med `requests`.
  - Opdaterede billed-API-versionen til `2025-04-01-preview`.
  - Erstattede det opdigtede afsnit om "temperature" (billedmodeller understøtter ikke `temperature`) og det
    billedindhold, der kun gælder DALL·E 2: **variationer** med et afsnit om **billedredigering** (masker/inpainting) .
  - Opdaterede `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, begge
    opgavenotebooks (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), og .NET- `.dib` notebooken.

### Fjernet

- Slettede de forældede `python/aoai-app-variation.py` og `python/oai-app-variation.py` eksempler
  (`images.create_variation` er kun til DALL·E 2 og understøttes ikke af `gpt-image`).
- Slettede 4 forældreløse billedaktiver, der var knyttet til det fjernede afsnit om sammenligning af temperatur
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Fjernede den unødvendige `requests` afhængighed fra lektionens Python-eksempler og requirements-filer.

### Valideret

- Kørte `aoai-app.py` fra start til slut mod en udrullet `gpt-image-1.5` model og bekræftede, at base64-
  afkodnings-/og lagringsforløbet producerer en PNG. Notebooks blev bekræftet som gyldig JSON.

## [2026-07-14] — Opdatering af standardmodel + vejledning om ræsonneringsmodeller

### Ændret

- **Standardchatmodellen `gpt-4o-mini` → `gpt-5-mini`** i pensummets eksempler, der kan køres,
  dokumentation og konfiguration. Ændringen skyldes modellernes livscyklusstatus: På Microsoft Foundry
  `gpt-4o-mini` (udfases den 2026-10-01) og hele `gpt-4.1` familien (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, udfases den 2026-10-14) er **under udfasning**, hvorimod **GPT-5-familien
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) er generelt tilgængelig** (udfases den 2027-02-06). Opdaterede:
  - `.env.copy`, `00-course-setup/03-providers.md` (anbefalet udrulning og `az cognitiveservices`
    udrulningskommandoer), samt README-filerne til lektion 04, 06, 07 og 15.
  - Python-eksemplerne i lektion 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) og scripts til lektion 08.
  - TypeScript- / og JavaScript-eksemplerne i lektion 06, 07 og 11 samt `.dib` .NET-notebooks til
    lektion 06 og 07.
  - Opgavenotebooks i lektion 04, 06, 07 og 11 (kodeceller), samt `shared/python/api_utils.py`
    eksempler i docstrings.
- **Vejledning om parametre til ræsonneringsmodeller (ny).** `gpt-5-mini` er en *ræsonnerings-* model: den **understøtter ikke**
  og bruger `temperature`/`top_p`, men bruger `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) i stedet for `max_tokens`. Derfor:
  - Fjernede `temperature`/`top_p`/`max_tokens` fra eksempler, der nu som standard bruger `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README-filen til RAG i lektion 15).
  - Tilføjede en **"Ræsonneringsmodeller bruger ikke `temperature`"** note til lektion 06, der forklarer, at
    ræsonneringsmodeller styres med **prompt engineering + ræsonneringskontroller** i stedet for
    samplingparametre, mens `temperature`/`top_p` fortsat er gyldige for modeller uden ræsonnering
    (GPT-4.x, Mistral, Llama, Phi, åbne modeller).
- **`gpt-5-mini` bruges ikke i selvstudiet om finjustering (lektion 18).** GPT-5 understøtter kun
  finjustering med forstærkningslæring (RFT); gennemgangen af supervised fine-tuning i lektion 18 (SFT) beholder
  `gpt-4.1-mini`, som understøtter SFT/DPO.
- **Temperature-demoer bruger en Llama-model.** For fortsat at kunne undervise i `temperature` (hvilke ræsonneringsmodeller
  afviser), bruges en `Llama-3.3-70B-Instruct` model via Foundry Models-slutpunktet. Tilføjede en ny
  `AZURE_INFERENCE_CHAT_MODEL` variabel til `.env.copy`; notebooks til lektion 04/06 `githubmodels` og
  eksemplet `06` `js-githubmodels` læser den (falder tilbage til `Llama-3.3-70B-Instruct`) og bevarer deres
  `temperature`/`top_p`/`max_tokens` demoer.
- **JS- / .NET-eksempler opdateret til GPT-5.** Fjernede `temperature`/`top_p`/`max_tokens` fra GPT-5-
  eksemplerne (`06` `recipe-app` TypeScript-, `06` `.dib` .NET – hvilket også øger `MaxOutputTokenCount`
  så ræsonneringsoutput ikke afkortes). `06` `js-githubmodels` Eksemplet
  temperaturdemo. Noten `.dib` forklarer, at `Azure.AI.Inference` + en Llama-model er måden at
  demonstrere `Temperature` i .NET.
- Beholdt `gpt-4o-mini` / `gpt-5-mini` hvor de stadig er korrekte: `tiktoken` referencer til tokenkodning
  tilgængelighedslister for modelkataloget og talemodeller i lektion 02 (`gpt-4o-transcribe`).
- Lektion 20's (Mistral-) og lektion 21's (Meta-) eksempler beholder `temperature`/`max_tokens` fordi de bruger
  Mistral-/og Llama-modeller, som understøtter disse parametre.

## [2026-07-06] — Opdatering og modernisering af indhold

En omfattende opdatering, der sikrer, at pensummet er korrekt for 2026: moderne API'er, aktuelle produkt- og
modelnavne, opdateret vejledning om udbydere og nye værktøjer til udvikleroplevelsen.

### Tilføjet

- **Microsoft Agent Framework-** afsnit i lektion `17-ai-agents` om enkeltstående chatagenter,
  værktøjer,/funktionskald, Azure OpenAI- (og Microsoft Foundry-) konfiguration samt orkestrering af arbejdsgange med flere agenter
  orkestrering af arbejdsgange (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** beskrevet som en offline- / udbyder på enheden (sammen med Ollama) i lektion
  `00-course-setup/03-providers.md` og lektion `19-slm`.
- **Kontinuerlige integrationsarbejdsgange**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (håndhæves for det vedligeholdte `shared/`
    modul og er vejledende for resten af pensummet), en vejledende ESLint-kontrol og et pytest-job.
  - `.github/workflows/security.yml` — CodeQL-analyse (Python + JavaScript/TypeScript) samt
    afhængighedsgennemgang ved pull requests.
- **Testpakke** under `tests/` — 41 pytest-tests, der dækker det fælles hjælpemodul.
- **Migreringsfærdighed for Azure OpenAI → Responses API** under
  `.github/skills/azure-openai-to-responses/` blev brugt som vejledning til API-migreringen.

### Ændret

- **Chat Completions API → Responses API** i alle Python- og TypeScript-chateksempler
  (`client.responses.create(...)` → `response.output_text`), herunder lektion 04, 06, 07, 11,
  15 og 18 samt deres README-filer.
- **GitHub Models → Microsoft Foundry Models** i løbende tekst, links og eksempler. GitHub Models
  udgår ved udgangen af juli 2026; eksemplerne peger nu på Microsoft Foundry-modelkataloget og bruger
  de `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` miljøvariabler.
- **`.env.copy`, `AGENTS.md`, og udbyderdokumentationen** er opdateret, så den afspejler, at Azure OpenAI nu er en del af
  Microsoft Foundry, og standard-API-versionen er hævet til `2024-10-21`.
- **TypeScript-eksempler** (lektion 06, 07, 08, 11) er migreret væk fra det udfasede `@azure/openai`
  beta-SDK'et til pakken `openai` pakken (chatapps bruger Responses API; søgeappen bruger
  indlejringsklienten).
- **..NET-notebooks** (`dotnet/*.dib`) standardiseret til `Azure.AI.OpenAI` **2.1.0**: lektion 06 og 07
  bruger `ChatClient` API'et, lektion 08 bruger `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), og
  lektion 09 bruger `ImageClient` (`GenerateImage`) med `gpt-image-1`, som erstatter den ældre
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` fra `1.0.0-beta.9`.
- **Modernisering af produktnavne**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lektion 14, 16, 17) og "Bing" → **Microsoft Copilot** (lektion 12), hvor disse henviste til de
  aktuelle produkter.
- **DevContainer** (`.devcontainer/`) leveres nu med Pylance, Black, Ruff, ESLint, Prettier og Copilot
  udvidelser, aktiverer formatering ved gemning og installerer `ruff`, `black`, `mypy`, og `pytest` så CI
  kontrollerne kan reproduceres lokalt.
- **Billedgenerering** (lektion 09) anbefaler `gpt-image-1` til Azure (Azure-kataloget har fjernet
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** opdateret, så det afspejler udført arbejde (API-migrering, CI,
  DevContainer, tests) og aktuelle oplysninger (oversættelserne udføres automatisk af
  Azure Co-op Translator; Assistants API er afløst af Responses API).

### Rettet

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` returnerer nu en
  tom streng ved input, der kun består af blanktegn, i stedet for at udløse fejlen "for kort" (i overensstemmelse med
  `None` tilfældet). Fundet og dækket af den nye testpakke.
- **Billedgenereringseksemplerne i lektion 09** — rettede faktiske fejl: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  og en variabel, der overskyggede `openai` modulet.
- **RAG-notebooken i lektion 15** — reparerede klientopsætningen, erstattede det fjernede `DataFrame.append`
  med `pd.concat`, og moderniserede brugen af det ældre SDK.
- Udfasede / udgåede modelnavne (`gpt-3.5-turbo`, `gpt-35-turbo`) erstattet med `gpt-4o-mini`
  i aktive eksempler; historiske resultater af finjustering i lektion 18 blev bevaret og kommenteret
  i stedet for at blive omskrevet.

### Udfasede / Bemærkninger

- **Eksempler på Microsoft Foundry Models** der bruger `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK'et (`client.complete()`) — `githubmodels-*` og `js-githubmodels` eksemplerne og lektion 19, 20,
  og 21 — forbliver på Model Inference API'et, som **ikke** understøtter Responses API. Disse er
  bevidst beholdt på dette SDK.
- `AzureOpenAI()` bevidst bevaret, hvor det stadig er passende (indlejringer og billedgenerering),
  da disse arbejdsgange ikke er en del af migreringen til Responses API.
- `text-embedding-ada-002` referencerne beholdes, hvor et forudberegnet indlejringsindeks afhænger af dem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->