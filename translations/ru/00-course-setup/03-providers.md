# Выбор и настройка поставщика LLM 🔑

Задания **могут** также быть настроены для работы с одним или несколькими развертываниями Больших Языковых Моделей (LLM) через поддерживаемого поставщика услуг, такого как OpenAI, Azure или Hugging Face. Они предоставляют _хостинг-эндпоинт_ (API), к которому мы можем программно обращаться, имея правильные учетные данные (API-ключ или токен). В этом курсе мы рассматриваем следующих поставщиков:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) с разнообразными моделями, включая основную серию GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) для моделей OpenAI с акцентом на готовность к использованию в корпоративной среде
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) для моделей от OpenAI, Meta, Mistral, Cohere, Microsoft и других компаний с аутентификацией через Microsoft Entra ID или ключ API ресурса, если она поддерживается конечной точкой
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) для моделей с открытым исходным кодом и сервера инференса
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) или [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst), если вы предпочитаете запускать модели полностью офлайн на собственном устройстве без необходимости в облачной подписке

**Вам потребуется использовать свои собственные аккаунты для этих упражнений**. Задания являются необязательными, поэтому вы можете настроить одного, всех или ни одного из поставщиков в зависимости от ваших интересов. Некоторые рекомендации по регистрации:

| Регистрация | Стоимость | Ключ API | Песочница | Комментарии |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Цены](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [На основе проекта](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Без кода, веб](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Доступно несколько моделей |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Цены](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Краткое руководство по SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Краткое руководство по Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Для доступа необходимо подать заявку заранее](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Цены](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Настройка проекта](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Песочница Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Требуется подписка Azure; проверьте стоимость моделей и инструментов, право на пробный доступ и квоты |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Цены](https://huggingface.co/pricing) | [Токены доступа](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [В Hugging Chat доступно ограниченное количество моделей](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Бесплатно (работает на вашем устройстве) | Не требуется | [Локальный CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Полностью автономная работа, совместимая с OpenAI конечная точка |
| | | | | |

Следуйте инструкциям ниже, чтобы _настроить_ этот репозиторий для использования с разными поставщиками. Задания, требующие конкретного поставщика, будут содержать один из этих тегов в имени файла:

- `aoai` - требуется конечная точка Azure OpenAI и ключ
- `oai` - требуется конечная точка OpenAI и ключ
- `hf` - требуется токен Hugging Face
- `githubmodels` - префикс устаревшего имени файла; для этих перенесённых примеров требуются конечная точка Microsoft Foundry Models и ключ

Вы можете настроить одного, никого или всех поставщиков. Соответствующие задания просто выдадут ошибку при отсутствии учетных данных.

## Создание файла `.env`

Предполагается, что вы уже прочитали приведенные выше инструкции, зарегистрировались у нужного поставщика и получили необходимые аутентификационные данные (API_KEY или токен). В случае Azure OpenAI предполагается, что у вас также есть действующее развертывание Azure OpenAI Service (эндпоинт) с по крайней мере одной GPT-моделью, развернутой для чат-комплитов.

Следующий шаг — настроить ваши **локальные переменные окружения** следующим образом:

1. Найдите в корневой папке файл `.env.copy`, который должен содержать примерно следующее:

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

2. Скопируйте этот файл в `.env` с помощью приведённой ниже команды. Этот файл _добавлен в .gitignore_, что позволяет защитить секреты.

   ```bash
   cp .env.copy .env
   ```

3. Заполните значения (замените заполнители справа от `=`), как описано в следующем разделе.

4. (По желанию) Если вы используете GitHub Codespaces, вы можете сохранить переменные среды как _секреты Codespaces_, связанные с этим репозиторием. В этом случае вам не потребуется настраивать локальный файл .env. **Однако обратите внимание: этот вариант работает, только если вы используете GitHub Codespaces.** Если вместо этого вы используете Docker Desktop, файл .env всё равно потребуется настроить.

## Заполнение файла `.env`

Давайте быстро рассмотрим названия переменных, чтобы понять, что они означают:

| Переменная  | Описание  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Это токен доступа пользователя, который вы настроили в своём профиле |
| OPENAI_API_KEY | Это ключ авторизации для использования сервиса с конечными точками OpenAI, не относящимися к Azure |
| AZURE_OPENAI_API_KEY | Это ключ авторизации для использования этого сервиса |
| AZURE_OPENAI_ENDPOINT | Это конечная точка развернутого ресурса Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Это конечная точка развертывания модели _генерации текста_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Это конечная точка развертывания модели _векторных представлений текста_ |
| AZURE_INFERENCE_ENDPOINT | Это базовая конечная точка вашего ресурса Microsoft Foundry (например, `https://<resource-name>.services.ai.azure.com`), используемая для моделей Microsoft Foundry. В примерах к ней добавляется `/openai/v1/` |
| AZURE_INFERENCE_CREDENTIAL | Это ключ API для вашего проекта Microsoft Foundry |
| | |

Примечание: Последние две переменные Azure OpenAI соответствуют модели по умолчанию для чат-комплита (генерации текста) и векторного поиска (эмбеддингов) соответственно. Инструкции по их настройке будут приведены в соответствующих заданиях.

## Настройка Azure OpenAI: через портал

> **Примечание:** Azure OpenAI Service теперь входит в состав [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ресурсы и развертывания по-прежнему отображаются в Azure Portal, но повседневное управление моделями (развертывания, песочница, мониторинг) теперь осуществляется через портал Foundry вместо прежней отдельной "Azure OpenAI Studio".

Значения эндпоинта и ключа Azure OpenAI вы найдете в [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), поэтому начнем оттуда.

1. Перейдите в [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst).
1. Нажмите опцию **Ключи и эндпоинт** в боковой панели (меню слева).
1. Нажмите **Показать ключи** — вы увидите: КЛЮЧ 1, КЛЮЧ 2 и Эндпоинт.
1. Используйте значение КЛЮЧ 1 для AZURE_OPENAI_API_KEY.
1. Используйте значение Эндпоинт для AZURE_OPENAI_ENDPOINT.

Далее нам понадобятся эндпоинты для конкретных развернутых моделей.

1. Нажмите опцию **Развертывания моделей** в боковой панели (левое меню) для ресурса Azure OpenAI.
1. На открывшейся странице нажмите **Перейти в портал Microsoft Foundry** (или **Управление развертываниями**, в зависимости от типа ресурса).

Вы попадете в портал Microsoft Foundry, где можно будет найти остальные значения, как описано ниже.

## Настройка Azure OpenAI: через портал Microsoft Foundry

1. Перейдите в [портал Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **через ваш ресурс**, как описано выше.
1. Нажмите вкладку **Развертывания** (боковая панель слева), чтобы увидеть текущие развернутые модели.
1. Если нужная модель не развернута, используйте **Развернуть модель** для ее развертывания из [каталога моделей](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Вам потребуется модель _генерации текста_ — мы рекомендуем: **gpt-5-mini**.
1. Вам потребуется модель _векторных представлений текста_ — мы рекомендуем **text-embedding-3-small**.

Теперь обновите переменные окружения, чтобы отражать используемое имя _развертывания_. Обычно оно совпадает с названием модели, если вы не меняли его явно. Например, у вас может быть:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Не забудьте сохранить файл .env после заполнения**. Теперь вы можете закрыть файл и вернуться к инструкциям для запуска ноутбука.

## Настройка OpenAI: Из профиля

Ваш API-ключ OpenAI можно найти в вашем [аккаунте OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Если у вас его нет, зарегистрируйтесь и создайте API-ключ. После получения ключа используйте его для заполнения переменной `OPENAI_API_KEY` в файле `.env`.

## Настройка Hugging Face: Из профиля

Ваш токен Hugging Face можно найти в настройках профиля на странице [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Не публикуйте и не делитесь токенами публично. Вместо этого создайте новый токен для использования в этом проекте и скопируйте его в файл `.env` под переменную `HUGGING_FACE_API_KEY`. _Примечание:_ технически это не API-ключ, но используется для аутентификации, поэтому мы сохраняем данное имя переменной для согласованности.

## Настройка Microsoft Foundry Models: Через портал

> **Примечание:** Каталог моделей Microsoft Foundry Models включает модели от нескольких поставщиков. Использование не обязательно бесплатно: проверьте выставление счетов по подписке, цены на модели и квоты. В существующих примерах курса используется стандартный SDK OpenAI через конечную точку `/openai/v1/` ресурса.

1. Перейдите в [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) и создайте проект Foundry (или откройте существующий).
1. Просмотрите [каталог моделей](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) и разверните модель, например `gpt-5-mini`.
1. На странице проекта **Обзор** скопируйте **конечную точку** и **ключ API**.
1. Используйте значение ключа для `AZURE_INFERENCE_CREDENTIAL`, а базовый URL-адрес ресурса — для `AZURE_INFERENCE_ENDPOINT` в файле `.env` — только `https://<resource-name>.services.ai.azure.com`, без суффикса `/models` или `/api/projects/...`. Примеры добавляют к нему `/openai/v1/` и используют SDK `openai`, поэтому одна и та же конечная точка работает с моделями OpenAI (например, `gpt-5-mini`) и другими моделями из каталога (например, `Llama-3.3-70B-Instruct`).

### Урок 17: настройка агента без ключа

[Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) использует **конечную точку
проекта**, а не указанный выше базовый URL ресурса. Для этого требуется Python 3.11+ (или .NET 8
SDK), развертывание модели и удостоверение Entra с ролью **Foundry User**
(ранее **Azure AI User**) в
соответствующей области действия. Для создания ресурсов и развертываний требуются дополнительные разрешения.
Следуйте [краткому руководству по ресурсу Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Выполните `az login`, выберите свою подписку, затем скопируйте из урока 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) в `.env` в каталог этого урока:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Установите закреплённые зависимости урока, а не добавляйте Agent Framework в
общую среду курса. В примерах используется `AzureCliCredential` в Python и
`DefaultAzureCredential` в .NET. Для развернутых приложений явно настройте управляемую
учётную запись. Ключ API модели или учётные данные GitHub не нужны.

## Оффлайн / локальные провайдеры

Если вы вовсе не хотите использовать облачную подписку, вы можете запускать совместимые открытые модели напрямую на своем устройстве:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - локальное решение от Microsoft. Оно автоматически выбирает лучший доступный провайдер исполнения (NPU, GPU или CPU) и предоставляет совместимый с OpenAI эндпоинт, так что вы можете использовать большую часть примеров из этого курса с минимальными изменениями. См. [документацию Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) для начала или установите с помощью `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - популярная альтернатива для запуска открытых моделей, таких как Llama, Phi, Mistral и Gemma локально.


См. [Урок 19: Создание с помощью SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) для практических примеров с использованием обоих вариантов.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->