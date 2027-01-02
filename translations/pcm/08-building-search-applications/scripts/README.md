# Prepare transcription data

The scripts wey dey prepare transcription data dey download YouTube video transcripts and prepare dem make dem fit work with the Semantic Search with OpenAI Embeddings and Functions sample.

Dem don test the scripts wey dey prepare transcription data for the latest releases of Windows 11, macOS Ventura, and Ubuntu 22.04 (an newer ones).

## Create the Azure OpenAI Service resources wey you need

> [!IMPORTANT]
> We dey suggest make you update Azure CLI to the latest version so e go work well with OpenAI
> See [Documentation](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Create one resource group

> [!NOTE]
> For these instructions, we dey use the resource group wey dem name "semantic-video-search" for East US.
> You fit change the name of the resource group, but if you dey change the location for the resources, 
> check [the model availability table](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Create one Azure OpenAI Service resource.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Get the endpoint and keys wey this application go use

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Deploy these models:
   - `text-embedding-3-small` version `1`, wey dem name `text-embedding-3-small`
   - `gpt-6-luna` version `2026-09-22`, wey dem name `gpt-6-luna`; first check [provider lifecycle review](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) and whether e dey available for your region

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

## Software wey you need

- [Python 3.12 or later](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); we dey recommend Python 3.14.11 for new environment.

## Environment variables

You need these environment variables to run the YouTube transcription data prep scripts.

### For Windows

We dey recommend make you add the variables to your `user` environment variables.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` for [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### For Linux and macOS

We dey recommend make you add these exports to your `~/.bashrc` or `~/.zshrc` file.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Install the Python libraries wey you need

The data-preparation scripts dey inside this repository; you no need clone another sample repository. From the repository root, enter the scripts folder and create one virtual environment.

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

## Run the YouTube transcription data prep scripts

Run the command for your operating system from the `08-building-search-applications/scripts` folder. The scripts dey call the YouTube Data API and Azure OpenAI, and dem fit charge you for am.

### For Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### For macOS and Linux

```bash
./prepare_transcripts_ai_show.sh
```

The three-minute search index dey write go `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->