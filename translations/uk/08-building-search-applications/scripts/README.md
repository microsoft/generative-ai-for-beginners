# Підготовка даних транскрипції

Скрипти підготовки даних транскрипції завантажують транскрипти відео з YouTube і готують їх до використання в прикладі семантичного пошуку з вбудовуваннями та функціями OpenAI.

Скрипти підготовки даних транскрипції протестовано в найновіших випусках Windows 11, macOS Ventura та Ubuntu 22.04 (і новіших).

## Створення необхідних ресурсів Azure OpenAI Service

> [!IMPORTANT]
> Радимо оновити Azure CLI до найновішої версії, щоб забезпечити сумісність з OpenAI
> Див. [документацію](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Створіть групу ресурсів

> [!NOTE]
> У цих інструкціях ми використовуємо групу ресурсів із назвою "semantic-video-search" у регіоні East US.
> Ви можете змінити назву групи ресурсів, але якщо змінюєте розташування ресурсів, 
> перевірте [таблицю доступності моделей](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Створіть ресурс Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Отримайте кінцеву точку та ключі для використання в цій програмі

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Розгорніть такі моделі:
   - `text-embedding-3-small` версії `1`, з назвою `text-embedding-3-small`
   - `gpt-6-luna` версії `2026-09-22`, з назвою `gpt-6-luna`; спершу перевірте [огляд життєвого циклу постачальника](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) та регіональну доступність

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
    --deployment-name gpt-6-luna \
    --model-name gpt-6-luna \
    --model-version "2026-09-22" \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "GlobalStandard"
```

## Необхідне програмне забезпечення

- [Python 3.12 або новішої версії](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); для нового середовища рекомендовано Python 3.14.11.

## Змінні середовища

Для запуску скриптів підготовки даних транскрипції YouTube потрібні такі змінні середовища.

### У Windows

Радимо додати змінні до розділу `user` змінних середовища.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` для [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### У Linux і macOS

Радимо додати наведені нижче команди експорту до файлу `~/.bashrc` або `~/.zshrc` .

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Встановлення необхідних бібліотек Python

Скрипти підготовки даних містяться в цьому репозиторії; клонувати окремий репозиторій із прикладом не потрібно. У кореневому каталозі репозиторію перейдіть до папки scripts і створіть віртуальне середовище.

У Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

У macOS і Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Запуск скриптів підготовки даних транскрипції YouTube

Запустіть команду для своєї операційної системи з папки `08-building-search-applications/scripts` . Скрипти викликають YouTube Data API та Azure OpenAI, за використання яких може стягуватися плата.

### У Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### У macOS і Linux

```bash
./prepare_transcripts_ai_show.sh
```

Індекс пошуку за три хвилини записується до `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->