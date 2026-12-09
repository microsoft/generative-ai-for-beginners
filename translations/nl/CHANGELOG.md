# Wijzigingslogboek

Alle opmerkelijke wijzigingen in het curriculum Generative AI for Beginners worden in dit bestand gedocumenteerd.

De indeling is gebaseerd op [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Omdat dit een
leercurriculum is en geen softwarepakket met versies, zijn de vermeldingen per datum gegroepeerd.

## [2026-12-04] — Les 17 over agentontwikkeling vernieuwd

### Gewijzigd

- Microsoft Agent Framework is het primaire framework voor les 17 gemaakt. Dit vervangt de verouderde
  tutorials over executors en onderzoeksprojecten door Foundry Models, beheerde agent-
  levenscycli, machtigingen voor hulpprogramma's, waarneembaarheid en een workflow voor een onderwijsstart-up.
- Voorbeelden met vastgezette Python 3.11+ en een .NET-equivalent toegevoegd, met Entra ID, getypeerde hulpprogramma's
  en opgeslagen sessies; gedeelde installatie-instructies en alternatieve tekst voor afbeeldingen bijgewerkt.
- Gegenereerde vertalingen en metagegevens van afbeeldingen gemarkeerd voor regeneratie via de workflow;
  vertaalde bestanden blijven ongewijzigd.

## [2026-11-03] — Overstappen van de uitgefaseerde Azure AI Inference SDK

### Gewijzigd

- De bèta- `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK is
  [op 2026-08-26 uitgefaseerd](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  De voorbeelden met Microsoft Foundry Models in lessen 04, 06, 07, 08, 11 en 21 (`githubmodels-*` en
  `js-githubmodels`) gebruiken nu de stabiele `openai` SDK met het Foundry- `/openai/v1/` eindpunt:
  `client.responses.create()` voor `gpt-5-mini`, en `client.chat.completions.create()` voor de
  Llama- `temperature` demo's en de Llama-modellen in les 21. Het JS-voorbeeld voor tool-calling in les 11 gebruikt nu
  Responses API- `function_call` / `function_call_output` items.
- `AZURE_INFERENCE_ENDPOINT` is nu de basis-URL van de Foundry-resource
  (`https://<resource-name>.services.ai.azure.com`, zonder `/models` achtervoegsel); voorbeelden voegen toe `/openai/v1/`.
- Verwijderd `azure-ai-inference` uit `requirements.txt`, `pyproject.toml`, en de devcontainer-
  omgeving, en `@azure-rest/ai-inference` / `@azure/core-auth` uit de bestanden in de hoofdmap en
  `js-githubmodels` `package.json` bestanden. Minimumversie van Python verhoogd naar `openai` minimaal `>=1.66.0` (Responses API).

## [2026-07-16] — Inhoudsvalidatie en afbeeldingsmateriaal voor les 09

### Gewijzigd

- **Les 10 (AI-apps zonder code):** twee verouderde `docs.microsoft.com/powerapps/...` Dataverse-
  links bijgewerkt naar de huidige `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (geverifieerde, werkende).
- **Les 17 (AI-agents):** een verouderd modelvoorbeeld gemoderniseerd (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) en een tijdelijke implementatienaam in het Agent Framework-voorbeeld
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Hoofdmap `README.md`:** de ontbrekende `?WT.mc_id=academic-105485-koreyst` tracking-ID toegevoegd aan de
  *Microsoft for Startups-* link.
- **Afbeeldingsmateriaal voor les 09** opnieuw gegenereerd met het `gpt-image` model: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, en
  `images/startup.png` (het voor-en-na-paar van het bewerkingsvoorbeeld is gemaakt via een echte/aanroep
  `client.images.edit` met een gegenereerd masker).

### Gevalideerd

- De README-bestanden voor lessen 01, 03, 05, 12, 14 en 16 gecontroleerd — allemaal actueel, met (de juiste Microsoft Foundry-
  naamgeving en links); geen wijzigingen nodig.
- Een volledige Markdown-validatie uitgevoerd op alle 41 Markdown-bestanden in de repository (vertalingen uitgesloten) op
  verouderde documentatiepaden, `/en-us/` Microsoft-lokalisaties, verouderde product-/modelnamen, ontbrekende tracking-
  ID's en verbroken relatieve links/en afbeeldingen. Alleen de ontbrekende *tracking-ID voor Microsoft for Startups* was een bruikbare bevinding; alle andere meldingen bleken
  onterechte positieven (automatisch gegenereerde vertaal-links,
  uitgecommentarieerde tijdelijke aanduidingen en structurele URL's van derden `/en/` structurele URL's).

## [2026-07-15] — Les 09 (Afbeeldingstoepassingen) Herschreven voor GPT Image-modellen

### Gewijzigd

- **Les 09 "Toepassingen voor afbeeldingsgeneratie bouwen" herschreven"** rond de huidige **`gpt-image`**
  modellenfamilie (standaard **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` ook algemeen beschikbaar), ter vervanging van de
  verouderde inhoud over DALL·E 2/en 3. Belangrijkste correcties:
  - `gpt-image` modellen retourneren de afbeelding als **base64 (`b64_json`)**, en niet als URL. Alle voorbeelden bijgewerkt om
    `base64.b64decode(...)` te gebruiken in plaats van een `url` te downloaden met `requests`.
  - De versie van de afbeeldings-API verhoogd naar `2025-04-01-preview`.
  - De verzonnen sectie over ‘temperature’ vervangen (afbeeldingsmodellen accepteren geen `temperature`) en de
    alleen voor DALL·E 2 geldende sectie over afbeeldings- **variaties** vervangen door een sectie over **afbeeldingsbewerking** (maskers/en inpainting) .
  - Bijgewerkt `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, beide
    opdrachtenotitieboeken (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)en het .NET- `.dib` notitieboek.

### Verwijderd

- De verouderde `python/aoai-app-variation.py` en `python/oai-app-variation.py` voorbeelden verwijderd
  (`images.create_variation` is alleen beschikbaar voor DALL·E 2 en wordt niet ondersteund door `gpt-image`).
- Vier verweesde afbeeldingsbestanden verwijderd die hoorden bij de verwijderde sectie over temperatuurvergelijkingen
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- De overbodige `requests` afhankelijkheid verwijderd uit de Python-voorbeelden en requirements van de les.

### Gevalideerd

- Van begin tot eind uitgevoerd `aoai-app.py` met een geïmplementeerd `gpt-image-1.5` model en bevestigd dat de base64-
  decodering en/opslag een PNG oplevert. Bevestigd dat de notitieboeken geldige JSON zijn.

## [2026-07-14] — Standaardmodel bijgewerkt en richtlijnen voor redeneermodellen

### Gewijzigd

- **Standaardchatmodel `gpt-4o-mini` → `gpt-5-mini`** in uitvoerbare voorbeelden in het hele curriculum,
  documentatie en configuratie. Dit is ingegeven door de levenscyclusstatus van modellen: op Microsoft Foundry
  `gpt-4o-mini` (wordt op 2026-10-01 uitgefaseerd) en de volledige `gpt-4.1` familie (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`worden op 2026-10-14 uitgefaseerd) en zijn **aan het uitfaseren**, terwijl de **GPT-5-familie
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) algemeen beschikbaar is** (wordt op 2027-02-06 uitgefaseerd). Bijgewerkt:
  - `.env.copy`, `00-course-setup/03-providers.md` (aanbevolen implementatie en `az cognitiveservices`
    implementatieopdrachten), en de README-bestanden voor lessen 04, 06, 07 en 15.
  - Python-voorbeelden in les 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) en scripts voor les 08.
  - TypeScript- / JavaScript-voorbeelden in lessen 06, 07 en 11, en de `.dib` .NET-notitieboeken voor
    lessen 06 en 07.
  - Opdrachtenotitieboeken in lessen 04, 06, 07 en 11 (codecellen), plus `shared/python/api_utils.py`
    voorbeelden in docstrings.
- **Richtlijnen voor parameters van redeneermodellen (nieuw).** `gpt-5-mini` is een *redeneer-* model: het **ondersteunt**
  niet `temperature`/`top_p`, en gebruikt `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) in plaats van `max_tokens`. Daarom:
  - Verwijderd `temperature`/`top_p`/`max_tokens` uit voorbeelden die nu standaard `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`gebruiken, en uit de RAG-README van les 15).
  - Een **"Redeneermodellen gebruiken geen `temperature`"** opmerking toegevoegd aan les 06, met uitleg dat
    redeneermodellen worden gestuurd met **prompt engineering en redeneerinstellingen** in plaats van
    samplingparameters, terwijl `temperature`/`top_p` geldig blijven voor niet-redeneermodellen
    (GPT-4.x, Mistral, Llama, Phi en open modellen).
- **`gpt-5-mini` wordt niet gebruikt voor de tutorial over fine-tuning (les 18).** GPT-5 ondersteunt alleen
  reinforcement fine-tuning (RFT); in de les 18-uitleg over supervised fine-tuning (SFT) blijft
  `gpt-4.1-mini`, dat SFT ondersteunt/en DPO.
- **Temperatuurdemo's gebruiken een Llama-model.** Om te blijven laten zien `temperature` (welke redeneermodellen
  afwijzen), wordt een `Llama-3.3-70B-Instruct` model gebruikt via het Foundry Models-eindpunt. Een nieuwe
  `AZURE_INFERENCE_CHAT_MODEL` variabele toegevoegd aan `.env.copy`; de notitieboeken van les 04 en/06 `githubmodels` het
  voorbeeld `06` `js-githubmodels` lezen deze uit (met terugval op `Llama-3.3-70B-Instruct`) en behouden hun
  `temperature`/`top_p`/`max_tokens` demo's.
- **JS- / .NET-voorbeelden bijgewerkt voor GPT-5.** Verwijderd `temperature`/`top_p`/`max_tokens` uit de GPT-5-
  voorbeelden (`06` `recipe-app` TypeScript- en `06` `.dib` .NET-voorbeelden — hiermee wordt ook `MaxOutputTokenCount`
  verhoogd, zodat redeneeruitvoer niet wordt afgekapt). Het `06` `js-githubmodels` voorbeeld gebruikt nu Llama om de
  temperatuurdemo te behouden. De `.dib` notities vermelden dat `Azure.AI.Inference` + een Llama-model de manier is om
  te demonstreren `Temperature` in .NET.
- Behouden `gpt-4o-mini` / `gpt-5-mini` waar ze nog correct zijn: `tiktoken` verwijzingen naar token-encoding
  lijsten met beschikbare modellen in de catalogus en spraakmodellen in les 02 (`gpt-4o-transcribe`).
- De (Mistral-) en (Meta-) voorbeelden in les 20 en 21 behouden `temperature`/`max_tokens` omdat ze gericht zijn op
  Mistral-/en Llama-modellen, die deze parameters ondersteunen.

## [2026-07-06] — Vernieuwing en modernisering van de inhoud

Een brede vernieuwing om het curriculum actueel te houden voor 2026: moderne API's, actuele product- en
modelnamen, bijgewerkte richtlijnen voor aanbieders en nieuwe hulpmiddelen voor ontwikkelaars.

### Toegevoegd

- **Sectie over Microsoft Agent Framework** in les `17-ai-agents` over enkelvoudige chatagents,
  hulpprogramma's/functieaanroepen, Azure OpenAI- (en Microsoft Foundry-) configuratie en orkestratie van workflows met meerdere agents
  workfloworkestratie (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** gedocumenteerd als offline / provider op het apparaat (naast Ollama) in les
  `00-course-setup/03-providers.md` en les `19-slm`.
- **Workflows voor continue integratie**:
  - `.github/workflows/code-quality.yml` — Ruff en Black (verplicht voor de onderhouden `shared/`
    module, adviserend voor de rest van het curriculum), een adviserende ESLint-controle en een pytest-taak.
  - `.github/workflows/security.yml` — CodeQL-analyse (Python en JavaScript-/TypeScript-) en
    afhankelijkheidscontrole bij pull-aanvragen.
- **Testsuite** met `tests/` — 41 pytest-tests voor de gedeelde utiliteitsmodule.
- **Migratievaardigheid voor Azure OpenAI → Responses API** toegevoegd
  `.github/skills/azure-openai-to-responses/` gebruikt als leidraad voor de API-migratie.

### Gewijzigd

- **Chat Completions API → Responses API** in alle chatvoorbeelden voor Python en TypeScript
  (`client.responses.create(...)` → `response.output_text`), waaronder lessen 04, 06, 07 en 11,
  15 en 18, plus de bijbehorende README-bestanden.
- **GitHub Models → Microsoft Foundry Models** in proza, links en voorbeelden. GitHub Models
  wordt eind juli 2026 uitgefaseerd; voorbeelden verwijzen nu naar de modelcatalogus van Microsoft Foundry en gebruiken
  de `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` omgevingsvariabelen.
- **`.env.copy`, `AGENTS.md`, en de providerdocumentatie** bijgewerkt om weer te geven dat Azure OpenAI nu onderdeel is
  van Microsoft Foundry, en de standaard-API-versie is verhoogd naar `2024-10-21`.
- **TypeScript-voorbeelden** (lessen 06, 07, 08, 11) gemigreerd van de verouderde `@azure/openai`
  bèta-SDK naar het `openai` pakket (chatapps gebruiken de Responses API; de zoekapp gebruikt de
  embeddingsclient).
- **..NET-notebooks** (`dotnet/*.dib`) gestandaardiseerd op `Azure.AI.OpenAI` **2.1.0**: lessen 06 en 07
  gebruiken de `ChatClient` API, les 08 gebruikt `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), en
  les 09 gebruikt `ImageClient` (`GenerateImage`) met `gpt-image-1`, ter vervanging van de verouderde
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` van `1.0.0-beta.9`.
- **Modernisering van productnamen**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lessen 14, 16, 17) en "Bing" → **Microsoft Copilot** (les 12), waar die verwezen naar de
  huidige producten.
- **DevContainer** (`.devcontainer/`) levert nu Pylance, Black, Ruff, ESLint, Prettier en Copilot
  extensies, schakelt formatteren bij opslaan in en installeert `ruff`, `black`, `mypy`, en `pytest` zodat de CI
  controles lokaal kunnen worden nagebootst.
- **Afbeeldingen genereren** (les 09) beveelt `gpt-image-1` aan voor Azure (de Azure-catalogus heeft verwijderd
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** bijgewerkt om afgerond werk weer te geven (API-migratie, CI,
  DevContainer, tests) en actuele informatie (vertalingen worden automatisch geproduceerd door de
  Azure Co-op Translator; de Assistants API is vervangen door de Responses API).

### Vastgezet

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` geeft nu een
  lege tekenreeks terug voor invoer die alleen uit witruimte bestaat, in plaats van een foutmelding dat de invoer "te kort" is (in overeenstemming met het
  `None` geval). Gevonden en afgedekt door de nieuwe testsuite.
- **Afbeeldingsvoorbeelden van les 09** — echte fouten gecorrigeerd: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  en een variabele die de `openai` module overschaduwde.
- **RAG-notebook van les 15** — de clientconfiguratie hersteld, de verwijderde `DataFrame.append`
  vervangen door `pd.concat`, en het gebruik van de verouderde SDK gemoderniseerd.
- Verouderde / uitgefaseerde modelnamen (`gpt-3.5-turbo`, `gpt-35-turbo`) vervangen door `gpt-4o-mini`
  in actieve voorbeelden; historische resultaten van fine-tuning in les 18 zijn behouden en van toelichting voorzien
  in plaats van herschreven.

### Verouderde / Opmerkingen

- **Voorbeelden van Microsoft Foundry Models** die de `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) gebruiken — de `githubmodels-*` en `js-githubmodels` voorbeelden en lessen 19, 20,
  en 21 — blijven de Model Inference API gebruiken, die **geen** ondersteuning biedt voor de Responses API. Deze zijn
  bewust op die SDK gehouden.
- `AzureOpenAI()` wordt bewust behouden waar dat nog passend is (embeddings en het genereren van afbeeldingen),
  aangezien die workflows geen deel uitmaken van de migratie naar de Responses API.
- `text-embedding-ada-002` verwijzingen blijven behouden wanneer een vooraf berekende embeddingindex ervan afhankelijk is.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->