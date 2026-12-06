# Промени

Всички забележителни промени в учебната програма Generative AI for Beginners са документирани в този файл.

Форматът е базиран на [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Тъй като това е
учебна програма, а не версиониран софтуер, записите са групирани по дата.

## [2026-12-04] — Обновяване на разработката на агент за Урок 17

### Променено

- Microsoft Agent Framework беше направен основната рамка за Урок 17, като замени остарелите
  уроци за изпълнители и изследователски проекти с Foundry Models, управлявани жизнени цикли на агенти,
  разрешения на инструменти, наблюдаемост и учебен стартъп работен поток.
- Добавени фиксирани примери с Python 3.11+ и еквивалент в .NET с използване на Entra ID, типизирани инструменти
  и съхранени сесии; актуализирани насоки за споделена настройка и алтернативен текст на изображения.
- Отбелязани генерираните преводи и метаданни на изображения за регенериране на работния поток;
  преведените файлове остават непроменени.

## [2026-11-03] — Мигриране от пенсионирания Azure AI Inference SDK

### Промени

- Бета версията на `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK беше
  [пенсионирана на 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Примерите с Microsoft Foundry Models в уроци 04, 06, 07, 08, 11 и 21 (`githubmodels-*` и
  `js-githubmodels`) вече използват стабилния `openai` SDK срещу Foundry `/openai/v1/` endpoint:
  `client.responses.create()` за `gpt-5-mini` и `client.chat.completions.create()` за
  Llama `temperature` демата и моделите Llama от урок 21. Примерът за извикване на инструменти в урок 11 на JS вече използва
  Responses API `function_call` / `function_call_output` елементи.
- `AZURE_INFERENCE_ENDPOINT` вече е базовият URL за ресурсите на Foundry
  (`https://<resource-name>.services.ai.azure.com`, без `/models` суфикс); примерите добавят `/openai/v1/`.
- Премахнат `azure-ai-inference` от `requirements.txt`, `pyproject.toml` и средата за разработка с контейнер,
  както и `@azure-rest/ai-inference` / `@azure/core-auth` от корена и
  `js-githubmodels` `package.json` файлове. Повишен минимумът за Python `openai` до `>=1.66.0` (Responses API).

## [2026-07-16] — Валидация на съдържанието + изображение активи за урок 09

### Промени

- **Урок 10 (low-code AI приложения):** обновени два пенсионирани `docs.microsoft.com/powerapps/...` Dataverse
  линка към текущия `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (проверени на живо).
- **Урок 17 (AI агенти):** модернизиран даден пример за модел (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) и името на placeholder за разгръщане в примера Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Корен `README.md`:** добавен липсващият `?WT.mc_id=academic-105485-koreyst` tracking ID към
  линка *Microsoft for Startups*.
- **Изображения активи за урок 09** регенерирани с модела `gpt-image`: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png` и
  `images/startup.png` (примерът за редактиране преди/след беше произведен чрез истинско
  `client.images.edit` повикване с генерирана маска).

### Валидация

- Одитирани README файловете за уроци 01, 03, 05, 12, 14 и 16 — всички актуални (правилно Microsoft Foundry
  наименования и връзки); не са необходими промени.
- Проведена пълна валидация на markdown във всички 41 markdown файла в хранилището (без преводните) за
  остарели пътища към документация, `/en-us/` Microsoft локали, остарели имена на продукти/модели, липсващи tracking
  ID, и счупени относителни връзки/изображения. Единствената приложима дупка беше липсващият *Microsoft for Startups* tracking ID;
  всички други флагове се потвърдиха като фалшиви позитивни (автоматично генерирани преводни връзки,
  коментирани плейсхолдъри и трети страни `/en/` структурни URL адреси).

## [2026-07-15] — Преписване на урок 09 (Изображения приложения) за GPT моделите за изображения

### Промени

- **Пренаписан урок 09 "Създаване на приложения за генериране на изображения"** около актуалния **`gpt-image`**
  семейство модели (по подразбиране **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` също GA), заменящо
  наследеното съдържание на DALL·E 2/3. Основни корекции:
  - `gpt-image` моделите връщат изображението като **base64 (`b64_json`)**, а не URL. Актуализирани са всички примери да използват
    `base64.b64decode(...)` вместо изтегляне на `url` с `requests`.
  - Повишена версията на image API до `2025-04-01-preview`.
  - Заменена е измислената секция "temperature" (image моделите не приемат `temperature`) и съдържанието за
    DALL·E-2-специфичните image **variations** с секция за **редактиране на изображение** (маска/попълване).
  - Актуализирани са `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, и двете
    учебни тетрадки (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`) и .NET `.dib` тетрадка.

### Премахнати

- Изтрити остарелите `python/aoai-app-variation.py` и `python/oai-app-variation.py` примери
  (`images.create_variation` е само за DALL·E-2 и не се поддържа от `gpt-image`).
- Изтрити 4 изолирани image ресурса, свързани с премахнатата секция за сравнение на температура
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Премахната е ненужната зависимост `requests` от Python примерите и изискванията в урока.

### Потвърдени

- Изпълнен `aoai-app.py` end-to-end срещу разгръната `gpt-image-1.5` модела и потвърдено, че процесът decode/save с base64
  генерира PNG. Тетрадките са потвърдени като валиден JSON.

## [2026-07-14] — Актуализация на подразбиращата се модел + насочване с reasoning модел

### Променено

- **Подразбиращ се чат модел `gpt-4o-mini` → `gpt-5-mini`** във всички изпълними примери,
  документация и конфигурация. Това е продиктувано от статуса на жизнения цикъл на модела: в Microsoft Foundry,
  `gpt-4o-mini` (спира 2026-10-01) и цялото семейство `gpt-4.1` (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, спират 2026-10-14) са в процес на **отпадане**, докато **семейство GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) е Общодостъпно** (спира 2027-02-06). Актуализирано:
  - `.env.copy`, `00-course-setup/03-providers.md` (препоръчително разгръщане и `az cognitiveservices`
    deploy команди), и README файловете за уроци 04, 06, 07 и 15.
  - Примери на Python в урок 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) и скриптовете на урок 08.
  - Примери на TypeScript / JavaScript в уроци 06, 07 и 11, и `.dib` .NET тетрадките за
    уроци 06 и 07.
  - Тетрадки за задания в уроци 04, 06, 07 и 11 (кодови клетки), плюс `shared/python/api_utils.py`
    примери с docstring.
- **Насоки за параметъра Reasoning-model (ново).** `gpt-5-mini` е *reasoning* модел: той **не**
  поддържа `temperature`/`top_p`, и използва `max_completion_tokens` (чат завършвания) /
  `max_output_tokens` (Responses API) вместо `max_tokens`. Съответно:
  - Премахнати `temperature`/`top_p`/`max_tokens` от примерите, които сега по подразбиране използват `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README на урок 15 RAG).
  - Добавена бележка **"Reasoning models не използват `temperature`"** в урок 06, която обяснява, че
    reasoning моделите се управляват чрез **prompt engineering + reasoning контролите**, а не
    чрез sampling настройки, докато `temperature`/`top_p` остават валидни за не-reasoning модели
    (GPT-4.x, Mistral, Llama, Phi, отворени модели).
- **`gpt-5-mini` не се използва за урока за фина настройка (урок 18).** GPT-5 поддържа само
  reinforcement fine-tuning (RFT); уроци 18 с ръчно наблюдавана фина настройка (SFT) запазва
  `gpt-4.1-mini`, която поддържа SFT/DPO.
- **Temperature демонстрациите използват Llama модел.** За да продължи образованието с `temperature` (което reasoning моделите
  отказват), се използва `Llama-3.3-70B-Instruct` модел чрез Foundry Models endpoint. Добавена е нова
  `AZURE_INFERENCE_CHAT_MODEL` променлива в `.env.copy`; уроци 04/06 `githubmodels` тетрадките и
  `06` `js-githubmodels` примерът я четат (с връщане към `Llama-3.3-70B-Instruct`) и запазват техните
  `temperature`/`top_p`/`max_tokens` демонстрации.
- **JS / .NET примерите са обновени за GPT-5.** Премахнати `temperature`/`top_p`/`max_tokens` от GPT-5
  примерите (`06` `recipe-app` TypeScript, `06` `.dib` .NET - който също повдига `MaxOutputTokenCount`
  за да не се съкращава reasoning изхода). `06` `js-githubmodels` примерът вече използва Llama, за да запази
  temperature демонстрацията си. `.dib` отбелязва, че `Azure.AI.Inference` + Llama модел е начинът да
  се демонстрира `Temperature` в .NET.
- `gpt-4o-mini` / `gpt-5-mini` са останали там, където остават точни: препратки към `tiktoken` кодиране на токени,
  списъци за достъпност на модели в каталог, и модели за реч от урок 02 (`gpt-4o-transcribe`).
- Примерите от урок 20 (Mistral) и 21 (Meta) запазват `temperature`/`max_tokens`, защото те са за
  Mistral/Llama модели, които поддържат тези параметри.

## [2026-07-06] — Обновяване за модернизация на съдържанието

Широко обновяване за поддържане на съвременност на учебната програма за 2026: модерни API, актуални
имена на продукти и модели, обновени препоръки за доставчици и нови инструменти за разработчици.

### Добавено

- Раздел **Microsoft Agent Framework** в урок `17-ai-agents` обхващащ единични чат агенти,
  инструменти/извикване на функции, Azure OpenAI (Microsoft Foundry) конфигурация и мулти-агент
  оркестрация на работен поток (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** документиран като офлайн / на устройството доставчик (заедно с Ollama) в
  `00-course-setup/03-providers.md` и урок `19-slm`.
- **Работни потоци за непрекъсната интеграция**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (наложени в поддържания `shared/`
    модул, като препоръка за останалата част от учебния материал), препоръчителен ESLint проход и pytest задание.
  - `.github/workflows/security.yml` — Анализ CodeQL (Python + JavaScript/TypeScript) и
    преглед на зависимости при pull request-и.
- **Тестове** под `tests/` — 41 pytest тестове покриващи споделения модул с помощни функции.
- **Умения за миграция от Azure OpenAI към Responses API** в
  `.github/skills/azure-openai-to-responses/`, използван за насочване на миграцията на API.

### Променено

- **Chat Completions API → Responses API** във всички Python и TypeScript чат примери
  (`client.responses.create(...)` → `response.output_text`), включително уроци 04, 06, 07, 11,
  15 и 18, плюс техните README файлове.
- **GitHub Models → Microsoft Foundry Models** в текста, връзките и примерите. GitHub Models
  се прекратява в края на юли 2026 г.; примерите вече сочат към каталога на моделите на Microsoft Foundry и използват
  променливите на околната среда `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL`.
- **`.env.copy`, `AGENTS.md` и документацията на доставчиците** са актуализирани, за да отразят, че Azure OpenAI вече е част
  от Microsoft Foundry, а подразбиращата се версия на API е повишена до `2024-10-21`.
- **Примери на TypeScript** (уроци 06, 07, 08, 11) преместени от остарелия `@azure/openai`
  бета SDK към пакета `openai` (чат приложенията използват Responses API; търсещото приложение използва
  embeddings клиента).
- **.NET тетрадки** (`dotnet/*.dib`) са стандартизирани на `Azure.AI.OpenAI` **2.1.0**: уроци 06 и 07
  използват API на `ChatClient`, урок 08 използва `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), и
  урок 09 използва `ImageClient` (`GenerateImage`) с `gpt-image-1`, заменяйки наследения
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` от `1.0.0-beta.9`.
- **Модернизация на имената на продуктите**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (уроци 14, 16, 17) и "Bing" → **Microsoft Copilot** (урок 12), където те се отнасят до
  настоящите продукти.
- **DevContainer** (`.devcontainer/`) вече включва разширенията Pylance, Black, Ruff, ESLint, Prettier и Copilot,
  включва включване на форматиране при запис и инсталира `ruff`, `black`, `mypy` и `pytest`, за да могат
  проверките в CI да се възпроизвеждат локално.
- **Генериране на изображения** (урок 09) препоръчва `gpt-image-1` за Azure (каталогът на Azure премахна
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** е актуализиран, за да отрази завършената работа (миграция на API, CI,
  DevContainer, тестове) и актуални факти (преводите се произвеждат автоматично от
  Azure Co-op Translator; Assistants API е заменен от Responses API).

### Поправени

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` вече връща
  празен низ за вход само с интервали вместо да връща грешка "твърде къс" (съобразено с
  случая `None`). Открито и покрито от новия набор тестове.
- **Примери за изображения в урок 09** — коригирани реални грешки: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  и променлива, която засенчваше модула `openai`.
- **RAG тетрадка в урок 15** — поправена конфигурацията на клиента, заместен премахнатият `DataFrame.append`
  с `pd.concat` и модернизирано използването на наследения SDK.
- Остарели / прекратени имена на модели (`gpt-3.5-turbo`, `gpt-35-turbo`) заменени с `gpt-4o-mini`
  в активните примери; историческите изходи от финна настройка в урок 18 са запазени и анотирани,
  а не преписани.

### Остарели / Забележки

- **Примерите на Microsoft Foundry Models** които използват `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — примерите и уроците `githubmodels-*` и `js-githubmodels` и 19, 20,
  и 21 — остават в Model Inference API, който **не** поддържа Responses API. Те са
  умишлено оставени в това SDK.
- `AzureOpenAI()` е умишлено запазен там, където все още е подходящ (вграждания и генериране на изображения),
  тъй като тези работни потоци не са част от миграцията към Responses API.
- `text-embedding-ada-002` препратките се запазват там, където предварително изчислен индекс на вграждания зависи от тях.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->