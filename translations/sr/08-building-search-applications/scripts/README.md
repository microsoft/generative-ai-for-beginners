# Припрема података за транскрипцију

Скрипте за припрему података за транскрипцију преузимају транскрипте YouTube видео-снимака и припремају их за употребу у примеру Semantic Search with OpenAI Embeddings and Functions.

Скрипте за припрему података за транскрипцију тестиране су на најновијим издањима оперативних система Windows 11, macOS Ventura и Ubuntu 22.04 (и новијим).

## Креирање потребних ресурса Azure OpenAI Service

> [!IMPORTANT]
> Предлажемо да ажурирате Azure CLI на најновију верзију како бисте осигурали компатибилност са OpenAI-јем
> Погледајте [документацију](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Креирајте групу ресурса

> [!NOTE]
> У овим упутствима користимо групу ресурса под називом „semantic-video-search“ у региону East US.
> Можете да промените назив групе ресурса, али ако мењате локацију ресурса, 
> проверите [табелу доступности модела](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Креирајте ресурс Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Преузмите крајњу тачку и кључеве за употребу у овој апликацији

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Примените следеће моделе:
   - `text-embedding-3-small` верзије `1`, под називом `text-embedding-3-small`
   - `gpt-5-mini` под називом `gpt-5-mini`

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

## Потребан софтвер

- [Python 3.12 или новији](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); за ново окружење препоручује се Python 3.14.11.

## Променљиве окружења

За покретање скрипти за припрему података за транскрипцију YouTube видео-снимака потребне су следеће променљиве окружења.

### У оперативном систему Windows

Препоручујемо да додате променљиве у `user` променљиве окружења.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` за [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### У оперативним системима Linux и macOS

Препоручујемо да у датотеку `~/.bashrc` или `~/.zshrc` додате следеће команде export.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Инсталирање потребних Python библиотека

Скрипте за припрему података налазе се у овом спремишту; није потребно да клонирате посебно огледно спремиште. У основном директоријуму спремишта отворите фасциклу scripts и креирајте виртуелно окружење.

У оперативном систему Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

У оперативним системима macOS и Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Покретање скрипти за припрему података за транскрипцију YouTube видео-снимака

Покрените команду за свој оперативни систем из фасцикле `08-building-search-applications/scripts` . Скрипте позивају YouTube Data API и Azure OpenAI, што може довести до трошкова.

### У оперативном систему Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### У оперативним системима macOS и Linux

```bash
./prepare_transcripts_ai_show.sh
```

Индекс претраге за три минута записује се у `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->