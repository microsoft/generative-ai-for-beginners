# Дневник промена

Све значајне промене наставног програма Generative AI for Beginners документоване су у овој датотеци.

Формат је заснован на [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Пошто је ово
наставни програм, а не софтверски пакет са верзијама, ставке су груписане по датуму.

## [2026-12-04] — Освежен развој агената у лекцији 17

### Измењено

- Microsoft Agent Framework је постављен као главни оквир у лекцији 17, заменивши застареле
  туторијале за извршиоце и истраживачке пројекте садржајем о Foundry Models, управљаним
  животним циклусима агената, дозволама за алате, видљивости рада и току рада образовног стартапа.
- Додати су примери са фиксираним зависностима за Python 3.11+ и .NET еквивалент који користи Entra ID, типизиране алате
  и трајно сачуване сесије; ажурирана су заједничка упутства за подешавање и алтернативни текст слика.
- Генерисани преводи и метаподаци слика означени су за поновно генерисање у току рада;
  преведене датотеке остају непромењене.

## [2026-11-03] — Прелазак са повученог Azure AI Inference SDK-а

### Измењено

- Бета `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK је
  [повучен 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Примери за Microsoft Foundry Models у лекцијама 04, 06, 07, 08, 11 и 21 (`githubmodels-*` и
  `js-githubmodels`) сада користе стабилни `openai` SDK са Foundry `/openai/v1/` крајњом тачком:
  `client.responses.create()` за `gpt-5-mini`, и `client.chat.completions.create()` за
  Llama `temperature` демонстрације и Llama моделе у лекцији 21. JS пример позивања алата у лекцији 11 сада користи
  Responses API `function_call` / `function_call_output` ставке.
- `AZURE_INFERENCE_ENDPOINT` је сада основни URL Foundry ресурса
  (`https://<resource-name>.services.ai.azure.com`, без `/models` суфикса); примери додају `/openai/v1/`.
- Уклоњен је `azure-ai-inference` из `requirements.txt`, `pyproject.toml`, и окружења развојног контејнера
  и `@azure-rest/ai-inference` / `@azure/core-auth` из коренске датотеке и
  `js-githubmodels` `package.json` датотека. Подигнута је минимална верзија Python `openai` на `>=1.66.0` (Responses API).

## [2026-07-16] — Провера садржаја и сликовни ресурси за лекцију 09

### Измењено

- **Лекција 10 (AI апликације са мало кода):** ажуриране су две везе ка повученим `docs.microsoft.com/powerapps/...` Dataverse
  страницама на актуелне `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (проверено доступне).
- **Лекција 17 (AI агенти):** осавремењен је застарели пример модела (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) и назив примене који је служио као чувар места у примеру за Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Коренски `README.md`:** додат је недостајући `?WT.mc_id=academic-105485-koreyst` идентификатор за праћење у
  *Microsoft for Startups* везу.
- **Сликовни ресурси за лекцију 09** поново су генерисани моделом `gpt-image` : `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, и
  `images/startup.png` (пар слика пре/после у примеру уређивања направљен је стварним
  `client.images.edit` позивом са генерисаном маском).

### Проверено

- Прегледане су README датотеке лекција 01, 03, 05, 12, 14 и 16 — све су актуелне (исправни Microsoft Foundry
  називи и везе); нису биле потребне измене.
- Извршена је потпуна Markdown провера свих 41 Markdown датотека у репозиторијуму (без превода) ради проналажења
  застарелих путања до документације, `/en-us/` Microsoft локализација, застарелих назива производа/модела, недостајућих идентификатора
  за праћење и неисправних релативних веза/слика. Само је један недостатак *Microsoft for Startups* идентификатора за праћење
  захтевао исправку; за све остале ознаке потврђено је да су лажно позитивне (аутоматски генерисане везе ка преводима,
  чувари места у коментарима и структурни `/en/` URL-ови трећих страна).

## [2026-07-15] — Лекција 09 (Апликације за слике) преписана за GPT моделе за слике

### Измењено

- **Преписана је лекција 09 „Израда апликација за генерисање слика"** тако да се заснива на актуелној **`gpt-image`**
  породици модела (подразумевано **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` такође опште доступни), чиме је замењен
  застарели DALL·E 2/3 садржај. Кључне исправке:
  - `gpt-image` модели враћају слику као **base64 (`b64_json`)**, а не као URL. Сви примери су ажурирани да користе
    `base64.b64decode(...)` уместо преузимања `url` помоћу `requests`.
  - Верзија API-ја за слике подигнута је на `2025-04-01-preview`.
  - Измишљени одељак „temperature“ (модели за слике не прихватају `temperature`) и
    садржај о **варијацијама** слика доступним само у DALL·E-2 замењени су одељком о **уређивању слика** (маскирање/попуњавање) .
  - Ажурирани су `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, обе
    бележнице са задацима (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), и .NET `.dib` бележница.

### Уклоњено

- Избрисани су застарели `python/aoai-app-variation.py` и `python/oai-app-variation.py` примери
  (`images.create_variation` је доступан само у DALL·E-2 и није подржан у `gpt-image`).
- Избрисана су 4 напуштена сликовна ресурса повезана са уклоњеним одељком о поређењу температура
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Уклоњена је непотребна `requests` зависност из Python примера и захтева лекције.

### Проверено

- Покренут је `aoai-app.py` од почетка до краја са примењеним `gpt-image-1.5` моделом и потврђено је да base64
  декодирање/чување даје PNG. Потврђено је да су бележнице исправан JSON.

## [2026-07-14] — Ажурирање подразумеваног модела и смернице за моделе за резоновање

### Измењено

- **Подразумевани модел за ћаскање `gpt-4o-mini` → `gpt-5-mini`** у извршивим примерима наставног програма,
  документацији и конфигурацији. Разлог је статус животног циклуса модела: на Microsoft Foundry-ју,
  `gpt-4o-mini` (повлачи се 2026-10-01) а цела `gpt-4.1` породица (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, повлачи се 2026-10-14) имају статус **застаревања**, док је **породица GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) опште доступна** (повлачи се 2027-02-06). Ажурирано је:
  - `.env.copy`, `00-course-setup/03-providers.md` (препоручена примена и `az cognitiveservices`
    команде за примену), као и README датотеке за лекције 04, 06, 07 и 15.
  - Python примери у лекцији 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) и скрипте у лекцији 08.
  - TypeScript / JavaScript примери у лекцијама 06, 07 и 11, као и `.dib` .NET бележнице за
    лекције 06 и 07.
  - Бележнице са задацима у лекцијама 04, 06, 07 и 11 (ћелије са кодом), као и `shared/python/api_utils.py`
    примери у docstring коментарима.
- **Смернице за параметре модела за резоновање (ново).** `gpt-5-mini` је *модел за резоновање* који **не**
  подржава `temperature`/`top_p`, а користи `max_completion_tokens` (допуне ћаскања) /
  `max_output_tokens` (Responses API) уместо `max_tokens`. Сходно томе:
  - Уклоњени су `temperature`/`top_p`/`max_tokens` из примера који сада подразумевано користе `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, RAG README лекције 15).
  - Додата је напомена **"Модели за резоновање не користе `temperature`"** у лекцију 06, која објашњава да се
    модели за резоновање усмеравају помоћу **инжењеринга упита и контрола резоновања** уместо
    параметара узорковања, док `temperature`/`top_p` остају важећи за моделе који не резонују
    (GPT-4.x, Mistral, Llama, Phi, отворени модели).
- **`gpt-5-mini` се не користи у туторијалу за фино подешавање (лекција 18).** GPT-5 подржава само
  фино подешавање поткрепљењем (RFT); водич за надгледано фино подешавање у лекцији 18 (SFT) задржава
  `gpt-4.1-mini`, који подржава SFT/DPO.
- **Демонстрације температуре користе Llama модел.** Да би се наставило подучавање о `temperature` (који модели за резоновање
  одбијају), `Llama-3.3-70B-Instruct` модел се користи преко крајње тачке Foundry Models. Додата је нова
  `AZURE_INFERENCE_CHAT_MODEL` променљива у `.env.copy`; у лекцији 04/06 `githubmodels` бележнице и
  пример `06` `js-githubmodels` је читају (уз подразумевано враћање на `Llama-3.3-70B-Instruct`) и задржавају своје
  `temperature`/`top_p`/`max_tokens` демонстрације.
- **JS / .NET примери ажурирани за GPT-5.** Уклоњени су `temperature`/`top_p`/`max_tokens` из GPT-5
  примера (`06` `recipe-app` TypeScript, `06` `.dib` .NET — који такође повећава `MaxOutputTokenCount`
  како излаз резоновања не би био скраћен). `06` `js-githubmodels` пример сада користи Llama да би задржао своју
  демонстрацију температуре. У `.dib` је наведено да су `Azure.AI.Inference` и Llama модел начин да се
  демонстрира `Temperature` у .NET-у.
- Задржани су `gpt-4o-mini` / `gpt-5-mini` тамо где су и даље исправни: `tiktoken` референце за кодирање токена
  , листе доступности у каталогу модела и говорни модели из лекције 02 (`gpt-4o-transcribe`).
- Примери из лекција 20 (Mistral) и 21 (Meta) задржавају `temperature`/`max_tokens` јер циљају
  Mistral/Llama моделе, који подржавају те параметре.

## [2026-07-06] — Осавремењивање садржаја

Опсежно освежавање како би наставни програм био тачан за 2026: савремени API-ји, актуелни називи производа и
модела, ажуриране смернице за добављаче и нови алати за развојно искуство.

### Додато

- **Microsoft Agent Framework** одељак у лекцији `17-ai-agents` који обухвата појединачне агенте за ћаскање,
  алате/позивање функција, Azure OpenAI (Microsoft Foundry) конфигурацију и вишеделатничку
  оркестрацију токова рада (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** документован као добављач за рад ван мреже / на уређају (поред Ollama) у
  `00-course-setup/03-providers.md` и лекцији `19-slm`.
- **Токови рада за континуирану интеграцију**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (обавезно за одржавани `shared/`
    модул, саветодавно за остатак наставног програма), саветодавна ESLint провера и pytest задатак.
  - `.github/workflows/security.yml` — CodeQL анализа (Python + JavaScript/TypeScript) и
    преглед зависности при захтевима за повлачење.
- **Скуп тестова** у `tests/` — 41 pytest тест који покрива заједнички помоћни модул.
- **Вештина за миграцију са Azure OpenAI на Responses API** у
  `.github/skills/azure-openai-to-responses/` која служи као водич за миграцију API-ја.

### Измењено

- **Chat Completions API → Responses API** у свим Python и TypeScript примерима за ћаскање
  (`client.responses.create(...)` → `response.output_text`), укључујући лекције 04, 06, 07, 11,
  15 и 18, као и њихове README датотеке.
- **GitHub Models → Microsoft Foundry Models** у прозном тексту, везама и примерима. GitHub Models
  престаје са радом крајем јула 2026; примери сада упућују на каталог модела Microsoft Foundry и користе
  те `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` променљиве окружења.
- **`.env.copy`, `AGENTS.md`и документација за провајдера** ажурирана је тако да одражава да је Azure OpenAI сада део платформе Microsoft Foundry
  а подразумевана верзија API-ја је повећана на `2024-10-21`.
- **Примери на језику TypeScript** (лекције 06, 07, 08, 11) прешли су са застарелог `@azure/openai`
  бета SDK-а на пакет `openai` пакет (апликације за ћаскање користе Responses API; апликација за претрагу користи
  клијент за уграђивања).
- **..NET бележнице** (`dotnet/*.dib`) стандардизоване су на `Azure.AI.OpenAI` **2.1.0**: лекције 06 и 07
  користе `ChatClient` API, лекција 08 користи `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), а
  лекција 09 користи `ImageClient` (`GenerateImage`) са `gpt-image-1`, замењујући застарели
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` из `1.0.0-beta.9`.
- **Осавремењавање назива производа**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (лекције 14, 16, 17) и „Bing“ → **Microsoft Copilot** (лекција 12), где су се ти називи односили на
  актуелне производе.
- **DevContainer** (`.devcontainer/`) сада укључује Pylance, Black, Ruff, ESLint, Prettier и Copilot
  екстензије, омогућава форматирање при чувању и инсталира `ruff`, `black`, `mypy`, као и `pytest` тако да се CI
  провере могу поновити локално.
- **Генерисање слика** (лекција 09) препоручује `gpt-image-1` за Azure (каталог Azure је уклонио
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** ажурирано је тако да одражава обављени посао (миграција API-ја, CI-ја,
  DevContainer-а, тестова) и актуелних чињеница (преводе аутоматски производи
  Azure Co-op Translator; Assistants API је замењен са Responses API-јем).

### Исправљено

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` сада враћа
  празан стринг за унос који садржи само размаке уместо да прикаже грешку „прекратко“ (што је у складу са
  `None` случајем). Пронађено је и обухваћено новим скупом тестова.
- **Примери слика из лекције 09** — исправљене су стварне грешке: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  и променљива која је заклањала `openai` модул.
- **RAG бележница за лекцију 15** — поправљено је подешавање клијента, замењен је уклоњени `DataFrame.append`
  са `pd.concat`и осавремењена је употреба застарелог SDK-а.
- Застарели / називи повучених модела (`gpt-3.5-turbo`, `gpt-35-turbo`) замењени су са `gpt-4o-mini`
  у активним примерима; историјски резултати финог подешавања у лекцији 18 су сачувани и означени
  уместо да буду преправљени.

### Застареле / напомене

- **Примери Microsoft Foundry Models** који користе `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` и `js-githubmodels` примери и лекције 19, 20,
  и 21 — и даље користе Model Inference API, који **не** подржава Responses API. Они су
  намерно остављени на том SDK-у.
- `AzureOpenAI()` намерно се задржава тамо где је и даље прикладно (уграђивања и генерисање слика),
  јер ти радни токови нису део миграције на Responses API.
- `text-embedding-ada-002` референце се задржавају тамо где од њих зависи унапред израчунати индекс уграђивања.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->