# Вибір і налаштування провайдера LLM 🔑

Завдання **можуть** бути налаштовані для роботи з одним або кількома розгортаннями великої мовної моделі (LLM) через підтримуваного сервісного провайдера, як-от OpenAI, Azure або Hugging Face. Вони надають _хостинговану кінцеву точку_ (API), до якої ми можемо програмно звертатися за допомогою відповідних облікових даних (API ключ або токен). У цьому курсі ми розглядаємо такі провайдери:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) з різноманітними моделями, включно з основною серією GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) для моделей OpenAI з орієнтацією на корпоративну готовність
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) пропонує моделі від OpenAI, Meta, Mistral, Cohere, Microsoft та інших, з аутентифікацією через Microsoft Entra ID або API-ключ ресурсу, підтримувану кінцевою точкою
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) для відкритих моделей і сервера виведення
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) або [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst), якщо ви хочете запускати моделі повністю офлайн на власному пристрої без хмарної підписки

**Для цих вправ вам потрібно користуватися власними обліковими записами**. Завдання є необов’язковими, тож ви можете обрати налаштувати одного, усі або жодного з провайдерів за вашим бажанням. Ось деякі рекомендації щодо реєстрації:

| Реєстрація | Вартість | API ключ | Пісочниця | Коментарі |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Ціни](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Проєктний доступ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Без коду, веб](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Доступні кілька моделей |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Ціни](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Швидкий старт SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Швидкий старт Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Потрібно подавати заявку на доступ](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Ціни](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Налаштування проєкту](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Пісочниця Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Потрібна підписка Azure; перевірте тарифи моделі/інструментів, умови пробного періоду та квоти |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Ціни](https://huggingface.co/pricing) | [Токени доступу](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat підтримує обмежений набір моделей](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Безкоштовно (працює на вашому пристрої) | Не потрібно | [Локальний CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Повністю офлайн, сумісна кінцева точка OpenAI |
| | | | | |

Виконайте інструкції нижче, щоб _налаштувати_ це сховище для роботи з різними провайдерами. Завдання, що потребують конкретного провайдера, матимуть один із цих тегів у назві файлу:

- `aoai` - потребує кінцеву точку та ключ Azure OpenAI
- `oai` - потребує кінцеву точку та ключ OpenAI
- `hf` - потребує токен Hugging Face
- `githubmodels` - старий префікс назви файлу; ці перенесені приклади потребують кінцевої точки та ключа Microsoft Foundry Models

Ви можете налаштувати одного, кількох або жодного з провайдерів. Пов’язані завдання просто викликатимуть помилку за відсутності облікових даних.

## Створіть файл `.env`

Припускаємо, що ви вже ознайомились з вказівками вище, зареєструвались у потрібного провайдера та отримали необхідні облікові дані для аутентифікації (API_KEY або токен). У разі Azure OpenAI припускаємо, що у вас також є діюче розгортання служби Azure OpenAI (кінцева точка) з принаймні однією моделлю GPT для чат-завдань.

Наступний крок — налаштувати ваші **локальні змінні середовища** так:

1. Знайдіть у кореневій папці файл `.env.copy`, у якому мають бути вміст подібний до цього:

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

2. Скопіюйте цей файл у `.env` за допомогою наведених команд. Цей файл _ігнорується git_, аби захистити ваші секрети.

   ```bash
   cp .env.copy .env
   ```

3. Заповніть значення (замініть заповнювачі праворуч від `=`), як описано в наступному розділі.

4. (Опція) Якщо ви користуєтесь GitHub Codespaces, можете зберегти змінні середовища як _секрети Codespaces_, пов’язані з цим репозиторієм. У такому разі локальний .env файл налаштовувати не потрібно. **Однак, ця опція працює тільки для GitHub Codespaces.** Якщо ви використовуєте Docker Desktop, .env файл все одно доведеться налаштувати.

## Заповніть файл `.env`

Швидко ознайомимось із назвами змінних, щоб зрозуміти, що вони означають:

| Змінна  | Опис  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Це токен доступу користувача, який ви налаштовуєте у своєму профілі |
| OPENAI_API_KEY | Це ключ авторизації для роботи з сервісом не Azure OpenAI |
| AZURE_OPENAI_API_KEY | Це ключ авторизації для роботи із цим сервісом |
| AZURE_OPENAI_ENDPOINT | Це розгорнута кінцева точка ресурсу Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Це кінцева точка розгортання _текстогенераційної_ моделі |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Це кінцева точка розгортання _моделі текстових векторних відображень_ |
| AZURE_INFERENCE_ENDPOINT | Це базова кінцева точка вашого ресурсу Microsoft Foundry (наприклад `https://<resource-name>.services.ai.azure.com`), використовується для Microsoft Foundry Models. Приклади додають до неї `/openai/v1/` |
| AZURE_INFERENCE_CREDENTIAL | Це API ключ вашого проєкту Microsoft Foundry |
| | |

Примітка: Останні дві змінні Azure OpenAI відображають модель за замовчуванням для чат-завдань (генерації тексту) і пошуку вектора (ембеддингів) відповідно. Інструкції для їх налаштування будуть визначені у відповідних завданнях.

## Налаштування Azure OpenAI: через портал

> **Примітка:** Служба Azure OpenAI тепер є частиною [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ресурси та розгортання все ще відображаються в Azure Portal, але щоденне керування моделями (розгортання, пісочниця, моніторинг) тепер відбувається у порталі Foundry замість колишнього окремого "Azure OpenAI Studio".

Значення кінцевої точки і ключа Azure OpenAI можна знайти в [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), тому почнемо саме звідти.

1. Перейдіть до [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Натисніть опцію **Keys and Endpoint** у боковому меню (зліва).
1. Натисніть **Show Keys** — повинні з’явитися: KEY 1, KEY 2 і Endpoint.
1. Використайте значення KEY 1 для AZURE_OPENAI_API_KEY
1. Використайте значення Endpoint для AZURE_OPENAI_ENDPOINT

Далі нам потрібні кінцеві точки для конкретних моделей, які ми розгорнули.

1. Натисніть опцію **Model deployments** у меню (зліва) ресурсу Azure OpenAI.
1. На сторінці натисніть **Go to Microsoft Foundry portal** (або **Manage Deployments**, залежно від типу вашого ресурсу)

Це перенаправить вас до порталу Microsoft Foundry, де ми знайдемо інші потрібні значення, описані нижче.

## Налаштування Azure OpenAI: через портал Microsoft Foundry

1. Перейдіть на [портал Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **через ваш ресурс** як описано вище.
1. Клікніть вкладку **Deployments** (у боковому меню зліва), щоб побачити розгорнуті моделі.
1. Якщо потрібна модель не розгорнута, скористайтесь кнопкою **Deploy model** для розгортання із [каталогу моделей](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Вам потрібна _текстогенераційна_ модель — рекомендуємо: **gpt-5-mini**
1. Вам потрібна _модель для текстових ембеддингів_ — рекомендуємо **text-embedding-3-small**

Тепер оновіть змінні середовища, щоб відобразити ім’я _Deployment_, яке використовувалося. Зазвичай це таке саме, як ім’я моделі, якщо ви його явно не змінювали. Тож, наприклад, може бути так:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Не забудьте зберегти файл .env після завершення**. Тепер можете закрити файл і повернутись до інструкцій для запуску ноутбука.

## Налаштування OpenAI: через профіль

Ваш OpenAI API ключ можна знайти у вашому [аккаунті OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Якщо у вас його немає, зареєструйтесь і створіть API ключ. Після отримання ключа використайте його, щоб заповнити змінну `OPENAI_API_KEY` у файлі `.env`.

## Налаштування Hugging Face: через профіль

Ваш токен Hugging Face можна знайти у профілі у розділі [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Не публікуйте та не передавайте його публічно. Натомість створіть новий токен для використання в цьому проєкті і скопіюйте його у файл `.env` у змінну `HUGGING_FACE_API_KEY`. _Примітка:_ це технічно не API ключ, але використовується для аутентифікації, тож зберігаємо таку назву для послідовності.

## Налаштування Microsoft Foundry Models: через портал

> **Примітка:** Microsoft Foundry Models пропонує багато провайдерів у каталозі моделей. Використання може бути не безкоштовним: перевірте рахунки за підписку, ціни моделей та квоти. Існуючі приклади курсу використовують стандартний OpenAI SDK через кінцеву точку ресурсу `/openai/v1/`.

1. Перейдіть на [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) і створіть (або відкрийте) проєкт Foundry.
1. Перегляньте [каталог моделей](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) і розгорніть модель, наприклад `gpt-5-mini`.
1. На сторінці **Overview** проєкту скопіюйте **endpoint** і **API key**.
1. Використайте значення ключа для `AZURE_INFERENCE_CREDENTIAL` і базову URL-адресу ресурсу для `AZURE_INFERENCE_ENDPOINT` у файлі `.env` — лише `https://<resource-name>.services.ai.azure.com` без жодних суфіксів `/models` або `/api/projects/...`. У прикладах додають `/openai/v1/` і використовують SDK `openai`, тож одна й та сама кінцева точка працює як для моделей OpenAI (наприклад `gpt-5-mini`), так і інших моделей каталогу (наприклад `Llama-3.3-70B-Instruct`).

### Урок 17: налаштування агента без ключа

[Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) використовує **проект
кінцева точка**, а не базова URL-адреса ресурсу, наведена вище. Вимагає Python 3.11+ (або .NET 8
SDK), розгортання моделі та ідентичність Entra з роллю **Foundry User**
(раніше **Azure AI User**) у
відповідній області. Для створення ресурсу/розгортання потрібні додаткові дозволи.
Дотримуйтеся інструкцій [Foundry resource quickstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Запустіть `az login`, виберіть свою підписку, а потім скопіюйте урок 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) до `.env` у цій директорії уроку:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Встановіть закріплені вимоги уроку замість додавання Agent Framework до загального
середовища курсу. Приклади використовують `AzureCliCredential` у Python і
`DefaultAzureCredential` у .NET. Для розгорнутих застосунків налаштуйте керовану
ідентичність явно. Ключ моделі API або облікові дані GitHub не потрібні.

## Оффлайн / Локальні постачальники

Якщо ви віддаєте перевагу зовсім не використовувати хмарну підписку, ви можете запускати сумісні відкриті моделі безпосередньо на власному пристрої:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - середовище виконання Microsoft на пристрої. Воно автоматично вибирає найкращий провайдер виконання (NPU, GPU або CPU) і надає кінцеву точку, сумісну з OpenAI, тож ви можете повторно використовувати більшість прикладів коду з цього курсу з мінімальними змінами. Дивіться [документацію Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) для початку або встановіть за допомогою `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - популярна альтернатива для запуску відкритих моделей, таких як Llama, Phi, Mistral і Gemma локально.

Дивіться [Урок 19: Побудова з SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) для практичних прикладів використання обох варіантів.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->