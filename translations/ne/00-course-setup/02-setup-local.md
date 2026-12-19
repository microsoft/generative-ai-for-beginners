# स्थानीय सेटअप 🖥️

**यदि सबै कुरा आफ्नै ल्यापटपमा चलाउन चाहनुहुन्छ भने यो मार्गदर्शिका प्रयोग गर्नुहोस्.**   
तपाईंसँग दुई विकल्प छन्: **(A) नेटिभ Python + भर्चुअल वातावरण** वा **(B) Docker सहितको VS Code Dev Container**.  
तपाईंलाई सजिलो लाग्ने विकल्प छान्नुहोस्—दुवैले एउटै पाठहरूमा लैजान्छन्।

**स्थानीय कोड र स्थानीय इन्फरेन्स फरक कुरा हुन्.** तलका विकल्पहरूले पाठ्यक्रमका
उपकरणहरू तपाईंको मेसिनमा स्थापना गर्छन्; क्लाउडका उदाहरणहरूका लागि अझै पनि सम्बन्धित प्रदायक आवश्यक हुन्छ। उपकरणमै
इन्फरेन्स गर्न नेटिभ वातावरण र [Foundry Local निदान](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
प्रयोग गर्नुहोस्। Codespaces ले तपाईंको ल्यापटपको loopback ठेगानामा पहुँच गर्न सक्दैन, र कन्टेनरको
`localhost` ले होस्ट मेसिनलाई होइन, कन्टेनरलाई जनाउँछ।

## १. पूर्वापेक्षाहरू

| उपकरण               | संस्करण / टिप्पणीहरू                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) सिफारिस गरिएको; न्यूनतम Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) पाठ ६–९ र ११ का TypeScript नमुनाहरूका लागि |
| **Git**            | नवीनतम (Xcode सँग आउँछ / Git for Windows / Linux प्याकेज प्रबन्धक)                   |
| **VS Code**        | वैकल्पिक, तर सिफारिस गरिएको <https://code.visualstudio.com>                             |
| **Docker Desktop** | *केवल* विकल्प B का लागि। निःशुल्क स्थापना: <https://docs.docker.com/desktop/>                |

> 💡 **सुझाव** – टर्मिनलमा उपकरणहरू जाँच गर्नुहोस्:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript नमुनाहरूका लागि, निर्भरताहरू स्थापना गर्नुअघि `node --version` जाँच गर्नुहोस्। प्रत्येक नमुना डाइरेक्टरीमा यो चलाउनुहोस् `npm ci`, `npm run build`, र `npm start`। समावेश गरिएको TypeScript 5 कम्पाइलर नै प्रयोग गर्नुहोस्: नमुनाहरूले `ts-node`प्रयोग गर्छन्, जसलाई TypeScript 7 मा उपलब्ध नभएको कम्पाइलर API चाहिन्छ।

Python 3.14 ले Python परियोजनाबाट बग समाधान र सुरक्षा सुधारहरू प्राप्त गर्छ। Python
3.12 र 3.13 ले सुरक्षा सुधारहरू प्राप्त गरिरहन्छन्, तर नयाँ वातावरण सुरु गर्न
सिफारिस गरिएका संस्करण होइनन्। [Python संस्करणको स्थिति](https://devguide.python.org/versions/)
इन्टरप्रिटर छान्दा हेर्नुहोस्।

हरेक पाठका लागि नयाँ Python संस्करणमा प्याकेजहरू छन् भनी नठानी, सिफारिस गरिएको संस्करणबाट सुरु गर्नुहोस्।
विशेष गरी, पाठ २० मा प्रयोग गरिएको FAISS लाइब्रेरीका लागि तपाईंको Python संस्करण र अपरेटिङ सिस्टमसँग मिल्ने बिल्ड
आवश्यक हुन्छ।

## २. विकल्प A – नेटिभ Python (सबैभन्दा छिटो)

### चरण १: यो रिपो क्लोन गर्नुहोस्

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### चरण २: भर्चुअल वातावरण बनाउनुहोस् र सक्रिय गर्नुहोस्

पहिले, यो चलाउनुहोस् `python --version` तपाईंको टर्मिनलले कुन इन्टरप्रिटर प्रयोग गरिरहेको छ भनेर जाँच गर्न।
यदि तपाईं विद्यमान वातावरण अपग्रेड गर्दै हुनुहुन्छ भने, पुरानो वातावरणको प्रतिलिपि बनाउनुको सट्टा
नयाँ Python स्थापना प्रयोग गरेर नयाँ वातावरण बनाउनुहोस्। भर्चुअल वातावरणले
यस पाठ्यक्रमका प्याकेजहरूलाई अन्य परियोजनाहरूबाट अलग राख्छ।

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ अब प्रॉम्प्ट यसरी सुरु हुनुपर्छ (.venv)—यसको अर्थ तपाईं वातावरणभित्र हुनुहुन्छ।

### चरण ३: निर्भरताहरू स्थापना गर्नुहोस्

```bash
python -m pip install -r requirements.txt
python -m pip check
```

यदि कुनै पाठको आफ्नै `requirements.txt`छ भने, त्यस पाठका लागि छुट्टै भर्चुअल वातावरण बनाउनुहोस्
र त्यो फाइल स्थापना गर्नुहोस्। यसले त्यस पाठका SDK संस्करणहरूलाई एउटै ठाउँमा राख्छ;
उदाहरणका लागि, पाठ १७ ले छुट्टै पिन गरिएको Agent Framework स्ट्याक प्रयोग गर्छ।

API कुञ्जीहरूबारे [खण्ड ३ मा जानुहोस्](#3-add-your-api-keys)

## २. विकल्प B – VS Code Dev Container (Docker)

हामीले यो रिपो र पाठ्यक्रमलाई यस्तो [विकास कन्टेनर](https://containers.dev?WT.mc_id=academic-105485-koreyst) सहित सेटअप गरेका छौँ, जसले Universal इमेजका .NET, Node.js र Java उपकरणहरू राख्छ र Python 3.14.11 चयन गर्छ। कन्फिगरेसन यहाँ छ `.devcontainer/devcontainer.json`। नोटबुक खोल्दा, यो **Python (GenAI पाठ्यक्रम)** कर्नेल चयन गर्नुहोस्।

>**यो किन छान्ने?**
>Codespaces कै जस्तै वातावरण; निर्भरताहरूमा भिन्नता हुँदैन।

### चरण ०: थप आवश्यक सामग्री स्थापना गर्नुहोस्

Docker Desktop – ```docker --version``` चलिरहेको छ भनी सुनिश्चित गर्नुहोस्।
VS Code Remote – Containers एक्सटेन्सन (ID: ms-vscode-remote.remote-containers).

### चरण १: VS Code मा रिपो खोल्नुहोस्

File ▸ Open Folder… → generative-ai-for-beginners

VS Code ले .devcontainer पत्ता लगाएर/ एउटा सूचना देखाउँछ।

### चरण २: कन्टेनरमा पुनः खोल्नुहोस्

“Reopen in Container” मा क्लिक गर्नुहोस्। Python र पाठ्यक्रमका प्याकेजहरू स्थापना हुँदा पहिलो बिल्डमा केही मिनेट लाग्न सक्छ।
टर्मिनल प्रॉम्प्ट देखिएपछि, तपाईं कन्टेनरभित्र हुनुहुन्छ।

## २. विकल्प C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) स्थापना गर्नका लागि हल्का इन्स्टलर [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)हो, जसले Python र केही प्याकेजहरू पनि स्थापना गर्छ।
Conda आफैँ एउटा प्याकेज प्रबन्धक हो, जसले विभिन्न Python [**भर्चुअल वातावरणहरू**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) र प्याकेजहरू सेटअप गर्न र तिनबीच स्विच गर्न सजिलो बनाउँछ। यसले मार्फत उपलब्ध नभएका प्याकेजहरू स्थापना गर्न पनि मद्दत गर्छ `pip`.

### चरण ०: Miniconda स्थापना गर्नुहोस्

यसको [MiniConda स्थापना मार्गदर्शिका](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) अनुसरण गरेर सेटअप गर्नुहोस्।

```bash
conda --version
```

### चरण १: भर्चुअल वातावरण बनाउनुहोस्

दिइएको `.devcontainer/environment.yml` फाइल रिपोको मूल डाइरेक्टरीबाट प्रयोग गर्नुहोस्।

### चरण २: आफ्नो वातावरण फाइल भर्नुहोस्

यो फाइलले Conda को `defaults`
च्यानलमा उपलब्ध नवीनतम Python 3.14 प्याच संस्करण चयन गर्छ। Conda प्याकेजहरू Python.org को रिलिजभन्दा ढिलो आउन सक्छन्; तपाईंलाई तुरुन्तै ठ्याक्कै Python 3.14.11 इन्टरप्रिटर चाहिन्छ भने विकल्प A
प्रयोग गर्नुहोस्।

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### चरण ३: आफ्नो Conda वातावरण बनाउनुहोस्

तलका आदेशहरू आफ्नो कमान्ड-लाइन/टर्मिनलमा चलाउनुहोस्

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

कुनै समस्या आएमा [Conda वातावरण मार्गदर्शिका](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) हेर्नुहोस्।

## २. विकल्प D – क्लासिक Jupyter / Jupyter Lab (तपाईंको ब्राउजरमा)

> **यो कसका लागि हो?**  
> क्लासिक Jupyter इन्टरफेस मन पराउने वा VS Code बिना नोटबुक चलाउन चाहने जोसुकैका लागि।  

### चरण १: Jupyter स्थापना भएको सुनिश्चित गर्नुहोस्

Jupyter स्थानीय रूपमा सुरु गर्न, टर्मिनलमा/जानुहोस्, पाठ्यक्रम डाइरेक्टरीमा पुग्नुहोस् र यो चलाउनुहोस्:

```bash
jupyter notebook
```

वा

```bash
jupyterhub
```

यसले Jupyter इन्स्ट्यान्स सुरु गर्नेछ र पहुँच गर्ने URL कमान्ड-लाइन विन्डोमा देखाउनेछ।

URL मा गएपछि, तपाईंले पाठ्यक्रमको रूपरेखा देख्नुहुनेछ र कुनै पनि `*.ipynb` फाइलमा जान सक्नुहुनेछ। उदाहरणका लागि, `08-building-search-applications/python/oai-solution.ipynb`.

## ३. आफ्ना API कुञ्जीहरू थप्नुहोस्

कुनै पनि प्रकारको एप्लिकेसन बनाउँदा आफ्ना API कुञ्जीहरू सुरक्षित राख्नु महत्त्वपूर्ण हुन्छ। कुनै पनि API कुञ्जी सिधै आफ्नो कोडमा नराख्न हामी सिफारिस गर्छौँ। ती विवरणहरू सार्वजनिक रिपोमा कमिट गर्दा सुरक्षा समस्या हुन सक्छ, र कसैले दुरुपयोग गरेमा अनावश्यक खर्चसमेत लाग्न सक्छ।
Python का लागि `.env` फाइल बनाउने र Microsoft Foundry Models का प्रमाणहरू थप्ने चरणबद्ध मार्गदर्शिका यहाँ छ:

> **ध्यान दिनुहोस्:** यस खण्डले कुञ्जीमा आधारित [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) उदाहरणहरू कन्फिगर गर्छ। तपाईंको स्रोतले API कुञ्जीहरू निष्क्रिय गरेको छ भने, पाठ्यक्रमका लागि मात्र कुञ्जीहरू सक्षम नगर्नुहोस्: यसको सट्टा [कुञ्जीविहीन पाठ ०६ सेटअप](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) वा [पाठ १७](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)प्रयोग गर्नुहोस्। Foundry Local लाई क्लाउड कुञ्जी चाहिँदैन, तर प्रारम्भिक मोडेल/रनटाइम डाउनलोडका लागि नेटवर्क जडान चाहिन्छ र यसको प्रिभ्यु समर्थन अवधि अझै पुष्टि भएको छैन।

1. **आफ्नो परियोजना डाइरेक्टरीमा जानुहोस्**: टर्मिनल वा कमान्ड प्रम्प्ट खोल्नुहोस् र `.env` फाइल बनाउन चाहनुभएको परियोजनाको मूल डाइरेक्टरीमा जानुहोस्।

   ```bash
   cd path/to/your/project
   ```

2. **यो `.env` फाइल बनाउनुहोस्**: आफ्नो मनपर्ने टेक्स्ट एडिटर प्रयोग गरेर `.env`नामको नयाँ फाइल बनाउनुहोस्। कमान्ड लाइन प्रयोग गर्दै हुनुहुन्छ भने, तपाईं `touch` (Unix-आधारित प्रणालीहरूमा) वा `echo` (Windows मा):

   प्रयोग गर्न सक्नुहुन्छ:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **यो `.env` फाइल सम्पादन गर्नुहोस्**: यो `.env` फाइल टेक्स्ट एडिटरमा खोल्नुहोस् (जस्तै VS Code, Notepad++ वा अन्य कुनै एडिटर)। फाइलमा तलका लाइनहरू थप्नुहोस् र खाली ठाउँहरूमा आफ्नो Microsoft Foundry परियोजनाको वास्तविक endpoint र API कुञ्जी राख्नुहोस्:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फाइल सुरक्षित गर्नुहोस्**: परिवर्तनहरू सुरक्षित गरेर टेक्स्ट एडिटर बन्द गर्नुहोस्।

5. **स्थापना गर्नुहोस् `python-dotenv`**: यदि तपाईंले पहिले नै स्थापना गर्नुभएको छैन भने, वातावरण चरहरू `python-dotenv` फाइलबाट आफ्नो Python एप्लिकेसनमा लोड गर्न `.env` प्याकेज स्थापना गर्नुपर्नेछ। यसलाई यसरी स्थापना गर्न सक्नुहुन्छ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **आफ्नो Python स्क्रिप्टमा वातावरण चरहरू लोड गर्नुहोस्**: आफ्नो Python स्क्रिप्टमा `python-dotenv` फाइलबाट वातावरण चरहरू लोड गर्न `.env` प्याकेज प्रयोग गर्नुहोस्:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

यति नै हो! तपाईंले सफलतापूर्वक `.env` फाइल बनाउनुभएको छ, Microsoft Foundry Models का प्रमाणहरू थप्नुभएको छ र तिनलाई आफ्नो Python एप्लिकेसनमा लोड गर्नुभएको छ।

🔐 .env फाइल कहिल्यै कमिट नगर्नुहोस्—यो पहिले नै .gitignore मा छ।
प्रदायकका सम्पूर्ण निर्देशनहरू यहाँ छन् [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## ४. अब के गर्ने?

| म यो गर्न चाहन्छु…          | यहाँ जानुहोस्…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| पाठ १ सुरु गर्नुहोस्      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM प्रदायक सेटअप गर्नुहोस् | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| अन्य शिक्षार्थीहरूलाई भेट्नुहोस् | [हाम्रो Discord मा सामेल हुनुहोस्](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ५. समस्या समाधान

| लक्षण                                   | समाधान                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python लाई PATH मा थप्नुहोस् वा स्थापना गरेपछि टर्मिनल फेरि खोल्नुहोस्            |
| `pip` wheels बिल्ड गर्न सकिँदैन (Windows)       | `pip install --upgrade pip setuptools wheel` त्यसपछि फेरि प्रयास गर्नुहोस्।        |
| `ModuleNotFoundError: dotenv`             | चलाउनुहोस् `pip install -r requirements.txt` (env स्थापना भएको थिएन).   |
| Docker बिल्ड असफल हुन्छ *डिस्कमा ठाउँ बाँकी छैन*        | Docker Desktop ▸ *सेटिङहरू* ▸ *स्रोतहरू* → डिस्कको आकार बढाउनुहोस्। |
| VS Code ले कन्टेनरमा पुनः खोल्न बारम्बार सोध्छ         | तपाईंले दुवै विकल्प सक्रिय गर्नुभएको हुन सक्छ; एउटा मात्र छान्नुहोस् (venv **वा** कन्टेनर)|
| OpenAI 401 / 429 त्रुटिहरू                   | जाँच गर्नुहोस् `OPENAI_API_KEY` मान / अनुरोध दर सीमाहरू।             |
| Conda ले अनुरोध गरिएको Python फेला पार्न सक्दैन    | चयन गरिएको च्यानलमा उपलब्ध संस्करणहरू जाँच गर्नुहोस्, वा Python.org को रिलिजका लागि विकल्प A प्रयोग गर्नुहोस्। |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->