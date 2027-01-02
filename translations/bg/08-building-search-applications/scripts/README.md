# Подготовка на данните за транскрипция

Скриптовете за подготовка на данните за транскрипция изтеглят транскрипции на видеоклипове от YouTube и ги подготвят за използване в примера за семантично търсене с вграждания и функции на OpenAI.

Скриптовете за подготовка на данните за транскрипция са тествани с най-новите версии на Windows 11, macOS Ventura и Ubuntu 22.04 (и по-нови).

## Създаване на необходимите ресурси на Azure OpenAI Service

> [!IMPORTANT]
> Препоръчваме да актуализирате Azure CLI до най-новата версия, за да осигурите съвместимост с OpenAI
> Вижте [документацията](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Създайте група ресурси

> [!NOTE]
> В тези инструкции използваме групата ресурси с име "semantic-video-search" в East US.
> Можете да промените името на групата ресурси, но ако промените местоположението на ресурсите, 
> проверете [таблицата за наличност на моделите](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Създайте ресурс на Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Получете крайната точка и ключовете за използване в това приложение

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Разположете следните модели:
   - `text-embedding-3-small` версия `1`, с име `text-embedding-3-small`
   - `gpt-6-luna` версия `2026-09-22`, с име `gpt-6-luna`; първо проверете [прегледа на жизнения цикъл на доставчика](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) и регионалната наличност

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

## Необходим софтуер

- [Python 3.12 или по-нова версия](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 се препоръчва за нова среда.

## Променливи на средата

За изпълнението на скриптовете за подготовка на данните от транскрипции на YouTube са необходими следните променливи на средата.

### В Windows

Препоръчваме да добавите променливите към вашите `user` променливи на средата.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` за [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### В Linux и macOS

Препоръчваме да добавите следните команди export във вашия `~/.bashrc` или `~/.zshrc` файл.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Инсталиране на необходимите библиотеки на Python

Скриптовете за подготовка на данните са включени в това хранилище; не е необходимо да клонирате отделно примерно хранилище. От основната папка на хранилището отворете папката със скриптове и създайте виртуална среда.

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

## Изпълнение на скриптовете за подготовка на данните от транскрипции на YouTube

Изпълнете командата за вашата операционна система от папката `08-building-search-applications/scripts` . Скриптовете извикват YouTube Data API и Azure OpenAI, което може да доведе до начисляване на такси.

### В Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### В macOS и Linux

```bash
./prepare_transcripts_ai_show.sh
```

Триминутният индекс за търсене се записва в `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->