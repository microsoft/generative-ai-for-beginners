# ट्रान्सक्रिप्शन डेटाची पूर्वतयारी

ट्रान्सक्रिप्शन डेटाच्या पूर्वतयारीसाठीच्या स्क्रिप्ट YouTube व्हिडिओंचे ट्रान्सक्रिप्ट डाउनलोड करतात आणि Semantic Search with OpenAI Embeddings and Functions नमुन्यासोबत वापरण्यासाठी ती तयार करतात.

ट्रान्सक्रिप्शन डेटाच्या पूर्वतयारीसाठीच्या स्क्रिप्टची चाचणी Windows 11, macOS Ventura आणि Ubuntu 22.04 च्या नवीनतम आवृत्त्यांवर (आणि त्यानंतरच्या आवृत्त्यांवर).

## आवश्यक Azure OpenAI Service संसाधने तयार करा

> [!IMPORTANT]
> OpenAI शी सुसंगतता सुनिश्चित करण्यासाठी Azure CLI नवीनतम आवृत्तीवर अद्ययावत करण्याची आम्ही शिफारस करतो
> पहा [दस्तऐवजीकरण](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. संसाधन गट तयार करा

> [!NOTE]
> या सूचनांसाठी आम्ही East US मधील "semantic-video-search" नावाचा संसाधन गट वापरत आहोत.
> तुम्ही संसाधन गटाचे नाव बदलू शकता; परंतु संसाधनांचे स्थान बदलताना, 
> तपासा [मॉडेल उपलब्धता सारणी](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service संसाधन तयार करा.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. या अनुप्रयोगात वापरण्यासाठी एंडपॉइंट आणि की मिळवा

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. पुढील मॉडेल तैनात करा:
   - `text-embedding-3-small` आवृत्ती `1`नावाचे `text-embedding-3-small`
   - `gpt-6-luna` आवृत्ती `2026-09-22`नावाचे `gpt-6-luna`; तपासा [प्रदाता जीवनचक्र पुनरावलोकन](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) आणि प्रादेशिक उपलब्धता आधी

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

## आवश्यक सॉफ्टवेअर

- [Python 3.12 किंवा त्यानंतरची आवृत्ती](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); नवीन वातावरणासाठी Python 3.14.11 ची शिफारस केली जाते.

## पर्यावरणीय व्हेरिएबल्स

YouTube ट्रान्सक्रिप्शन डेटाच्या पूर्वतयारीसाठीच्या स्क्रिप्ट चालवण्यासाठी पुढील पर्यावरणीय व्हेरिएबल्स आवश्यक आहेत.

### Windows वर

व्हेरिएबल्स तुमच्या `user` पर्यावरणीय व्हेरिएबल्समध्ये जोडण्याची शिफारस केली जाते.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` साठी [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux आणि macOS वर

पुढील export आदेश तुमच्या `~/.bashrc` किंवा `~/.zshrc` फाइलमध्ये जोडण्याची शिफारस केली जाते.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## आवश्यक Python लायब्ररी स्थापित करा

डेटा-पूर्वतयारीच्या स्क्रिप्ट या रिपॉझिटरीमध्ये समाविष्ट आहेत; तुम्हाला वेगळी नमुना रिपॉझिटरी क्लोन करण्याची गरज नाही. रिपॉझिटरीच्या मूळ फोल्डरमधून scripts फोल्डरमध्ये जा आणि व्हर्च्युअल एन्व्हायर्नमेंट तयार करा.

Windows वर:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS आणि Linux वर:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube ट्रान्सक्रिप्शन डेटाच्या पूर्वतयारीसाठीच्या स्क्रिप्ट चालवा

तुमच्या ऑपरेटिंग सिस्टमसाठीची कमांड `08-building-search-applications/scripts` फोल्डरमधून चालवा. या स्क्रिप्ट YouTube Data API आणि Azure OpenAI ला कॉल करतात, ज्यासाठी शुल्क आकारले जाऊ शकते.

### Windows वर

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS आणि Linux वर

```bash
./prepare_transcripts_ai_show.sh
```

तीन-मिनिटांचा शोध निर्देशांक येथे लिहिला जातो `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->