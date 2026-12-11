# Подготовка данных транскрипции

Скрипты подготовки данных транскрипции загружают расшифровки видео с YouTube и подготавливают их для использования в примере Semantic Search with OpenAI Embeddings and Functions.

Скрипты подготовки данных транскрипции проверены на последних выпусках Windows 11, macOS Ventura и Ubuntu 22.04 (и более поздних версиях).

## Создание необходимых ресурсов Azure OpenAI Service

> [!IMPORTANT]
> Рекомендуем обновить Azure CLI до последней версии для обеспечения совместимости с OpenAI
> См. [документацию](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Создайте группу ресурсов

> [!NOTE]
> В этих инструкциях используется группа ресурсов с именем "semantic-video-search" в регионе East US.
> Вы можете изменить имя группы ресурсов, но при смене расположения ресурсов 
> проверьте [таблицу доступности моделей](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Создайте ресурс Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Получите конечную точку и ключи для использования в этом приложении

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Разверните следующие модели:
   - `text-embedding-3-small` версии `1`, с именем `text-embedding-3-small`
   - `gpt-5-mini` с именем `gpt-5-mini`

```console
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --scale-settings-scale-type "Standard"
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name gpt-5-mini \
    --model-name gpt-5-mini \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "Standard"
```

## Необходимое программное обеспечение

- [Python 3.12 или более поздней версии](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); для новой среды рекомендуется Python 3.14.11.

## Переменные среды

Для запуска скриптов подготовки данных транскрипции YouTube необходимы следующие переменные среды.

### В Windows

Рекомендуем добавить переменные в `user` переменные среды.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` для [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### В Linux и macOS

Рекомендуем добавить следующие команды экспорта в файл `~/.bashrc` или `~/.zshrc` файл.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Установка необходимых библиотек Python

Скрипты подготовки данных включены в этот репозиторий; клонировать отдельный репозиторий с примером не нужно. В корне репозитория перейдите в папку со скриптами и создайте виртуальную среду.

В Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

В macOS и Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Запуск скриптов подготовки данных транскрипции YouTube

Выполните команду для своей операционной системы из папки `08-building-search-applications/scripts` . Скрипты обращаются к YouTube Data API и Azure OpenAI, за использование которых может взиматься плата.

### В Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### В macOS и Linux

```bash
./prepare_transcripts_ai_show.sh
```

Индекс поиска для трёхминутных фрагментов записывается в `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->