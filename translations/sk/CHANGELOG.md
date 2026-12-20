# Záznam zmien

V tomto súbore sú zdokumentované všetky významné zmeny v učebných materiáloch Generative AI for Beginners.

Formát vychádza z [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Keďže ide o
vzdelávacie učebné materiály, nie o softvérový balík s verziami, položky sú zoskupené podľa dátumu.

## [2026-12-04] — Obnovenie lekcie 17 o vývoji agentov

### Zmenené

- Microsoft Agent Framework sa stal hlavným rámcom lekcie 17 a nahradil zastarané
  tutoriály o vykonávačoch a výskumných projektoch ukážkami Foundry Models, spravovanými životnými cyklami agentov,
  oprávneniami nástrojov, pozorovateľnosťou a pracovným postupom pre vzdelávací startup.
- Pridané ukážky pre Python 3.11+ s pripnutými verziami a ekvivalent pre .NET využívajúci Entra ID, typované nástroje
  a trvalé relácie; aktualizované spoločné pokyny na nastavenie a alternatívny text obrázkov.
- Preklady vytvorené automaticky a metadáta obrázkov označené na opätovné vygenerovanie pracovným postupom;
  preložené súbory zostávajú nezmenené.

## [2026-11-03] — Prechod z vyradenej súpravy Azure AI Inference SDK

### Zmenené

- Beta verzia `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK bola
  [vyradená 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Ukážky Microsoft Foundry Models v lekciách 04, 06, 07, 08, 11 a 21 (`githubmodels-*` a
  `js-githubmodels`) teraz používajú stabilnú `openai` súpravu SDK voči koncovému bodu Foundry `/openai/v1/` :
  `client.responses.create()` pre `gpt-5-mini`, a `client.chat.completions.create()` pre ukážky
  Llama `temperature` a modely Llama v lekcii 21. Ukážka volania nástrojov v JS v lekcii 11 teraz používa
  položky `function_call` / `function_call_output` Responses API.
- `AZURE_INFERENCE_ENDPOINT` je teraz základná URL adresa prostriedku Foundry
  (`https://<resource-name>.services.ai.azure.com`, bez `/models` prípony); ukážky pripájajú `/openai/v1/`.
- Odstránené `azure-ai-inference` z `requirements.txt`, `pyproject.toml`a vývojového kontajnera
  prostredia a `@azure-rest/ai-inference` / `@azure/core-auth` z koreňového adresára a súborov
  `js-githubmodels` `package.json` . Zvýšená minimálna verzia Pythonu `openai` na `>=1.66.0` (Responses API).

## [2026-07-16] — Overenie obsahu + obrázkové podklady lekcie 09

### Zmenené

- **Lekcia 10 (aplikácie umelej inteligencie s minimom kódu):** aktualizované dva zastarané odkazy na `docs.microsoft.com/powerapps/...` Dataverse
  aktuálnymi odkazmi na `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (overené a funkčné).
- **Lekcia 17 (agenti umelej inteligencie):** modernizovaný zastaraný príklad modelu (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) a zástupný názov nasadenia v ukážke Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Koreňový adresár `README.md`:** doplnené chýbajúce `?WT.mc_id=academic-105485-koreyst` ID sledovania do odkazu
  *Microsoft for Startups* .
- **Obrázkové podklady lekcie 09** znovu vygenerované pomocou `gpt-image` modelu: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`a
  `images/startup.png` (ukážka úprav pred a po/bola vytvorená pomocou skutočného
  `client.images.edit` volania s vygenerovanou maskou).

### Overené

- Skontrolované súbory README lekcií 01, 03, 05, 12, 14 a 16 — všetky používajú aktuálne (správne pomenovanie Microsoft Foundry
  a odkazy); zmeny neboli potrebné.
- Vykonané úplné overenie Markdownu vo všetkých 41 súboroch Markdown v repozitári (s výnimkou prekladov) s cieľom nájsť
  zastarané cesty k dokumentácii, `/en-us/` miestne nastavenia Microsoftu, zastarané názvy produktov a/modelov, chýbajúce ID sledovania
  a nefunkčné relatívne odkazy/na obrázky. Jediným riešiteľným problémom bolo chýbajúce *ID sledovania* Microsoft for Startups;
  všetky ostatné upozornenia sa potvrdili ako falošne pozitívne (odkazy v automaticky generovaných prekladoch,
  zakomentované zástupné prvky a štrukturálne URL adresy tretích strán `/en/` —).

## [2026-07-15] — Lekcia 09 (Aplikácie na prácu s obrázkami) Prepracovanie pre obrazové modely GPT

### Zmenené

- **Prepracovaná lekcia 09 „Tvorba aplikácií na generovanie obrázkov"** s využitím aktuálnej **`gpt-image`**
  rodiny modelov (ako predvolenej **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` a tiež všeobecne dostupnej); obsah o zastaraných modeloch
  DALL·E 2/a 3 bol nahradený. Hlavné opravy:
  - `gpt-image` modely vracajú obrázok vo formáte **base64 (`b64_json`)**, Všetky ukážky aktualizované tak, aby namiesto sťahovania
    `base64.b64decode(...)` obrázka používali `url` s `requests`.
  - Verzia rozhrania API pre obrázky zvýšená na `2025-04-01-preview`.
  - Nahradená vymyslená časť o „teplote“ (obrazové modely tento parameter nepodporujú `temperature`) a obsah o
    obrázkoch výhradne pre DALL·E 2 **variantoch** časťou o **úprave obrázkov** (s maskou/a vypĺňaní oblastí) .
  - Aktualizované `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, oba
    zošity so zadaniami (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)a zošit pre .NET `.dib` .

### Odstránené

- Odstránená zastaraná ukážka `python/aoai-app-variation.py` a `python/oai-app-variation.py` ukážky
  (`images.create_variation` je určená iba pre DALL·E 2 a nie je podporovaná `gpt-image`).
- Odstránené 4 osirelé obrázkové podklady súvisiace s odstránenou časťou porovnávajúcou teplotu
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Odstránená nepotrebná `requests` závislosť z ukážok Pythonu a súboru requirements lekcie.

### Overené

- Spustené `aoai-app.py` od začiatku do konca voči nasadenému `gpt-image-1.5` modelu; potvrdené, že dekódovanie reťazca base64
  a uloženie/vytvorí súbor PNG. Potvrdené, že zošity obsahujú platný JSON.

## [2026-07-14] — Aktualizácia predvoleného modelu + pokyny pre modely s uvažovaním

### Zmenené

- **Predvolený model chatu `gpt-4o-mini` → `gpt-5-mini`** v spustiteľných ukážkach učebných materiálov,
  dokumentácii a konfigurácii. Dôvodom bol stav životného cyklu modelov: v Microsoft Foundry sa
  `gpt-4o-mini` (vyradí 2026-10-01) a celá rodina `gpt-4.1` modelov (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`sa vyradí 2026-10-14) zatiaľ čo **sa postupne vyraďuje**, rodina modelov **GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) je všeobecne dostupná** (a vyradí sa 2027-02-06). Aktualizované:
  - `.env.copy`, `00-course-setup/03-providers.md` (odporúčané nasadenie a `az cognitiveservices`
    príkazy na nasadenie)a súbory README lekcií 04, 06, 07 a 15.
  - Ukážky Pythonu v lekcii 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) a skripty lekcie 08.
  - Ukážky TypeScriptu / a JavaScriptu v lekciách 06, 07 a 11 a zošity `.dib` .NET pre
    lekcie 06 a 07.
  - Zošity so zadaniami v lekciách 04, 06, 07 a 11 (buniek s kódom)a tiež `shared/python/api_utils.py`
    príklady v docstringoch.
- **Pokyny k parametrom modelov s uvažovaním (nový).** `gpt-5-mini` je model na *uvažovanie* : nepodporuje **parameter temperature**
  a podporuje `temperature`/`top_p`; používa `max_completion_tokens` (dokončovania chatu) /
  `max_output_tokens` (Responses API) namiesto toho `max_tokens`. V súlade s tým:
  - Odstránené `temperature`/`top_p`/`max_tokens` z ukážok, ktoré teraz predvolene používajú `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`a zo súboru README pre RAG v lekcii 15).
  - Pridaná poznámka **"Modely s uvažovaním nepoužívajú `temperature`"** do lekcie 06, v ktorej sa vysvetľuje, že
    modely s uvažovaním sa riadia pomocou **prompt engineeringu a ovládacích prvkov uvažovania** a nie
    parametrov vzorkovania, ktoré `temperature`/`top_p` naďalej fungujú pri modeloch bez uvažovania
    (GPT-4.x, Mistral, Llama, Phi a otvorené modely).
- **`gpt-5-mini` sa nepoužíva v návode na dolaďovanie (lekcie 18).** GPT-5 podporuje iba
  dolaďovanie pomocou posilňovaného učenia (RFT); návod na dolaďovanie pod dohľadom v lekcii 18 (SFT) naďalej používa
  `gpt-4.1-mini`, ktoré podporuje SFT/a DPO.
- **Ukážky teploty používajú model Llama.** Aby sa naďalej vyučovalo, ako `temperature` (modely s uvažovaním
  odmietajú parameter temperature), používa sa model `Llama-3.3-70B-Instruct` cez koncový bod Foundry Models. Pridaná nová
  `AZURE_INFERENCE_CHAT_MODEL` premenná do `.env.copy`; zošity lekcie 04/06 `githubmodels` a ukážka
  v `06` `js-githubmodels` ju načítajú (s náhradnou hodnotou `Llama-3.3-70B-Instruct`) a zachovávajú svoje
  `temperature`/`top_p`/`max_tokens` ukážky.
- **Ukážky JS / a .NET aktualizované pre GPT-5.** Odstránené `temperature`/`top_p`/`max_tokens` z ukážok GPT-5
  v jazykoch (`06` `recipe-app` TypeScript, `06` `.dib` .NET — zvýšený aj `MaxOutputTokenCount`
  tak, aby sa výstup uvažovania neskrátil). Ukážka `06` `js-githubmodels` teraz používa Llama, aby zachovala svoju
  ukážku teploty. Poznámka v `.dib` uvádza, že `Azure.AI.Inference` a model Llama sú spôsobom, ako
  predviesť `Temperature` v .NET.
- Ponechané `gpt-4o-mini` / `gpt-5-mini` tam, kde sú stále správne: `tiktoken` odkazy na kódovanie tokenov
  , zoznamy dostupnosti v katalógu modelov a modely reči v lekcii 02 (`gpt-4o-transcribe`).
- Lekcia 20 používa model (Mistral) a lekcia 21 model (Meta) ; ukážky naďalej používajú `temperature`/`max_tokens` pretože sú určené pre modely
  Mistral/a Llama, ktoré tieto parametre podporujú.

## [2026-07-06] — Obnovenie a modernizácia obsahu

Rozsiahla aktualizácia, ktorá zabezpečuje presnosť učebných materiálov pre rok 2026: moderné rozhrania API, aktuálne názvy produktov a
modelov, aktualizované pokyny pre poskytovateľov a nové nástroje na zlepšenie skúseností vývojárov.

### Pridané

- **časť Microsoft Agent Framework** v lekcii `17-ai-agents` venujúca sa samostatným chatovacím agentom,
  nástrojom,/volaniu funkcií, Azure OpenAI, (Microsoft Foundry) a orchestrácii pracovných postupov s viacerými agentmi
  workflow. (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** zdokumentovaný ako offline / poskytovateľ pre zariadenie (popri Ollama) v
  `00-course-setup/03-providers.md` a lekcii `19-slm`.
- **Pracovné postupy kontinuálnej integrácie**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (vynucované pre udržiavaný `shared/`
    modul a odporúčané pre zvyšok učebných materiálov), odporúčaná kontrola ESLint a úloha pytest.
  - `.github/workflows/security.yml` — Analýza CodeQL (Python + JavaScript,/TypeScript) a
    kontrola závislostí pri žiadostiach o stiahnutie zmien.
- **Súprava testov** v rámci `tests/` — 41 testov pytest pokrývajúcich spoločný pomocný modul.
- **Zručnosť migrácie z Azure OpenAI na Responses API** v rámci
  `.github/skills/azure-openai-to-responses/` použitá ako pomôcka pri migrácii rozhrania API.

### Zmenené

- **Rozhranie API Chat Completions → Responses API** vo všetkých ukážkach chatu v jazykoch Python a TypeScript
  (`client.responses.create(...)` → `response.output_text`), vrátane lekcií 04, 06, 07, 11,
  15 a 18, ako aj ich súborov README.
- **GitHub Models → Microsoft Foundry Models** v celom texte, odkazoch a ukážkach. GitHub Models
  budú ukončené na konci júla 2026; ukážky teraz odkazujú na katalóg modelov Microsoft Foundry a používajú
  premenné `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` prostredia.
- **`.env.copy`, `AGENTS.md`, a dokumentácia poskytovateľa** bola aktualizovaná, aby odrážala, že Azure OpenAI je teraz súčasťou
  Microsoft Foundry a predvolená verzia rozhrania API sa zvýšila na `2024-10-21`.
- **Ukážky v TypeScripte** (lekcie 06, 07, 08, 11) boli migrované z nepodporovaného `@azure/openai`
  beta SDK na `openai` balík (chatovacie aplikácie používajú Responses API; vyhľadávacia aplikácia používa klienta
  embeddings).
- **.notebooky pre .NET** (`dotnet/*.dib`) zjednotili používanie na `Azure.AI.OpenAI` **2.1.0**: lekciách 06 a 07
  používajú `ChatClient` API, lekcia 08 používa `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)a
  lekcia 09 používa `ImageClient` (`GenerateImage`) s `gpt-image-1`, čím nahrádza zastarané
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` z `1.0.0-beta.9`.
- **Modernizácia názvov produktov**: "Azure AI Studio“ / „Azure AI Foundry“ → **Microsoft Foundry**
  (lekcie 14, 16, 17) a „Bing“ → **Microsoft Copilot** (lekcia 12), kde tieto názvy označovali
  aktuálne produkty.
- **DevContainer** (`.devcontainer/`) teraz obsahuje Pylance, Black, Ruff, ESLint, Prettier a Copilot
  rozšírenia, zapína formátovanie pri ukladaní a inštaluje `ruff`, `black`, `mypy`a `pytest` aby bolo možné kontroly CI
  zopakovať lokálne.
- **Generovanie obrázkov** (lekcia 09) odporúča `gpt-image-1` pre Azure (z katalógu Azure odstránil
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** aktualizované tak, aby odrážali dokončenú prácu (migrácia API, CI,
  DevContainer, testy) a aktuálne informácie (preklady sa vytvárajú automaticky pomocou
  Azure Co-op Translator; Assistants API nahradilo Responses API).

### Opravy

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` teraz vracia
  prázdny reťazec pre vstup obsahujúci iba prázdne znaky namiesto chyby „príliš krátky“ (v súlade s
  `None` prípadom). Zistené a pokryté novou testovacou súpravou.
- **Ukážky obrázkov v lekcii 09** — opravené skutočné chyby: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  a premenná, ktorá zatienila `openai` modul.
- **Notebook RAG v lekcii 15** — opravené nastavenie klienta, odstránené nepodporované `DataFrame.append`
  nahradené pomocou `pd.concat`a modernizované používanie zastaraného SDK.
- Zastarané / názvy vyradených modelov (`gpt-3.5-turbo`, `gpt-35-turbo`) nahradené názvami `gpt-4o-mini`
  v aktívnych ukážkach; historické výstupy dolaďovania v lekcii 18 sa zachovali a doplnili poznámkami
  namiesto prepísania.

### Zastarané / Poznámky

- **Ukážky modelov Microsoft Foundry** ktoré používajú `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — ukážky `githubmodels-*` a `js-githubmodels` a lekcie 19, 20
  a 21 — naďalej používajú Model Inference API, ktoré **nepodporuje** Responses API. Tieto ukážky sú
  zámerne ponechané na tomto SDK.
- `AzureOpenAI()` sa zámerne ponecháva tam, kde je stále vhodné (embeddings a generovanie obrázkov),
  keďže tieto pracovné postupy nie sú súčasťou migrácie na Responses API.
- `text-embedding-ada-002` odkazy sa zachovávajú tam, kde od nich závisí vopred vypočítaný index embeddings.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->