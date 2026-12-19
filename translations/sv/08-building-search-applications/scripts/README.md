# Förberedelse av transkriptionsdata

Skripten för förberedelse av transkriptionsdata hämtar transkript från YouTube-videor och förbereder dem för användning med exemplet Semantisk sökning med OpenAI-inbäddningar och funktioner.

Skripten för förberedelse av transkriptionsdata har testats med de senaste versionerna av Windows 11, macOS Ventura och Ubuntu 22.04 (och senare).

## Skapa de Azure OpenAI Service-resurser som krävs

> [!IMPORTANT]
> Vi rekommenderar att du uppdaterar Azure CLI till den senaste versionen för att säkerställa kompatibilitet med OpenAI
> Se [dokumentationen](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Skapa en resursgrupp

> [!NOTE]
> I de här instruktionerna använder vi resursgruppen med namnet "semantic-video-search" i East US.
> Du kan ändra namnet på resursgruppen, men om du ändrar resursens plats, 
> kontrollera [tabellen över modelltillgänglighet](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Skapa en Azure OpenAI Service-resurs.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Hämta slutpunkten och nycklarna för användning i det här programmet

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Distribuera följande modeller:
   - `text-embedding-3-small` version `1`, med namnet `text-embedding-3-small`
   - `gpt-6-luna` version `2026-09-22`, med namnet `gpt-6-luna`; kontrollera först [granskningen av leverantörens livscykel](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) och regional tillgänglighet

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

## Programvara som krävs

- [Python 3.12 eller senare](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 rekommenderas för en ny miljö.

## Miljövariabler

Följande miljövariabler krävs för att köra skripten för förberedelse av YouTube-transkriptionsdata.

### På Windows

Vi rekommenderar att du lägger till variablerna i dina `user` miljövariabler.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` för [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### På Linux och macOS

Vi rekommenderar att du lägger till följande exporter i din `~/.bashrc` eller `~/.zshrc` fil.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Installera de Python-bibliotek som krävs

Skripten för dataförberedelse ingår i det här arkivet; du behöver inte klona ett separat exempelarkiv. Gå till skriptmappen från arkivets rot och skapa en virtuell miljö.

På Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS och Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Kör skripten för förberedelse av YouTube-transkriptionsdata

Kör kommandot för ditt operativsystem från `08-building-search-applications/scripts` mappen. Skripten anropar YouTube Data API och Azure OpenAI, vilket kan medföra kostnader.

### På Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### På macOS och Linux

```bash
./prepare_transcripts_ai_show.sh
```

Sökindexet för tre minuter skrivs till `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->