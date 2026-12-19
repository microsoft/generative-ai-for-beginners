# Ændringslog

Alle bemærkelsesværdige ændringer i pensummet Generative AI for Beginners dokumenteres i denne fil.

Formatet er baseret på [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Da dette er et
læringspensum snarere end en versionsstyret softwarepakke, er posterne grupperet efter dato.

## [2026-12-04] — Opdatering af lektion 17 om agentudvikling

### Ændret

- Microsoft Agent Framework blev gjort til det primære framework i lektion 17, som erstatter de forældede
  vejledninger om executor og forskningsprojekter med Foundry Models, administrerede agenters
  livscyklusser, værktøjstilladelser, observerbarhed og en arbejdsgang for en uddannelsesstartup.
- Tilføjet fastlåste Python 3.11+-eksempler og en tilsvarende .NET-version med Entra ID, typede værktøjer
  og vedvarende sessioner; fælles vejledning til opsætning og alternativ tekst til billeder blev opdateret.
- Markerede genererede oversættelser og billedmetadata til regenerering i arbejdsgangen;
  oversatte filer forbliver uændrede.

## [2026-11-03] — Migrering væk fra det udfasede Azure AI Inference SDK

### Ændret

- Betaversionen af `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK'et blev
  [udfaset den 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Eksemplerne med Microsoft Foundry Models i lektion 04, 06, 07, 08, 11 og 21 (`githubmodels-*` og
  `js-githubmodels`) bruger nu det stabile `openai` SDK mod Foundry- `/openai/v1/` slutpunktet:
  `client.responses.create()` til `gpt-5-mini`, og `client.chat.completions.create()` til
  Llama `temperature` demoerne og Llama-modellerne i lektion 21. JS-eksemplet med værktøjskald i lektion 11 bruger nu
  Responses API `function_call` / `function_call_output` elementer.
- `AZURE_INFERENCE_ENDPOINT` er nu basis-URL'en for Foundry-ressourcen
  (`https://<resource-name>.services.ai.azure.com`, uden `/models` suffiks); eksemplerne tilføjer `/openai/v1/`.
- Fjernet `azure-ai-inference` fra `requirements.txt`, `pyproject.toml`, og udviklingscontainerens
  miljø samt `@azure-rest/ai-inference` / `@azure/core-auth` fra rodens
  `js-githubmodels` `package.json` filer. Hævede minimumsversionen af Python `openai` til `>=1.66.0` (Responses API).

## [2026-07-16] — Indholdsvalidering + billedressourcer til lektion 09

### Ændret

- **Lektion 10 (AI-apps med lav kode):** fik opdateret to forældede `docs.microsoft.com/powerapps/...` Dataverse
  links til de aktuelle `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (bekræftede, fungerende).
- **Lektion 17 (AI-agenter):** fik moderniseret et forældet modeleksempel (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) og et pladsholdernavn på implementeringen i Agent Framework-eksemplet
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Rodmappen `README.md`:** fik tilføjet det manglende `?WT.mc_id=academic-105485-koreyst` sporings-id til
  *Microsoft for Startups-* linket.
- **Billedressourcerne til lektion 09** blev genskabt med `gpt-image` modellen: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, og
  `images/startup.png` (før/efter-parret i redigeringseksemplet blev fremstillet via et reelt/kald
  `client.images.edit` med en genereret maske).

### Valideret

- Gennemgik README-filerne til lektion 01, 03, 05, 12, 14 og 16 — alle er aktuelle (med korrekt Microsoft Foundry-
  navngivning og links); ingen ændringer nødvendige.
- Udførte en fuld validering af Markdown på alle 41 Markdown-filer i repositoriet (oversættelser udelukket) for
  forældede dokumentationsstier, `/en-us/` Microsoft-lokaliteter, forældede produkt-/og modelnavne, manglende sporings-
  id'er og ødelagte relative links/til billeder. Kun det ene *sporings-id-mellemrum for Microsoft for Startups* kunne løses; alle andre markeringer var bekræftede falske positiver
  — (autogenererede oversættelseslinks,
  udkommenterede pladsholdere og tredjeparters `/en/` strukturelle URL'er).

## [2026-07-15] — Lektion 09 (billedapplikationer) omskrevet til GPT Image-modeller

### Ændret

- **Lektion 09, "Opbygning af billedgenereringsapplikationer"** blev omskrevet med udgangspunkt i den aktuelle **`gpt-image`**
  modelfamilie (standard **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` også generelt tilgængelig), og det
  forældede indhold om DALL·E 2/3 blev erstattet. Vigtige rettelser:
  - `gpt-image` modeller returnerer billedet som **base64 (`b64_json`)**, alle eksempler blev opdateret, så de bruger
    `base64.b64decode(...)` i stedet for at downloade en `url` med `requests`.
  - Billed-API-versionen blev hævet til `2025-04-01-preview`.
  - Det opdigtede afsnit om "temperature" blev erstattet (billedmodeller understøtter ikke `temperature`) og det
    udelukkende DALL·E-2-baserede billed- **variationer** indhold med et afsnit om **billedredigering** (masker/inpainting) .
  - Opdateret `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, begge
    opgave-notesbøger (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)samt .NET- `.dib` notesbogen.

### Fjernet

- De forældede `python/aoai-app-variation.py` og `python/oai-app-variation.py` eksempler blev slettet
  (`images.create_variation` er kun til DALL·E 2 og understøttes ikke af `gpt-image`).
- Slettede 4 forældreløse billedressourcer, der var knyttet til det fjernede afsnit med sammenligning af temperature
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Den unødvendige `requests` afhængighed blev fjernet fra lektionens Python-eksempler og kravfil.

### Valideret

- Kørte `aoai-app.py` fra start til slut mod en implementeret `gpt-image-1.5` model og bekræftede, at base64-
  afkodnings-/og lagringsprocessen opretter en PNG. Det blev bekræftet, at notesbøgerne er gyldig JSON.

## [2026-07-14] — Opdatering af standardmodel + vejledning om ræsonneringsmodeller

### Ændret

- **Standard-chatmodellen `gpt-4o-mini` → `gpt-5-mini`** på tværs af pensummets eksempler, der kan køres,
  dokumentation og konfiguration. Ændringen skyldtes modellernes livscyklusstatus: På Microsoft Foundry
  `gpt-4o-mini` (udfases den 2026-10-01) og hele `gpt-4.1` familien (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, udfases den 2026-10-14) er **under udfasning**, mens **GPT-5-familien
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) er generelt tilgængelig** (udfases den 2027-02-06). Opdateret:
  - `.env.copy`, `00-course-setup/03-providers.md` (anbefalet implementering og `az cognitiveservices`
    implementeringskommandoer), samt README-filerne til lektion 04, 06, 07 og 15.
  - Python-eksempler i lektion 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) og scripts til lektion 08.
  - TypeScript- / og JavaScript-eksempler i lektion 06, 07 og 11 samt `.dib` .NET-notesbøgerne til
    lektion 06 og 07.
  - Opgave-notesbøgerne i lektion 04, 06, 07 og 11 (kodeceller)samt `shared/python/api_utils.py`
    eksempler i docstrings.
- **Vejledning om parametre til ræsonneringsmodeller (Den nye).** `gpt-5-mini` er en *ræsonnerings-* model: Den **understøtter ikke**
  og bruger `temperature`/`top_p`, men anvender `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) i stedet for `max_tokens`. Derfor:
  - Fjernet `temperature`/`top_p`/`max_tokens` fra eksempler, der nu som standard bruger `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, og fra README-filen til RAG i lektion 15).
  - Tilføjet en **"Ræsonneringsmodeller bruger ikke `temperature`"** bemærkning i lektion 06, der forklarer, at
    ræsonneringsmodeller styres med **prompt engineering + ræsonneringskontroller** i stedet for
    samplingparametre, som stadig `temperature`/`top_p` er gyldige for modeller uden ræsonnering
    (GPT-4.x, Mistral, Llama, Phi, åbne modeller).
- **`gpt-5-mini` bruges ikke til vejledningen om finjustering (lektion 18).** GPT-5 understøtter kun
  forstærkningsbaseret finjustering (RFT); gennemgangen af overvåget finjustering i lektion 18 (SFT) beholder
  `gpt-4.1-mini`, som understøtter SFT/DPO.
- **Temperature-demoer bruger en Llama-model.** For fortsat at lære om `temperature` (hvilke ræsonneringsmodeller
  afviser)bruges en `Llama-3.3-70B-Instruct` model via Foundry Models-slutpunktet. Tilføjet en ny
  `AZURE_INFERENCE_CHAT_MODEL` variabel til `.env.copy`; notesbøgerne i lektion 04 og/06 `githubmodels` eksemplet
  læser den `06` `js-githubmodels` ind (med reserveværdien `Llama-3.3-70B-Instruct`) og bevarer deres
  `temperature`/`top_p`/`max_tokens` demoer.
- **JS- / .NET-eksempler opdateret til GPT-5.** Fjernet `temperature`/`top_p`/`max_tokens` fra GPT-5-
  eksemplerne (`06` `recipe-app` TypeScript- `06` `.dib` .NET — hvilket også hæver `MaxOutputTokenCount`
  så ræsonneringsoutput ikke afkortes). `06` `js-githubmodels` Eksemplet bruger nu Llama for at bevare sin
  temperature-demo. I `.dib` bemærkes det, at `Azure.AI.Inference` + en Llama-model er måden at
  demonstrere `Temperature` i .NET.
- Beholdt `gpt-4o-mini` / `gpt-5-mini` hvor de stadig er korrekte: `tiktoken` referencer til tokenkodning
  lister over tilgængelighed i modelkataloget og talemodeller i lektion 02 (`gpt-4o-transcribe`).
- Eksemplerne med Mistral i lektion 20 (Mistral) og Meta i lektion 21 (Meta) beholder `temperature`/`max_tokens` da de er målrettet
  Mistral-/og Llama-modeller, der understøtter disse parametre.

## [2026-07-06] — Opdatering af indholdsmodernisering

En bred opdatering, der sikrer, at pensummet er korrekt for 2026: moderne API'er, aktuelle produktnavne og
modelnavne, opdateret vejledning om udbydere og nye værktøjer til udvikleroplevelsen.

### Tilføjet

- **Microsoft Agent Framework-** afsnit i lektion `17-ai-agents` om enkeltstående chatagenter,
  værktøjer/funktionskald, Azure OpenAI- (Microsoft Foundry-) konfiguration og orkestrering af multiagent-
  arbejdsgange (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** dokumenteret som en offline- / udbyder på enheden (sammen med Ollama) i
  `00-course-setup/03-providers.md` og lektion `19-slm`.
- **Arbejdsgange for kontinuerlig integration**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (håndhæves for det vedligeholdte `shared/`
    modul og er vejledende for resten af pensummet), med et vejledende ESLint-tjek og et pytest-job.
  - `.github/workflows/security.yml` — CodeQL-analyse (Python + JavaScript-/og TypeScript-) samt
    afhængighedsgennemgang ved pull requests.
- **Testpakke** under `tests/` — 41 pytest-tests, der dækker det fælles hjælpemodul.
- **Azure OpenAI → Responses API-migreringsfærdighed** under
  `.github/skills/azure-openai-to-responses/` blev brugt til at vejlede API-migreringen.

### Ændret

- **Chat Completions API → Responses API** på tværs af alle Python- og TypeScript-chat-eksempler
  (`client.responses.create(...)` → `response.output_text`), herunder lektion 04, 06, 07, 11,
  15 og 18 samt deres README-filer.
- **GitHub Models → Microsoft Foundry Models** gennemgående i brødtekst, links og eksempler. GitHub Models
  udgår ved udgangen af juli 2026; eksemplerne henviser nu til Microsoft Foundry-modelkataloget og bruger
  de `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` miljøvariabler.
- **`.env.copy`, `AGENTS.md`, og udbyderdokumentationen** opdateret, så den afspejler, at Azure OpenAI nu er en del af
  Microsoft Foundry, og standard-API-versionen er hævet til `2024-10-21`.
- **TypeScript-eksempler** (lektion 06, 07, 08, 11) er migreret væk fra det forældede `@azure/openai`
  betaværktøjssæt til `openai` pakken (chatapps bruger Responses API; søgeappen bruger
  embeddings-klienten).
- **.NET-notesbøger** (`dotnet/*.dib`) standardiseret til `Azure.AI.OpenAI` **2.1.0**: lektion 06 og 07
  bruger `ChatClient` API'et, lektion 08 bruger `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), og
  lektion 09 bruger `ImageClient` (`GenerateImage`) med `gpt-image-1`, som erstatter det gamle
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` fra `1.0.0-beta.9`.
- **Modernisering af produktnavne**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lektion 14, 16, 17) og "Bing" → **Microsoft Copilot** (lektion 12), hvor disse henviste til de
  aktuelle produkter.
- **DevContainer** (`.devcontainer/`) indeholder nu Pylance, Black, Ruff, ESLint, Prettier og Copilot
  udvidelser, aktiverer formatering ved lagring og installerer `ruff`, `black`, `mypy`, og `pytest` så CI
  kontrollerne kan reproduceres lokalt.
- **Billedgenerering** (lektion 09) anbefaler `gpt-image-1` til Azure (Azure-kataloget har fjernet
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** opdateret, så det afspejler det udførte arbejde (API-migrering, CI,
  DevContainer, tests) og aktuelle oplysninger (oversættelser udføres automatisk af
  Azure Co-op Translator; Assistants API er erstattet af Responses API).

### Rettet

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` returnerer nu en
  tom streng for input, der kun består af blanktegn, i stedet for at give en fejl om, at inputtet er "for kort" (i overensstemmelse med
  `None` tilfældet). Fundet og dækket af den nye testpakke.
- **Billedeksemplerne i lektion 09** — rettede faktiske fejl: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  og en variabel, der skyggede for `openai` modulet.
- **RAG-notesbogen i lektion 15** — reparerede klientopsætningen, erstattede det fjernede `DataFrame.append`
  med `pd.concat`, og moderniserede brugen af det gamle SDK.
- Forældede / udgåede modelnavne (`gpt-3.5-turbo`, `gpt-35-turbo`) erstattet med `gpt-4o-mini`
  i aktive eksempler; historiske resultater fra finjustering i lektion 18 blev bevaret og forsynet med noter
  i stedet for at blive omskrevet.

### Forældede / Noter

- **Microsoft Foundry Models-eksempler** der bruger `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK'et (`client.complete()`) — `githubmodels-*` og `js-githubmodels` eksemplerne samt lektion 19, 20,
  og 21 — bruger fortsat Model Inference API, som **ikke** understøtter Responses API. Disse er
  bevidst blevet på det SDK.
- `AzureOpenAI()` bevidst bevaret, hvor det stadig er relevant (embeddings og billedgenerering),
  da disse arbejdsgange ikke er en del af migreringen til Responses API.
- `text-embedding-ada-002` referencer bevares, hvor et forudberegnet embedding-indeks afhænger af dem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->