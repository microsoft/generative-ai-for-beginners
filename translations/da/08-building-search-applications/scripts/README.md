# Klargøring af transskriptionsdata

Scripts til klargøring af transskriptionsdata henter transskripter fra YouTube-videoer og forbereder dem til brug med eksemplet Semantic Search with OpenAI Embeddings and Functions.

Scripts til klargøring af transskriptionsdata er blevet testet på de seneste udgivelser af Windows 11, macOS Ventura og Ubuntu 22.04 (og nyere).

## Opret de nødvendige Azure OpenAI Service-ressourcer

> [!IMPORTANT]
> Vi anbefaler, at du opdaterer Azure CLI til den nyeste version for at sikre kompatibilitet med OpenAI
> Se [dokumentationen](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Opret en ressourcegruppe

> [!NOTE]
> I denne vejledning bruger vi ressourcegruppen med navnet "semantic-video-search" i East US.
> Du kan ændre navnet på ressourcegruppen, men hvis du ændrer placeringen af ressourcerne, 
> skal du tjekke [tabellen over modeltilgængelighed](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Opret en Azure OpenAI Service-ressource.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Hent slutpunktet og nøglerne til brug i denne applikation

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Udrul følgende modeller:
   - `text-embedding-3-small` version `1`, med navnet `text-embedding-3-small`
   - `gpt-6-luna` version `2026-09-22`, med navnet `gpt-6-luna`; tjek [gennemgangen af udbyderens livscyklus](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) og den regionale tilgængelighed først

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

## Nødvendig software

- [Python 3.12 eller nyere](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 anbefales til et nyt miljø.

## Miljøvariabler

Følgende miljøvariabler er nødvendige for at køre scripts til klargøring af YouTube-transskriptionsdata.

### På Windows

Det anbefales at føje variablerne til dine `user` miljøvariabler.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` for [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### På Linux og macOS

Det anbefales at føje følgende eksportkommandoer til din `~/.bashrc` eller `~/.zshrc` fil.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Installer de nødvendige Python-biblioteker

Scripts til klargøring af data findes i dette repository; du behøver ikke at klone et separat eksempelrepository. Gå fra roden af repositoryet ind i mappen scripts, og opret et virtuelt miljø.

På Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS og Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Kør scripts til klargøring af YouTube-transskriptionsdata

Kør kommandoen for dit operativsystem fra mappen `08-building-search-applications/scripts` . Scriptsene kalder YouTube Data API og Azure OpenAI, hvilket kan medføre omkostninger.

### På Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### På macOS og Linux

```bash
./prepare_transcripts_ai_show.sh
```

Søgeindekset på tre minutter skrives til `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->