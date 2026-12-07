# Voorbereiding van transcriptiegegevens

De scripts voor de voorbereiding van transcriptiegegevens downloaden YouTube-videotranscripten en maken deze klaar voor gebruik met het voorbeeld Semantic Search met OpenAI Embeddings and Functions.

De scripts voor de voorbereiding van transcriptiegegevens zijn getest op de nieuwste releases van Windows 11, macOS Ventura en Ubuntu 22.04 (en hoger).

## Vereiste Azure OpenAI Service-resources maken

> [!IMPORTANT]
> We raden aan de Azure CLI bij te werken naar de nieuwste versie om compatibiliteit met OpenAI te garanderen
> Zie [documentatie](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Een resourcegroep maken

> [!NOTE]
> Voor deze instructies gebruiken we de resourcegroep met de naam "semantic-video-search" in East US.
> Je kunt de naam van de resourcegroep wijzigen, maar als je de locatie van de resources wijzigt, 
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

1. De volgende modellen implementeren:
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

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) of hoger

## Omgevingsvariabelen

De volgende omgevingsvariabelen zijn vereist om de scripts voor de voorbereiding van YouTube-transcriptiegegevens uit te voeren.

### In Windows

We raden aan de variabelen toe te voegen aan je omgevingsvariabelen van `user`.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` for [USER] > `New`.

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

### In Linux en macOS

We raden aan de volgende exports toe te voegen aan je bestand `~/.bashrc` of `~/.zshrc`.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## De vereiste Python-bibliotheken installeren

1. Installeer de [git-client](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) als deze nog niet is geïnstalleerd.
1. Kloon het voorbeeld vanuit een `Terminal`-venster naar de gewenste map voor de repository.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. Navigeer naar de map `data_prep`.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Maak een virtuele Python-omgeving.

    In Windows:

    ```powershell
    python -m venv .venv
    ```

    In macOS en Linux:

    ```bash
    python3 -m venv .venv
    ```

1. Activeer de virtuele Python-omgeving.

   In Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   In macOS en Linux:

   ```bash
   source .venv/bin/activate
   ```

1. Installeer de vereiste bibliotheken.

   In Windows:

   ```powershell
   pip install -r requirements.txt
   ```

   In macOS en Linux:

   ```bash
   pip3 install -r requirements.txt
   ```

## De scripts voor de voorbereiding van YouTube-transcriptiegegevens uitvoeren

### In Windows

```powershell
.\transcripts_prepare.ps1
```

### In macOS en Linux

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->