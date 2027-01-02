# ಪ್ರತಿಲೇಖನ ಡೇಟಾ ಸಿದ್ಧತೆ

ಪ್ರತಿಲೇಖನ ಡೇಟಾ ಸಿದ್ಧತಾ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು YouTube ವೀಡಿಯೊಗಳ ಪ್ರತಿಲೇಖನಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ, Semantic Search with OpenAI Embeddings and Functions ಮಾದರಿಯೊಂದಿಗೆ ಬಳಸಲು ಅವುಗಳನ್ನು ಸಿದ್ಧಪಡಿಸುತ್ತವೆ.

ಪ್ರತಿಲೇಖನ ಡೇಟಾ ಸಿದ್ಧತಾ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಇತ್ತೀಚಿನ ಬಿಡುಗಡೆಗಳಾದ Windows 11, macOS Ventura ಮತ್ತು Ubuntu 22.04 (ಮತ್ತು ನಂತರದ ಆವೃತ್ತಿಗಳಲ್ಲಿ).

## ಅಗತ್ಯವಿರುವ Azure OpenAI Service ಸಂಪನ್ಮೂಲಗಳನ್ನು ರಚಿಸಿ

> [!IMPORTANT]
> OpenAI ಜತೆ ಹೊಂದಾಣಿಕೆಯನ್ನು ಖಚಿತಪಡಿಸಲು Azure CLI ಅನ್ನು ಇತ್ತೀಚಿನ ಆವೃತ್ತಿಗೆ ನವೀಕರಿಸಲು ನಾವು ಸಲಹೆ ನೀಡುತ್ತೇವೆ
> ನೋಡಿ [ದಸ್ತಾವೇಜನ್ನು](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನು ರಚಿಸಿ

> [!NOTE]
> ಈ ಸೂಚನೆಗಳಿಗಾಗಿ, ನಾವು East US‌ನಲ್ಲಿರುವ "semantic-video-search" ಹೆಸರಿನ ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನು ಬಳಸುತ್ತಿದ್ದೇವೆ.
> ನೀವು ಸಂಪನ್ಮೂಲ ಗುಂಪಿನ ಹೆಸರನ್ನು ಬದಲಾಯಿಸಬಹುದು. ಆದರೆ ಸಂಪನ್ಮೂಲಗಳ ಸ್ಥಳವನ್ನು ಬದಲಾಯಿಸುವಾಗ, 
> ಪರಿಶೀಲಿಸಿ [ಮಾದರಿಗಳ ಲಭ್ಯತೆಯ ಕೋಷ್ಟಕವನ್ನು](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿ.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. ಈ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಬಳಸಲು ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀಗಳನ್ನು ಪಡೆಯಿರಿ

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. ಕೆಳಗಿನ ಮಾದರಿಗಳನ್ನು ನಿಯೋಜಿಸಿ:
   - `text-embedding-3-small` ಆವೃತ್ತಿ `1`ಹೆಸರಿನ `text-embedding-3-small`
   - `gpt-6-luna` ಆವೃತ್ತಿ `2026-09-22`ಹೆಸರಿನ `gpt-6-luna`; ಮೊದಲು ಪರಿಶೀಲಿಸಿ [ಪ್ರೊವೈಡರ್‌ನ ಜೀವನಚಕ್ರ ಪರಿಶೀಲನೆ](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) ಮತ್ತು ಪ್ರಾದೇಶಿಕ ಲಭ್ಯತೆಯನ್ನು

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

## ಅಗತ್ಯವಿರುವ ಸಾಫ್ಟ್‌ವೇರ್

- [Python 3.12 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); ಹೊಸ ಪರಿಸರಕ್ಕಾಗಿ Python 3.14.11 ಅನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ.

## ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು

YouTube ಪ್ರತಿಲೇಖನ ಡೇಟಾ ಸಿದ್ಧತಾ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಚಲಾಯಿಸಲು ಕೆಳಗಿನ ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು ಅಗತ್ಯವಿವೆ.

### Windows‌ನಲ್ಲಿ

ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ನಿಮ್ಮ `user` ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳಿಗೆ ಸೇರಿಸಲು ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` ಗಾಗಿ [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux ಮತ್ತು macOS‌ನಲ್ಲಿ

ಕೆಳಗಿನ ರಫ್ತು ಸೂಚನೆಗಳನ್ನು ನಿಮ್ಮ `~/.bashrc` ಅಥವಾ `~/.zshrc` ಫೈಲ್‌ಗೆ ಸೇರಿಸಲು ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## ಅಗತ್ಯವಿರುವ Python ಲೈಬ್ರರಿಗಳನ್ನು ಸ್ಥಾಪಿಸಿ

ಡೇಟಾ ಸಿದ್ಧತಾ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲೇ ಸೇರಿವೆ; ಪ್ರತ್ಯೇಕ ಮಾದರಿ ರೆಪೊಸಿಟರಿಯನ್ನು ಕ್ಲೋನ್ ಮಾಡುವ ಅಗತ್ಯವಿಲ್ಲ. ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ, scripts ಫೋಲ್ಡರ್‌ಗೆ ಹೋಗಿ ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರಚಿಸಿ.

Windows‌ನಲ್ಲಿ:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ಮತ್ತು Linux‌ನಲ್ಲಿ:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube ಪ್ರತಿಲೇಖನ ಡೇಟಾ ಸಿದ್ಧತಾ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಚಲಾಯಿಸಿ

ನಿಮ್ಮ ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಮ್‌ಗೆ ಸಂಬಂಧಿಸಿದ ಆಜ್ಞೆಯನ್ನು `08-building-search-applications/scripts` ಫೋಲ್ಡರ್‌ನಿಂದ ಚಲಾಯಿಸಿ. ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು YouTube Data API ಮತ್ತು Azure OpenAI ಅನ್ನು ಕರೆಯುತ್ತವೆ; ಇದಕ್ಕೆ ಶುಲ್ಕ ವಿಧಿಸಬಹುದು.

### Windows‌ನಲ್ಲಿ

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS ಮತ್ತು Linux‌ನಲ್ಲಿ

```bash
./prepare_transcripts_ai_show.sh
```

ಮೂರು ನಿಮಿಷಗಳ ಹುಡುಕಾಟ ಸೂಚಿಯನ್ನು ಬರೆಯಲಾಗುವುದು `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->