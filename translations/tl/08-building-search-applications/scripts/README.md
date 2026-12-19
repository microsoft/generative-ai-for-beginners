# Paghahanda ng data ng transkripsyon

Nagda-download ang mga script para sa paghahanda ng data ng transkripsyon ng mga transcript ng mga video sa YouTube at inihahanda ang mga ito para magamit sa halimbawang Semantic Search with OpenAI Embeddings and Functions.

Nasubukan na ang mga script para sa paghahanda ng data ng transkripsyon sa mga pinakabagong release ng Windows 11, macOS Ventura at Ubuntu 22.04 (at mas bago).

## Gumawa ng mga kinakailangang resource ng Azure OpenAI Service

> [!IMPORTANT]
> Iminumungkahi naming i-update mo ang Azure CLI sa pinakabagong bersyon para matiyak ang pagiging tugma sa OpenAI
> Tingnan ang [dokumentasyon](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Gumawa ng resource group

> [!NOTE]
> Para sa mga tagubiling ito, ginagamit namin ang resource group na pinangalanang "semantic-video-search" sa East US.
> Maaari mong palitan ang pangalan ng resource group, pero kung babaguhin mo ang lokasyon para sa mga resource, 
> tingnan ang [talahanayan ng availability ng modelo](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Gumawa ng resource ng Azure OpenAI Service.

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
   - `gpt-6-luna` bersyon `2026-09-22`, na pinangalanang `gpt-6-luna`; tingnan muna ang [pagsusuri sa lifecycle ng provider](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) at ang availability sa rehiyon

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

## Kinakailangang software

- [Python 3.12 o mas bago](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); inirerekomenda ang Python 3.14.11 para sa bagong kapaligiran.

## Mga variable ng kapaligiran

Kinakailangan ang mga sumusunod na variable ng kapaligiran para patakbuhin ang mga script sa paghahanda ng data ng transkripsyon ng YouTube.

### Sa Windows

Inirerekomendang idagdag ang mga variable sa iyong `user` mga variable ng kapaligiran.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` para sa [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Sa Linux at macOS

Inirerekomendang idagdag ang mga sumusunod na export sa iyong `~/.bashrc` o `~/.zshrc` file.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## I-install ang mga kinakailangang library ng Python

Kasama sa repositoryong ito ang mga script para sa paghahanda ng data; hindi mo kailangang i-clone ang hiwalay na sample repository. Mula sa root ng repository, pumunta sa folder ng mga script at gumawa ng virtual environment.

Sa Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sa macOS at Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Patakbuhin ang mga script para sa paghahanda ng data ng transkripsyon ng YouTube

Patakbuhin ang command para sa iyong operating system mula sa folder na `08-building-search-applications/scripts` . Tumatawag ang mga script sa YouTube Data API at Azure OpenAI, na maaaring magdulot ng mga singil.

### Sa Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### Sa macOS at Linux

```bash
./prepare_transcripts_ai_show.sh
```

Isinusulat ang tatlong minutong search index sa `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->