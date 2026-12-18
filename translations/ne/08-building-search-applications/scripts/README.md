# ट्रान्सक्रिप्सन डेटा तयारी

ट्रान्सक्रिप्सन डेटा तयारीका स्क्रिप्टहरूले YouTube भिडियोका ट्रान्सक्रिप्टहरू डाउनलोड गरी Semantic Search with OpenAI Embeddings and Functions नमुनामा प्रयोग गर्न तयार पार्छन्।

ट्रान्सक्रिप्सन डेटा तयारीका स्क्रिप्टहरू Windows 11, macOS Ventura र Ubuntu 22.04 का नवीनतम संस्करणहरूमा परीक्षण गरिएका छन् (र त्यसपछिका संस्करणहरूमा).

## आवश्यक Azure OpenAI Service स्रोतहरू सिर्जना गर्नुहोस्

> [!IMPORTANT]
> OpenAI सँग अनुकूलता सुनिश्चित गर्न Azure CLI लाई नवीनतम संस्करणमा अद्यावधिक गर्न हामी सुझाव दिन्छौँ
> हेर्नुहोस् [कागजात](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. स्रोत समूह सिर्जना गर्नुहोस्

> [!NOTE]
> यी निर्देशनहरूका लागि हामी East US मा "semantic-video-search" नामको स्रोत समूह प्रयोग गर्दैछौँ।
> तपाईं स्रोत समूहको नाम परिवर्तन गर्न सक्नुहुन्छ, तर स्रोतहरूको स्थान परिवर्तन गर्दा, 
> जाँच गर्नुहोस् [मोडेल उपलब्धता तालिका](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service स्रोत सिर्जना गर्नुहोस्।

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. यस अनुप्रयोगमा प्रयोग गर्नका लागि एन्डपोइन्ट र कुञ्जीहरू प्राप्त गर्नुहोस्

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. निम्न मोडेलहरू डिप्लोय गर्नुहोस्:
   - `text-embedding-3-small` संस्करण `1`, नामको `text-embedding-3-small`
   - `gpt-5-mini` नामको `gpt-5-mini`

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

## आवश्यक सफ्टवेयर

- [Python 3.12 वा सोभन्दा पछिल्लो संस्करण](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); नयाँ वातावरणका लागि Python 3.14.11 सिफारिस गरिन्छ।

## वातावरणीय चरहरू

YouTube ट्रान्सक्रिप्सन डेटा तयारीका स्क्रिप्टहरू चलाउन निम्न वातावरणीय चरहरू आवश्यक छन्।

### Windows मा

यी चरहरूलाई तपाईंका `user` वातावरणीय चरहरूमा थप्न सिफारिस गरिन्छ।
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` का लागि [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux र macOS मा

निम्न निर्यात आदेशहरू तपाईंको `~/.bashrc` वा `~/.zshrc` फाइलमा थप्न सिफारिस गरिन्छ।

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## आवश्यक Python लाइब्रेरीहरू स्थापना गर्नुहोस्

डेटा तयारीका स्क्रिप्टहरू यस रिपोजिटरीमा समावेश छन्; तपाईंले छुट्टै नमुना रिपोजिटरी क्लोन गर्नुपर्दैन। रिपोजिटरीको मूल फोल्डरबाट scripts फोल्डरमा जानुहोस् र भर्चुअल वातावरण सिर्जना गर्नुहोस्।

Windows मा:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS र Linux मा:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube ट्रान्सक्रिप्सन डेटा तयारीका स्क्रिप्टहरू चलाउनुहोस्

आफ्नो अपरेटिङ सिस्टमका लागि आदेश `08-building-search-applications/scripts` फोल्डरबाट चलाउनुहोस्। स्क्रिप्टहरूले YouTube Data API र Azure OpenAI प्रयोग गर्छन्, जसमा शुल्क लाग्न सक्छ।

### Windows मा

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS र Linux मा

```bash
./prepare_transcripts_ai_show.sh
```

तीन-मिनेटको खोज सूचकाङ्क यहाँ लेखिन्छ `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->