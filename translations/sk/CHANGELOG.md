# Zoznam zmien

Všetky významné zmeny v učebnom pláne Generatívnej umelej inteligencie pre začiatočníkov sú zdokumentované v tomto súbore.

Formát je založený na [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Keďže ide o
učebný plán, nie o verzovaný softvérový balík, záznamy sú zoradené podľa dátumu.

## [2026-12-04] — Obnovenie výučby vývoja agenta v Lekcii 17

### Zmenené

- Microsoft Agent Framework sa stal hlavným rámcom Lekcie 17, nahradil zastarané
  návody na vykonávanie a výskumné projekty modelmi Foundry, správou životného cyklu agentov,
  povoleniami nástrojov, sledovateľnosťou a pracovným postupom pre startup v oblasti vzdelávania.
- Pridané pripnuté ukážky pre Python 3.11+ a ekvivalent pre .NET používajúci Entra ID, typizované nástroje
  a pretrvávajúce relácie; aktualizované spoločné usmernenia na nastavenie a alt text obrázkov.
- Označené vygenerované preklady a metaúdaje obrázkov na obnovu pracovného postupu;
  preložené súbory zostávajú nezmenené.

## [2026-11-03] — Migrácia z ukončeného SDK Azure AI Inference

### Zmenené

- Beta SDK `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) bol
  [ukončený dňa 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Ukážky Microsoft Foundry Models v lekciách 04, 06, 07, 08, 11 a 21 (`githubmodels-*` a
  `js-githubmodels`) teraz používajú stabilné SDK `openai` na Foundry `/openai/v1/` endpoint:
  `client.responses.create()` pre `gpt-5-mini` a `client.chat.completions.create()` pre
  Llama `temperature` ukážky a Llama modely v lekcii 21. Ukážka volania nástroja JS v lekcii 11 teraz používa
  položky Responses API `function_call` / `function_call_output`.
- `AZURE_INFERENCE_ENDPOINT` je teraz základná URL zdroja Foundry
  (`https://<resource-name>.services.ai.azure.com`, bez prípony `/models`); ukážky pridávajú `/openai/v1/`.
- Zrušené `azure-ai-inference` z `requirements.txt`, `pyproject.toml` a vývojového kontajnera
  prostredia, a `@azure-rest/ai-inference` / `@azure/core-auth` z koreňa a
  `js-githubmodels` `package.json` súbory. Zvýšil sa minimálny Python `openai` na `>=1.66.0` (Responses API).

## [2026-07-16] — Overenie obsahu + obrázkové zdroje Lekcie 09

### Zmenené

- **Lekcia 10 (low-code AI aplikácie):** aktualizované dve vyradené `docs.microsoft.com/powerapps/...` Dataverse 
  odkazy na aktuálny `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (overené naživo).
- **Lekcia 17 (AI agenti):** modernizovaný zastaralý príklad modelu (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) a zástupný názov nasadenia vo vzorci Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Koreň `README.md`:** pridané chýbajúce sledovacie ID `?WT.mc_id=academic-105485-koreyst` do
  odkazu *Microsoft for Startups*.
- **Obrázkové zdroje Lekcie 09** znovuvygenerované pomocou modelu `gpt-image`: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, a
  `images/startup.png` (pár pred/po v príklade úprav bol vytvorený cez skutočný
  hovorený `client.images.edit` s vygenerovanou maskou).

### Overené

- Overené README súbory pre lekcie 01, 03, 05, 12, 14 a 16 — všetky aktuálne (správne pomenovanie a odkazy Microsoft Foundry);
  zmeny neboli potrebné.
- Prebehol úplný markdown overenie vo všetkých 41 markdown súboroch v repozitári (preklady vylúčené) kvôli
  zastaraným cestám dokumentácie, `/en-us/` lokalizáciám Microsoftu, zastaraným názvom produktov/modelov, chýbajúcim sledovacím
  ID, a nefunkčným relatívnym odkazom/obrázkom. Jediný problém so sledovacím ID *Microsoft for Startups* bol
  riešiteľný; všetky ostatné upozornenia boli potvrdené ako falošné poplachy (automaticky generované prekladové odkazy,
  zakomentované zástupné symboly a štrukturálne URL tretích strán `/en/`).

## [2026-07-15] — Lekcia 09 (Aplikácie obrázkov) Prepis pre GPT Image Modely

### Zmeny

- **Prepracovaná lekcia 09 "Budovanie aplikácií generujúcich obrázky"** okolo aktuálneho **`gpt-image`**
  rodina modelov (predvolené **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` tiež GA), nahrádzajúca
  starší obsah DALL·E 2/3. Kľúčové opravy:
  - Modely `gpt-image` vracajú obrázok ako **base64 (`b64_json`)**, nie URL. Aktualizovali sme všetky príklady na
    `base64.b64decode(...)` namiesto sťahovania `url` s `requests`.
  - Zvýšili sme verziu API pre obrázky na `2025-04-01-preview`.
  - Nahradili sme vymyslenú sekciu "temperature" (modely obrázkov neberú `temperature`) a obsah o
    variáciách obrázkov iba pre DALL·E-2 sekciou o **úprave obrázkov** (maskovanie / domaľovanie).
  - Aktualizované `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, obe
    zadávacie notebooky (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), a .NET `.dib` notebook.

### Odstránené

- Vymazané zastarané vzory `python/aoai-app-variation.py` a `python/oai-app-variation.py`
  (`images.create_variation` je iba pre DALL·E-2 a nie je podporovaný v `gpt-image`).
- Vymazané 4 opustené obrazové súbory súvisiace s odstránenou sekciou porovnania teplôt
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Odstránená nepotrebná závislosť `requests` z ukážok Pythonu a požiadaviek lekcie.

### Overené

- Prebehol test `aoai-app.py` end-to-end proti nasadenému modelu `gpt-image-1.5` a potvrdené, že základný
  decode/save postup produkuje PNG. Notebooky overené ako platný JSON.

## [2026-07-14] — Aktualizácia predvoleného modelu + Usmernenie modelu odôvodnenia

### Zmenené

- **Predvolený chatovací model `gpt-4o-mini` → `gpt-5-mini`** v celej škále spustiteľných príkladov osnovy,
  dokumentácie a konfigurácie. Toto bolo riadené stavom životného cyklu modelu: na Microsoft Foundry,
  `gpt-4o-mini` (ukončený 2026-10-01) a celá rodina `gpt-4.1` (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, ukončenie 2026-10-14) sú **známkované ako zastaralé**, zatiaľ čo **rodina GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) je všeobecne dostupná** (ukončenie 2027-02-06). Aktualizované:
  - `.env.copy`, `00-course-setup/03-providers.md` (odporúčané nasadenie a `az cognitiveservices`
    príkazy na nasadenie), a README pre lekcie 04, 06, 07 a 15.
  - Python príklady v lekcii 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) a skripty lekcie 08.
  - TypeScript / JavaScript príklady v lekciách 06, 07 a 11, a `.dib` .NET zošity pre
    lekcie 06 a 07.
  - Zadávacie zošity v lekciách 04, 06, 07 a 11 (kódujúce bunky), plus príklady `shared/python/api_utils.py`
    docstringov.
- **Usmernenie k parametrom models reasoning (nové).** `gpt-5-mini` je *reasoning* model: neumožňuje **nie**
  podporu `temperature`/`top_p` a používa `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) namiesto `max_tokens`. Podľa toho:
  - Odstránili sme `temperature`/`top_p`/`max_tokens` zo vzoriek, ktoré teraz štandardne používajú `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, lesson 15 RAG README).
  - Pridali sme poznámku **"Reasoning models nepoužívajú `temperature`"** do lekcie 06, ktorá vysvetľuje, že
    reasoning modely sa riadia **prompt engineering + reasoning controls** namiesto
    samplingských nastavovačov, pričom `temperature`/`top_p` zostávajú platné pre nerezoningové modely
    (GPT-4.x, Mistral, Llama, Phi, open models).
- **`gpt-5-mini` sa nepoužíva pre tutoriál jemného doladenia (lekcia 18).** GPT-5 podporuje
  iba reinforcement fine-tuning (RFT); prechod v lekcii 18 nepretržitého jemného doladenia (SFT) ponecháva
  `gpt-4.1-mini`, ktorý podporuje SFT/DPO.
- **Demo ukážky s teplotou používajú model Llama.** Na udržanie vyučovania `temperature` (ktorý odmietajú
  modely na uvažovanie) sa cez endpoint Foundry Models používa model `Llama-3.3-70B-Instruct`. Bola pridaná nová
  premenná `AZURE_INFERENCE_CHAT_MODEL` do `.env.copy`; lekcia 04/06 `githubmodels` zápisníky a
  vzorové ukážky `06` `js-githubmodels` ju načítajú (s fallbackom na `Llama-3.3-70B-Instruct`) a
  udržiavajú svoje `temperature`/`top_p`/`max_tokens` ukážky.
- **JS / .NET vzorky aktualizované pre GPT-5.** Z GPT-5 boli odstránené `temperature`/`top_p`/`max_tokens`
  príklady (`06` `recipe-app` TypeScript, `06` `.dib` .NET - ktoré tiež zvyšujú `MaxOutputTokenCount`
  takže výstup uvažovania nie je orezaný). `06` `js-githubmodels` príklad teraz používa Llama na udržanie svojej
  demonštrácie teploty. `.dib` poznamenáva, že `Azure.AI.Inference` + model Llama sú spôsobom, ako
  demonštrovať `Temperature` v .NET.
- Ľavé `gpt-4o-mini` / `gpt-5-mini` na mieste, kde zostávajú presné: odkazy na kódovanie tokenov `tiktoken`,
  zoznamy dostupnosti katalógu modelov, a rečové modely lekcie 02 (`gpt-4o-transcribe`).
- Ukážky z lekcií 20 (Mistral) a 21 (Meta) si ponechávajú `temperature`/`max_tokens`, pretože
  sú zamerané na modely Mistral/Llama, ktoré tieto parametre podporujú.

## [2026-07-06] — Obnovenie modernizácie obsahu

Všeobecná aktualizácia s cieľom udržať osnovy presné pre rok 2026: moderné API, aktuálne názvy produktov a
názvy modelov, aktualizované pokyny poskytovateľa a nové nástroje pre vývojársku skúsenosť.

### Pridané

- Sekcia **Microsoft Agent Framework** v lekcii `17-ai-agents` pokrývajúca agentov pre jedno chatovanie,
  nástroje/volanie funkcií, konfiguráciu Azure OpenAI (Microsoft Foundry) a orchestráciu
  workflow viacagentového systému (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** dokumentovaný ako offline / lokálny poskytovateľ (spolu s Ollama) v
  `00-course-setup/03-providers.md` a lekcii `19-slm`.
- **Workflowy kontinuálnej integrácie**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (vynucované na udržiavanom module `shared/`,
    doporučené v celej osnovy), poradenský ESLint beh a pytest úloha.
  - `.github/workflows/security.yml` — Analýza CodeQL (Python + JavaScript/TypeScript) a
    kontrola závislostí pri pull requestoch.
- **Súbor testov** pod `tests/` — 41 pytest testov pokrývajúcich spoločný utility modul.
- **Zručnosť migrácie z Azure OpenAI → Responses API** pod
  `.github/skills/azure-openai-to-responses/` slúžiaca na usmernenie pri migrácii API.

### Zmenené

- **Chat Completions API → Responses API** vo všetkých Python a TypeScript ukážkach chatu
  (`client.responses.create(...)` → `response.output_text`), vrátane lekcií 04, 06, 07, 11,
  15 a 18, plus ich README súborov.
- **GitHub Models → Microsoft Foundry Models** v celom texte, odkazoch a príkladoch. GitHub Models
  sa ukončujú koncom júla 2026; príklady teraz odkazujú na katalóg modelov Microsoft Foundry a používajú
  premenné prostredia `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL`.
- **`.env.copy`, `AGENTS.md` a dokumentácia poskytovateľa** aktualizované tak, aby odrážali, že Azure OpenAI je teraz súčasťou
  Microsoft Foundry a predvolená verzia API bola zvýšená na `2024-10-21`.
- **TypeScript príklady** (lekcie 06, 07, 08, 11) prešli z nepodporovaného beta SDK `@azure/openai`
  na balík `openai` (chat aplikácie používajú Responses API; vyhľadávacia aplikácia používa
  embeddings klienta).
- **.NET notebooky** (`dotnet/*.dib`) štandardizované na `Azure.AI.OpenAI` **2.1.0**: lekcie 06 a 07
  používajú API `ChatClient`, lekcia 08 používa `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), a
  lekcia 09 používa `ImageClient` (`GenerateImage`) s `gpt-image-1`, nahrádzajúc původné
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` z `1.0.0-beta.9`.
- **Modernizácia názvov produktov**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lekcie 14, 16, 17) a "Bing" → **Microsoft Copilot** (lekcia 12), kde tieto názvy odkazovali na
  aktuálne produkty.
- **DevContainer** (`.devcontainer/`) teraz obsahuje rozšírenia Pylance, Black, Ruff, ESLint, Prettier a Copilot,
  povoluje formátovanie pri ukladaní a inštaluje `ruff`, `black`, `mypy` a `pytest`, aby sa CI
  kontroly dali lokálne replikovať.
- **Generovanie obrázkov** (lekcia 09) odporúča `gpt-image-1` pre Azure (Azure katalóg už nezahŕňa
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** aktualizované, aby odrážalo dokončenú prácu (migrácia API, CI,
  DevContainer, testy) a aktuálne fakty (preklady sa produkujú automaticky pomocou
  Azure Co-op Translator; API Assistants je nahradené Responses API).

### Opravené

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` teraz vracia
  prázdny reťazec pre vstup obsahujúci iba medzery namiesto vyvolania chyby "príliš krátky" (v súlade s
  `None` prípad). Nájsť a pokryté novou testovacou sadou.
- **Ukážky obrázkov lekcie 09** — opravené skutočné chyby: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  a premenná, ktorá tiene modul `openai`.
- **Zošit lekcie 15 RAG** — opravené nastavenie klienta, nahradený odstránený `DataFrame.append`
  s `pd.concat` a zmodernizované používanie staršieho SDK.
- Zastaralé / vyradené názvy modelov (`gpt-3.5-turbo`, `gpt-35-turbo`) nahradené `gpt-4o-mini`
  v aktívnych ukážkach; historické výstupy doladenia v lekcii 18 boli zachované a anotované
  namiesto prepísania.

### Zastaralé / Poznámky

- **Ukážky modelov Microsoft Foundry**, ktoré používajú `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — ukážky `githubmodels-*` a `js-githubmodels` a lekcie 19, 20,
  a 21 — zostávajú na Model Inference API, ktoré **nepodporuje** Responses API. Tieto sú
  zámerne ponechané v tomto SDK.
- `AzureOpenAI()` je zámerne zachovaný tam, kde je stále vhodný (embeddingy a generovanie obrázkov),
  keďže tieto pracovné postupy nie sú súčasťou migrácie na Responses API.
- `text-embedding-ada-002` odkazy sú zachované tam, kde na nich závisí predpočítaný embedding index.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->