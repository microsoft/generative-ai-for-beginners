# Transcription data prep

The transcription data prep scripts download YouTube video transcripts and prepare them for use with the Semantic Search with OpenAI Embeddings and Functions sample.

The transcription data prep scripts have been tested on the latest releases Windows 11, macOS Ventura and Ubuntu 22.04 (and above).

## Create required Azure OpenAI Service resources

> [!IMPORTANT]
> We suggest you update the Azure CLI to the latest version to ensure compatibility with OpenAI
> See [Documentation](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Create a resource group

> [!NOTE]
> For these instructions we're using the resource group named "semantic-video-search" in East US.
> You can change the name of the resource group, but when changing the location for the resources, 
> check the [model availability table](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Create an Azure OpenAI Service resource.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Get the endpoint and keys for usage in this application

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Deploy the following models:
   - `text-embedding-3-small` version `1`, named `text-embedding-3-small`
   - `gpt-6-luna` version `2026-09-22`, named `gpt-6-luna`; check the [provider lifecycle review](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) and regional availability first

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

## Required software

- [Python 3.12 or later](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 is recommended for a new environment.

## Environment variables

The following environment variables are required to run the YouTube transcription data prep scripts.

### On Windows

Recommend adding the variables to your `user` environment variables.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` for [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### On Linux and macOS

Recommend adding the following exports to your `~/.bashrc` or `~/.zshrc` file.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Install the required Python libraries

The data-preparation scripts are included in this repository; you do not need to clone a separate sample repository. From the repository root, enter the scripts folder and create a virtual environment.

On Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS and Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the YouTube transcription data prep scripts

Run the command for your operating system from the `08-building-search-applications/scripts` folder. The scripts call the YouTube Data API and Azure OpenAI, which may incur charges.

### On Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### On macOS and Linux

```bash
./prepare_transcripts_ai_show.sh
```

The three-minute search index is written to `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->