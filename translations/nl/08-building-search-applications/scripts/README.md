# Voorbereiding van transcriptiegegevens

De scripts voor de voorbereiding van transcriptiegegevens downloaden YouTube-videotranscripties en bereiden deze voor op gebruik met het voorbeeld Semantic Search with OpenAI Embeddings and Functions.

De scripts voor de voorbereiding van transcriptiegegevens zijn getest op de nieuwste releases van Windows 11, macOS Ventura en Ubuntu 22.04 (en hoger).

## Vereiste Azure OpenAI Service-resources maken

> [!IMPORTANT]
> We raden u aan de Azure CLI bij te werken naar de nieuwste versie om compatibiliteit met OpenAI te garanderen
> Zie [de documentatie](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Een resourcegroep maken

> [!NOTE]
> Voor deze instructies gebruiken we de resourcegroep met de naam "semantic-video-search" in East US.
> U kunt de naam van de resourcegroep wijzigen, maar als u de locatie van de resources wijzigt, 
> raadpleeg dan de [tabel met modelbeschikbaarheid](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Een Azure OpenAI Service-resource maken.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Het eindpunt en de sleutels ophalen voor gebruik in deze toepassing

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Implementeer de volgende modellen:
   - `text-embedding-3-small` versie `1`, met de naam `text-embedding-3-small`
   - `gpt-5-mini` met de naam `gpt-5-mini`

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

## Vereiste software

- [Python 3.12 of hoger](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 wordt aanbevolen voor een nieuwe omgeving.

## Omgevingsvariabelen

De volgende omgevingsvariabelen zijn vereist om de scripts voor de voorbereiding van YouTube-transcriptiegegevens uit te voeren.

### Op Windows

We raden aan de variabelen toe te voegen aan uw `user` omgevingsvariabelen.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` voor [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Op Linux en macOS

We raden aan de volgende exportopdrachten toe te voegen aan uw `~/.bashrc` of `~/.zshrc` bestand.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## De vereiste Python-bibliotheken installeren

De scripts voor gegevensvoorbereiding zijn opgenomen in deze repository; u hoeft geen aparte voorbeeldrepository te klonen. Ga vanuit de hoofdmap van de repository naar de map scripts en maak een virtuele omgeving aan.

Op Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Op macOS en Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## De scripts voor de voorbereiding van YouTube-transcriptiegegevens uitvoeren

Voer de opdracht voor uw besturingssysteem uit vanuit de map `08-building-search-applications/scripts` . De scripts maken gebruik van de YouTube Data API en Azure OpenAI, waarvoor mogelijk kosten in rekening worden gebracht.

### Op Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### Op macOS en Linux

```bash
./prepare_transcripts_ai_show.sh
```

De zoekindex van drie minuten wordt geschreven naar `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->