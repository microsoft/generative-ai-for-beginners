# प्रतिलेखन डेटा तयारी

प्रतिलेखन डेटा तयारीच्या स्क्रिप्ट YouTube व्हिडिओंचे प्रतिलेख डाउनलोड करतात आणि ते OpenAI एम्बेडिंग्ज आणि फंक्शन्ससह सिमॅंटिक शोध नमुन्यासाठी तयार करतात.

प्रतिलेखन डेटा तयारीच्या स्क्रिप्टची Windows 11, macOS Ventura आणि Ubuntu 22.04 च्या नवीनतम आवृत्त्यांवर चाचणी घेण्यात आली आहे (आणि त्यावरील).

## आवश्यक Azure OpenAI Service संसाधने तयार करा

> [!IMPORTANT]
> OpenAI शी सुसंगतता सुनिश्चित करण्यासाठी Azure CLI नवीनतम आवृत्तीवर अद्ययावत करण्याची आम्ही शिफारस करतो
> पहा [दस्तऐवजीकरण](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. संसाधन गट तयार करा

> [!NOTE]
> या सूचनांसाठी, आम्ही East US मधील "semantic-video-search" नावाचा संसाधन गट वापरत आहोत.
> तुम्ही संसाधन गटाचे नाव बदलू शकता; परंतु संसाधनांचे स्थान बदलताना, 
> हे तपासा: [मॉडेल उपलब्धता तक्ता](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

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

1. खालील मॉडेल तैनात करा:
   - `text-embedding-3-small` आवृत्ती `1`नावाचे, `text-embedding-3-small`
   - `gpt-5-mini` नावाचे `gpt-5-mini`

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

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) किंवा त्याहून पुढील आवृत्ती

## पर्यावरणीय व्हेरिएबल्स

YouTube प्रतिलेखन डेटा तयारीच्या स्क्रिप्ट चालवण्यासाठी खालील पर्यावरणीय व्हेरिएबल्स आवश्यक आहेत.

### Windows वर

व्हेरिएबल्स येथे जोडण्याची शिफारस आहे: `user` पर्यावरणीय व्हेरिएबल्स.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` साठी [USER] > `New`.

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

### Linux आणि macOS वर

खालील एक्सपोर्ट्स येथे जोडण्याची शिफारस आहे: `~/.bashrc` किंवा `~/.zshrc` फाइल.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## आवश्यक Python लायब्ररी स्थापित करा

1. स्थापित करा [git क्लायंट](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) तो आधीपासून स्थापित नसल्यास.
1. टर्मिनल `Terminal` विंडोमधून, नमुना तुमच्या पसंतीच्या रेपो फोल्डरमध्ये क्लोन करा.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. येथे जा: `data_prep` फोल्डर.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Python व्हर्च्युअल एन्व्हायर्नमेंट तयार करा.

    Windows वर:

    ```powershell
    python -m venv .venv
    ```

    macOS आणि Linux वर:

    ```bash
    python3 -m venv .venv
    ```

1. Python व्हर्च्युअल एन्व्हायर्नमेंट सक्रिय करा.

   Windows वर:

   ```powershell
   .venv\Scripts\activate
   ```

   macOS आणि Linux वर:

   ```bash
   source .venv/bin/activate
   ```

1. आवश्यक लायब्ररी स्थापित करा.

   Windows वर:

   ```powershell
   pip install -r requirements.txt
   ```

   macOS आणि Linux वर:

   ```bash
   pip3 install -r requirements.txt
   ```

## YouTube प्रतिलेखन डेटा तयारीच्या स्क्रिप्ट चालवा

### Windows वर

```powershell
.\transcripts_prepare.ps1
```

### macOS आणि Linux वर

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->