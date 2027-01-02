# ការរៀបចំទិន្នន័យប្រតិចារឹក

ស្គ្រីបរៀបចំទិន្នន័យប្រតិចារឹកទាញយកប្រតិចារឹកវីដេអូ YouTube ហើយរៀបចំពួកវាសម្រាប់ប្រើជាមួយគំរូ Semantic Search with OpenAI Embeddings and Functions។

ស្គ្រីបរៀបចំទិន្នន័យប្រតិចារឹកត្រូវបានសាកល្បងជាមួយកំណែចុងក្រោយបំផុតរបស់ Windows 11, macOS Ventura និង Ubuntu 22.04 (និងកំណែថ្មីជាងនេះ).

## បង្កើតធនធាន Azure OpenAI Service ដែលត្រូវការ

> [!IMPORTANT]
> យើងស្នើឱ្យអ្នកធ្វើបច្ចុប្បន្នភាព Azure CLI ទៅកំណែចុងក្រោយបំផុត ដើម្បីធានាភាពឆបគ្នាជាមួយ OpenAI
> សូមមើល [ឯកសារណែនាំ](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. បង្កើតក្រុមធនធាន

> [!NOTE]
> សម្រាប់ការណែនាំទាំងនេះ យើងប្រើក្រុមធនធានដែលមានឈ្មោះថា "semantic-video-search" នៅ East US។
> អ្នកអាចប្ដូរឈ្មោះក្រុមធនធានបាន ប៉ុន្តែប្រសិនបើប្ដូរទីតាំងសម្រាប់ធនធាន 
> សូមពិនិត្យមើល [តារាងភាពអាចប្រើបាននៃម៉ូដែល](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. បង្កើតធនធាន Azure OpenAI Service។

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. ទទួល endpoint និង keys សម្រាប់ប្រើក្នុងកម្មវិធីនេះ

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. ដាក់ពង្រាយម៉ូដែលខាងក្រោម៖
   - `text-embedding-3-small` កំណែ `1`, ដែលមានឈ្មោះ `text-embedding-3-small`
   - `gpt-6-luna` កំណែ `2026-09-22`, ដែលមានឈ្មោះ `gpt-6-luna`; សូមពិនិត្យមើល [ការពិនិត្យឡើងវិញអំពីវដ្តជីវិតរបស់អ្នកផ្តល់សេវា](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) និងភាពអាចប្រើបានតាមតំបន់ជាមុនសិន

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

## កម្មវិធីដែលត្រូវការ

- [Python 3.12 ឬថ្មីជាងនេះ](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 ត្រូវបានណែនាំសម្រាប់បរិស្ថានថ្មី។

## អថេរបរិស្ថាន

អថេរបរិស្ថានខាងក្រោមត្រូវការជាចាំបាច់ ដើម្បីដំណើរការស្គ្រីបរៀបចំទិន្នន័យប្រតិចារឹក YouTube។

### នៅលើ Windows

សូមបន្ថែមអថេរទាំងនេះទៅក្នុង `user` អថេរបរិស្ថានរបស់អ្នក។
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` សម្រាប់ [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### នៅលើ Linux និង macOS

សូមបន្ថែមពាក្យបញ្ជា export ខាងក្រោមទៅក្នុង `~/.bashrc` ឬ `~/.zshrc` ឯកសារ។

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## ដំឡើងបណ្ណាល័យ Python ដែលត្រូវការ

ស្គ្រីបរៀបចំទិន្នន័យមាននៅក្នុងឃ្លាំងកូដនេះរួចហើយ ដូច្នេះអ្នកមិនចាំបាច់ក្លូនឃ្លាំងកូដគំរូផ្សេងទៀតទេ។ ពីថតគោលរបស់ឃ្លាំងកូដ សូមចូលទៅថតស្គ្រីប ហើយបង្កើតបរិស្ថាននិម្មិត។

នៅលើ Windows៖

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

នៅលើ macOS និង Linux៖

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## ដំណើរការស្គ្រីបរៀបចំទិន្នន័យប្រតិចារឹក YouTube

ដំណើរការពាក្យបញ្ជាសម្រាប់ប្រព័ន្ធប្រតិបត្តិការរបស់អ្នកពីថត `08-building-search-applications/scripts` ។ ស្គ្រីបទាំងនេះហៅ YouTube Data API និង Azure OpenAI ដែលអាចបង្កើតការគិតថ្លៃ។

### នៅលើ Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### នៅលើ macOS និង Linux

```bash
./prepare_transcripts_ai_show.sh
```

សន្ទស្សន៍ស្វែងរករយៈពេលបីនាទីត្រូវបានសរសេរទៅកាន់ `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->