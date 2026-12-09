# Припрема података за транскрипцију

Скрипте за припрему података за транскрипцију преузимају транскрипте YouTube видео-снимака и припремају их за коришћење у узорку Семантичка претрага помоћу OpenAI уграђивања и функција.

Скрипте за припрему података за транскрипцију тестиране су на најновијим издањима оперативних система Windows 11, macOS Ventura и Ubuntu 22.04 (и новијим).

## Креирајте потребне ресурсе услуге Azure OpenAI

> [!IMPORTANT]
> Предлажемо да ажурирате Azure CLI на најновију верзију како бисте обезбедили компатибилност са OpenAI-јем
> Погледајте [документацију](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Креирајте групу ресурса

> [!NOTE]
> У овим упутствима користимо групу ресурса под називом "semantic-video-search" у региону East US.
> Можете да промените назив групе ресурса, али приликом промене локације ресурса,
> проверите [табелу доступности модела](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Креирајте ресурс услуге Azure OpenAI.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Преузмите крајњу тачку и кључеве за коришћење у овој апликацији

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Примените следеће моделе:
   - `text-embedding-3-small` верзију `1`, под називом `text-embedding-3-small`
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

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) или новији

## Променљиве окружења

Следеће променљиве окружења су потребне за покретање скрипти за припрему података транскрипције YouTube видео-снимака.

### У оперативном систему Windows

Препоручујемо да додате променљиве у променљиве окружења `user`.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` за [USER] > `New`.

```text
AZURE_OPENAI_API_KEY  \<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT \<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME \<your Azure OpenAI Service model deployment name>
GOOGLE_DEVELOPER_API_KEY = \<your Google developer API key>
```

<!-- You can add the environment variables to your PowerShell profile.

```powershell
$env:AZURE_OPENAI_API_KEY = "<your Azure OpenAI Service API key>"
$env:AZURE_OPENAI_ENDPOINT = "<your Azure OpenAI Service endpoint>"
$env:AZURE_OPENAI_MODEL_DEPLOYMENT_NAME = "<your Azure OpenAI Service model deployment name>"
$env:GOOGLE_DEVELOPER_API_KEY = "<your Google developer API key>"
``` -->

### У оперативним системима Linux и macOS

Препоручујемо да додате следеће наредбе export у датотеку `~/.bashrc` или `~/.zshrc`.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## Инсталирајте потребне Python библиотеке

1. Инсталирајте [git клијент](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) ако већ није инсталиран.
1. У прозору `Terminal` клонирајте узорак у фасциклу репозиторијума по избору.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. Идите у фасциклу `data_prep`.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Креирајте виртуелно Python окружење.

    У оперативном систему Windows:

    ```powershell
    python -m venv .venv
    ```

    У оперативним системима macOS и Linux:

    ```bash
    python3 -m venv .venv
    ```

1. Активирајте виртуелно Python окружење.

   У оперативном систему Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   У оперативним системима macOS и Linux:

   ```bash
   source .venv/bin/activate
   ```

1. Инсталирајте потребне библиотеке.

   У оперативном систему Windows:

   ```powershell
   pip install -r requirements.txt
   ```

   У оперативним системима macOS и Linux:

   ```bash
   pip3 install -r requirements.txt
   ```

## Покрените скрипте за припрему података за транскрипцију YouTube видео-снимака

### У оперативном систему Windows

```powershell
.\transcripts_prepare.ps1
```

### У оперативним системима macOS и Linux

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->