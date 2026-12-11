# Prepare transcription data

Di scripts wey prepare transcription data dey download YouTube video transcripts and prepare dem make people fit use dem wit di Semantic Search with OpenAI Embeddings and Functions sample.

Dem don test di transcription data prep scripts on di latest releases of Windows 11, macOS Ventura and Ubuntu 22.04 (and newer).

## Create di Azure OpenAI Service resources wey you need

> [!IMPORTANT]
> We suggest make you update Azure CLI to di latest version so e go work well wit OpenAI
> See [Documentation](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Create one resource group

> [!NOTE]
> For dis instruction, we dey use di resource group wey dem name "semantic-video-search" for East US.
> You fit change di name of di resource group, but if you change di location for di resources, 
> check di [model availability table](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Create one Azure OpenAI Service resource.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Get di endpoint and keys to use for dis application

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Deploy dese models:
   - `text-embedding-3-small` version `1`, wey dem name `text-embedding-3-small`
   - `gpt-5-mini` wey dem name `gpt-5-mini`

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

## Software wey you need

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) or newer

## Environment variables

You need dese environment variables to run di YouTube transcription data prep scripts.

### For Windows

We recommend make you add di variables to your `user` environment variables.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` for [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### For Linux and macOS

We recommend make you add dese exports to your `~/.bashrc` or `~/.zshrc` file.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Install di Python libraries wey you need

Di data-preparation scripts dey inside dis repository; you no need clone another sample repository. From di root of di repository, go inside di scripts folder and create one virtual environment.

For Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For macOS and Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run di YouTube transcription data prep scripts

Run di command for your operating system from di `08-building-search-applications/scripts` folder. Di scripts dey call YouTube Data API and Azure OpenAI, and you fit get charges.

### For Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### For macOS and Linux

```bash
./prepare_transcripts_ai_show.sh
```

Di three-minute search index dey save to `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->