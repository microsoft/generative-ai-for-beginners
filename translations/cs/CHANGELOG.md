# Protokol změn

V tomto souboru jsou zdokumentovány všechny významné změny kurikula Generative AI for Beginners.

Formát vychází z dokumentu [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Protože jde o
vzdělávací kurikulum, nikoli o verzovaný softwarový balíček, jsou položky řazeny podle data.

## [2026-12-04] — Obnovení vývoje agentů v lekci 17

### Změněno

- Microsoft Agent Framework se stal primárním frameworkem pro lekci 17 a nahradil zastaralé
  kurzy Executor a výzkumného projektu kurzy Foundry Models, spravovanými životními cykly agentů,
  oprávněními nástrojů, pozorovatelností a pracovním postupem pro vzdělávací startup.
- Přidány ukázky pro Python 3.11+ s připnutými verzemi a ekvivalent pro .NET využívající Entra ID, typované nástroje
  a trvalé relace; aktualizovány společné pokyny k nastavení a alternativní texty obrázků.
- Vygenerované překlady a metadata obrázků označeny pro opětovné vygenerování pracovním postupem;
  přeložené soubory zůstávají beze změny.

## [2026-11-03] — Přechod z vyřazeného Azure AI Inference SDK

### Změněno

- Beta verze `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK byla
  [vyřazena 26. 8. 2026](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Ukázky Microsoft Foundry Models v lekcích 04, 06, 07, 08, 11 a 21 (`githubmodels-*` a
  `js-githubmodels`) nyní používají stabilní `openai` SDK vůči koncovému bodu Foundry `/openai/v1/` :
  `client.responses.create()` pro `gpt-5-mini`, a `client.chat.completions.create()` pro
  Llama `temperature` ukázky a modely Llama v lekci 21. Ukázka volání nástrojů JS v lekci 11 nyní používá
  Responses API `function_call` / `function_call_output` položky.
- `AZURE_INFERENCE_ENDPOINT` je nyní základní URL prostředku Foundry
  (`https://<resource-name>.services.ai.azure.com`, bez `/models` přípony); ukázky přidávají `/openai/v1/`.
- Odebráno `azure-ai-inference` z `requirements.txt`, `pyproject.toml`a vývojového kontejneru
  prostředí a `@azure-rest/ai-inference` / `@azure/core-auth` z kořenových souborů a souborů
  `js-githubmodels` `package.json` . Minimální verze Pythonu zvýšena na `openai` verzi `>=1.66.0` (Responses API).

## [2026-07-16] — Ověření obsahu + obrazové podklady lekce 09

### Změněno

- **Lekce 10 (aplikace AI s nízkým množstvím kódu):** aktualizovány dva zastaralé odkazy na `docs.microsoft.com/powerapps/...` Dataverse
  na aktuální `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (ověřené funkční).
- **Lekce 17 (agenti AI):** modernizován zastaralý příklad modelu (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) a zástupný název nasazení v ukázce Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Kořen `README.md`:** doplněno chybějící `?WT.mc_id=academic-105485-koreyst` ID sledování do odkazu na
  *Microsoft for Startups* .
- **Obrazové podklady lekce 09** znovu vytvořeny pomocí `gpt-image` modelu: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`a
  `images/startup.png` (dvojice obrázků před a po v příkladu úprav byla vytvořena skutečným/voláním
  `client.images.edit` s vygenerovanou maskou).

### Ověřeno

- Prověřeny soubory README lekcí 01, 03, 05, 12, 14 a 16 — všechny jsou aktuální a používají (správné názvy a odkazy na Microsoft Foundry
  a); nebyly nutné žádné změny.
- Provedena úplná validace Markdownu napříč všemi 41 soubory Markdown v repozitáři (bez překladů) kvůli
  zastaralým cestám v dokumentaci, `/en-us/` lokalizacím Microsoftu, zastaralým názvům produktů a/modelů, chybějícím ID
  sledování a nefunkčním relativním odkazům/a obrázkům. Pouze jediná mezera v ID sledování *Microsoft for Startups* byla
  opravitelná; všechna ostatní upozornění byla potvrzena jako falešně pozitivní (automaticky generované odkazy na překlady,
  zakomentované zástupné prvky a strukturální adresy URL třetích stran `/en/` strukturální adresy URL).

## [2026-07-15] — Lekce 09 (Aplikace pro práci s obrázky) Přepracování pro modely GPT Image

### Změněno

- **Přepracována lekce 09 „Vytváření aplikací pro generování obrázků"** s využitím aktuální **`gpt-image`**
  řady modelů (výchozí **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` rovněž obecně dostupné)a nahrazen
  obsah pro zastaralé DALL·E 2/a DALL·E 3. Hlavní opravy:
  - `gpt-image` modely vracejí obrázek jako **base64 (`b64_json`)**, Všechny ukázky aktualizovány tak, aby používaly
    `base64.b64decode(...)` místo stahování obrázku `url` s `requests`.
  - Verze rozhraní API pro obrázky zvýšena na `2025-04-01-preview`.
  - Nahrazena smyšlená část „temperature“ (modely obrázků tento parametr nepřijímají `temperature`) a obsah zaměřený na
    obrázky **varianty** pouze pro DALL·E 2 **úpravy obrázků** (maskou/výplně) .
  - Aktualizovány `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`oba
    notebooky se zadáním (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)a notebook .NET `.dib` .

### Odebráno

- Odstraněny zastaralé ukázky `python/aoai-app-variation.py` a `python/oai-app-variation.py` ukázky
  (`images.create_variation` je určen pouze pro DALL·E 2 a není podporován `gpt-image`).
- Odstraněny 4 osiřelé obrazové podklady spojené s odstraněnou částí porovnání teploty
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Odstraněna zbytečná `requests` závislost z ukázek Pythonu v lekci a ze souboru requirements.

### Ověřeno

- Provedeno `aoai-app.py` end-to-end vůči nasazenému modelu `gpt-image-1.5` a potvrzeno, že dekódování base64
  a ukládání/vytvoří soubor PNG. Byla potvrzena platnost JSON notebooků.

## [2026-07-14] — Aktualizace výchozího modelu + pokyny k modelům uvažování

### Změněno

- **Výchozí model chatu `gpt-4o-mini` → `gpt-5-mini`** v spustitelných ukázkách kurikula,
  dokumentaci a konfiguraci. Důvodem byl stav životního cyklu modelu: v Microsoft Foundry
  `gpt-4o-mini` (bude vyřazen 1. 10. 2026) a celá řada `gpt-4.1` modelů (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`bude vyřazena 14. 10. 2026) jsou **ve fázi vyřazování,**, zatímco řada **GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) je obecně dostupná** (a bude vyřazena 6. 2. 2027). Aktualizováno:
  - `.env.copy`, `00-course-setup/03-providers.md` (doporučené nasazení a `az cognitiveservices`
    příkazy pro nasazení)a soubory README lekcí 04, 06, 07 a 15.
  - Ukázky Pythonu v lekci 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) a skripty lekce 08.
  - TypeScript / ukázky JavaScriptu v lekcích 06, 07 a 11 a `.dib` notebooky .NET pro
    lekce 06 a 07.
  - Notebooky se zadáním v lekcích 04, 06, 07 a 11 (buňky s kódem)a také `shared/python/api_utils.py`
    příklady v docstringách.
- **Pokyny k parametrům modelů uvažování (nový).** `gpt-5-mini` je *uvažovací* model: nepodporuje **parametr**
  a používá `temperature`/`top_p`místo něj `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) místo `max_tokens`. Proto:
  - Odebráno `temperature`/`top_p`/`max_tokens` z ukázek, které nyní jako výchozí používají `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`README RAG lekce 15).
  - Přidána **"Modely uvažování nepoužívají `temperature`"** poznámka do lekce 06 s vysvětlením, že
    modely uvažování se řídí pomocí **prompt engineeringu a ovládacích prvků uvažování** namísto
    parametrů vzorkování, které však `temperature`/`top_p` zůstávají platné pro modely bez uvažování
    (GPT-4.x, Mistral, Llama, Phi a otevřené modely).
- **`gpt-5-mini` se nepoužívá pro kurz dolaďování (lekce 18).** GPT-5 podporuje pouze
  dolaďování pomocí posilovaného učení (RFT); v lekci 18 postup pro dolaďování pod dohledem (SFT) nadále používá
  `gpt-4.1-mini`, který podporuje SFT/a DPO.
- **Ukázky teploty používají model Llama.** Aby bylo možné dál učit `temperature` (které modely uvažování
  odmítají), používá se `Llama-3.3-70B-Instruct` model přes koncový bod Foundry Models. Přidána nová
  `AZURE_INFERENCE_CHAT_MODEL` proměnná do `.env.copy`; notebooky lekce 04 a/06 `githubmodels` ukázkový kód
  ji `06` `js-githubmodels` načítají (s výchozí hodnotou `Llama-3.3-70B-Instruct`) a zachovávají své
  `temperature`/`top_p`/`max_tokens` ukázky.
- **Ukázky JS / a .NET aktualizovány pro GPT-5.** Odebráno `temperature`/`top_p`/`max_tokens` z ukázek GPT-5
  ukázky (`06` `recipe-app` TypeScriptu, `06` `.dib` a .NET — zároveň se tím zvýší `MaxOutputTokenCount`
  aby se výstup uvažování nezkracoval). Ukázka `06` `js-githubmodels` nyní používá Llama, aby zachovala svou
  ukázku teploty. Dokumentace `.dib` uvádí, že `Azure.AI.Inference` a model Llama jsou způsobem, jak
  předvést `Temperature` v .NET.
- Ponecháno `gpt-4o-mini` / `gpt-5-mini` tam, kde zůstává platné: `tiktoken` odkazy na kódování tokenů
  seznamy dostupnosti modelů v katalogu a modely řeči v lekci 02 (`gpt-4o-transcribe`).
- Ukázky Mistral v lekci 20 (Mistral) a v lekci 21 (Meta) nadále používají `temperature`/`max_tokens` protože jsou určeny pro
  modely Mistral/a Llama, které tyto parametry podporují.

## [2026-07-06] — Aktualizace a modernizace obsahu

Rozsáhlá aktualizace, která zajistí přesnost kurikula pro rok 2026: moderní rozhraní API, aktuální názvy produktů a
modelů, aktualizované pokyny pro poskytovatele a nové nástroje pro vývojářské prostředí.

### Přidáno

- **Microsoft Agent Framework** část v lekci `17-ai-agents` zahrnující samostatné chatovací agenty,
  nástroje,/volání funkcí, Azure OpenAI, (Microsoft Foundry,) konfiguraci a orchestraci pracovních postupů
  s více agenty (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** zdokumentován jako offline / poskytovatel pro zařízení (vedle Ollama) v
  `00-course-setup/03-providers.md` a lekci `19-slm`.
- **Pracovní postupy průběžné integrace**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (vynuceny u udržovaného `shared/`
    modulu, doporučující kontrola ve zbytku kurikula), doporučující kontrola ESLintem a úloha pytest.
  - `.github/workflows/security.yml` — Analýza CodeQL (Python + JavaScript,/TypeScript) a
    kontrola závislostí u žádostí o začlenění.
- **Sada testů** pod `tests/` — 41 testů pytest pokrývajících sdílený pomocný modul.
- **Dovednost pro migraci z Azure OpenAI na Responses API** v
  `.github/skills/azure-openai-to-responses/` byla použita jako vodítko pro migraci API.

### Změněno

- **Chat Completions API → Responses API** ve všech ukázkách chatu v Pythonu a TypeScriptu
  (`client.responses.create(...)` → `response.output_text`), včetně lekcí 04, 06, 07, 11,
  15 a 18 a jejich souborů README.
- **GitHub Models → Microsoft Foundry Models** v celém textu, odkazech a ukázkách. GitHub Models
  končí na konci července 2026; ukázky nyní odkazují na katalog modelů Microsoft Foundry a používají
  následující `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` proměnné prostředí.
- **`.env.copy`, `AGENTS.md`, a dokumentace poskytovatelů** aktualizována tak, aby odrážela, že Azure OpenAI je nyní součástí
  Microsoft Foundry a výchozí verze API byla zvýšena na `2024-10-21`.
- **Ukázky v TypeScriptu** (lekce 06, 07, 08, 11) byly převedeny z nepodporovaného `@azure/openai`
  beta SDK na `openai` balíček (chatovací aplikace používají Responses API; vyhledávací aplikace používá
  klienta pro embeddings).
- **.notebooky .NET** (`dotnet/*.dib`) sjednoceny na `Azure.AI.OpenAI` **2.1.0**: lekce 06 a 07
  používají `ChatClient` API, lekce 08 používá `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), a
  lekce 09 používá `ImageClient` (`GenerateImage`) s `gpt-image-1`, čímž nahrazuje zastaralé
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` z `1.0.0-beta.9`.
- **Modernizace názvů produktů**: "Azure AI Studio“ / „Azure AI Foundry“ → **Microsoft Foundry**
  (lekce 14, 16, 17) a „Bing“ → **Microsoft Copilot** (lekce 12), kde tyto názvy označovaly
  aktuální produkty.
- **DevContainer** (`.devcontainer/`) nyní obsahuje Pylance, Black, Ruff, ESLint, Prettier a Copilot
  rozšíření, povoluje formátování při uložení a instaluje `ruff`, `black`, `mypy`, a `pytest` aby bylo možné
  kontroly CI reprodukovat lokálně.
- **Generování obrázků** (lekce 09) doporučuje `gpt-image-1` pro Azure (protože katalog Azure vyřadil
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** aktualizováno tak, aby odráželo dokončenou práci (migrace API, CI,
  DevContainer, testů) a aktuálních informací (překlady automaticky vytváří
  Azure Co-op Translator; Assistants API bylo nahrazeno Responses API).

### Opraveno

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` nyní vrací
  prázdný řetězec pro vstup obsahující pouze bílé znaky, místo aby vyvolalo chybu „příliš krátký“ (v souladu s
  `None` případem). Bylo nalezeno a pokryto novou sadou testů.
- **Ukázky obrázků v lekci 09** — opraveny skutečné chyby: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  a proměnná, která zastínila `openai` modul.
- **Notebook RAG lekce 15** — opravena konfigurace klienta, odstraněný prvek nahrazen `DataFrame.append`
  za `pd.concat`a modernizováno používání zastaralého SDK.
- Zastaralé / vyřazené názvy modelů (`gpt-3.5-turbo`, `gpt-35-turbo`) nahrazeny `gpt-4o-mini`
  v aktivních ukázkách; historické výstupy dolaďování v lekci 18 byly zachovány a opatřeny poznámkami
  místo toho, aby byly přepsány.

### Zastaralé / Poznámky

- **Ukázky modelů Microsoft Foundry** které používají `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` a `js-githubmodels` ukázky a lekce 19, 20,
  a 21 — nadále používají Model Inference API, které **ne** podporuje Responses API. Tyto ukázky jsou
  záměrně ponechány u tohoto SDK.
- `AzureOpenAI()` je záměrně zachováno tam, kde je to stále vhodné (embeddings a generování obrázků),
  protože tyto postupy nejsou součástí migrace na Responses API.
- `text-embedding-ada-002` odkazy jsou zachovány tam, kde na nich závisí předpočítaný index embeddings.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->