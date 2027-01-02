# प्रतिलेखन डेटा की तैयारी

प्रतिलेखन डेटा की तैयारी वाली स्क्रिप्ट YouTube वीडियो के प्रतिलेख डाउनलोड करती हैं और उन्हें Semantic Search with OpenAI Embeddings and Functions नमूने में उपयोग के लिए तैयार करती हैं।

प्रतिलेखन डेटा की तैयारी वाली स्क्रिप्ट Windows 11, macOS Ventura और Ubuntu 22.04 के नवीनतम रिलीज़ पर परीक्षित की गई हैं (और उसके बाद के संस्करणों पर).

## आवश्यक Azure OpenAI Service संसाधन बनाएँ

> [!IMPORTANT]
> OpenAI के साथ संगतता सुनिश्चित करने के लिए हमारा सुझाव है कि आप Azure CLI को नवीनतम संस्करण में अपडेट करें
> देखें [दस्तावेज़](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. एक संसाधन समूह बनाएँ

> [!NOTE]
> इन निर्देशों के लिए हम East US में "semantic-video-search" नाम के संसाधन समूह का उपयोग कर रहे हैं।
> आप संसाधन समूह का नाम बदल सकते हैं, लेकिन संसाधनों का स्थान बदलते समय, 
> देखें [मॉडल उपलब्धता तालिका](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service संसाधन बनाएँ।

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. इस एप्लिकेशन में उपयोग के लिए एंडपॉइंट और कुंजियाँ प्राप्त करें

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. निम्नलिखित मॉडल डिप्लॉय करें:
   - `text-embedding-3-small` संस्करण `1`, जिसका नाम है `text-embedding-3-small`
   - `gpt-6-luna` संस्करण `2026-09-22`, जिसका नाम है `gpt-6-luna`; पहले इसकी जाँच करें: [प्रदाता के जीवनचक्र की समीक्षा](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) और क्षेत्रीय उपलब्धता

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

## आवश्यक सॉफ़्टवेयर

- [Python 3.12 या बाद का संस्करण](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); नए परिवेश के लिए Python 3.14.11 की अनुशंसा की जाती है।

## पर्यावरण चर

YouTube प्रतिलेखन डेटा की तैयारी वाली स्क्रिप्ट चलाने के लिए निम्नलिखित पर्यावरण चर आवश्यक हैं।

### Windows पर

चर को अपने `user` पर्यावरण चर में जोड़ने की अनुशंसा की जाती है।
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` के लिए [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux और macOS पर

निम्नलिखित exports को अपनी `~/.bashrc` या `~/.zshrc` फ़ाइल में जोड़ने की अनुशंसा की जाती है।

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## आवश्यक Python लाइब्रेरी इंस्टॉल करें

डेटा तैयार करने वाली स्क्रिप्ट इस रिपॉज़िटरी में शामिल हैं; आपको अलग नमूना रिपॉज़िटरी क्लोन करने की आवश्यकता नहीं है। रिपॉज़िटरी के रूट से scripts फ़ोल्डर में जाएँ और वर्चुअल एनवायरनमेंट बनाएँ।

Windows पर:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS और Linux पर:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube प्रतिलेखन डेटा की तैयारी वाली स्क्रिप्ट चलाएँ

अपने ऑपरेटिंग सिस्टम के लिए कमांड `08-building-search-applications/scripts` फ़ोल्डर से चलाएँ। ये स्क्रिप्ट YouTube Data API और Azure OpenAI को कॉल करती हैं, जिनके लिए शुल्क लग सकता है।

### Windows पर

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS और Linux पर

```bash
./prepare_transcripts_ai_show.sh
```

तीन मिनट का खोज इंडेक्स यहाँ लिखा जाता है `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->