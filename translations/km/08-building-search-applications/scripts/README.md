# ការរៀបចំទិន្នន័យសម្រាប់ការបម្លែងសំឡេងជាអត្ថបទ

ស្គ្រីបរៀបចំទិន្នន័យសម្រាប់ការបម្លែងសំឡេងជាអត្ថបទ ទាញយកប្រតិចារឹកវីដេអូ YouTube និងរៀបចំពួកវាសម្រាប់ប្រើជាមួយគំរូ Semantic Search with OpenAI Embeddings and Functions។

ស្គ្រីបរៀបចំទិន្នន័យសម្រាប់ការបម្លែងសំឡេងជាអត្ថបទ ត្រូវបានសាកល្បងជាមួយកំណែចេញផ្សាយចុងក្រោយនៃ Windows 11, macOS Ventura និង Ubuntu 22.04 (និងកំណែក្រោយៗទៀត).

## បង្កើតធនធាន Azure OpenAI Service ដែលត្រូវការ

> [!IMPORTANT]
> យើងសូមណែនាំឱ្យធ្វើបច្ចុប្បន្នភាព Azure CLI ទៅកំណែចុងក្រោយបំផុត ដើម្បីធានាភាពឆបគ្នាជាមួយ OpenAI
> សូមមើល [ឯកសារណែនាំ](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. បង្កើតក្រុមធនធាន

> [!NOTE]
> សម្រាប់ការណែនាំទាំងនេះ យើងកំពុងប្រើក្រុមធនធានដែលមានឈ្មោះថា "semantic-video-search" នៅ East US។
> អ្នកអាចប្តូរឈ្មោះក្រុមធនធានបាន ប៉ុន្តែនៅពេលប្តូរទីតាំងសម្រាប់ធនធាន 
> សូមពិនិត្យមើល [តារាងភាពអាចរកបាននៃម៉ូដែល](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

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
   - `text-embedding-3-small` កំណែ `1`ដែលមានឈ្មោះថា `text-embedding-3-small`
   - `gpt-5-mini` ដែលមានឈ្មោះថា `gpt-5-mini`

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

## កម្មវិធីដែលត្រូវការ

- [Python 3.12 ឬថ្មីជាងនេះ](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); យើងណែនាំឱ្យប្រើ Python 3.14.11 សម្រាប់បរិស្ថានថ្មី។

## អថេរបរិស្ថាន

ត្រូវការអថេរបរិស្ថានខាងក្រោម ដើម្បីដំណើរការស្គ្រីបរៀបចំទិន្នន័យសម្រាប់ការបម្លែងសំឡេងជាអត្ថបទពី YouTube។

### នៅលើ Windows

សូមណែនាំឱ្យបន្ថែមអថេរទាំងនេះទៅក្នុង `user` អថេរបរិស្ថាន។
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` សម្រាប់ [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### នៅលើ Linux និង macOS

សូមណែនាំឱ្យបន្ថែមពាក្យបញ្ជា export ខាងក្រោមទៅក្នុង `~/.bashrc` ឬ `~/.zshrc` ឯកសារ។

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## ដំឡើងបណ្ណាល័យ Python ដែលត្រូវការ

ស្គ្រីបរៀបចំទិន្នន័យមានរួចជាស្រេចក្នុងឃ្លាំងកូដនេះ ដូច្នេះអ្នកមិនចាំបាច់ក្លូនឃ្លាំងកូដគំរូដាច់ដោយឡែកទេ។ ពីថតឫសរបស់ឃ្លាំងកូដ សូមចូលទៅកាន់ថត scripts ហើយបង្កើតបរិស្ថាននិម្មិត។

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

## ដំណើរការស្គ្រីបរៀបចំទិន្នន័យសម្រាប់ការបម្លែងសំឡេងជាអត្ថបទពី YouTube

ដំណើរការពាក្យបញ្ជាសម្រាប់ប្រព័ន្ធប្រតិបត្តិការរបស់អ្នកពីថត `08-building-search-applications/scripts` ។ ស្គ្រីបទាំងនេះហៅ YouTube Data API និង Azure OpenAI ដែលអាចនឹងមានការគិតថ្លៃ។

### នៅលើ Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### នៅលើ macOS និង Linux

```bash
./prepare_transcripts_ai_show.sh
```

លិបិក្រមស្វែងរករយៈពេលបីនាទីត្រូវបានសរសេរទៅក្នុង `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->