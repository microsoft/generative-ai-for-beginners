# Выбор и настройка поставщика LLM 🔑

Задания **также можно** настроить для работы с одним или несколькими развертываниями больших языковых моделей (LLM) через поддерживаемого поставщика услуг, например OpenAI, Azure или Hugging Face. Они предоставляют _размещенную конечную точку_ (API) к которой можно программно обращаться при наличии соответствующих учетных данных (ключа или токена API). В этом курсе мы рассмотрим следующих поставщиков:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) с широким выбором моделей, включая основную серию GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) для моделей OpenAI с упором на готовность к корпоративному использованию
 - [Модели Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) для моделей OpenAI, Meta, Mistral, Cohere, Microsoft и других, с аутентификацией через Microsoft Entra ID или ключ API ресурса, если это поддерживается конечной точкой
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) для моделей с открытым исходным кодом и сервера инференса
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) или [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) если вы предпочитаете запускать модели полностью автономно на своем устройстве, без необходимости в облачной подписке

**Для выполнения этих упражнений вам понадобятся собственные учетные записи**. Задания необязательны, поэтому в зависимости от ваших интересов вы можете настроить одного, всех или ни одного из поставщиков. Рекомендации по регистрации:

| Регистрация | Стоимость | Ключ API | Песочница | Комментарии |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Цены](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [На основе проектов](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Без кода, веб](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Доступно несколько моделей |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Цены](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Краткое руководство по SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Краткое руководство по Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Для доступа нужно заранее подать заявку](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Цены](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Настройка проекта](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Песочница Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Требуется подписка Azure; проверьте стоимость использования модели/инструментов, соответствие условиям пробного периода и квоты |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Цены](https://huggingface.co/pricing) | [Токены доступа](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [В Hugging Chat доступно ограниченное число моделей](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Бесплатно (работает на вашем устройстве) | Не требуется | [Локальный CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Полностью автономно, конечная точка совместима с OpenAI |
| | | | | |

Следуйте приведенным ниже инструкциям, чтобы _настроить_ этот репозиторий для работы с разными поставщиками. В заданиях, для которых требуется определенный поставщик, в имени файла будет указан один из следующих тегов:

- `aoai` - требуется конечная точка и ключ Azure OpenAI
- `oai` - требуется конечная точка и ключ OpenAI
- `hf` - требуется токен Hugging Face
- `githubmodels` - префикс устаревшего имени файла; для этих перенесенных примеров нужны конечная точка и ключ Microsoft Foundry Models

Можно настроить одного, нескольких или ни одного поставщика. При отсутствии учетных данных соответствующие задания просто завершатся с ошибкой.

## Создание `.env` файла

Предполагается, что вы уже ознакомились с приведенными выше рекомендациями, зарегистрировались у нужного поставщика и получили необходимые учетные данные для аутентификации (API_KEY или токен). Для Azure OpenAI также предполагается наличие действующего развертывания Azure OpenAI Service (конечной точки) как минимум с одной развернутой моделью GPT для генерации ответов в чате.

Следующий шаг — настроить **переменные локального окружения** следующим образом:

1. Найдите в корневой папке `.env.copy` файл, содержимое которого должно выглядеть примерно так:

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

2. Скопируйте этот файл в `.env` с помощью приведенной ниже команды. Этот файл _добавлен в gitignore_, для защиты секретов.

   ```bash
   cp .env.copy .env
   ```

3. Заполните значения (заменив заполнители в правой части `=`) согласно описанию в следующем разделе.

4. (Вариант) Если вы используете GitHub Codespaces, можно сохранить переменные окружения как _секреты Codespaces_ для этого репозитория. В таком случае настраивать локальный файл .env не потребуется. **Однако учтите, что этот вариант работает только при использовании GitHub Codespaces.** Если вместо этого вы используете Docker Desktop, файл .env все равно потребуется.

## Заполнение `.env` файла

Кратко рассмотрим имена переменных, чтобы понять, что они означают:

| Переменная  | Описание  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Это токен доступа пользователя, настроенный в вашем профиле |
| OPENAI_API_KEY | Это ключ авторизации для использования службы с конечными точками OpenAI, не относящимися к Azure |
| AZURE_OPENAI_API_KEY | Это ключ авторизации для использования данной службы |
| AZURE_OPENAI_ENDPOINT | Это развернутая конечная точка ресурса Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Это _генерация текста_ развернутая конечная точка модели |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Это _текстовые эмбеддинги_ развернутая конечная точка модели |
| AZURE_INFERENCE_ENDPOINT | Это базовая конечная точка ресурса Microsoft Foundry (например `https://<resource-name>.services.ai.azure.com`), используемая для Microsoft Foundry Models. Примеры добавляют к ней `/openai/v1/` это значение |
| AZURE_INFERENCE_CREDENTIAL | Это ключ API для проекта Microsoft Foundry |
| | |

Примечание. Последние две переменные Azure OpenAI задают модель по умолчанию для генерации ответов в чате (генерации текста) и векторного поиска (эмбеддингов) соответственно. Инструкции по их настройке будут приведены в соответствующих заданиях.

## Настройка Azure OpenAI: через портал

> **Примечание:** Azure OpenAI Service теперь входит в состав [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ресурсы и развертывания по-прежнему отображаются на портале Azure, но повседневное управление моделями (развертываниями, песочницей и мониторингом) теперь выполняется на портале Foundry, а не в прежней отдельной среде «Azure OpenAI Studio».

Значения конечной точки и ключа Azure OpenAI можно найти на [портале Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) — давайте начнем с него.

1. Перейдите на [портал Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Нажмите **Ключи и конечная точка** на боковой панели (в меню слева).
1. Нажмите **Показать ключи** — должны отобразиться следующие значения: KEY 1, KEY 2 и Endpoint.
1. Используйте значение KEY 1 для AZURE_OPENAI_API_KEY
1. Используйте значение Endpoint для AZURE_OPENAI_ENDPOINT

Далее нам нужны конечные точки для конкретных развернутых моделей.

1. Нажмите **Развертывания моделей** на боковой панели (в меню слева) для ресурса Azure OpenAI.
1. На открывшейся странице нажмите **Перейти на портал Microsoft Foundry** (или **Управление развертываниями**, в зависимости от типа ресурса)

Откроется портал Microsoft Foundry, где можно найти остальные значения, описанные ниже.

## Настройка Azure OpenAI: через портал Microsoft Foundry

1. Перейдите на [портал Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **из вашего ресурса** как описано выше.
1. Нажмите вкладку **Развертывания** на (левой боковой панели) чтобы просмотреть развернутые модели.
1. Если нужная вам модель не развернута, воспользуйтесь пунктом **Развернуть модель** и разверните ее из [каталога моделей](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Вам понадобится _модель генерации текста_ — рекомендуем: **gpt-5-mini**
1. Вам понадобится _модель создания текстовых эмбеддингов_ — рекомендуем **text-embedding-3-small**

Теперь обновите переменные окружения, указав используемое _имя развертывания_ . Обычно оно совпадает с именем модели, если вы не задали его отдельно. Например, значения могут выглядеть так:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Не забудьте сохранить файл .env по завершении**. Теперь можно закрыть файл и вернуться к инструкциям по запуску записной книжки.

## Настройка OpenAI: через профиль

Ключ API OpenAI можно найти в своей [учетной записи OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Если у вас ее нет, зарегистрируйтесь и создайте ключ API. Получив ключ, укажите его в переменной `OPENAI_API_KEY` в `.env` файле.

## Настройка Hugging Face: через профиль

Токен Hugging Face можно найти в профиле в разделе [Токены доступа](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Не публикуйте и не передавайте эти данные другим. Вместо этого создайте новый токен для данного проекта и скопируйте его в `.env` файл, в переменную `HUGGING_FACE_API_KEY` . _Примечание:_ Технически это не ключ API, а средство аутентификации; мы сохраняем такое название для единообразия.

## Настройка Microsoft Foundry Models: через портал

> **Примечание:** В Microsoft Foundry Models представлен каталог моделей от разных поставщиков. Использование не обязательно бесплатно: проверьте тарификацию подписки, цены на модели и квоты. В существующих примерах курса используется стандартный пакет SDK OpenAI через конечную точку `/openai/v1/` ресурса.

1. Перейдите на [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) и создайте (или откройте) проект Foundry.
1. Просмотрите [каталог моделей](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) и разверните модель, например `gpt-5-mini`.
1. На странице **Обзор** проекта скопируйте **конечную точку** и **ключ API**.
1. Используйте значение ключа для `AZURE_INFERENCE_CREDENTIAL` а базовый URL ресурса — для `AZURE_INFERENCE_ENDPOINT` в вашем `.env` файле — только `https://<resource-name>.services.ai.azure.com`, без суффикса `/models` или `/api/projects/...` . Примеры добавляют к ней `/openai/v1/` и используют `openai` SDK, поэтому одна и та же конечная точка подходит для моделей OpenAI (например `gpt-5-mini`) и других моделей из каталога (например `Llama-3.3-70B-Instruct`).

### Урок 17: настройка агента без ключей

[Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) использует **конечную точку
проекта**, , а не указанную выше базовую конечную точку ресурса. Требуется Python 3.12+ (или .NET 8
SDK), развернутая модель и удостоверение Entra с ролью **Пользователь Foundry** в области
(ранее называвшейся **Пользователь Azure AI**) с
соответствующей областью действия. Для создания ресурса и развертывания/требуются дополнительные разрешения.
Следуйте инструкциям [краткого руководства по ресурсам Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Запустите `az login`, выберите подписку и скопируйте конечную точку урока 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) в `.env` каталог этого урока:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Установите закрепленные зависимости для этого урока, а не добавляйте Agent Framework в общую среду
курса. В примерах используются `AzureCliCredential` в Python и
`DefaultAzureCredential` в .NET. Для развернутых приложений явно настройте управляемое удостоверение. Ключ API модели и учетные данные GitHub не требуются.
Управляемое удостоверение необходимо настроить явно. Ключ API модели и учетные данные GitHub не требуются.

## Автономная работа / Локальные поставщики

Если вы предпочитаете вовсе не пользоваться облачной подпиской, можно запускать совместимые модели с открытым исходным кодом непосредственно на своем устройстве:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — среда выполнения Microsoft на устройстве. Она автоматически выбирает оптимальный поставщик вычислений (NPU, GPU или CPU) и предоставляет конечную точку, совместимую с OpenAI, поэтому большую часть примеров кода курса можно использовать практически без изменений. Инструкции по началу работы см. в [документации Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) или установите программу с помощью `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — популярная альтернатива для локального запуска таких моделей с открытым исходным кодом, как Llama, Phi, Mistral и Gemma.

См. [урок 19: работа с малыми языковыми моделями](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) где приведены практические примеры использования обоих вариантов.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->