# Журнал змін

Усі помітні зміни в навчальній програмі Generative AI for Beginners зафіксовані у цьому файлі.

Формат базується на [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Оскільки це навчальна програма, а не версійний програмний пакет, записи згруповані за датами.


## [2026-12-04] — Оновлення розробки агента в уроці 17

### Змінено

- Microsoft Agent Framework став основним фреймворком уроку 17, замінивши застарілі
  керівництва для виконавців та дослідницьких проєктів на Foundry Models, керовані життєві цикли агента,
  дозволи для інструментів, спостережуваність і навчальний робочий процес для стартапів.
- Додані закріплені зразки для Python 3.11+ і еквівалент на .NET з використанням Entra ID, типізовані інструменти
  та збережені сесії; оновлені спільні інструкції з налаштування та альтернативний текст для зображень.
- Позначено згенеровані переклади та метадані зображень для регенерації робочого процесу;
  перекладені файли залишаються без змін.

## [2026-11-03] — Перехід з застарілого Azure AI Inference SDK

### Змінено

- Бета-версія `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK була
  [виведена з експлуатації 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Зразки Microsoft Foundry Models у уроках 04, 06, 07, 08, 11 і 21 (`githubmodels-*` і
  `js-githubmodels`) тепер використовують стабільний `openai` SDK з кінцевою точкою Foundry `/openai/v1/`:
  `client.responses.create()` для `gpt-5-mini`, і `client.chat.completions.create()` для
  демонстрацій Llama `temperature` та моделей Llama уроку 21. Зразок виклику інструментів JS уроку 11 тепер використовує
  Responses API `function_call` / `function_call_output` об’єкти.
- `AZURE_INFERENCE_ENDPOINT` тепер базова URL-адреса ресурсу Foundry
  (`https://<resource-name>.services.ai.azure.com`, без суфікса `/models`); зразки додають `/openai/v1/`.
- Виключено `azure-ai-inference` із `requirements.txt`, `pyproject.toml` та середовища контейнера розробки,
  а також `@azure-rest/ai-inference` / `@azure/core-auth` з кореневого каталогу та
  файлів `js-githubmodels` `package.json`. Піднято мінімальну версію Python `openai` до `>=1.66.0` (Responses API).

## [2026-07-16] — Перевірка контенту + активи зображень уроку 09

### Змінено

- **Урок 10 (додатки з AI низького коду):** оновлено два застарілі посилання `docs.microsoft.com/powerapps/...` Dataverse
  на актуальні `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (перевірено у реальному часі).
- **Урок 17 (AI агенти):** модернізовано застарілий приклад моделі (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) і ім’я заповнювача для розгортання у зразку Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Кореневий `README.md`:** додано відсутній ідентифікатор відстеження `?WT.mc_id=academic-105485-koreyst` до
  посилання *Microsoft for Startups*.
- **Активи зображень уроку 09** регенеровані з моделлю `gpt-image`: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png` і
  `images/startup.png` (пара до/після прикладу редагування створена за допомогою реального
  виклику `client.images.edit` з згенерованою маскою).

### Перевірено

- Проведено аудит README для уроків 01, 03, 05, 12, 14 і 16 — усі актуальні (коректна номенклатура та посилання Microsoft Foundry);
  змін не потребують.
- Проведено повну валідацію markdown для всіх 41 markdown файлу в репозиторії (окрім перекладів),
  перевірено застарілі шляхи документації, `/en-us/` локалі Microsoft, застарілі назви продуктів/моделей, відсутні ідентифікатори відстеження
  та непрацюючі відносні посилання/зображення. Єдина прогалина в ідентифікаторі відстеження — у *Microsoft for Startups*.
  практичні; всі інші прапорці були підтверджені як хибні спрацьовування (автоматично згенеровані посилання на переклад,
  закоментовані заповнювачі та сторонні `/en/` структурні URL-адреси).

## [2026-07-15] — Урок 09 (Застосунки зображень) Переписано для моделей GPT Image

### Змінено

- **Переписано урок 09 "Створення застосунків генерації зображень"** навколо поточного **`gpt-image`**
  родина моделей (за замовчуванням **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` також GA), замінюючи
  застарілий контент DALL·E 2/3. Ключові виправлення:
  - моделі `gpt-image` повертають зображення у вигляді **base64 (`b64_json`)**, а не URL. Оновлено всі приклади для
    `base64.b64decode(...)` замість завантаження `url` з `requests`.
  - Версія API для зображень підвищена до `2025-04-01-preview`.
  - Видалено фіктивний розділ "temperature" (моделі для зображень не приймають `temperature`) та
    контент **варіацій** зображень, притаманний лише DALL·E-2, замінено на розділ **редагування зображення** (маска/добудова).
  - Оновлено `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, обидва
    зразки завдань (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`) та .NET зразок записної книжки `.dib`.

### Видалено

- Видалено застарілі зразки `python/aoai-app-variation.py` та `python/oai-app-variation.py`,
  (`images.create_variation` призначений тільки для DALL·E-2 і не підтримується `gpt-image`).
- Видалено 4 невживані активи зображень, пов’язані з видаленим розділом порівняння температури
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Прибрано непотрібну залежність `requests` з прикладів Python і вимог уроку.

### Перевірено

- Проведено повний тест `aoai-app.py` на розгорнутій моделі `gpt-image-1.5` і підтверджено, що потік декодування/збереження base64
  створює PNG. Записні книжки підтверджені як валідний JSON.

## [2026-07-14] — Оновлення моделі за замовчуванням + Керівництво моделлю міркування

### Зміни

- **Модель чату за замовчуванням `gpt-4o-mini` → `gpt-5-mini`** у всіх виконуваних прикладах навчальної програми,
  документації та конфігурації. Це було викликано статусом життєвого циклу моделі: у Microsoft Foundry,
  `gpt-4o-mini` (виводиться з експлуатації 2026-10-01) та вся родина `gpt-4.1` (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, виводити з експлуатації 2026-10-14) є **Застарілими**, тоді як **серія GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) загальнодоступні** (припиняють підтримку 2027-02-06). Оновлено:
  - `.env.copy`, `00-course-setup/03-providers.md` (рекомендовані команди розгортання та `az cognitiveservices`
    deploy), а також README для уроків 04, 06, 07 і 15.
  - Приклади на Python в уроці 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) та скрипти уроку 08.
  - Приклади на TypeScript / JavaScript у уроках 06, 07 і 11, а також `.dib` .NET зошити для
    уроків 06 і 07.
  - Зошити із завданнями в уроках 04, 06, 07 і 11 (код-сегменти), плюс `shared/python/api_utils.py`
    приклади з рядками документації.
- **Рекомендації щодо параметрів reasoning-моделі (нове).** `gpt-5-mini` — це модель *reasoning*: вона **не**
  підтримує `temperature`/`top_p`, і використовує `max_completion_tokens` (чат-компліти) /
  `max_output_tokens` (Responses API) замість `max_tokens`. Відповідно:
  - Видалено `temperature`/`top_p`/`max_tokens` із прикладів, які тепер за замовчуванням застосовують `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README з уроку 15 RAG).
  - Додано примітку **"Reasoning-моделі не використовують `temperature`"** в уроці 06, де пояснено, що
    reasoning-моделі керуються **prompt engineering + керуванням reasoning**, а не
    налаштуваннями семплування, тоді як `temperature`/`top_p` залишаються дійсними для не-reasoning моделей
    (GPT-4.x, Mistral, Llama, Phi, open моделі).
- **`gpt-5-mini` не використовується у навчальному матеріалі по fine-tuning (урок 18).** GPT-5 підтримує
  лише reinforcement fine-tuning (RFT); тут урок 18 із supervised fine-tuning (SFT) залишає
  `gpt-4.1-mini`, який підтримує SFT/DPO.
- **Демо з температурою використовує модель Llama.** Щоб продовжувати навчати `temperature` (яку reasoning-моделі
  відхиляють), використовується модель `Llama-3.3-70B-Instruct` через точку доступу Foundry Models. Додано нову
  змінну `AZURE_INFERENCE_CHAT_MODEL` в `.env.copy`; зошити уроків 04/06 `githubmodels` і
  приклад `06` `js-githubmodels` читають її (з поверненням до `Llama-3.3-70B-Instruct`) і зберігають свої
  демо `temperature`/`top_p`/`max_tokens`.
- **JS / .NET приклади оновлено для GPT-5.** Видалено `temperature`/`top_p`/`max_tokens` з GPT-5
  прикладів (`06` `recipe-app` TypeScript, `06` `.dib` .NET - також піднято `MaxOutputTokenCount`,
  щоб запобігти обрізанню виходу reasoning). Приклад `06` `js-githubmodels` тепер використовує Llama для збереження демо з температурою.
  `.dib` зазначає, що `Azure.AI.Inference` + модель Llama — це спосіб
  демонструвати `Temperature` у .NET.
- Залишено `gpt-4o-mini` / `gpt-5-mini` там, де вони лишаються актуальними: посилання на кодування токенів `tiktoken`,
  списки доступності моделей у каталозі, та мовні моделі уроку 02 (`gpt-4o-transcribe`).
- Приклади з уроків 20 (Mistral) і 21 (Meta) зберігають `temperature`/`max_tokens`, бо вони зорієнтовані
  на моделі Mistral/Llama, які підтримують ці параметри.

## [2026-07-06] — Оновлення контенту

Широке оновлення для підтримки актуальності навчального плану на 2026 рік: сучасні API, поточні назви продуктів і
моделей, оновлені рекомендації по провайдерах, нові інструменти для роботи розробника.

### Додано

- Розділ **Microsoft Agent Framework** в уроці `17-ai-agents`, що охоплює одноагентні чат-агенти,
  інструменти і функції виклику, конфігурація Azure OpenAI (Microsoft Foundry) та мультиагентську
  оркестрацію робочих процесів (`SequentialBuilder` / `ConcurrentBuilder`).
- Документовано **Foundry Local** як офлайн / локального провайдера (поруч з Ollama) в
  `00-course-setup/03-providers.md` і уроці `19-slm`.
- **Процеси безперервної інтеграції**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (примусове дотримання у підтримуваному модулі `shared/`,
    рекомендації для решти курсу), проходження ESLint, та виконання pytest.
  - `.github/workflows/security.yml` — аналіз CodeQL (Python + JavaScript/TypeScript) та
    перевірка залежностей у запитах на злиття.
- **Тестовий набір** під `tests/` — 41 pytest тест, що охоплюють спільний утилітний модуль.
- **Вміння перенесення Azure OpenAI → Responses API** в
  `.github/skills/azure-openai-to-responses/` для керівництва міграцією API.

### Змінено

- **Chat Completions API → Responses API** у всіх прикладах чату на Python та TypeScript
  (`client.responses.create(...)` → `response.output_text`), включаючи уроки 04, 06, 07, 11,
  15 та 18, а також їх README.
- **GitHub Models → Microsoft Foundry Models** у всьому тексті, посиланнях і прикладах. GitHub Models
  припиняє роботу наприкінці липня 2026 року; приклади зараз посилаються на каталог моделей Microsoft Foundry і використовують
  змінні середовища `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL`.
- **`.env.copy`, `AGENTS.md` та документація провайдера** оновлені, щоб відобразити, що Azure OpenAI тепер є частиною
  Microsoft Foundry, а версія API за замовчуванням піднята до `2024-10-21`.
- **TypeScript приклади** (уроки 06, 07, 08, 11) мігрували з застарілого `@azure/openai`
  beta SDK до пакету `openai` (чат-додатки використовують Responses API; пошуковий додаток використовує
  клієнт embeddings).
- **.NET ноутбуки** (`dotnet/*.dib`) стандартизовані на `Azure.AI.OpenAI` **2.1.0**: уроки 06 і 07
  використовують API `ChatClient`, урок 08 — `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), а
  урок 09 — `ImageClient` (`GenerateImage`) з `gpt-image-1`, замінюючи застарілий
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` з `1.0.0-beta.9`.
- **Модернізація назв продуктів**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (уроки 14, 16, 17) та "Bing" → **Microsoft Copilot** (урок 12), де йшлося про
  актуальні продукти.
- **DevContainer** (`.devcontainer/`) тепер включає розширення Pylance, Black, Ruff, ESLint, Prettier і Copilot,
  увімкнено форматування під час збереження, встановлено `ruff`, `black`, `mypy`, та `pytest`, щоб перевірки CI
  могли повторюватися локально.
- **Генерація зображень** (урок 09) рекомендує `gpt-image-1` для Azure (каталог Azure вилучив
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** оновлено для відображення завершеної роботи (міграція API, CI,
  DevContainer, тести) та актуальних фактів (переклади створюються автоматично за допомогою
  Azure Co-op Translator; API Assistants замінено Responses API).

### Виправлено

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` тепер повертає
  порожній рядок для вводу, що містить лише пропуски, замість помилки "занадто коротко" (відповідно до
  випадку `None`). Знайдено та покрито новим набором тестів.
- **Приклади зображень уроку 09** — виправлено реальні баги: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  та змінна, яка затіняла модуль `openai`.
- **Ноутбук RAG уроку 15** — виправлено налаштування клієнта, замінено видалений `DataFrame.append`
  на `pd.concat`, та модернізовано використання застарілого SDK.
- Застарілі / видалені назви моделей (`gpt-3.5-turbo`, `gpt-35-turbo`) замінені на `gpt-4o-mini`
  в активних прикладах; історичні дані тонкого налаштування в уроці 18 збережені і позначені,
  а не переписані.

### Застаріле / Примітки

- **Приклади Microsoft Foundry Models**, які використовують `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — приклади `githubmodels-*` і `js-githubmodels` та уроки 19, 20
  і 21 — залишаються на Model Inference API, який **не** підтримує Responses API. Вони
  навмисно залишені на цьому SDK.
- `AzureOpenAI()` навмисно збережено, де це ще доречно (embeddings і генерація зображень),
  оскільки ці робочі процеси не є частиною міграції Responses API.
- Посилання `text-embedding-ada-002` збережені, де індекс передобчислених embeddings залежить від них.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->