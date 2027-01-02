# ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ ਡਾਟਾ ਤਿਆਰੀ

ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ ਡਾਟਾ ਤਿਆਰੀ ਸਕ੍ਰਿਪਟਾਂ YouTube ਵੀਡੀਓਜ਼ ਦੇ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਡਾਊਨਲੋਡ ਕਰਦੀਆਂ ਹਨ ਅਤੇ ਉਹਨਾਂ ਨੂੰ Semantic Search with OpenAI Embeddings and Functions ਸੈਂਪਲ ਵਿੱਚ ਵਰਤਣ ਲਈ ਤਿਆਰ ਕਰਦੀਆਂ ਹਨ।

ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ ਡਾਟਾ ਤਿਆਰੀ ਸਕ੍ਰਿਪਟਾਂ ਨੂੰ Windows 11, macOS Ventura ਅਤੇ Ubuntu 22.04 ਦੇ ਨਵੀਨਤਮ ਰਿਲੀਜ਼ਾਂ ਉੱਤੇ ਟੈਸਟ ਕੀਤਾ ਗਿਆ ਹੈ (ਅਤੇ ਇਸ ਤੋਂ ਬਾਅਦ ਦੇ ਸੰਸਕਰਣਾਂ ਉੱਤੇ).

## ਲੋੜੀਂਦੇ Azure OpenAI Service ਸਰੋਤ ਬਣਾਓ

> [!IMPORTANT]
> ਅਨੁਕੂਲਤਾ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ ਅਸੀਂ Azure CLI ਨੂੰ ਨਵੀਨਤਮ ਸੰਸਕਰਣ ਵਿੱਚ ਅੱਪਡੇਟ ਕਰਨ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਦੇ ਹਾਂ
> ਵੇਖੋ [ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. ਇੱਕ ਸਰੋਤ ਸਮੂਹ ਬਣਾਓ

> [!NOTE]
> ਇਨ੍ਹਾਂ ਹਦਾਇਤਾਂ ਲਈ, ਅਸੀਂ East US ਵਿੱਚ "semantic-video-search" ਨਾਮ ਦਾ ਸਰੋਤ ਸਮੂਹ ਵਰਤ ਰਹੇ ਹਾਂ।
> ਤੁਸੀਂ ਸਰੋਤ ਸਮੂਹ ਦਾ ਨਾਮ ਬਦਲ ਸਕਦੇ ਹੋ, ਪਰ ਸਰੋਤਾਂ ਦੀ ਸਥਿਤੀ ਬਦਲਦੇ ਸਮੇਂ, 
> ਜਾਂਚੋ [ਮਾਡਲ ਉਪਲਬਧਤਾ ਸਾਰਣੀ](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service ਸਰੋਤ ਬਣਾਓ।

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. ਇਸ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਵਰਤੋਂ ਲਈ ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀਆਂ ਪ੍ਰਾਪਤ ਕਰੋ

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. ਹੇਠਾਂ ਦਿੱਤੇ ਮਾਡਲ ਡਿਪਲੌਇ ਕਰੋ:
   - `text-embedding-3-small` ਸੰਸਕਰਣ `1`ਨਾਮ ਵਾਲਾ `text-embedding-3-small`
   - `gpt-6-luna` ਸੰਸਕਰਣ `2026-09-22`ਨਾਮ ਵਾਲਾ `gpt-6-luna`; ਜਾਂਚੋ [ਪ੍ਰਦਾਤਾ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਦੀ ਸਮੀਖਿਆ](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) ਅਤੇ ਪਹਿਲਾਂ ਖੇਤਰੀ ਉਪਲਬਧਤਾ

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

## ਲੋੜੀਂਦਾ ਸੌਫਟਵੇਅਰ

- [Python 3.12 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); ਨਵੇਂ ਵਾਤਾਵਰਣ ਲਈ Python 3.14.11 ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।

## ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

YouTube ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ ਡਾਟਾ ਤਿਆਰੀ ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਉਣ ਲਈ ਹੇਠਾਂ ਦਿੱਤੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਲੋੜੀਂਦੇ ਹਨ।

### Windows ਉੱਤੇ

ਵੇਰੀਏਬਲਾਂ ਨੂੰ ਆਪਣੇ `user` ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਨ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` ਲਈ [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux ਅਤੇ macOS ਉੱਤੇ

ਹੇਠਾਂ ਦਿੱਤੇ export ਕਮਾਂਡਾਂ ਨੂੰ ਆਪਣੇ `~/.bashrc` ਜਾਂ `~/.zshrc` ਫ਼ਾਈਲ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਨ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## ਲੋੜੀਂਦੀਆਂ Python ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਸਟਾਲ ਕਰੋ

ਡਾਟਾ-ਤਿਆਰੀ ਸਕ੍ਰਿਪਟਾਂ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ; ਤੁਹਾਨੂੰ ਵੱਖਰੀ ਸੈਂਪਲ ਰਿਪੋਜ਼ਟਰੀ ਕਲੋਨ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ। ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ, scripts ਫੋਲਡਰ ਵਿੱਚ ਜਾਓ ਅਤੇ ਇੱਕ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਬਣਾਓ।

Windows ਉੱਤੇ:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ਅਤੇ Linux ਉੱਤੇ:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ ਡਾਟਾ ਤਿਆਰੀ ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਓ

ਆਪਣੇ ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ ਲਈ ਕਮਾਂਡ ਨੂੰ `08-building-search-applications/scripts` ਫੋਲਡਰ ਤੋਂ ਚਲਾਓ। ਸਕ੍ਰਿਪਟਾਂ YouTube Data API ਅਤੇ Azure OpenAI ਨੂੰ ਕਾਲ ਕਰਦੀਆਂ ਹਨ, ਜਿਸ ਨਾਲ ਖ਼ਰਚਾ ਹੋ ਸਕਦਾ ਹੈ।

### Windows ਉੱਤੇ

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS ਅਤੇ Linux ਉੱਤੇ

```bash
./prepare_transcripts_ai_show.sh
```

ਤਿੰਨ-ਮਿੰਟ ਦਾ ਖੋਜ ਇੰਡੈਕਸ ਇੱਥੇ ਲਿਖਿਆ ਜਾਂਦਾ ਹੈ `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->