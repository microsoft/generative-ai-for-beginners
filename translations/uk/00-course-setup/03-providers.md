# Вибір і налаштування постачальника LLM 🔑

Завдання **також можна** налаштувати для роботи з однією або кількома моделями великих мовних моделей (LLM) через підтримуваного постачальника послуг, як-от OpenAI, Azure або Hugging Face. Вони надають _розміщену кінцеву точку_ (API) до якої можна програмно звертатися з відповідними обліковими даними (ключем API або токеном). У цьому курсі ми розглянемо таких постачальників:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) із різноманітними моделями, зокрема основною серією GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) для моделей OpenAI з акцентом на корпоративне використання
 - [Моделі Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) для моделей від OpenAI, Meta, Mistral, Cohere, Microsoft та інших із автентифікацією через Microsoft Entra ID або ключ API ресурсу, якщо це підтримується кінцевою точкою
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) для моделей із відкритим кодом і сервера інференсу
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) або [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) якщо ви віддаєте перевагу повністю автономному запуску моделей на власному пристрої без потреби в хмарній підписці

**Для цих вправ вам знадобляться власні облікові записи**. Завдання необов’язкові, тож ви можете налаштувати одного, усіх або жодного з постачальників — на власний розсуд. Ось кілька порад щодо реєстрації:

| Реєстрація | Вартість | Ключ API | Ігрове середовище | Примітки |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Ціни](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [На основі проєкту](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Без коду, вебінтерфейс](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Доступно кілька моделей |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Ціни](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Короткий посібник із SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Короткий посібник зі Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Потрібно заздалегідь подати заявку на доступ](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Ціни](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Налаштування проєкту](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Ігрове середовище Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Потрібна підписка Azure; перевірте модель/плату за використання засобів, відповідність критеріям пробного періоду та квоти |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Ціни](https://huggingface.co/pricing) | [Токени доступу](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [У Hugging Chat доступна обмежена кількість моделей](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Безкоштовно (працює на вашому пристрої) | Не потрібен | [Локальний інтерфейс командного рядка/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Повністю автономна робота, кінцева точка сумісна з OpenAI |
| | | | | |

Дотримуйтеся наведених нижче вказівок, щоб _налаштувати_ цей репозиторій для роботи з різними постачальниками. До завдань, для яких потрібен певний постачальник, у назві файлу буде додано один із таких тегів:

- `aoai` - потрібні кінцева точка й ключ Azure OpenAI
- `oai` - потрібні кінцева точка й ключ OpenAI
- `hf` - потрібен токен Hugging Face
- `githubmodels` - застарілий префікс назви файлу; для перенесених прикладів потрібні кінцева точка й ключ Microsoft Foundry Models

Ви можете налаштувати одного, кількох або жодного з постачальників. Завдання, для яких бракуватиме облікових даних, просто завершаться помилкою.

## Створення `.env` файлу

Припускаємо, що ви вже ознайомилися з наведеними вище рекомендаціями, зареєструвалися у відповідного постачальника й отримали потрібні облікові дані для автентифікації (API_KEY або токен). Для Azure OpenAI ми також припускаємо, що у вас є дійсне розгортання Azure OpenAI Service (кінцевої точки) принаймні з однією розгорнутою моделлю GPT для завершення чату.

Наступний крок — налаштувати **змінні середовища на локальному комп’ютері** таким чином:

1. Знайдіть у кореневій папці `.env.copy` файл, вміст якого має бути приблизно таким:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Скопіюйте цей файл до `.env` за допомогою наведеної нижче команди. Цей файл додано до _gitignore_, для захисту секретів.

   ```bash
   cp .env.copy .env
   ```

3. Заповніть значення (замініть заповнювачі з правого боку `=`) відповідно до опису в наступному розділі.

4. (Варіант) Якщо ви використовуєте GitHub Codespaces, можна зберегти змінні середовища як _секрети Codespaces_ для цього репозиторію. У такому разі вам не потрібно буде налаштовувати локальний файл .env. **Однак зауважте, що цей варіант працює лише в GitHub Codespaces.** Якщо натомість ви використовуєте Docker Desktop, файл .env усе одно потрібно буде налаштувати.

## Заповнення `.env` файлу

Коротко розгляньмо назви змінних, щоб зрозуміти, що вони означають:

| Змінна  | Опис  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Це токен доступу користувача, налаштований у вашому профілі |
| OPENAI_API_KEY | Це ключ авторизації для використання служби з кінцевими точками OpenAI, відмінними від Azure |
| AZURE_OPENAI_API_KEY | Це ключ авторизації для використання цієї служби |
| AZURE_OPENAI_ENDPOINT | Це розгорнута кінцева точка ресурсу Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Це _генерації тексту_ кінцева точка розгортання моделі |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Це _векторних подань тексту_ кінцева точка розгортання моделі |
| AZURE_INFERENCE_ENDPOINT | Це базова кінцева точка вашого ресурсу Microsoft Foundry (наприклад `https://<resource-name>.services.ai.azure.com`), що використовується для Microsoft Foundry Models. Приклади додають до неї `/openai/v1/` цей шлях |
| AZURE_INFERENCE_CREDENTIAL | Це ключ API вашого проєкту Microsoft Foundry |
| | |

Примітка. Останні дві змінні Azure OpenAI задають модель за замовчуванням для завершення чату (генерації тексту) і векторного пошуку (векторних подань) відповідно. Вказівки щодо їх налаштування наведено у відповідних завданнях.

## Налаштування Azure OpenAI: через портал

> **Примітка:** Azure OpenAI Service тепер є частиною [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ресурси й розгортання, як і раніше, відображаються на порталі Azure, але повсякденне керування моделями (розгортаннями, ігровим середовищем і моніторингом) тепер відбувається на порталі Foundry, а не в окремій старій версії «Azure OpenAI Studio».

Значення кінцевої точки й ключа Azure OpenAI можна знайти на [порталі Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) тож почнімо звідти.

1. Перейдіть на [портал Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Натисніть **Keys and Endpoint** на бічній панелі (меню ліворуч).
1. Натисніть **Show Keys** — має з’явитися таке: KEY 1, KEY 2 і Endpoint.
1. Використайте значення KEY 1 для AZURE_OPENAI_API_KEY
1. Використайте значення Endpoint для AZURE_OPENAI_ENDPOINT

Далі нам знадобляться кінцеві точки для конкретних розгорнутих моделей.

1. Натисніть **Model deployments** на бічній панелі (меню ліворуч) ресурсу Azure OpenAI.
1. На сторінці, що відкриється, натисніть **Go to Microsoft Foundry portal** (або **Manage Deployments**, залежно від типу вашого ресурсу)

Ви перейдете на портал Microsoft Foundry, де знайдете інші значення, як описано нижче.

## Налаштування Azure OpenAI: через портал Microsoft Foundry

1. Перейдіть на [портал Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **зі сторінки свого ресурсу** як описано вище.
1. Натисніть вкладку **Deployments** на (бічній панелі ліворуч) щоб переглянути розгорнуті моделі.
1. Якщо потрібну модель ще не розгорнуто, скористайтеся пунктом **Deploy model** щоб розгорнути її з [каталогу моделей](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Вам знадобиться модель _генерації тексту_ рекомендуємо: **gpt-5-mini**
1. Вам знадобиться модель _векторизації тексту_ рекомендуємо **text-embedding-3-small**

Тепер оновіть змінні середовища, вказавши _ім’я розгортання_ яке використовується. Зазвичай воно збігається з назвою моделі, якщо ви не змінили його вручну. Наприклад, у вас може бути:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Не забудьте зберегти файл .env після завершення**. Тепер можна закрити файл і повернутися до вказівок із запуску ноутбука.

## Налаштування OpenAI: через профіль

Ключ API OpenAI можна знайти у своєму [обліковому записі OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Якщо у вас його немає, зареєструйте обліковий запис і створіть ключ API. Отримавши ключ, можна використати його для заповнення змінної `OPENAI_API_KEY` у `.env` файлі.

## Налаштування Hugging Face: через профіль

Токен Hugging Face можна знайти у своєму профілі в розділі [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Не публікуйте й не поширюйте його. Натомість створіть новий токен для цього проєкту й скопіюйте його у `.env` файл у змінну `HUGGING_FACE_API_KEY` . _Примітка:_ Технічно це не ключ API, але він використовується для автентифікації, тому для узгодженості ми залишаємо таку назву.

## Налаштування Microsoft Foundry Models: через портал

> **Примітка:** Microsoft Foundry Models пропонує каталог моделей від кількох постачальників. Використання не обов’язково безкоштовне: перевірте тарифікацію підписки, ціни на моделі й квоти. У наявних прикладах курсу використовується стандартний SDK OpenAI через `/openai/v1/` кінцеву точку ресурсу.

1. Перейдіть до [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) і створіть (або відкрийте) проєкт Foundry.
1. Перегляньте [каталог моделей](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) і розгорніть модель, наприклад `gpt-5-mini`.
1. На сторінці **Overview** проєкту скопіюйте **кінцеву точку** і **ключ API**.
1. Використайте значення ключа для `AZURE_INFERENCE_CREDENTIAL` а базову URL-адресу ресурсу — для `AZURE_INFERENCE_ENDPOINT` у вашому `.env` файлі — лише `https://<resource-name>.services.ai.azure.com`, без суфіксів `/models` або `/api/projects/...` . Приклади додають до неї `/openai/v1/` цей шлях і використовують `openai` SDK, тож та сама кінцева точка працює з моделями OpenAI (наприклад `gpt-5-mini`) та іншими моделями з каталогу (наприклад `Llama-3.3-70B-Instruct`).

### Урок 17: налаштування агента без ключа

[Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) використовує **кінцеву точку проєкту
замість наведеної вище базової URL-адреси ресурсу. Потрібен Python 3.12+**, або .NET 8 (SDK
, розгортання моделі й ідентичність Entra з роллю)Foundry User **для** раніше —
(Azure AI User **у**) відповідній області дії. Для створення розгортання ресурсу
потрібні додаткові дозволи./Дотримуйтеся вказівок
короткого посібника з ресурсів Foundry [. Запустіть](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

, виберіть підписку, а потім скопіюйте `az login`для уроку 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) у `.env` каталог цього уроку:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Установіть зафіксовані залежності уроку замість додавання Agent Framework до спільного середовища
курсу. У прикладах використовуються `AzureCliCredential` у Python і
`DefaultAzureCredential` у .NET. Для розгорнутих програм налаштуйте керовану
ідентичність явно. Ключ API моделі чи облікові дані GitHub не потрібні.

## Автономна робота / Локальні постачальники

Якщо ви не хочете користуватися хмарною підпискою, можна запускати сумісні відкриті моделі безпосередньо на власному пристрої:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — середовище виконання Microsoft на пристрої. Воно автоматично вибирає найкращий засіб виконання (NPU, GPU або CPU) і надає кінцеву точку, сумісну з OpenAI, тож більшість прикладів коду з цього курсу можна використати з мінімальними змінами. Докладніше див. у [документації Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) щоб розпочати роботу, або встановіть його для `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — популярна альтернатива для локального запуску відкритих моделей, як-от Llama, Phi, Mistral і Gemma.

Див. [Урок 19: розробка з малими мовними моделями](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) щоб попрактикуватися з обома варіантами.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->