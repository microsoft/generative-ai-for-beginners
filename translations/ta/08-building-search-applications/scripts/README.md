# டிரான்ஸ்கிரிப்ஷன் தரவைத் தயாரித்தல்

டிரான்ஸ்கிரிப்ஷன் தரவைத் தயாரிக்கும் ஸ்கிரிப்ட்கள், YouTube வீடியோ டிரான்ஸ்கிரிப்ட்களைப் பதிவிறக்கி, Semantic Search with OpenAI Embeddings and Functions மாதிரியில் பயன்படுத்துவதற்காக அவற்றைத் தயாரிக்கின்றன.

டிரான்ஸ்கிரிப்ஷன் தரவைத் தயாரிக்கும் ஸ்கிரிப்ட்கள், Windows 11, macOS Ventura மற்றும் Ubuntu 22.04 ஆகியவற்றின் சமீபத்திய வெளியீடுகளில் சோதிக்கப்பட்டுள்ளன (மற்றும் அதற்குப் பிந்தையவை).

## தேவையான Azure OpenAI Service வளங்களை உருவாக்குதல்

> [!IMPORTANT]
> OpenAI உடனான இணக்கத்தன்மையை உறுதிசெய்ய, Azure CLI-ஐ அதன் சமீபத்திய பதிப்புக்குப் புதுப்பிக்குமாறு பரிந்துரைக்கிறோம்
> பார்க்கவும் [ஆவணங்கள்](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. வளக் குழுவை உருவாக்கவும்

> [!NOTE]
> இந்த வழிமுறைகளுக்கு, East US-இல் உள்ள "semantic-video-search" என்ற வளக் குழுவைப் பயன்படுத்துகிறோம்.
> வளக் குழுவின் பெயரை மாற்றலாம்; ஆனால் வளங்களுக்கான இருப்பிடத்தை மாற்றும்போது, 
> சரிபார்க்கவும் [மாதிரி கிடைக்கும் அட்டவணையை](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service வளத்தை உருவாக்கவும்.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. இந்தப் பயன்பாட்டில் பயன்படுத்த, இறுதிப்புள்ளி மற்றும் விசைகளைப் பெறவும்

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. பின்வரும் மாதிரிகளைப் பயன்படுத்தவும்:
   - `text-embedding-3-small` பதிப்பு `1`என்ற பெயரில் `text-embedding-3-small`
   - `gpt-6-luna` பதிப்பு `2026-09-22`என்ற பெயரில் `gpt-6-luna`; முதலில் சரிபார்க்கவும்: [வழங்குநர் வாழ்க்கைச் சுழற்சி மதிப்பாய்வு](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) மற்றும் பிராந்தியக் கிடைப்புத்தன்மை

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

## தேவையான மென்பொருள்

- [Python 3.12 அல்லது அதற்குப் பிந்தைய பதிப்பு](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst)புதிய சூழலுக்கு Python 3.14.11 பரிந்துரைக்கப்படுகிறது.

## சூழல் மாறிகள்

YouTube டிரான்ஸ்கிரிப்ஷன் தரவைத் தயாரிக்கும் ஸ்கிரிப்ட்களை இயக்க, பின்வரும் சூழல் மாறிகள் தேவை.

### Windows-இல்

மாறிகளை உங்கள் `user` சூழல் மாறிகளில் சேர்க்குமாறு பரிந்துரைக்கிறோம்.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` இதற்கு [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux மற்றும் macOS-இல்

பின்வரும் ஏற்றுமதி கட்டளைகளை உங்கள் `~/.bashrc` அல்லது `~/.zshrc` கோப்பில் சேர்க்குமாறு பரிந்துரைக்கிறோம்.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## தேவையான Python நூலகங்களை நிறுவுதல்

தரவைத் தயாரிக்கும் ஸ்கிரிப்ட்கள் இந்தக் களஞ்சியத்தில் உள்ளன; தனியாக ஒரு மாதிரிக் களஞ்சியத்தை நகலெடுக்கத் தேவையில்லை. களஞ்சியத்தின் மூலக் கோப்புறையிலிருந்து, scripts கோப்புறைக்குச் சென்று மெய்நிகர் சூழலை உருவாக்கவும்.

Windows-இல்:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS மற்றும் Linux-இல்:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube டிரான்ஸ்கிரிப்ஷன் தரவைத் தயாரிக்கும் ஸ்கிரிப்ட்களை இயக்குதல்

உங்கள் இயக்க முறைமைக்கான கட்டளையை `08-building-search-applications/scripts` கோப்புறையிலிருந்து இயக்கவும். ஸ்கிரிப்ட்கள் YouTube Data API மற்றும் Azure OpenAI-ஐ அழைக்கும்; இதற்குக் கட்டணம் விதிக்கப்படலாம்.

### Windows-இல்

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS மற்றும் Linux-இல்

```bash
./prepare_transcripts_ai_show.sh
```

மூன்று நிமிடத் தேடல் குறியீடு எழுதப்படும் இடம் `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->