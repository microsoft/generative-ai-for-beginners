# Protokol změn

Všechny významné změny v učebních materiálech Generative AI for Beginners jsou zaznamenány v tomto souboru.

Formát vychází z [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Protože jde o
vzdělávací kurikulum, nikoli o verzovaný softwarový balíček, jsou jednotlivé záznamy seskupeny podle data.

## [2026-12-04] — Aktualizace lekce 17 o vývoj agentů

### Změněno

- Microsoft Agent Framework se stal hlavním frameworkem lekce 17 a nahradil zastaralé
  kurzy o executorech a výzkumném projektu ukázkami Foundry Models, spravovanými životními cykly agentů,
  oprávněními nástrojů, observabilitou a pracovním postupem pro vzdělávací startup.
- Přidány ukázky pro Python 3.11+ s připnutými verzemi a ekvivalentní ukázka pro .NET využívající Entra ID, typované nástroje
  a trvalé relace; aktualizovány společné pokyny k nastavení a alternativní texty obrázků.
- Generované překlady a metadata obrázků označeny k opětovnému vygenerování pracovním postupem;
  přeložené soubory zůstávají beze změny.

## [2026-11-03] — Přechod ze zastaralé sady Azure AI Inference SDK

### Změněno

- Beta verze `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK byla
  [vyřazena 26. 8. 2026](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Ukázky Microsoft Foundry Models v lekcích 04, 06, 07, 08, 11 a 21 (`githubmodels-*` a
  `js-githubmodels`) nyní používají stabilní `openai` SDK vůči koncovému bodu Foundry `/openai/v1/` :
  `client.responses.create()` pro `gpt-5-mini`a `client.chat.completions.create()` pro
  ukázky Llama `temperature` a modely Llama v lekci 21. Ukázka volání nástrojů v JS v lekci 11 nyní používá položky
  Responses API `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` je nyní základní URL prostředku Foundry
  (`https://<resource-name>.services.ai.azure.com`, bez `/models` přípony); ukázky připojují `/openai/v1/`.
- Odebrány `azure-ai-inference` z `requirements.txt`, `pyproject.toml`a vývojového kontejneru
  prostředí a `@azure-rest/ai-inference` / `@azure/core-auth` z kořenových souborů a
  `js-githubmodels` `package.json` souborů. Minimální verze Pythonu zvýšena na `openai` Responses API `>=1.66.0` (Responses API).

## [2026-07-16] — Ověření obsahu a obrazové podklady lekce 09

### Změněno

- **Lekce 10 (aplikace umělé inteligence s nízkým množstvím kódu):** aktualizovány dva zastaralé odkazy na `docs.microsoft.com/powerapps/...` Dataverse
  na aktuální `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (ověřený funkční).
- **Lekce 17 (agenti umělé inteligence):** modernizován zastaralý příklad modelu (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) a zástupný název nasazení v ukázce Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Kořenová složka `README.md`:** doplněno chybějící `?WT.mc_id=academic-105485-koreyst` ID pro sledování do odkazu
  *Microsoft for Startups* .
- **Obrazové podklady lekce 09** znovu vygenerovány pomocí modelu `gpt-image` model: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`a
  `images/startup.png` (příklad úprav „před“/„po“ vytvořen pomocí skutečného
  `client.images.edit` volání s vygenerovanou maskou).

### Ověřeno

- Zkontrolovány soubory README k lekcím 01, 03, 05, 12, 14 a 16 — všechny obsahují aktuální (správné názvosloví Microsoft Foundry
  a odkazy); nebyly nutné žádné změny.
- Provedeno úplné ověření Markdownu ve všech 41 souborech Markdown v repozitáři (překlady byly vynechány) kvůli
  zastaralým cestám v dokumentaci, `/en-us/` lokálním nastavením Microsoftu, zastaralým názvům produktů a/modelů, chybějícím ID pro sledování
  a nefunkčním relativním odkazům/na obrázky. Pouze jediná mezera v ID pro sledování u *Microsoft for Startups* byla skutečná; všechny ostatní příznaky byly potvrzeny jako falešně pozitivní nálezy
  ; všechny ostatní příznaky byly potvrzeny jako falešně pozitivní nálezy (odkazy na automaticky generované překlady,
  zakomentované zástupné prvky a strukturální URL třetích stran `/en/` strukturální URL třetích stran).

## [2026-07-15] — Lekce 09 (Aplikace pro práci s obrázky) Přepracování pro modely GPT Image

### Změněno

- **Přepracována lekce 09 „Vytváření aplikací pro generování obrázků"** s využitím aktuální **`gpt-image`**
  řady modelů (výchozí **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` také obecně dostupná), nahrazen
  zastaralý obsah o DALL·E 2/a DALL·E 3. Hlavní opravy:
  - `gpt-image` modely vracejí obrázek ve formátu **base64 (`b64_json`)**, Místo stahování aktualizovány všechny ukázky tak, aby používaly
    `base64.b64decode(...)` místo stahování obrázku `url` s `requests`.
  - Verze rozhraní Image API zvýšena na `2025-04-01-preview`.
  - Nahrazena vymyšlená část o „teplotě“ (obrazové modely parametr `temperature`) Aktualizován
    obsah o variacích obrázků dostupných pouze v DALL·E 2 **variace** částí o **úpravách obrázků** (masce/doplňování obrázků) .
  - Aktualizovány `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, oba
    sešity se zadáními (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)a sešit pro .NET `.dib` .

### Odebráno

- Odstraněna zastaralá ukázka `python/aoai-app-variation.py` a `python/oai-app-variation.py` ukázky
  (`images.create_variation` je určena pouze pro DALL·E 2 a není podporována `gpt-image`).
- Odstraněny 4 osiřelé obrazové podklady spojené s odebranou částí o porovnávání teploty
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Odebrána zbytečná závislost `requests` z ukázek Pythonu a souboru requirements této lekce.

### Ověřeno

- Provedeno `aoai-app.py` testování od začátku do konce proti nasazenému modelu a potvrzeno, že dekódování `gpt-image-1.5` modelu a potvrzeno, že dekódování base64
  a ukládání/vytvoří soubor PNG. Potvrzena platnost sešitů jako JSON.

## [2026-07-14] — Aktualizace výchozího modelu a pokyny k modelům pro uvažování

### Změněno

- **Výchozí chatovací model `gpt-4o-mini` → `gpt-5-mini`** ve spustitelných ukázkách kurikula,
  dokumentaci a konfiguraci. Důvodem byl stav životního cyklu modelů: v Microsoft Foundry
  `gpt-4o-mini` (bude vyřazen 1. 10. 2026) a celá řada `gpt-4.1` rodina (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`bude vyřazena 14. 10. 2026) jsou **postupně vyřazovány**, zatímco **řada GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) je obecně dostupná** (bude vyřazena 6. 2. 2027). Aktualizováno:
  - `.env.copy`, `00-course-setup/03-providers.md` (doporučené nasazení a `az cognitiveservices`
    příkazy k nasazení)a soubory README k lekcím 04, 06, 07 a 15.
  - Ukázky Pythonu v lekci 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) a skripty v lekci 08.
  - TypeScript / Ukázky JavaScriptu v lekcích 06, 07 a 11 a sešity pro .NET `.dib` Sešity .NET pro
    lekce 06 a 07.
  - Sešity se zadáními v lekcích 04, 06, 07 a 11 (buňky s kódem)a příklady v docstringách `shared/python/api_utils.py`
    Příklady v docstringách
- **Pokyny k parametrům modelů pro uvažování (nový).** `gpt-5-mini` je *model pro uvažování* model pro uvažování: **nepodporuje**
  podporuje `temperature`/`top_p`a používá `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) místo `max_tokens`. Proto:
  - Odebráno `temperature`/`top_p`/`max_tokens` z ukázek, které nyní ve výchozím nastavení používají `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`soubor README k RAG v lekci 15).
  - Doplněna **"Modely pro uvažování nepoužívají `temperature`"** poznámka do lekce 06, která vysvětluje, že
    modely pro uvažování se řídí pomocí **prompt engineeringu a ovládacích prvků uvažování** místo
    parametrů vzorkování, které jsou přitom stále platné pro modely bez uvažování `temperature`/`top_p` jsou stále platné pro modely bez uvažování
    (GPT-4.x, Mistral, Llama, Phi a otevřené modely).
- **`gpt-5-mini` se nepoužívá pro kurz dolaďování (lekce 18).** GPT-5 podporuje pouze
  dolaďování pomocí posilovaného učení (RFT); postup pro dohlížené dolaďování v lekci 18 (SFT) ponechává
  `gpt-4.1-mini`které podporuje SFT/DPO.
- **Ukázky teploty používají model Llama.** Aby bylo možné ukázat `temperature` (které modely pro uvažování
  odmítají), používá se `Llama-3.3-70B-Instruct` model prostřednictvím koncového bodu Foundry Models. Přidána nová
  `AZURE_INFERENCE_CHAT_MODEL` proměnná do `.env.copy`sešitů v lekci 04 a/06 `githubmodels` sešity
  a ukázka `06` `js-githubmodels` čte ji (s náhradní hodnotou `Llama-3.3-70B-Instruct`) a ponechávají své
  `temperature`/`top_p`/`max_tokens` ukázky.
- **Ukázky JS / a .NET aktualizovány pro GPT-5.** Odebráno `temperature`/`top_p`/`max_tokens` z ukázek GPT-5
  ukázky (`06` `recipe-app` TypeScript, `06` `.dib` .NET — což také zvyšuje `MaxOutputTokenCount`
  aby výstup uvažování nebyl zkrácen). Ukázka `06` `js-githubmodels` nyní používá Llama, aby zachovala svou
  ukázku teploty. Poznámky v `.dib` uvádějí, že `Azure.AI.Inference` a model Llama jsou způsob, jak
  předvést `Temperature` v .NET.
- Ponecháno `gpt-4o-mini` / `gpt-5-mini` tam, kde zůstává přesné: `tiktoken` kódování tokenů
  reference, seznamy dostupnosti modelů v katalogu a modely řeči v lekci 02 (`gpt-4o-transcribe`).
- Lekce 20 používá model (Mistral) a lekce 21 model (Meta) ; jejich ukázky zachovávají `temperature`/`max_tokens` protože cílí na modely
  Mistral/a Llama, které tyto parametry podporují.

## [2026-07-06] — Aktualizace a modernizace obsahu

Rozsáhlá aktualizace, která zajistí přesnost kurikula pro rok 2026: moderní API, aktuální názvy produktů a
modelů, aktualizované pokyny pro poskytovatele a nové nástroje pro vývojáře.

### Přidáno

- **Microsoft Agent Framework** část do lekce `17-ai-agents` věnovaná jednotlivým konverzačním agentům,
  nástrojům/volání funkcí, Azure OpenAI (Microsoft Foundry) konfiguraci a orchestraci pracovních postupů s více agenty
  orchestrace pracovních postupů (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** zdokumentováno jako offline / poskytovatel pro lokální zařízení (vedle Ollama) v
  `00-course-setup/03-providers.md` a lekci `19-slm`.
- **Pracovní postupy kontinuální integrace**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (vynucovány u udržovaného `shared/`
    modulu a doporučeny pro zbytek kurikula), doporučující kontrola ESLint a úloha pytest.
  - `.github/workflows/security.yml` — Analýza CodeQL (Python + JavaScript/TypeScript) a
    kontrola závislostí při žádostech o začlenění změn.
- **Testovací sada** s využitím `tests/` — 41 testů pytest pokrývajících sdílený pomocný modul.
- **Dovednost migrace z Azure OpenAI na Responses API** v rámci
  `.github/skills/azure-openai-to-responses/` byla použita jako vodítko při migraci API.

### Změněno

- **Chat Completions API → Responses API** ve všech ukázkách chatu pro Python a TypeScript
  (`client.responses.create(...)` → `response.output_text`), včetně lekcí 04, 06, 07, 11,
  15 a 18 a jejich souborů README.
- **GitHub Models → Microsoft Foundry Models** v celém textu, odkazech a ukázkách. GitHub Models
  bude ukončeno na konci července 2026; ukázky nyní odkazují na katalog modelů Microsoft Foundry a používají
  proměnné `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` prostředí.
- **`.env.copy`, `AGENTS.md`, a dokumentace poskytovatelů** byla aktualizována, aby odrážela, že Azure OpenAI je nyní součástí
  Microsoft Foundry a výchozí verze API byla zvýšena na `2024-10-21`.
- **Ukázky v TypeScriptu** (lekce 06, 07, 08, 11) byly migrovány ze zastaralého `@azure/openai`
  beta SDK na balíček `openai` balíčku (chatovací aplikace používají Responses API; vyhledávací aplikace používá klienta
  pro embeddings).
- **.poznámkové bloky .NET** (`dotnet/*.dib`) sjednoceny na `Azure.AI.OpenAI` **2.1.0**: lekce 06 a 07
  používají `ChatClient` API, lekce 08 používá `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)a
  lekce 09 používá `ImageClient` (`GenerateImage`) s `gpt-image-1`, čímž nahrazuje zastaralý
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` z `1.0.0-beta.9`.
- **Modernizace názvů produktů**: "Azure AI Studio / Azure AI Foundry → **Microsoft Foundry**
  (lekce 14, 16, 17) a „Bing“ → **Microsoft Copilot** (lekce 12), pokud označovaly
  současné produkty.
- **DevContainer** (`.devcontainer/`) nyní obsahuje Pylance, Black, Ruff, ESLint, Prettier a rozšíření Copilot
  zapíná formátování při uložení a instaluje `ruff`, `black`, `mypy`, a `pytest` aby bylo možné kontroly CI
  reprodukovat místně.
- **Generování obrázků** (lekce 09) doporučuje `gpt-image-1` pro Azure (katalog Azure vyřadil
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** aktualizováno tak, aby odráželo dokončenou práci (migrace API, CI,
  DevContainer, testy) a aktuální fakta (překlady automaticky vytváří
  Azure Co-op Translator; rozhraní Assistants API bylo nahrazeno rozhraním Responses API).

### Opraveno

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` nyní vrací
  prázdný řetězec pro vstup obsahující pouze bílé znaky, místo aby vyvolalo chybu „příliš krátký“ (v souladu s
  `None` případem). Nová sada testů problém odhalila a pokrývá ho.
- **Ukázky obrázků v lekci 09** — opraveny skutečné chyby: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  a proměnnou, která zastínila `openai` modul.
- **RAG notebook v lekci 15** — opraveno nastavení klienta, nahrazení odstraněného `DataFrame.append`
  za `pd.concat`, a modernizováno používání zastaralého SDK.
- Zastaralé / názvy vyřazených modelů (`gpt-3.5-turbo`, `gpt-35-turbo`) byly nahrazeny `gpt-4o-mini`
  v aktivních ukázkách; historické výstupy z dolaďování v lekci 18 byly zachovány a opatřeny poznámkami
  místo toho, aby byly přepsány.

### Zastaralé / poznámky

- **Ukázky Microsoft Foundry Models** které používají `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` a `js-githubmodels` ukázky a lekce 19, 20,
  a 21 — zůstávají u rozhraní Model Inference API, které **ne** podporuje rozhraní Responses API. Tyto ukázky a lekce jsou
  záměrně ponechány u tohoto SDK.
- `AzureOpenAI()` je záměrně zachováno tam, kde je to stále vhodné (embeddings a generování obrázků),
  protože tyto pracovní postupy nejsou součástí migrace na Responses API.
- `text-embedding-ada-002` odkazy jsou zachovány, pokud na nich závisí předem vypočítaný index embeddings.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->