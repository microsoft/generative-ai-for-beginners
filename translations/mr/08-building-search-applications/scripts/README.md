# प्रतिलेखन डेटा पूर्वतयारी

प्रतिलेखन डेटा पूर्वतयारी स्क्रिप्ट YouTube व्हिडिओंचे प्रतिलेख डाउनलोड करतात आणि OpenAI एम्बेडिंग्ज आणि फंक्शन्ससह सिमँटिक सर्च नमुन्यात वापरण्यासाठी ते तयार करतात.

प्रतिलेखन डेटा पूर्वतयारी स्क्रिप्टची Windows 11, macOS Ventura आणि Ubuntu 22.04 च्या नवीनतम आवृत्त्यांवर चाचणी घेण्यात आली आहे (आणि त्यावरील आवृत्त्यांवर).

## आवश्यक Azure OpenAI Service संसाधने तयार करा

> [!IMPORTANT]
> OpenAI सोबत सुसंगतता सुनिश्चित करण्यासाठी Azure CLI नवीनतम आवृत्तीवर अपडेट करण्याची आम्ही शिफारस करतो
> पाहा [दस्तऐवजीकरण](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. संसाधन गट तयार करा

> [!NOTE]
> या सूचनांसाठी, आम्ही East US मध्ये "semantic-video-search" नावाचा संसाधन गट वापरत आहोत.
> तुम्ही संसाधन गटाचे नाव बदलू शकता; परंतु संसाधनांचे स्थान बदलताना, 
> तपासा [मॉडेल उपलब्धता तक्ता](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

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

1. खालील मॉडेल्स तैनात करा:
   - `text-embedding-3-small` आवृत्ती `1`, नावाने `text-embedding-3-small`
   - `gpt-5-mini` नावाने `gpt-5-mini`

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

## आवश्यक सॉफ्टवेअर

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) किंवा त्यावरील आवृत्ती

## पर्यावरणीय चल

YouTube प्रतिलेखन डेटा पूर्वतयारी स्क्रिप्ट चालवण्यासाठी खालील पर्यावरणीय चल आवश्यक आहेत.

### Windows वर

चल तुमच्या `user` पर्यावरणीय चलांमध्ये जोडण्याची शिफारस आहे.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` साठी [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux आणि macOS वर

खालील exports तुमच्या `~/.bashrc` किंवा `~/.zshrc` फाइलमध्ये जोडण्याची शिफारस आहे.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## आवश्यक Python लायब्ररी इन्स्टॉल करा

डेटा-पूर्वतयारी स्क्रिप्ट या रिपॉझिटरीमध्ये समाविष्ट आहेत; तुम्हाला वेगळी नमुना रिपॉझिटरी क्लोन करण्याची गरज नाही. रिपॉझिटरीच्या मूळ फोल्डरमधून scripts फोल्डरमध्ये जा आणि व्हर्च्युअल एन्व्हायर्नमेंट तयार करा.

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

## YouTube प्रतिलेखन डेटा पूर्वतयारी स्क्रिप्ट चालवा

तुमच्या ऑपरेटिंग सिस्टमसाठीची कमांड `08-building-search-applications/scripts` फोल्डरमधून चालवा. या स्क्रिप्ट YouTube Data API आणि Azure OpenAI कॉल करतात, ज्यासाठी शुल्क लागू शकते.

### Windows वर

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS आणि Linux वर

```bash
./prepare_transcripts_ai_show.sh
```

तीन मिनिटांचा शोध इंडेक्स येथे लिहिला जातो `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->