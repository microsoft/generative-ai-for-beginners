# Припрема података за транскрипцију

Скрипте за припрему података за транскрипцију преузимају транскрипте YouTube видео-снимака и припремају их за употребу у примеру Семантичке претраге са OpenAI уграђивањима и функцијама.

Скрипте за припрему података за транскрипцију тестиране су на најновијим издањима система Windows 11, macOS Ventura и Ubuntu 22.04 (и новијим).

## Креирање потребних ресурса Azure OpenAI услуге

> [!IMPORTANT]
> Предлажемо да ажурирате Azure CLI на најновију верзију како бисте обезбедили компатибилност са OpenAI
> Погледајте [документацију](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Креирајте групу ресурса

> [!NOTE]
> У овим упутствима користимо групу ресурса под називом „semantic-video-search“ у региону East US.
> Можете да промените назив групе ресурса, али ако мењате локацију ресурса, 
> проверите [табелу доступности модела](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Креирајте ресурс Azure OpenAI услуге.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Набавите крајњу тачку и кључеве за употребу у овој апликацији

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Примените следеће моделе:
   - `text-embedding-3-small` верзија `1`, под називом `text-embedding-3-small`
   - `gpt-6-luna` верзија `2026-09-22`, под називом `gpt-6-luna`; најпре проверите [преглед животног циклуса добављача](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) и регионалну доступност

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

## Потребан софтвер

- [Python 3.12 или новији](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); за ново окружење препоручује се Python 3.14.11.

## Променљиве окружења

Следеће променљиве окружења су потребне за покретање скрипти за припрему података за транскрипцију YouTube видео-снимака.

### У систему Windows

Препоручује се да променљиве додате у своје `user` променљиве окружења.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` за [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### У систему Linux и macOS

Препоручује се да додате следеће export команде у своју датотеку `~/.bashrc` или `~/.zshrc` .

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Инсталирајте потребне Python библиотеке

Скрипте за припрему података налазе се у овом репозиторијуму; није потребно да клонирате засебан пример репозиторијума. У корену репозиторијума отворите фасциклу са скриптама и креирајте виртуелно окружење.

У систему Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

У систему macOS и Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Покретање скрипти за припрему података за транскрипцију YouTube видео-снимака

Покрените команду за свој оперативни систем из фасцикле `08-building-search-applications/scripts` . Скрипте позивају YouTube Data API и Azure OpenAI, што може да доведе до трошкова.

### У систему Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### У систему macOS и Linux

```bash
./prepare_transcripts_ai_show.sh
```

Индекс претраге за троминутни интервал се записује у `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->