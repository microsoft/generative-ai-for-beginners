# Maandalizi ya data ya unukuzi

Hati za maandalizi ya data ya unukuzi hupakua nakala za video za YouTube na kuzitayarisha zitumike katika mfano wa Utafutaji wa Kisemantiki wenye Embeddings na Functions za OpenAI.

Hati za maandalizi ya data ya unukuzi zimejaribiwa kwenye matoleo mapya zaidi ya Windows 11, macOS Ventura na Ubuntu 22.04 (na matoleo mapya zaidi).

## Unda rasilimali zinazohitajika za Azure OpenAI Service

> [!IMPORTANT]
> Tunapendekeza usasishe Azure CLI hadi toleo jipya zaidi ili kuhakikisha inaoana na OpenAI
> Angalia [hati](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Unda kikundi cha rasilimali

> [!NOTE]
> Kwa maagizo haya tunatumia kikundi cha rasilimali kinachoitwa "semantic-video-search" katika East US.
> Unaweza kubadilisha jina la kikundi cha rasilimali, lakini unapobadilisha eneo la rasilimali, 
> hakikisha umeangalia [jedwali la upatikanaji wa modeli](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Unda rasilimali ya Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Pata endpoint na funguo za kutumia katika programu hii

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Sambaza modeli zifuatazo:
   - `text-embedding-3-small` toleo `1`, inayoitwa `text-embedding-3-small`
   - `gpt-5-mini` inayoitwa `gpt-5-mini`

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

## Programu zinazohitajika

- [Python 3.12 au toleo jipya zaidi](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 inapendekezwa kwa mazingira mapya.

## Vigeu vya mazingira

Vigeu vifuatavyo vya mazingira vinahitajika ili kuendesha hati za maandalizi ya data ya unukuzi wa YouTube.

### Kwenye Windows

Inapendekezwa kuongeza vigeu hivyo kwenye `user` vigeu vya mazingira.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` kwa [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Kwenye Linux na macOS

Inapendekezwa kuongeza amri zifuatazo za export kwenye `~/.bashrc` au `~/.zshrc` faili.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Sakinisha maktaba za Python zinazohitajika

Hati za maandalizi ya data zimejumuishwa kwenye hazina hii; huhitaji kuiga hazina tofauti ya mfano. Kutoka kwenye mzizi wa hazina, nenda kwenye folda ya hati na uunde mazingira pepe.

Kwenye Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Kwenye macOS na Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Endesha hati za maandalizi ya data ya unukuzi wa YouTube

Endesha amri ya mfumo wako wa uendeshaji kutoka kwenye folda ya `08-building-search-applications/scripts` . Hati hizi hutumia YouTube Data API na Azure OpenAI, ambazo zinaweza kusababisha gharama.

### Kwenye Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### Kwenye macOS na Linux

```bash
./prepare_transcripts_ai_show.sh
```

Faharasa ya utafutaji ya dakika tatu huandikwa kwenye `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->