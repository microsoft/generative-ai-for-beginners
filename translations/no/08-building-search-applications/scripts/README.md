# Klargjøring av transkripsjonsdata

Skriptene for klargjøring av transkripsjonsdata laster ned transkripsjoner av YouTube-videoer og klargjør dem for bruk med eksempelet Semantic Search with OpenAI Embeddings and Functions.

Skriptene for klargjøring av transkripsjonsdata er testet på de nyeste versjonene av Windows 11, macOS Ventura og Ubuntu 22.04 (og nyere).

## Opprett nødvendige Azure OpenAI Service-ressurser

> [!IMPORTANT]
> Vi anbefaler at du oppdaterer Azure CLI til den nyeste versjonen for å sikre kompatibilitet med OpenAI
> Se [dokumentasjonen](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Opprett en ressursgruppe

> [!NOTE]
> I denne veiledningen bruker vi ressursgruppen «semantic-video-search» i East US.
> Du kan endre navnet på ressursgruppen, men hvis du endrer plasseringen av ressursene, 
> må du sjekke [tabellen over tilgjengelige modeller](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Opprett en Azure OpenAI Service-ressurs.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Hent endepunktet og nøklene som skal brukes i dette programmet

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Distribuer følgende modeller:
   - `text-embedding-3-small` versjon `1`, med navnet `text-embedding-3-small`
   - `gpt-6-luna` versjon `2026-09-22`, med navnet `gpt-6-luna`; sjekk [leverandørens gjennomgang av livssyklusen](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) og regional tilgjengelighet først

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

## Nødvendig programvare

- [Python 3.12 eller nyere](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 anbefales for et nytt miljø.

## Miljøvariabler

Følgende miljøvariabler er nødvendige for å kjøre skriptene for klargjøring av YouTube-transkripsjonsdata.

### På Windows

Vi anbefaler at du legger til variablene i `user` miljøvariablene dine.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` for [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### På Linux og macOS

Vi anbefaler at du legger til følgende eksportkommandoer i `~/.bashrc` eller `~/.zshrc` filen.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Installer de nødvendige Python-bibliotekene

Skriptene for klargjøring av data er inkludert i dette repositoriet. Du trenger ikke å klone et separat eksempelrepositorium. Gå til skriptmappen fra roten av repositoriet, og opprett et virtuelt miljø.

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

## Kjør skriptene for klargjøring av YouTube-transkripsjonsdata

Kjør kommandoen for operativsystemet ditt fra `08-building-search-applications/scripts` mappen. Skriptene kaller YouTube Data API og Azure OpenAI, noe som kan medføre kostnader.

### På Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### På macOS og Linux

```bash
./prepare_transcripts_ai_show.sh
```

Den tre minutter lange søkeindeksen skrives til `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->