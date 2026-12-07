# Paghahanda ng data ng transkripsyon

Nagda-download ang mga script para sa paghahanda ng data ng transkripsyon ng mga transcript ng video sa YouTube at inihahanda ang mga ito para gamitin sa halimbawang Semantic Search with OpenAI Embeddings and Functions.

Nasubukan na ang mga script para sa paghahanda ng data ng transkripsyon sa mga pinakabagong release ng Windows 11, macOS Ventura at Ubuntu 22.04 (at mas bago).

## Gumawa ng mga kinakailangang resource para sa Azure OpenAI Service

> [!IMPORTANT]
> Iminumungkahi naming i-update mo ang Azure CLI sa pinakabagong bersyon para matiyak ang pagiging tugma sa OpenAI
> Tingnan ang [Dokumentasyon](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Gumawa ng resource group

> [!NOTE]
> Para sa mga tagubiling ito, ginagamit namin ang resource group na pinangalanang "semantic-video-search" sa East US.
> Maaari mong baguhin ang pangalan ng resource group, ngunit kapag binabago ang lokasyon ng mga resource, 
> tingnan ang [talahanayan ng availability ng modelo](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Gumawa ng resource para sa Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Kunin ang endpoint at mga key na gagamitin sa application na ito

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. I-deploy ang mga sumusunod na modelo:
   - `text-embedding-3-small` bersyon `1`, na pinangalanang `text-embedding-3-small`
   - `gpt-5-mini` na pinangalanang `gpt-5-mini`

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

## Kinakailangang software

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) o mas bago

## Mga variable ng environment

Kinakailangan ang mga sumusunod na variable ng environment para patakbuhin ang mga script para sa paghahanda ng data ng transkripsyon sa YouTube.

### Sa Windows

Inirerekomendang idagdag ang mga variable sa iyong mga variable ng environment na `user`.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` para sa [USER] > `New`.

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

### Sa Linux at macOS

Inirerekomendang idagdag ang mga sumusunod na export sa iyong `~/.bashrc` o `~/.zshrc` file.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## I-install ang mga kinakailangang library ng Python

1. I-install ang [git client](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) kung hindi pa ito naka-install.
1. Mula sa window ng `Terminal`, i-clone ang sample sa folder ng repo na gusto mo.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. Pumunta sa folder na `data_prep`.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Gumawa ng virtual environment ng Python.

    Sa Windows:

    ```powershell
    python -m venv .venv
    ```

    Sa macOS at Linux:

    ```bash
    python3 -m venv .venv
    ```

1. I-activate ang virtual environment ng Python.

   Sa Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   Sa macOS at Linux:

   ```bash
   source .venv/bin/activate
   ```

1. I-install ang mga kinakailangang library.

   Sa Windows:

   ```powershell
   pip install -r requirements.txt
   ```

   Sa macOS at Linux:

   ```bash
   pip3 install -r requirements.txt
   ```

## Patakbuhin ang mga script para sa paghahanda ng data ng transkripsyon sa YouTube

### Sa Windows

```powershell
.\transcripts_prepare.ps1
```

### Sa macOS at Linux

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->