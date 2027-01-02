# ട്രാൻസ്ക്രിപ്ഷൻ ഡാറ്റ തയ്യാറാക്കൽ

ട്രാൻസ്ക്രിപ്ഷൻ ഡാറ്റ തയ്യാറാക്കുന്നതിനുള്ള സ്ക്രിപ്റ്റുകൾ YouTube വീഡിയോ ട്രാൻസ്ക്രിപ്റ്റുകൾ ഡൗൺലോഡ് ചെയ്യുകയും OpenAI എംബെഡിംഗുകളും ഫങ്ഷനുകളും ഉപയോഗിച്ചുള്ള സെമാന്റിക് തിരയൽ സാമ്പിളിൽ ഉപയോഗിക്കാൻ അവ തയ്യാറാക്കുകയും ചെയ്യുന്നു.

ട്രാൻസ്ക്രിപ്ഷൻ ഡാറ്റ തയ്യാറാക്കുന്നതിനുള്ള സ്ക്രിപ്റ്റുകൾ Windows 11, macOS Ventura, Ubuntu 22.04 എന്നിവയുടെ ഏറ്റവും പുതിയ പതിപ്പുകളിൽ പരീക്ഷിച്ചിട്ടുണ്ട് (ഉൾപ്പെടെ അതിന് ശേഷമുള്ള പതിപ്പുകളിലും).

## ആവശ്യമായ Azure OpenAI Service വിഭവങ്ങൾ സൃഷ്ടിക്കുക

> [!IMPORTANT]
> OpenAI-യുമായുള്ള പൊരുത്തം ഉറപ്പാക്കാൻ Azure CLI ഏറ്റവും പുതിയ പതിപ്പിലേക്ക് അപ്‌ഡേറ്റ് ചെയ്യാൻ ഞങ്ങൾ നിർദേശിക്കുന്നു
> കാണുക [ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. ഒരു റിസോഴ്‌സ് ഗ്രൂപ്പ് സൃഷ്ടിക്കുക

> [!NOTE]
> ഈ നിർദ്ദേശങ്ങൾക്കായി, East US-ലെ "semantic-video-search" എന്ന പേരിലുള്ള റിസോഴ്‌സ് ഗ്രൂപ്പാണ് ഞങ്ങൾ ഉപയോഗിക്കുന്നത്.
> റിസോഴ്‌സ് ഗ്രൂപ്പിന്റെ പേര് മാറ്റാം. എന്നാൽ വിഭവങ്ങളുടെ ലൊക്കേഷൻ മാറ്റുമ്പോൾ, 
> പരിശോധിക്കുക [മോഡലുകളുടെ ലഭ്യതാ പട്ടിക](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. ഒരു Azure OpenAI Service റിസോഴ്‌സ് സൃഷ്ടിക്കുക.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. ഈ ആപ്ലിക്കേഷനിൽ ഉപയോഗിക്കാൻ എൻഡ്‌പോയിന്റും കീകളും നേടുക

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. താഴെപ്പറയുന്ന മോഡലുകൾ വിന്യസിക്കുക:
   - `text-embedding-3-small` പതിപ്പ് `1`എന്ന പേരിൽ `text-embedding-3-small`
   - `gpt-6-luna` പതിപ്പ് `2026-09-22`എന്ന പേരിൽ `gpt-6-luna`; ആദ്യം പരിശോധിക്കുക [പ്രൊവൈഡറിന്റെ ലൈഫ്‌സൈക്കിൾ അവലോകനം](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) പ്രാദേശിക ലഭ്യതയും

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

## ആവശ്യമായ സോഫ്റ്റ്‌വെയർ

- [Python 3.12 അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ്](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); പുതിയ എൻവയോൺമെന്റിനായി Python 3.14.11 ശുപാർശ ചെയ്യുന്നു.

## എൻവയോൺമെന്റ് വേരിയബിളുകൾ

YouTube ട്രാൻസ്ക്രിപ്ഷൻ ഡാറ്റ തയ്യാറാക്കുന്നതിനുള്ള സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിപ്പിക്കാൻ താഴെപ്പറയുന്ന എൻവയോൺമെന്റ് വേരിയബിളുകൾ ആവശ്യമാണ്.

### Windows-ൽ

വേരിയബിളുകൾ നിങ്ങളുടെ `user` എൻവയോൺമെന്റ് വേരിയബിളുകളിൽ ചേർക്കാൻ ശുപാർശ ചെയ്യുന്നു.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` എന്നതിനായി [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux, macOS എന്നിവയിൽ

താഴെപ്പറയുന്ന export കമാൻഡുകൾ നിങ്ങളുടെ `~/.bashrc` അല്ലെങ്കിൽ `~/.zshrc` ഫയലിൽ ചേർക്കാൻ ശുപാർശ ചെയ്യുന്നു.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## ആവശ്യമായ Python ലൈബ്രറികൾ ഇൻസ്റ്റാൾ ചെയ്യുക

ഡാറ്റ തയ്യാറാക്കുന്നതിനുള്ള സ്ക്രിപ്റ്റുകൾ ഈ റിപ്പോസിറ്ററിയിൽ ഉൾപ്പെടുത്തിയിട്ടുണ്ട്; വേറൊരു സാമ്പിൾ റിപ്പോസിറ്ററി ക്ലോൺ ചെയ്യേണ്ടതില്ല. റിപ്പോസിറ്ററിയുടെ റൂട്ടിൽ നിന്ന് scripts ഫോൾഡറിലേക്ക് പോയി ഒരു വിർച്വൽ എൻവയോൺമെന്റ് സൃഷ്ടിക്കുക.

Windows-ൽ:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS, Linux എന്നിവയിൽ:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube ട്രാൻസ്ക്രിപ്ഷൻ ഡാറ്റ തയ്യാറാക്കുന്നതിനുള്ള സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക

നിങ്ങളുടെ ഓപ്പറേറ്റിംഗ് സിസ്റ്റത്തിനായുള്ള കമാൻഡ് `08-building-search-applications/scripts` ഫോൾഡറിൽ നിന്ന് പ്രവർത്തിപ്പിക്കുക. സ്ക്രിപ്റ്റുകൾ YouTube Data API-യും Azure OpenAI-യും ഉപയോഗിക്കുന്നതിനാൽ നിരക്കുകൾ ഈടാക്കിയേക്കാം.

### Windows-ൽ

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS, Linux എന്നിവയിൽ

```bash
./prepare_transcripts_ai_show.sh
```

മൂന്ന് മിനിറ്റ് ദൈർഘ്യമുള്ള തിരയൽ ഇൻഡക്സ് എഴുതപ്പെടുന്നത് `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->