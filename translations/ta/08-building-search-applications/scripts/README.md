# படியெடுத்தல் தரவுத் தயாரிப்பு

படியெடுத்தல் தரவுத் தயாரிப்புக்கான ஸ்கிரிப்டுகள், YouTube வீடியோவின் உரைப் பதிவிறக்கங்களைப் பதிவிறக்கி, OpenAI உட்பொதிவுகள் மற்றும் செயல்பாடுகளுடன் கூடிய சொற்பொருள் தேடல் மாதிரியில் பயன்படுத்துவதற்காக அவற்றைத் தயாரிக்கின்றன.

படியெடுத்தல் தரவுத் தயாரிப்புக்கான ஸ்கிரிப்டுகள், Windows 11, macOS Ventura மற்றும் Ubuntu 22.04 ஆகியவற்றின் சமீபத்திய பதிப்புகளில் சோதிக்கப்பட்டுள்ளன (மற்றும் அதற்குப் பிந்தைய பதிப்புகளில்).

## தேவையான Azure OpenAI Service வளங்களை உருவாக்குதல்

> [!IMPORTANT]
> OpenAI உடனான இணக்கத்தன்மையை உறுதிசெய்ய, Azure CLI-ஐ சமீபத்திய பதிப்புக்குப் புதுப்பிக்குமாறு பரிந்துரைக்கிறோம்
> பார்க்கவும் [ஆவணங்கள்](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. ஒரு வளக் குழுவை உருவாக்கவும்

> [!NOTE]
> இந்த வழிமுறைகளுக்கு, East US-இல் உள்ள "semantic-video-search" என்ற வளக் குழுவைப் பயன்படுத்துகிறோம்.
> வளக் குழுவின் பெயரை மாற்றலாம்; ஆனால் வளங்களுக்கான இருப்பிடத்தை மாற்றும்போது, 
> சரிபார்க்கவும் [மாதிரி கிடைக்கும் நிலை அட்டவணையை](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service வளத்தை உருவாக்கவும்.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. இந்தப் பயன்பாட்டில் பயன்படுத்த, எண்ட்பாயிண்ட் மற்றும் விசைகளைப் பெறவும்

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. பின்வரும் மாதிரிகளைப் பயன்படுத்தவும்:
   - `text-embedding-3-small` பதிப்பு `1`, பெயரிடப்பட்டது `text-embedding-3-small`
   - `gpt-5-mini` பெயரிடப்பட்டது `gpt-5-mini`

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

## தேவையான மென்பொருள்

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) அல்லது அதற்குப் பிந்தைய பதிப்பு

## சுற்றுச்சூழல் மாறிகள்

YouTube படியெடுத்தல் தரவுத் தயாரிப்புக்கான ஸ்கிரிப்டுகளை இயக்க, பின்வரும் சுற்றுச்சூழல் மாறிகள் தேவை.

### Windows-இல்

மாறிகளை உங்கள் `user` சுற்றுச்சூழல் மாறிகளில் சேர்க்குமாறு பரிந்துரைக்கிறோம்.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` க்காக [USER] > `New`.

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

### Linux மற்றும் macOS-இல்

பின்வரும் ஏற்றுமதி கட்டளைகளை உங்கள் `~/.bashrc` அல்லது `~/.zshrc` கோப்பில் சேர்க்குமாறு பரிந்துரைக்கிறோம்.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## தேவையான Python நூலகங்களை நிறுவுதல்

1. நிறுவவும் [Git கிளையண்டை](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) அது ஏற்கெனவே நிறுவப்படவில்லை என்றால்.
1. ஒரு `Terminal` சாளரத்திலிருந்து, மாதிரியை உங்களுக்கு விருப்பமான களஞ்சியக் கோப்புறையில் குளோன் செய்யவும்.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. இதற்குச் செல்லவும் `data_prep` கோப்புறை.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. ஒரு Python மெய்நிகர் சூழலை உருவாக்கவும்.

    Windows-இல்:

    ```powershell
    python -m venv .venv
    ```

    macOS மற்றும் Linux-இல்:

    ```bash
    python3 -m venv .venv
    ```

1. Python மெய்நிகர் சூழலைச் செயல்படுத்தவும்.

   Windows-இல்:

   ```powershell
   .venv\Scripts\activate
   ```

   macOS மற்றும் Linux-இல்:

   ```bash
   source .venv/bin/activate
   ```

1. தேவையான நூலகங்களை நிறுவவும்.

   Windows-இல்:

   ```powershell
   pip install -r requirements.txt
   ```

   macOS மற்றும் Linux-இல்:

   ```bash
   pip3 install -r requirements.txt
   ```

## YouTube படியெடுத்தல் தரவுத் தயாரிப்புக்கான ஸ்கிரிப்டுகளை இயக்குதல்

### Windows-இல்

```powershell
.\transcripts_prepare.ps1
```

### macOS மற்றும் Linux-இல்

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->